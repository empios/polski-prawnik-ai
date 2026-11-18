#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
segment_text.py — Segmentacja polskiego tekstu prawnego
==========================================================

Cel: podzielić ciągły tekst prawny na jednostki argumentacyjne — takie,
z których każda odpowiada JEDNEJ operacji intelektualnej (jedno twierdzenie,
jedna przesłanka, jeden wniosek, jeden warunek). Ta granularność jest
optymalna dla GTMØ (mała jednostka → mało tokenów → czyste obliczenie
D/S/E; jednocześnie wystarczająco duża, żeby zawierała sygnał leksykonowy).

Zasady segmentacji w kolejności priorytetów:

  1. Twarde granice — wykroczniki numerowane i strukturalne:
     "1.", "a)", "§ 3", "Art. 5", "ust. 2", wraz z nowym akapitem.
     Te granice nigdy nie są pomijane.

  2. Miękkie granice — spójniki metadyskursywne:
     "zatem", "tym samym", "w związku z powyższym", "jednak",
     "po pierwsze", "ponadto". Sygnalizują zmianę operacji argumentacyjnej.

  3. Granica zdaniowa — fallback przez znaki końca zdania (. ! ?).
     Gdy brak strukturalnych markerów.

Po segmentacji stosujemy dwie korekty:

  - Zbyt krótkie segmenty (≤ 3 tokeny) łączymy z następnym — pojedyncze
    słowo nie jest jednostką argumentacyjną.

  - Zbyt długie segmenty (> 80 tokenów) tniemy dalej na granicy zdaniowej.
    Długi segment rozmywa sygnał GTMØ (średnia „po wszystkim").

Wyjście: lista obiektów Segment z numerycznym id (od 1), pozycjami
char_start/char_end w oryginale (do debugowania/odtworzenia), liczbą
tokenów słów i typem źródła granicy (na potrzeby interpretacji).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Optional


# =============================================================================
# STRUKTURY DANYCH
# =============================================================================

@dataclass
class Segment:
    """
    Jednostka argumentacyjna wyodrębniona z tekstu.

    Pola podstawowe (wypełniane podczas segmentacji):
      id, text, char_start, char_end, n_tokens, source_type, meta_marker

    Pola uzupełniane przez pipeline (początkowo puste):
      embeddings_shape — krotka (n_tokens, dim) dla weryfikacji
      phi9             — wynik GTMØ: {F3, K6, K6_diag}
      backend          — nazwa backendu embeddingów
      gate             — decyzja bramki GTMØ
      classification   — wynik klasyfikatora leksykonowego
      segment_hash     — SHA-256 segmentu (liczony po wszystkim)
    """
    id: int
    text: str
    char_start: int
    char_end: int
    n_tokens: int
    source_type: str  # 'numeric_list'|'new_para'|'meta_marker'|'sentence'
    meta_marker: Optional[str] = None

    # Wypełniane przez pipeline
    embeddings_shape: Optional[tuple] = None
    phi9: dict = field(default_factory=dict)
    backend: str = ""
    gate: str = ""
    classification: dict = field(default_factory=dict)
    segment_hash: str = ""


# =============================================================================
# WZORCE GRANIC
# =============================================================================

# Twarde granice strukturalne — wykroczniki zawsze rozpoczynają nową jednostkę.
HARD_BOUNDARIES = [
    # Numeryczne listy: "1.", "12.", "§1", "§12", "Art. 5", itp.
    r'(?:^|\n)\s*(?:\d+\.(?!\d)|§\s*\d+|[aA]rt\.\s*\d+|\([a-z]\)|[a-z]\))',
    # Ustęp i punkt
    r'(?:^|\n)\s*(?:ust\.\s*\d+|pkt\s*\d+)',
    # Nowy akapit (dwa newline z rzędu)
    r'\n\s*\n',
]
HARD_BOUNDARY_RE = re.compile('|'.join(HARD_BOUNDARIES), re.UNICODE)


# Miękkie granice — spójniki metadyskursywne sygnalizujące zmianę operacji.
# NIE są to sygnały TYPU wnioskowania (to domena leksykonu), tylko sygnały
# GRANICY między jednostkami argumentacyjnymi.
META_MARKERS_START = [
    # Konkluzja / wniosek
    r'\bz\s+powyższego\s+wynika\b', r'\bz\s+powyższych\s+względów\b',
    r'\bw\s+związku\s+z\s+powyższym\b', r'\bprzeto\b', r'\bzatem\b',
    r'\bwobec\s+tego\b', r'\bwobec\s+powyższego\b', r'\btym\s+samym\b',
    r'\ba\s+zatem\b', r'\bco\s+prowadzi\s+do\s+wniosku\b',
    r'\bprowadzi\s+to\s+do\s+wniosku\b', r'\bstąd\s+wniosek\b',
    r'\bnależy\s+zatem\s+przyjąć\b', r'\bw\s+konsekwencji\b',
    # Przesłanka / uzasadnienie
    r'\bpo\s+pierwsze\b', r'\bpo\s+drugie\b', r'\bpo\s+trzecie\b',
    r'\bpo\s+czwarte\b', r'\bnadto\b', r'\ba\s+nadto\b',
    r'\bponadto\b', r'\bco\s+więcej\b', r'\bprzy\s+czym\b',
    r'\bdodatkowo\b', r'\bwreszcie\b', r'\bw\s+szczególności\b',
    # Kontrast / zastrzeżenie
    r'\bjednak\b', r'\bjednakowoż\b', r'\bjednakże\b', r'\bnatomiast\b',
    r'\btymczasem\b', r'\bz\s+drugiej\s+strony\b', r'\bz\s+kolei\b',
    # Warunek / hipoteza
    r'\bjeżeli\s+zaś\b', r'\bgdy\s+zaś\b', r'\bo\s+ile\s+zaś\b',
    r'\bw\s+przypadku\s+gdy\b', r'\bw\s+sytuacji\s+gdy\b',
]
META_MARKER_RE = re.compile(
    '(' + '|'.join(META_MARKERS_START) + ')',
    re.IGNORECASE | re.UNICODE
)


# Wzorzec końca zdania — fallback, gdy brak innych granic.
# Uwzględnia kropkę, wykrzyknik, pytajnik, ale NIE skróty (dr., np., itd.).
# Lista skrótów jest heurystyczna, nie wyczerpująca, ale zapobiega
# najczęstszym false positives.
POLISH_ABBREVIATIONS = {
    'dr', 'prof', 'inż', 'mgr', 'lic', 'dyr', 'płk', 'gen',
    'art', 'ust', 'pkt', 'lit', 'tj', 'tzw', 'np', 'itd', 'itp',
    'm.in', 'tzn', 'n.e', 'p.n.e', 'ul', 'al', 'pl',
}

# Regex sentence boundary: . ! ? ; ale nie po skrócie
# Uproszczenie: splitter na `. `, `? `, `! `, `; ` i sprawdzamy skróty osobno
SENTENCE_END_RE = re.compile(r'([.!?;])\s+', re.UNICODE)


# =============================================================================
# LIMITY SEGMENTÓW
# =============================================================================

MIN_TOKENS = 4      # segmenty ≤ MIN_TOKENS-1 łączymy z następnym
MAX_TOKENS = 80     # segmenty > MAX_TOKENS tniemy na granicy zdaniowej


# =============================================================================
# ALGORYTM SEGMENTACJI
# =============================================================================

def _split_by_hard_boundaries(text: str) -> List[tuple]:
    """
    Dzieli tekst na fragmenty przy twardych granicach strukturalnych.
    Zwraca listę (fragment_text, char_start, source_type).
    """
    fragments = []
    # Znajdujemy wszystkie twarde granice
    boundaries = [0]  # zaczynamy od pozycji 0
    for match in HARD_BOUNDARY_RE.finditer(text):
        # Granica to pozycja MATCHA (nie start dopasowania), żeby wciąć
        # marker numeryczny do następnego fragmentu ("1. treść..." zostaje
        # razem, nie rozrywamy "1." od "treść")
        pos = match.start()
        if pos > boundaries[-1]:
            boundaries.append(pos)
    boundaries.append(len(text))

    for i in range(len(boundaries) - 1):
        start = boundaries[i]
        end = boundaries[i + 1]
        frag = text[start:end].strip()
        if not frag:
            continue
        # Określ źródło
        if i == 0:
            source = 'initial'
        else:
            source = 'hard_boundary'
        fragments.append((frag, start, source))

    return fragments


def _split_by_meta_markers(fragment: str, base_start: int) -> List[tuple]:
    """
    Dalsze dzielenie fragmentu przez meta-markery.
    Zwraca listę (sub_text, abs_char_start, marker_used_or_None).
    """
    sub_results = []
    # Znajdź wszystkie wystąpienia meta-markerów
    positions = [0]
    markers_used = [None]  # marker PRZED każdym sub-fragmentem
    for match in META_MARKER_RE.finditer(fragment):
        pos = match.start()
        if pos > positions[-1]:
            positions.append(pos)
            markers_used.append(match.group(0))
    positions.append(len(fragment))

    for i in range(len(positions) - 1):
        start = positions[i]
        end = positions[i + 1]
        sub_text = fragment[start:end].strip()
        if not sub_text:
            continue
        marker = markers_used[i] if i > 0 else None
        sub_results.append((sub_text, base_start + start, marker))

    return sub_results


def _is_abbreviation_ending(text_before: str) -> bool:
    """Sprawdza, czy zakończony fragment to skrót polski."""
    # Ostatnie słowo przed kropką
    stripped = text_before.rstrip().rstrip('.')
    if not stripped:
        return False
    last_word = stripped.split()[-1].lower()
    return last_word in POLISH_ABBREVIATIONS


def _split_by_sentences(text: str, base_start: int) -> List[tuple]:
    """
    Dzieli tekst na zdania (fallback granica).
    Unika rozrywania na skrótach polskich.
    """
    sentences = []
    last_end = 0
    for match in SENTENCE_END_RE.finditer(text):
        end = match.end()
        # Sprawdź skrót
        before = text[last_end:match.start()]
        if _is_abbreviation_ending(before + match.group(1)):
            continue
        sentence = text[last_end:end].strip()
        if sentence:
            sentences.append((sentence, base_start + last_end))
        last_end = end

    # Ostatnie zdanie (bez końcowego znaku interpunkcji)
    tail = text[last_end:].strip()
    if tail:
        sentences.append((tail, base_start + last_end))

    return sentences


def _count_tokens(text: str) -> int:
    """Liczba słów w tekście (whitespace-split). Tania przybliżona miara."""
    return len(text.split())


def _merge_short_with_next(segments: List[Segment]) -> List[Segment]:
    """
    Łączy segmenty za krótkie (< MIN_TOKENS) z następnym.

    Iteracyjnie: dopóki istnieje segment za krótki, łączymy go z następnym.
    Jeśli za krótki jest OSTATNI, łączymy z poprzednim (backward merge).
    """
    if not segments:
        return segments

    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(segments):
            if segments[i].n_tokens < MIN_TOKENS:
                if i + 1 < len(segments):
                    # Połącz z następnym
                    merged_text = segments[i].text + ' ' + segments[i + 1].text
                    segments[i] = Segment(
                        id=segments[i].id,
                        text=merged_text,
                        char_start=segments[i].char_start,
                        char_end=segments[i + 1].char_end,
                        n_tokens=_count_tokens(merged_text),
                        source_type=segments[i].source_type,
                        meta_marker=segments[i].meta_marker,
                    )
                    segments.pop(i + 1)
                    changed = True
                elif i > 0:
                    # Ostatni jest za krótki — merge wstecz
                    merged_text = segments[i - 1].text + ' ' + segments[i].text
                    segments[i - 1] = Segment(
                        id=segments[i - 1].id,
                        text=merged_text,
                        char_start=segments[i - 1].char_start,
                        char_end=segments[i].char_end,
                        n_tokens=_count_tokens(merged_text),
                        source_type=segments[i - 1].source_type,
                        meta_marker=segments[i - 1].meta_marker,
                    )
                    segments.pop(i)
                    changed = True
                    # Przerwij tę iterację, zaczniemy od nowa
                    break
                else:
                    # Jedyny segment, za krótki — zachowujemy (nic nie zrobimy)
                    i += 1
            else:
                i += 1

    # Re-numeracja ID po scaleniu
    for idx, seg in enumerate(segments):
        seg.id = idx + 1
    return segments


def _split_into_sentences(seg: Segment) -> List[Segment]:
    """
    Dzieli segment na zdania na granicach kropki/wykrzyknika/pytajnika.

    Wywoływana ZAWSZE po hard_boundaries i meta_markers, bo zdania
    są naturalnymi jednostkami argumentacyjnymi. Jeśli segment zawiera
    tylko jedno zdanie, zwraca siebie bez zmian.

    Zachowuje typ źródła segmentu nadrzędnego (np. gdy segment pochodzi
    z numerowanej listy, wszystkie zdania z niego też noszą ten typ,
    co jest poprawne — informacja o strukturalnym kontekście zachowana).
    """
    sentences = _split_by_sentences(seg.text, seg.char_start)

    # Jedno zdanie — nic nie dzielimy
    if len(sentences) <= 1:
        return [seg]

    result = []
    for sent_text, sent_start in sentences:
        sent_end = sent_start + len(sent_text)
        # Jeśli to pierwsze zdanie segmentu, dziedziczy meta_marker;
        # kolejne zdania to już sentence-split
        is_first = (sent_start == seg.char_start)
        result.append(Segment(
            id=seg.id,  # id poprawione później
            text=sent_text,
            char_start=sent_start,
            char_end=sent_end,
            n_tokens=_count_tokens(sent_text),
            source_type=seg.source_type if is_first else 'sentence',
            meta_marker=seg.meta_marker if is_first else None,
        ))
    return result


def _split_long_segment(seg: Segment) -> List[Segment]:
    """
    Dzieli ewentualne pozostałe zbyt długie segmenty (> MAX_TOKENS) na zdania.

    Po etapie _split_into_sentences większość segmentów powinna już być
    „rozmiaru zdania". Ten etap jest zabezpieczeniem dla przypadków,
    gdzie pojedyncze zdanie ma > MAX_TOKENS tokenów — próbujemy
    rekursywnego podziału, ale jeśli się nie da, zostawiamy.
    """
    if seg.n_tokens <= MAX_TOKENS:
        return [seg]

    # Jeśli jest już tylko jedno zdanie, nic nie zrobimy
    sentences = _split_by_sentences(seg.text, seg.char_start)
    if len(sentences) <= 1:
        return [seg]

    # Inaczej użyj podziału zdaniowego
    return _split_into_sentences(seg)


def segment_legal_text(text: str) -> List[Segment]:
    """
    Główna funkcja segmentacji.

    Pipeline:
      1. Podział na twardych granicach strukturalnych (numeracja, akapity).
      2. W każdym fragmencie podział przez meta-markery.
      3. Konstrukcja Segment'ów z typem źródła.
      4. Scalenie za krótkich z następnymi.
      5. Podział za długich na zdania.

    Gwarancje:
      - Każdy Segment ma n_tokens ≥ MIN_TOKENS (chyba że cały tekst jest
        krótszy), to na poziomie agregatu.
      - Każdy segment ≤ MAX_TOKENS (chyba że pojedyncze zdanie je przekracza).
      - ID są nadawane sekwencyjnie od 1.
      - Tekst oryginału jest zachowany bez modyfikacji — char_start/end
        pozwalają odtworzyć pozycje w oryginale.

    Args:
        text: tekst prawny do segmentacji (UTF-8)

    Returns:
        Lista Segment'ów, gotowa do dalszego etapu (embeddingi + GTMØ).
    """
    if not text or not text.strip():
        return []

    # Etap 1: Hard boundaries
    hard_fragments = _split_by_hard_boundaries(text)

    # Etap 2: Meta markers wewnątrz fragmentów
    all_segments = []
    seg_id = 1
    for frag_text, frag_start, frag_source in hard_fragments:
        sub_fragments = _split_by_meta_markers(frag_text, frag_start)
        for sub_text, sub_start, marker in sub_fragments:
            if _count_tokens(sub_text) == 0:
                continue

            # Typ źródła
            if marker is not None:
                source_type = 'meta_marker'
            elif frag_source == 'hard_boundary':
                # Sprawdź, czy to numerowana lista czy paragraf
                first_char = frag_text[:5]
                if re.match(r'^\s*(?:\d+\.|\([a-z]\)|[a-z]\)|§|art)', first_char, re.IGNORECASE):
                    source_type = 'numeric_list'
                else:
                    source_type = 'new_para'
            else:
                source_type = 'sentence'

            all_segments.append(Segment(
                id=seg_id,
                text=sub_text,
                char_start=sub_start,
                char_end=sub_start + len(sub_text),
                n_tokens=_count_tokens(sub_text),
                source_type=source_type,
                meta_marker=marker,
            ))
            seg_id += 1

    # Etap 3: Scal za krótkie
    all_segments = _merge_short_with_next(all_segments)

    # Etap 4: KLUCZOWE — podziel każdy segment na zdania.
    # To jest naturalna granica argumentacyjna. Wcześniejsze etapy
    # (hard boundaries, meta_markers) łapią grube granice strukturalne,
    # ale wewnątrz nich zdania są osobnymi operacjami myślowymi,
    # które należy analizować osobno przez GTMØ.
    post_sentence_split = []
    for seg in all_segments:
        pieces = _split_into_sentences(seg)
        post_sentence_split.extend(pieces)

    # Etap 5: Ponowne scalanie krótkich (np. „Art. 5." samo w sobie)
    post_sentence_split = _merge_short_with_next(post_sentence_split)

    # Etap 6: Zabezpieczenie dla ewentualnych bardzo długich pojedynczych zdań
    final_segments = []
    for seg in post_sentence_split:
        pieces = _split_long_segment(seg)
        final_segments.extend(pieces)

    # Finalna re-numeracja
    for idx, seg in enumerate(final_segments):
        seg.id = idx + 1

    return final_segments


# =============================================================================
# SELF-TEST
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("segment_text.py — SELF-TEST")
    print("=" * 60)

    # Test 1: Tekst z numeracją
    text1 = """
Artykuł 5. Każdy ma prawo do sprawiedliwego procesu.

1. Zasada bezpośredniości wymaga, aby sąd samodzielnie przeprowadzał dowody.
2. Zasada kontradyktoryjności gwarantuje równość stron w procesie.

Z powyższego wynika, że prawo do obrony jest fundamentalne.
"""
    segs1 = segment_legal_text(text1)
    print(f"\nTEST 1: Tekst z numeracją ({len(segs1)} segmentów)")
    for s in segs1:
        print(f"  [{s.id:02d}] n_tok={s.n_tokens:3d} src={s.source_type:15s} "
              f"marker={s.meta_marker or '-'}")
        print(f"       \"{s.text[:70]}{'...' if len(s.text) > 70 else ''}\"")

    # Test 2: Tekst narracyjny bez numeracji
    text2 = """
Jeżeli osoba fizyczna zawiera umowę sprzedaży nieruchomości, to umowa taka
musi być sporządzona w formie aktu notarialnego. W przypadku niedochowania
tej formy, umowa jest nieważna z mocy prawa. Analogicznie stosuje się te
reguły do umów użytkowania wieczystego. Jednak nie dotyczy to umów najmu
krótkoterminowego, które mogą być zawierane ustnie.
"""
    segs2 = segment_legal_text(text2)
    print(f"\nTEST 2: Tekst narracyjny ({len(segs2)} segmentów)")
    for s in segs2:
        print(f"  [{s.id:02d}] n_tok={s.n_tokens:3d} src={s.source_type:15s} "
              f"marker={s.meta_marker or '-'}")
        print(f"       \"{s.text[:70]}{'...' if len(s.text) > 70 else ''}\"")

    # Test 3: Determinizm — ten sam tekst daje te same segmenty
    print("\nTEST 3: Determinizm")
    segs3a = segment_legal_text(text1)
    segs3b = segment_legal_text(text1)
    same = (len(segs3a) == len(segs3b)) and all(
        segs3a[i].text == segs3b[i].text
        and segs3a[i].char_start == segs3b[i].char_start
        for i in range(len(segs3a))
    )
    print(f"  2× segmentacja daje identyczne wyniki: {same}")
    assert same

    print("\n" + "=" * 60)
    print("SELF-TEST ZAKOŃCZONY POMYŚLNIE")
    print("=" * 60)
