#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
classify_segment.py v3.0 — Klasyfikator typu wnioskowania
==========================================================

Wersja 3.0 wprowadza trzy zasadnicze rozszerzenia wobec v2.0:

1. SLIDING-WINDOW MATCHING dla sygnałów wieloczłonowych
   ------------------------------------------------------
   Sygnał z polem `anchors` (lista wzorców) + `token_distance` (liczba
   tokenów) matchuje, gdy WSZYSTKIE anchors pojawiają się w oknie
   `token_distance` tokenów whitespace-split. Zastępuje mało precyzyjny
   regex typu `\\bjeżeli\\b[^.!?]{1,300}\\bto\\b` — stary wzorzec liczył
   znaki, nowy liczy słowa, co jest semantycznie prawidłowe (długie zdanie
   z wieloma przecinkami nie rozmywa matchu).

   Algorytm:
     a) Tokenizacja whitespace-split (deterministyczna, bez modelu).
        Każdy token dostaje indeks pozycji (0-indexed).
     b) Dla każdego anchora znajdź wszystkie pozycje matchowania w tekście.
        Mapuj offset znakowy na indeks tokenu (najbliższy token przed offsetem).
     c) Sprawdź, czy istnieje kombinacja pozycji (po jednej z każdego anchora),
        taka że max(positions) - min(positions) ≤ token_distance.
     d) Jeśli tak — sygnał trafiony. Jeśli nie — nie trafiony.

2. FORCE_OVERRIDE — short-circuit priorytetowy
   ---------------------------------------------
   Sygnał z flagą `force_override: true` wygrywa NATYCHMIAST, niezależnie
   od wag ważonego głosowania. Gdy wiele sygnałów z tą flagą matchuje,
   wygrywa ten z najwyższą sumą wag. W praktyce używane dla DEF_LEGAL —
   definicja legalna zawsze bije inne interpretacje.

3. GATE_HINTS — synergia z bramką GTMØ
   ---------------------------------------
   Kategoria (poprzez sygnały, które jej należą) może dostarczyć pole
   `gate_hints` interpretujące wartości F³ w kontekście kategorii:
     - expect_low_S: True → niska S jest SPODZIEWANĄ właściwością (nie
       anomalią sugerującą entymemat). Przykład: COLLIS — reguła kolizyjna
       derogująca inną zawsze ma niższą stabilność wektora.
     - expect_high_E: True → wysoka E jest właściwością kategorii.
       Przykład: AXIO_GEN — klauzule ocenne z natury mają rozmytą semantykę.

   Klasyfikator PRZEKAZUJE gate_hints do wyniku klasyfikacji jako pole
   `gate_explanation`. NIE modyfikuje decyzji bramki (zachowany twardy
   rozdział F³ vs leksykon), tylko wzbogaca interpretację w raporcie DOCX.

Moduł wymaga obecności `lemmatize_text.py` w tym samym katalogu (dla
przyszłego rozszerzenia o lemmatized patterns — obecnie klasyfikator
działa tylko na raw tekście).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from segment_text import Segment


# =============================================================================
# ŁADOWANIE LEKSYKONU
# =============================================================================

_LEKSYKON_CACHE: Dict[str, Any] = {'data': None, 'compiled_signals': None}


def _compile_pattern(pattern_str: str) -> re.Pattern:
    """Kompiluje wzorzec regex z flagami IGNORECASE | UNICODE | DOTALL."""
    return re.compile(pattern_str, re.IGNORECASE | re.UNICODE | re.DOTALL)


def _load_leksykon(path: Path) -> Dict[str, Any]:
    """
    Ładuje leksykon i kompiluje regexy z cachingiem modułowym.

    Obsługuje dwa typy sygnałów:
      - LEGACY (v2.0 compat): pole `pattern` (pojedynczy regex).
      - NOWY (v3.0): pole `anchors` (lista dict z `pattern`) + `token_distance`.

    Oba typy mogą mieć `konteksty_wykluczajace`, `force_override`, `gate_hints`.
    """
    if _LEKSYKON_CACHE['data'] is not None and _LEKSYKON_CACHE['loaded_from'] == str(path):
        return _LEKSYKON_CACHE

    data = json.loads(path.read_text(encoding='utf-8'))

    compiled = []
    for sig in data['sygnaly']:
        entry: Dict[str, Any] = {
            'id': sig['id'],
            'kategoria': sig['kategoria'],
            'funktor': sig['funktor'],
            'sila': sig['sila'],
            'opis': sig.get('opis', ''),
            'force_override': sig.get('force_override', False),
            'gate_hints': sig.get('gate_hints', {}),
            'exclusions': [_compile_pattern(ex) for ex in sig.get('konteksty_wykluczajace', [])],
            'type': None,
        }

        if 'anchors' in sig:
            # Nowy schemat v3.0 — sliding window matching
            entry['type'] = 'anchors'
            entry['anchors'] = [_compile_pattern(a['pattern']) for a in sig['anchors']]
            entry['token_distance'] = sig.get('token_distance', 20)
        elif 'pattern' in sig:
            # Legacy schemat v2.0 — single regex
            entry['type'] = 'pattern'
            entry['pattern'] = _compile_pattern(sig['pattern'])
        else:
            raise ValueError(
                f"Sygnał {sig['id']} nie ma ani 'pattern', ani 'anchors' — pomijam"
            )

        compiled.append(entry)

    _LEKSYKON_CACHE['data'] = data
    _LEKSYKON_CACHE['compiled_signals'] = compiled
    _LEKSYKON_CACHE['loaded_from'] = str(path)
    return _LEKSYKON_CACHE


# =============================================================================
# SLIDING-WINDOW MATCHING — NOWY ALGORYTM v3.0
# =============================================================================

_TOKEN_SPLIT_RE = re.compile(r"\S+")


def _tokenize_with_positions(text: str) -> List[Tuple[str, int, int]]:
    """
    Tokenizuje tekst whitespace-split, zwraca listę (token, start_char, end_char).

    To jest prosta, deterministyczna tokenizacja — nie wymaga modelu NLP.
    Indeks tokenu w liście jest jego "numerem słowa".

    Przykład:
      _tokenize_with_positions("Ala ma kota.")
      → [('Ala', 0, 3), ('ma', 4, 6), ('kota.', 7, 12)]
    """
    return [(m.group(0), m.start(), m.end()) for m in _TOKEN_SPLIT_RE.finditer(text)]


def _char_offset_to_token_idx(char_offset: int, tokens: List[Tuple[str, int, int]]) -> int:
    """
    Zamienia pozycję znakową na indeks tokenu (binary search).
    Zwraca indeks tokenu, w którego zakresie znajduje się offset, lub
    najbliższy poprzedni token jeśli offset trafia w biały znak.
    """
    # Linear scan wystarczy dla segmentów do ~1000 tokenów
    for i, (tok, start, end) in enumerate(tokens):
        if char_offset < end:
            return i
    return len(tokens) - 1  # offset za końcem — ostatni token


def _match_anchors_in_window(
    anchors: List[re.Pattern],
    text: str,
    max_token_distance: int,
) -> Optional[Tuple[int, int]]:
    """
    Sprawdza, czy wszystkie anchors pojawiają się w oknie token_distance tokenów.

    Zwraca (token_idx_min, token_idx_max) pierwszego trafionego okna lub None.

    Algorytm:
      1. Dla każdego anchora zbierz listę pozycji (token indices) gdzie trafia.
      2. Wykonaj iloczyn kartezjański (dla małej liczby trafień — realistycznie
         ≤3 matches/anchor, ≤3 anchors = ≤27 kombinacji — akceptowalne).
      3. Dla każdej kombinacji sprawdź max-min ≤ max_token_distance.
      4. Zwróć pierwszą pasującą.

    Ostrzeżenie wydajnościowe: dla bardzo powszechnych anchorów
    (np. "\\bto\\b" w długim tekście) liczba matches może być duża. W
    obecnej implementacji limituję do 10 najwcześniejszych matches per anchor.
    """
    if not anchors:
        return None

    tokens = _tokenize_with_positions(text)
    if not tokens:
        return None

    # Znajdź pozycje każdego anchora
    MAX_MATCHES_PER_ANCHOR = 10
    all_positions = []
    for anchor_pat in anchors:
        positions = []
        for m in anchor_pat.finditer(text):
            if len(positions) >= MAX_MATCHES_PER_ANCHOR:
                break
            positions.append(_char_offset_to_token_idx(m.start(), tokens))
        if not positions:
            # Ten anchor nie trafił w ogóle — cały sygnał nie trafia
            return None
        all_positions.append(sorted(set(positions)))

    # Iloczyn kartezjański — sprawdź każdą kombinację
    from itertools import product
    for combo in product(*all_positions):
        span = max(combo) - min(combo)
        if span <= max_token_distance:
            return (min(combo), max(combo))

    return None


def _signal_matches(sig: Dict[str, Any], text: str) -> bool:
    """
    Sprawdza czy dany sygnał matchuje do tekstu.

    Obsługuje oba typy schematu (pattern / anchors) + konteksty wykluczające.
    """
    if sig['type'] == 'pattern':
        if not sig['pattern'].search(text):
            return False
    elif sig['type'] == 'anchors':
        window = _match_anchors_in_window(
            sig['anchors'], text, sig['token_distance']
        )
        if window is None:
            return False
    else:
        return False

    # Sprawdź wykluczenia
    for ex_pat in sig['exclusions']:
        if ex_pat.search(text):
            return False

    return True


# =============================================================================
# ZBIERANIE MATCHED SIGNALS
# =============================================================================

def _find_matching_signals(text: str, compiled_signals: List[Dict]) -> List[Dict]:
    """
    Zwraca listę sygnałów które trafiają w tekst — oba typy schematu.
    """
    found = []
    for sig in compiled_signals:
        if _signal_matches(sig, text):
            # Dodaj informację o matched_text (dla raportowania)
            if sig['type'] == 'pattern':
                m = sig['pattern'].search(text)
                matched_text = m.group(0) if m else ''
            else:
                # Dla anchors — konkatenujemy nazwy anchorów
                matched_text = (
                    f"[anchors, token_distance≤{sig['token_distance']}]"
                )
            found.append({
                'id': sig['id'],
                'matched_text': matched_text,
                'kategoria': sig['kategoria'],
                'funktor': sig['funktor'],
                'sila': sig['sila'],
                'opis': sig['opis'],
                'force_override': sig['force_override'],
                'gate_hints': sig['gate_hints'],
                'type': sig['type'],
            })

    # Stabilna kolejność dla determinizmu
    found.sort(key=lambda s: (s['kategoria'], s['id']))
    return found


# =============================================================================
# GŁOSOWANIE Z FORCE_OVERRIDE
# =============================================================================

def _weighted_vote_v3(signals: List[Dict]) -> Optional[Dict]:
    """
    Rozstrzyga klasyfikację z uwzględnieniem force_override.

    Algorytm:
      1. Jeśli jakiekolwiek sygnały mają force_override=True:
         - Zbierz je wszystkie (ignoruj pozostałe).
         - Policz wagi (A=2, B=1).
         - Zwycięzca to kategoria o najwyższej sumie wag.
         - Tiebreak alfabetyczny.
      2. W przeciwnym razie: klasyczne ważone głosowanie po wszystkich sygnałach.
    """
    if not signals:
        return None

    # Sprawdź force_override
    force_signals = [s for s in signals if s['force_override']]
    pool = force_signals if force_signals else signals

    scores: Dict[str, int] = {}
    first_seen: Dict[str, Dict] = {}
    a_count: Dict[str, int] = {}

    for sig in pool:
        cat = sig['kategoria']
        weight = 2 if sig['sila'] == 'A' else 1
        scores[cat] = scores.get(cat, 0) + weight
        if cat not in first_seen:
            first_seen[cat] = sig
        if sig['sila'] == 'A':
            a_count[cat] = a_count.get(cat, 0) + 1

    sorted_cats = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    winner = sorted_cats[0][0]

    return {
        'primary_kategoria': winner,
        'primary_funktor': first_seen[winner]['funktor'],
        'score': sorted_cats[0][1],
        'a_signals': a_count.get(winner, 0),
        'all_scores': dict(scores),
        'decided_by_force_override': bool(force_signals),
    }


# =============================================================================
# AGREGACJA GATE_HINTS
# =============================================================================

def _aggregate_gate_hints(matching_signals: List[Dict], winner_kategoria: str) -> Dict[str, Any]:
    """
    Scala gate_hints z sygnałów zwycięzcy w jeden słownik dla raportu DOCX.

    Logika: gate_hints wygranej kategorii wygrywają, jeżeli są obecne w
    przynajmniej jednym z jej sygnałów. Jeśli nie, zwraca pusty słownik.

    Pola agregowane:
      - expect_low_S (bool) — any_of wśród zwycięskich sygnałów
      - expect_high_E (bool) — any_of
      - gate_suppression_reason (str) — konkatenacja unikalnych powodów
    """
    winner_sigs = [s for s in matching_signals if s['kategoria'] == winner_kategoria]
    merged: Dict[str, Any] = {}

    expect_low_S = any(s['gate_hints'].get('expect_low_S') for s in winner_sigs)
    expect_high_E = any(s['gate_hints'].get('expect_high_E') for s in winner_sigs)
    reasons = []
    for s in winner_sigs:
        r = s['gate_hints'].get('gate_suppression_reason')
        if r and r not in reasons:
            reasons.append(r)

    if expect_low_S:
        merged['expect_low_S'] = True
    if expect_high_E:
        merged['expect_high_E'] = True
    if reasons:
        merged['gate_suppression_reasons'] = reasons

    return merged


# =============================================================================
# REKONSTRUKCJA P → W (bez zmian vs v2.0, ale z adaptacją do force_override)
# =============================================================================

IMP_RECONSTRUCTION_PATTERNS = [
    (r'\bjeżeli\b\s+(.+?)\s*,\s*(?:to\s+)?(.+?)\s*[.!?;]', 'jeżeli-to'),
    (r'\bo\s+ile\b\s+(.+?)\s*,?\s*to\s+(.+?)\s*[.!?;]', 'o-ile-to'),
    (r'\bw\s+przypadku\s+gdy\b\s+(.+?)\s*,\s*(.+?)\s*[.!?;]', 'w-przypadku-gdy'),
]
_IMP_COMPILED = [(re.compile(p, re.IGNORECASE | re.UNICODE | re.DOTALL), n)
                 for p, n in IMP_RECONSTRUCTION_PATTERNS]


def _reconstruct_argument_structure(text: str, category: str) -> Dict[str, Any]:
    result = {'premises_explicit': [], 'premises_implicit': [], 'conclusion': None}
    if category not in ('KRZ_IMP', 'KRZ_IMP_DEF'):
        return result
    for pat, name in _IMP_COMPILED:
        m = pat.search(text)
        if m:
            ant, cons = m.group(1).strip(), m.group(2).strip()
            if ant and cons:
                result['premises_explicit'].append(ant)
                result['conclusion'] = cons
                return result
    result['premises_implicit'] = [
        '[REKONSTRUKCJA] P: poprzednik (nie znaleziono automatycznie)',
        '[REKONSTRUKCJA] W: następnik (nie znaleziono automatycznie)',
    ]
    return result


# =============================================================================
# NAZWY KATEGORII — ROZSZERZONE O v3.0
# =============================================================================

REASONING_TYPE_NAMES = {
    # v2.0
    'KRZ_IMP':    'Wnioskowanie warunkowe (implikacja →)',
    'KRZ_IMP_DEF': 'Implikacja obalalna (defeasible →ᵈ)',
    'KRZ_KONJ':   'Koniunkcja (∧)',
    'KRZ_ALT':    'Alternatywa nierozłączna (∨)',
    'KRZ_ALT_X':  'Alternatywa rozłączna (⊻)',
    'KRZ_NEG':    'Negacja logiczna (¬)',
    'KRZ_ROWW':   'Równoważność logiczna (↔)',
    'SYL_SaP':    'Zdanie ogólne twierdzące (∀)',
    'SYL_SeP':    'Zdanie ogólne przeczące (∀¬)',
    'SYL_SiP':    'Zdanie szczegółowe twierdzące (∃)',
    'SYL_SoP':    'Zdanie szczegółowe przeczące (∃¬)',
    'PRA_SIMILE': 'Argumentum a simile — analogia (≈)',
    'PRA_MAIORI': 'A maiori ad minus (≫)',
    'PRA_MINORI': 'A minori ad maius (≪)',
    'PRA_CONTR':  'Argumentum a contrario (¬≈)',
    'PRA_INSTR':  'Dyrektywa instrumentalna (⊢)',
    'NORM_OBL':   'Obowiązek normatywny deontyczny (O)',
    'NORM_PERM':  'Uprawnienie — permisja deontyczna (P)',
    'NORM_PROH':  'Zakaz normatywny — prohibicja deontyczna (F)',
    'DEF_LEGAL':  'Definicja legalna stipulatywna (≔)',
    'PRES_LEGAL': 'Presumpcja prawna — domniemanie (δ)',
    # NEW v3.0
    'TEMPORAL':   'Logika temporalna — warunek czasowy (T)',
    'COLLIS':     'Reguła kolizyjna — lex specialis/posterior (⚔)',
    'EPIS':       'Epistemika dowodowa (E_d)',
    'AXIO_GEN':   'Klauzula ocenna — norma otwarta (⟨α⟩)',
    'IMPL_CONV':  'Implikatura konwersacyjna — brak sygnałów (~>)',
    'NIEROZSTRZYGALNY': 'Nierozstrzygalny — D poniżej progu GTMØ',
}


# =============================================================================
# GŁÓWNA FUNKCJA KLASYFIKACJI
# =============================================================================

def classify_segment(seg: Segment, compiled_signals: List[Dict]) -> Dict[str, Any]:
    """
    Klasyfikuje pojedynczy segment — v3.0 z force_override + gate_hints.

    Interfejs identyczny z v2.0 — zwraca dict z polami używanymi przez
    run_pipeline.py i generate_report.js. Nowe pole: `gate_explanation`.
    """
    text = seg.text
    gate = seg.gate

    if gate == 'NIEROZSTRZYGALNY':
        return {
            'reasoning_type': REASONING_TYPE_NAMES['NIEROZSTRZYGALNY'],
            'primary_kategoria': 'NIEROZSTRZYGALNY',
            'primary_funktor': '?',
            'certainty': 'NIEROZSTRZYGALNY_GTMO',
            'signals': [],
            'premises_explicit': [],
            'premises_implicit': [],
            'conclusion': None,
            'gaps': [
                'Segment otrzymał gate=NIEROZSTRZYGALNY — niska determinacja D. '
                'Klasyfikacja leksykonowa pominięta.'
            ],
            'gate_reason': 'D < D_thresh',
            'gate_explanation': {},
        }

    signals = _find_matching_signals(text, compiled_signals)

    if not signals:
        gaps = []
        if gate == 'ENTYM_SUSPECTED':
            gaps.append('Gate=ENTYM_SUSPECTED (niska S) + brak sygnałów leksykonu ⇒ prawdopodobny entymemat.')
        elif gate == 'IMPL_SUSPECTED':
            gaps.append('Gate=IMPL_SUSPECTED (wysoka E) + brak sygnałów ⇒ prawdopodobna implikatura konwersacyjna.')
        else:
            gaps.append('Brak sygnałów leksykonowych. Segment może być opisowy.')
        return {
            'reasoning_type': REASONING_TYPE_NAMES['IMPL_CONV'],
            'primary_kategoria': 'IMPL_CONV',
            'primary_funktor': '~>',
            'certainty': 'BRAK_SYGNAŁÓW',
            'signals': [],
            'premises_explicit': [],
            'premises_implicit': [],
            'conclusion': None,
            'gaps': gaps,
            'gate_explanation': {},
        }

    # Rozstrzygnięcie głosowania z force_override
    vote = _weighted_vote_v3(signals)
    primary = vote['primary_kategoria']
    certainty = 'ZAKOTWICZONA' if vote['a_signals'] > 0 else 'SŁABA'
    if vote['decided_by_force_override']:
        certainty = 'ZAKOTWICZONA_FORCE'  # jeszcze wyższa pewność

    struct = _reconstruct_argument_structure(text, primary)

    # Gate hints — scalamy z wygranej kategorii
    gate_explanation = _aggregate_gate_hints(signals, primary)

    # Podnieś flagi z bramki jako gaps (zależnie od gate_explanation)
    gaps = []
    if gate == 'ENTYM_SUSPECTED':
        if gate_explanation.get('expect_low_S'):
            gaps.append(
                'Bramka sygnalizuje ENTYM_SUSPECTED (niska S), ALE klasyfikacja '
                f'jako {primary} przewiduje niższą S jako właściwość kategorii '
                '(nie anomalię). Gate explanation stosuje się.'
            )
        else:
            gaps.append(
                f'Bramka ENTYM_SUSPECTED + kategoria {primary} (bez expect_low_S) '
                '⇒ ukryta przesłanka możliwa (entymemat).'
            )
    elif gate == 'IMPL_SUSPECTED':
        if gate_explanation.get('expect_high_E'):
            gaps.append(
                'Bramka sygnalizuje IMPL_SUSPECTED (wysoka E), ALE klasyfikacja '
                f'jako {primary} przewiduje wyższą E jako właściwość kategorii. '
                'Gate explanation stosuje się.'
            )
        else:
            gaps.append(
                f'Bramka IMPL_SUSPECTED + kategoria {primary} (bez expect_high_E) '
                '⇒ implikatura konwersacyjna możliwa.'
            )

    return {
        'reasoning_type': REASONING_TYPE_NAMES.get(primary, f'Nieznany: {primary}'),
        'primary_kategoria': primary,
        'primary_funktor': vote['primary_funktor'],
        'certainty': certainty,
        'signals': signals,
        'vote_scores': vote['all_scores'],
        'decided_by_force_override': vote['decided_by_force_override'],
        'premises_explicit': struct['premises_explicit'],
        'premises_implicit': struct['premises_implicit'],
        'conclusion': struct['conclusion'],
        'gaps': gaps,
        'gate_explanation': gate_explanation,
    }


def classify_all_segments(segments: List[Segment], leksykon_path: Path) -> List[Segment]:
    """Klasyfikuje wszystkie segmenty. Mutuje seg.classification in-place."""
    cache = _load_leksykon(leksykon_path)
    compiled = cache['compiled_signals']
    for seg in segments:
        seg.classification = classify_segment(seg, compiled)
    return segments


# =============================================================================
# WALIDACJA LEKSYKONU (nowe w v3.0 — executable spec)
# =============================================================================

def validate_lexicon(leksykon_path: Path) -> Dict[str, Any]:
    """
    Sprawdza wszystkie test_positive / test_negative fixtures z leksykonu.
    Zwraca raport z liczbą trafień, niepowodzeń, i listami błędnych sygnałów.

    Użycie: `python3 classify_segment.py validate leksykon.json`
    """
    cache = _load_leksykon(leksykon_path)
    compiled = cache['compiled_signals']
    data = cache['data']

    pos_fails = []
    neg_fails = []
    pos_total = 0
    neg_total = 0

    # Zbierz sygnały z testami
    for sig_raw in data['sygnaly']:
        sig_compiled = next(s for s in compiled if s['id'] == sig_raw['id'])
        for pos in sig_raw.get('test_positive', []):
            pos_total += 1
            if not _signal_matches(sig_compiled, pos):
                pos_fails.append({'sig_id': sig_raw['id'], 'text': pos})
        for neg in sig_raw.get('test_negative', []):
            neg_total += 1
            if _signal_matches(sig_compiled, neg):
                neg_fails.append({'sig_id': sig_raw['id'], 'text': neg})

    return {
        'pos_total': pos_total,
        'pos_fails': pos_fails,
        'neg_total': neg_total,
        'neg_fails': neg_fails,
        'total_tests': pos_total + neg_total,
        'total_failures': len(pos_fails) + len(neg_fails),
        'coverage': (pos_total + neg_total - len(pos_fails) - len(neg_fails)) / (pos_total + neg_total) if (pos_total + neg_total) > 0 else 0,
    }


# =============================================================================
# SELF-TEST
# =============================================================================

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == 'validate':
        path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).parent / 'leksykon.json'
        report = validate_lexicon(path)
        print(f"=== WALIDACJA LEKSYKONU {path.name} ===")
        print(f"Testy ogółem: {report['total_tests']} "
              f"({report['pos_total']} pos + {report['neg_total']} neg)")
        print(f"Niepowodzenia: {report['total_failures']} "
              f"({len(report['pos_fails'])} false neg + {len(report['neg_fails'])} false pos)")
        print(f"Pokrycie: {report['coverage']*100:.2f}%")
        if report['pos_fails']:
            print(f"\nFalse negatives (test_positive nie trafia):")
            for f in report['pos_fails'][:20]:
                print(f"  {f['sig_id']:15s}: \"{f['text'][:85]}\"")
        if report['neg_fails']:
            print(f"\nFalse positives (test_negative trafia):")
            for f in report['neg_fails'][:20]:
                print(f"  {f['sig_id']:15s}: \"{f['text'][:85]}\"")
        sys.exit(0 if report['total_failures'] == 0 else 1)

    # Standard self-test
    print("=" * 70)
    print("classify_segment.py v3.0 — SELF-TEST")
    print("=" * 70)

    leksykon_path = Path(__file__).parent / 'leksykon.json'
    cache = _load_leksykon(leksykon_path)
    compiled = cache['compiled_signals']
    print(f"\nZaładowano leksykon: {len(compiled)} sygnałów")

    n_pattern = sum(1 for s in compiled if s['type'] == 'pattern')
    n_anchors = sum(1 for s in compiled if s['type'] == 'anchors')
    n_force = sum(1 for s in compiled if s['force_override'])
    n_hints = sum(1 for s in compiled if s['gate_hints'])
    print(f"  Legacy schema (pattern): {n_pattern}")
    print(f"  New schema (anchors+token_distance): {n_anchors}")
    print(f"  force_override: {n_force}")
    print(f"  gate_hints: {n_hints}")

    # Test sliding window
    print("\n--- TEST: Sliding window matching ---")
    text1 = "Jeżeli osoba fizyczna zawiera umowę sprzedaży nieruchomości, to umowa musi być pisemna."
    seg1 = Segment(id=1, text=text1, char_start=0, char_end=len(text1),
                    n_tokens=len(text1.split()), source_type='sentence',
                    gate='PASS', phi9={})
    cls1 = classify_segment(seg1, compiled)
    print(f"  Segment: {text1[:60]}...")
    print(f"  Kategoria: {cls1['primary_kategoria']} (funktor {cls1['primary_funktor']})")
    print(f"  Sygnałów trafionych: {len(cls1['signals'])}")
    assert cls1['primary_kategoria'] == 'KRZ_IMP'

    # Test force_override
    print("\n--- TEST: force_override (DEF_LEGAL) ---")
    text2 = "Ilekroć w niniejszej ustawie mowa jest o osobie fizycznej, rozumie się przez to człowieka."
    seg2 = Segment(id=2, text=text2, char_start=0, char_end=len(text2),
                    n_tokens=len(text2.split()), source_type='sentence',
                    gate='PASS', phi9={})
    cls2 = classify_segment(seg2, compiled)
    print(f"  Segment: {text2[:60]}...")
    print(f"  Kategoria: {cls2['primary_kategoria']}")
    print(f"  Decided by force_override: {cls2.get('decided_by_force_override')}")
    assert cls2['primary_kategoria'] == 'DEF_LEGAL'

    # Test gate_hints (COLLIS)
    print("\n--- TEST: gate_hints (COLLIS → expect_low_S) ---")
    text3 = "Przepis szczególny ma pierwszeństwo przed regulacją kodeksu cywilnego."
    seg3 = Segment(id=3, text=text3, char_start=0, char_end=len(text3),
                    n_tokens=len(text3.split()), source_type='sentence',
                    gate='ENTYM_SUSPECTED', phi9={})
    cls3 = classify_segment(seg3, compiled)
    print(f"  Segment: {text3}")
    print(f"  Kategoria: {cls3['primary_kategoria']}")
    print(f"  gate_explanation: {cls3['gate_explanation']}")
    print(f"  gaps: {cls3['gaps']}")
    assert cls3['primary_kategoria'] == 'COLLIS'
    assert cls3['gate_explanation'].get('expect_low_S') is True

    print("\n" + "=" * 70)
    print("SELF-TEST ZAKOŃCZONY POMYŚLNIE")
    print("=" * 70)
