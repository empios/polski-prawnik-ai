#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hash_utils.py — Narzędzia SHA-256 dla gwarancji deterministyczności
======================================================================

Ten moduł realizuje kluczowe wymaganie GTMØ (AX₂): każdy artefakt wyjściowy
pipeline musi być opatrzony SHA-256 fingerprintem, aby umożliwić empiryczną
weryfikację powtarzalności wyników. Dwie osoby uruchamiające ten sam
skill na tym samym tekście na różnych maszynach powinny dostać identyczne
hashe — to jest obiektywny dowód determinizmu.

Koncepcyjnie hashujemy cztery rzeczy:

  1. INPUT HASH — SHA-256 kanonicznie znormalizowanego tekstu wejściowego.
     Normalizacja: dekodowanie UTF-8, strip białych znaków z końców.
     Cel: Ten sam tekst (niezależnie od "niewidzialnych" różnic w EOL itp.)
     daje ten sam hash wejściowy.

  2. ALGORITHM FINGERPRINT — SHA-256 wszystkich stałych GTMØ plus wersji.
     Cel: Zmiana dowolnej stałej (np. WEIERSTRASS_D_A) zmienia fingerprint.
     Jeśli ktoś uruchomi ten sam tekst, ale podmienił stałe, hashy się
     nie zgodzą, i natychmiast to wyjdzie.

  3. SEGMENT HASH — SHA-256 kanonicznie zserializowanego Φ⁹ dla segmentu
     (F³ + K⁶ + diagnostyka). Cel: verification "per segment" — jeśli
     jeden segment dał inny wynik między uruchomieniami, od razu widać
     który.

  4. OUTPUT HASH — SHA-256 pełnego JSON-u wyniku (z wyłączeniem samego
     pola output_hash, bo inaczej byłby cykl). Cel: globalny fingerprint
     całej analizy; porównanie dwóch hashów wyjściowych potwierdza
     identyczność wszystkiego: progi, klasyfikacje, segmenty.

Kanoniczna serializacja JSON używana w hashowaniu:
  - sort_keys=True (kolejność kluczy nieistotna)
  - separators=(',', ':') (brak białych znaków)
  - ensure_ascii=False (UTF-8 rodzimy, polskie znaki jak żyją)
  - nieużywane: indent, linia końcowa

Te ustawienia razem dają kanoniczną postać JSON (zgodnie z RFC 8785
Canonical JSON — choć nie w 100% ścisłą, wystarczająco stabilną dla
naszych potrzeb wewnątrz jednego pipeline'u).
"""

import hashlib
import json
from typing import Any, Dict


# =============================================================================
# PODSTAWOWE PRYMITYWY
# =============================================================================

def sha256_bytes(data: bytes) -> str:
    """Zwraca hex-digest SHA-256 dla surowych bajtów."""
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()


def sha256_text(text: str) -> str:
    """
    SHA-256 tekstu jako UTF-8 bez normalizacji.

    Używane dla pól, gdzie chcemy dokładną reprezentację bytową.
    Dla kanonicznego hashowania dokumentu wejściowego użyj
    `sha256_canonical_input_text`.
    """
    return sha256_bytes(text.encode('utf-8'))


def sha256_canonical_input_text(text: str) -> str:
    """
    SHA-256 kanonicznie znormalizowanego tekstu wejściowego.

    Normalizacja:
      - dekodowanie UTF-8 (już zrobione, bo przyjmujemy str)
      - strip() usuwa leading/trailing whitespace (w tym BOM, jeśli jest)
      - normalizacja końców linii: wszystkie wariantu (CRLF, CR) → LF

    Cel: aby tekst zachowywał się tak samo niezależnie od:
      - platformy (Windows/Linux/Mac EOL)
      - dodanych/brakujących znaków białych na początku/końcu
      - BOM dodanego przez Windows Notepad
    """
    # Normalizacja end-of-line
    normalized = text.replace('\r\n', '\n').replace('\r', '\n')
    # Strip leading/trailing whitespace (w tym newlines)
    normalized = normalized.strip()
    return sha256_bytes(normalized.encode('utf-8'))


def sha256_json_canonical(obj: Any) -> str:
    """
    SHA-256 kanonicznie zserializowanego JSON-u dowolnego obiektu.

    Kanoniczność:
      - sort_keys=True
      - separators=(',', ':')
      - ensure_ascii=False (czytelne polskie znaki w JSON, stabilne bajty UTF-8)

    Konsekwencje:
      - {'a': 1, 'b': 2} i {'b': 2, 'a': 1} dają ten sam hash ✓
      - float'y 0.5 i 0.50 dają ten sam hash (repr przez json.dumps)
      - int 5 i float 5.0 dają RÓŻNE hashy (bo "5" vs "5.0") — ostrożnie!
    """
    canonical = json.dumps(
        obj,
        ensure_ascii=False,
        sort_keys=True,
        separators=(',', ':'),
    )
    return sha256_bytes(canonical.encode('utf-8'))


# =============================================================================
# SPECYFICZNE HASHE DLA GTMØ
# =============================================================================

def compute_algorithm_fingerprint(gtmo_constants: Dict[str, Any]) -> str:
    """
    Oblicza SHA-256 wszystkich kanonicznych stałych GTMØ plus wersji.

    Argumentem jest słownik kluczy->wartości ze stałymi. Typowo wywołujący
    pakuje wszystkie stałe z `gtmo_pure_dse.py` (WEIERSTRASS_D_A, ...,
    K6_ALPHA, K6_C_BASE, etc.) plus string wersji.

    Liczby zespolone są rozkładane na dwie części (real, imag) dla
    zachowania stabilności serializacji: `complex` nie jest natywnie
    wspierany przez json.dumps.

    Cel: gdy ktoś zmieni np. WEIERSTRASS_D_A z 0.5 na 0.51, fingerprint
    się zmieni. Dwa uruchomienia z tymi samymi stałymi → ten sam
    fingerprint. Pozwala to wykryć "ciche" zmiany algorytmu.
    """
    # Defensywnie rozwijamy complex numbers
    fingerprint_dict = {}
    for key, value in gtmo_constants.items():
        if isinstance(value, complex):
            fingerprint_dict[f'{key}__real'] = float(value.real)
            fingerprint_dict[f'{key}__imag'] = float(value.imag)
        elif isinstance(value, list):
            # Lista może zawierać complex'y (np. JULIA_C_PARAMS)
            expanded = []
            for item in value:
                if isinstance(item, complex):
                    expanded.append({
                        'real': float(item.real),
                        'imag': float(item.imag),
                    })
                else:
                    expanded.append(item)
            fingerprint_dict[key] = expanded
        else:
            fingerprint_dict[key] = value
    return sha256_json_canonical(fingerprint_dict)


def compute_segment_hash(
    segment_text: str,
    phi9_structured: Dict[str, Any],
    gate: str,
    classification: Dict[str, Any],
) -> str:
    """
    SHA-256 dla pojedynczego segmentu.

    Obejmuje:
      - tekst segmentu (kanonicznie, ale bez strip — bo to część całości)
      - F³ × K⁶ × diagnostyka (pełny Φ⁹ result)
      - decyzja bramki (PASS|NIEROZSTRZYGALNY|...)
      - klasyfikacja (primary_kategoria, funktor, sygnały)

    Ten hash jest publikowany przy każdym segmencie w wyjściu JSON, co
    umożliwia verification per-segment. Jeśli w dwóch uruchomieniach
    segment A dał różne segment_hash, wiemy że coś niezgodnego się
    stało DLA TEGO KONKRETNEGO SEGMENTU — lokalizacja problemu szybka.

    Nie włączamy do hasha pola 'segment_hash' samego w sobie (cyrkularność).
    """
    payload = {
        'text': segment_text,
        'phi9': phi9_structured,
        'gate': gate,
        'classification': _strip_hash_fields(classification),
    }
    return sha256_json_canonical(payload)


def compute_output_hash(full_result: Dict[str, Any]) -> str:
    """
    SHA-256 pełnego wyniku analizy (z wyłączeniem samych pól hashowych).

    Przed hashowaniem ekstrahujemy i usuwamy:
      - meta.algorithm_fingerprint
      - meta.input_hash
      - meta.output_hash (ten właśnie liczymy, nie ma prawa być w payload'zie)
      - meta.hash_verification
      - z każdego segmentu: segment_hash

    Pola METADANE ŚRODOWISKA — wykluczone z output_hash (BUG-2 FIX):
      - meta.timestamp_utc  — niedeterministyczne (czas uruchomienia)
      - meta.elapsed_sec    — niedeterministyczne (czas wykonania)
      - meta.environment    — nazwa środowiska (claude_ai/claude_code/forced)
                              opisowa, nie wpływa na wyniki analizy
      - meta.lemmatizer_backend — backend lematyzatora (spacy/naive_stemmer)
                                   UWAGA: lematyzator w v3.0 NIE jest jeszcze
                                   podpięty do klasyfikatora — jest zarejestrowany
                                   w algorithm_fingerprint (poprawnie), ale nie
                                   wpływa na wyniki klasyfikacji. Wliczanie go
                                   do output_hash tworzyłoby fałszywy alarm
                                   "nieterminizmu" gdy środowisko zmienia
                                   dostępność spaCy (np. instalacja/deinstalacja).
                                   Gdy v3.1 podepnie lematyzator do klasyfikatora,
                                   to pole wróci do output_hash.
      - meta.lemmatizer_id  — z tego samego powodu co lemmatizer_backend

    UWAGA: meta.backend (backend embeddingów: char_ngram_md5 / herbert_layer6)
    NIE jest wykluczony — bo backend embeddingów FAKTYCZNIE wpływa na wyniki
    (różne embeddingi → różne D/S/E). Zmiana backendu = inna analiza.

    To jest hash "pełnego stanu wyniku analitycznego". Jego niezmienność między
    uruchomieniami jest dowodem, że CAŁY pipeline (od segmentacji, przez GTMØ,
    progi, klasyfikację) zachowuje się deterministycznie dla tego backendu.
    """
    # Głęboka kopia przez JSON roundtrip dla bezpieczeństwa mutacji
    result_copy = json.loads(json.dumps(full_result, ensure_ascii=False))

    # Usuń pola hashowe + niedeterministyczne/metadane-środowiska
    if 'meta' in result_copy and isinstance(result_copy['meta'], dict):
        for field in (
            'algorithm_fingerprint',
            'input_hash',
            'output_hash',
            'hash_verification',
            'timestamp_utc',      # niedeterministyczne (czas uruchomienia)
            'elapsed_sec',        # niedeterministyczne (czas wykonania)
            'environment',        # metadana środowiska, nie wpływa na wyniki
            'lemmatizer_backend', # BUG-2 FIX: lematyzator nie podpięty do
            'lemmatizer_id',      #   klasyfikatora w v3.0 — nie wpływa na wyniki
        ):
            result_copy['meta'].pop(field, None)

    # Usuń segment_hash z każdego segmentu
    for seg in result_copy.get('segments', []):
        if isinstance(seg, dict):
            seg.pop('segment_hash', None)

    return sha256_json_canonical(result_copy)


def _strip_hash_fields(obj: Dict[str, Any]) -> Dict[str, Any]:
    """
    Usuwa zagnieżdżone pola zawierające słowo "hash" (case-insensitive)
    z kopii obiektu. Wywołujemy to dla classification, żeby ewentualne
    przyszłe hash fields tam nie tworzyły cykli.
    """
    if not isinstance(obj, dict):
        return obj
    result = {}
    for k, v in obj.items():
        if 'hash' in k.lower():
            continue
        if isinstance(v, dict):
            result[k] = _strip_hash_fields(v)
        elif isinstance(v, list):
            result[k] = [_strip_hash_fields(item) if isinstance(item, dict) else item
                         for item in v]
        else:
            result[k] = v
    return result


# =============================================================================
# WERYFIKACJA
# =============================================================================

def verify_hashes(result: Dict[str, Any]) -> Dict[str, Any]:
    """
    Waliduje zgodność wszystkich zadeklarowanych hashów w wyniku.

    Przelicza output_hash z bieżących danych i porównuje z zadeklarowanym.
    Przelicza segment_hash dla każdego segmentu i porównuje.

    Returns:
        dict z raportem weryfikacji:
          {
            'output_hash_valid': bool,
            'output_hash_declared': str,
            'output_hash_recomputed': str,
            'segments_verified': int,
            'segments_invalid': [ {id, declared, recomputed}, ... ]
          }

    Ta funkcja jest narzędziem audytu — uruchamiana post-hoc na
    zapisanym JSON-ie pozwala zweryfikować, czy plik nie został
    zmodyfikowany po zapisie (tamperproofing).
    """
    report = {
        'output_hash_valid': None,
        'output_hash_declared': None,
        'output_hash_recomputed': None,
        'segments_verified': 0,
        'segments_invalid': [],
    }

    # Zweryfikuj output_hash
    declared_output = result.get('meta', {}).get('output_hash')
    recomputed_output = compute_output_hash(result)
    report['output_hash_declared'] = declared_output
    report['output_hash_recomputed'] = recomputed_output
    report['output_hash_valid'] = (declared_output == recomputed_output)

    # Zweryfikuj per-segment hashe
    for seg in result.get('segments', []):
        seg_id = seg.get('id')
        declared_seg_hash = seg.get('segment_hash')
        # Przelicz dla tego segmentu
        recomputed_seg_hash = compute_segment_hash(
            segment_text=seg.get('text', ''),
            phi9_structured=seg.get('phi9', {}),
            gate=seg.get('gate', ''),
            classification=seg.get('classification', {}),
        )
        if declared_seg_hash == recomputed_seg_hash:
            report['segments_verified'] += 1
        else:
            report['segments_invalid'].append({
                'id': seg_id,
                'declared': declared_seg_hash,
                'recomputed': recomputed_seg_hash,
            })

    return report


# =============================================================================
# SELF-TEST
# =============================================================================

if __name__ == "__main__":
    # Demonstracja wszystkich funkcji hashowych na realnych danych
    print("=" * 60)
    print("hash_utils.py — SELF-TEST")
    print("=" * 60)

    # Test 1: Stabilność sha256_canonical_input_text dla różnych EOL
    t1_unix = "Artykuł 1.\nWszyscy ludzie rodzą się wolni."
    t1_win = "Artykuł 1.\r\nWszyscy ludzie rodzą się wolni."
    t1_mac = "Artykuł 1.\rWszyscy ludzie rodzą się wolni."
    t1_space = "  Artykuł 1.\nWszyscy ludzie rodzą się wolni.  \n\n"
    h1_unix = sha256_canonical_input_text(t1_unix)
    h1_win = sha256_canonical_input_text(t1_win)
    h1_mac = sha256_canonical_input_text(t1_mac)
    h1_space = sha256_canonical_input_text(t1_space)
    print(f"\nTest 1: Kanoniczna normalizacja EOL/whitespace")
    print(f"  Unix  : {h1_unix[:16]}...")
    print(f"  Win   : {h1_win[:16]}...")
    print(f"  Mac   : {h1_mac[:16]}...")
    print(f"  Spaces: {h1_space[:16]}...")
    assert h1_unix == h1_win == h1_mac == h1_space, \
        "FAIL: Kanoniczne normalizacje powinny dać ten sam hash"
    print("  -> WSZYSTKIE IDENTYCZNE (OK)")

    # Test 2: sha256_json_canonical niezależność od kolejności kluczy
    d1 = {'a': 1, 'b': 2, 'c': {'x': 10, 'y': 20}}
    d2 = {'c': {'y': 20, 'x': 10}, 'b': 2, 'a': 1}
    h2_1 = sha256_json_canonical(d1)
    h2_2 = sha256_json_canonical(d2)
    print(f"\nTest 2: Kanoniczny JSON niezależny od kolejności")
    print(f"  d1: {h2_1[:16]}...")
    print(f"  d2: {h2_2[:16]}...")
    assert h2_1 == h2_2
    print("  -> IDENTYCZNE (OK)")

    # Test 3: algorithm_fingerprint uwzględnia complex numbers
    constants_a = {
        'WEIERSTRASS_D_A': 0.5,
        'K6_C_BASE': complex(-0.8, 0.156),
        'JULIA_C_PARAMS': [complex(-0.8, 0.156), complex(-0.7, 0.27)],
        'version': 'v10.0',
    }
    constants_b = dict(constants_a)  # identyczna kopia
    constants_c = dict(constants_a)
    constants_c['WEIERSTRASS_D_A'] = 0.51  # zmienione!
    fp_a = compute_algorithm_fingerprint(constants_a)
    fp_b = compute_algorithm_fingerprint(constants_b)
    fp_c = compute_algorithm_fingerprint(constants_c)
    print(f"\nTest 3: Algorithm fingerprint")
    print(f"  A (oryginał): {fp_a[:16]}...")
    print(f"  B (kopia):    {fp_b[:16]}...")
    print(f"  C (0.5→0.51): {fp_c[:16]}...")
    assert fp_a == fp_b, "Identyczne stałe → ten sam fingerprint"
    assert fp_a != fp_c, "Zmiana stałej → inny fingerprint"
    print("  -> A==B, A!=C (OK)")

    # Test 4: verify_hashes roundtrip
    fake_result = {
        'meta': {
            'input_hash': 'abc',
            'algorithm_fingerprint': 'def',
        },
        'segments': [
            {
                'id': 1,
                'text': 'Test segment.',
                'phi9': {'F3': {'D': 0.5, 'S': 0.6, 'E': 0.3}},
                'gate': 'PASS',
                'classification': {'primary_kategoria': 'KRZ_IMP'},
            }
        ]
    }
    # Doliczamy segment_hash i output_hash
    seg = fake_result['segments'][0]
    seg['segment_hash'] = compute_segment_hash(
        seg['text'], seg['phi9'], seg['gate'], seg['classification']
    )
    fake_result['meta']['output_hash'] = compute_output_hash(fake_result)
    verification = verify_hashes(fake_result)
    print(f"\nTest 4: Weryfikacja hashów")
    print(f"  output_hash_valid: {verification['output_hash_valid']}")
    print(f"  segments_verified: {verification['segments_verified']}")
    print(f"  segments_invalid:  {len(verification['segments_invalid'])}")
    assert verification['output_hash_valid']
    assert verification['segments_verified'] == 1
    assert len(verification['segments_invalid']) == 0
    print("  -> WERYFIKACJA POZYTYWNA (OK)")

    print("\n" + "=" * 60)
    print("SELF-TEST ZAKOŃCZONY POMYŚLNIE")
    print("=" * 60)
