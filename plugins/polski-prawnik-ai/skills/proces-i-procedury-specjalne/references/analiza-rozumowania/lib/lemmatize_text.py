#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lemmatize_text.py — Deterministyczny backend lematyzacji dual-environment
============================================================================

Ten moduł jest fundamentem klasyfikatora v3.0. Dostarcza lematyzację tekstu
polskiego w dwóch równorzędnych trybach, analogicznie do `embed_text.py`:

1. spaCy (`pl_core_news_sm`)
   ---------------------------
   Prawdziwa lematyzacja lingwistyczna oparta na modelu statystycznym
   trenowanym na polskim Uniwersalnym Korpusie Zależności (Universal
   Dependencies). Model wielkości ~50 MB, dostarcza lematyzator oraz
   POS-tagger. Wczytywany raz przy pierwszym użyciu.

   Determinizm: spaCy w trybie eval działa w pełni deterministycznie — nie
   ma losowych warstw, nie używa dropout przy inferencji. Ten sam tekst
   wejściowy daje ten sam output lematyzacji bit-w-bit przy każdym wywołaniu.

   Dostępność: wymaga pakietu spacy (instalowalny przez pip) oraz
   pobranego modelu pl_core_news_sm. U użytkownika z pełnym dostępem do
   internetu instalacja zajmuje kilka minut i wymaga ~50 MB miejsca.

2. Naive stemmer
   --------------
   Deterministyczny stemmer regułowy, czysto Python+regex, bez żadnych
   zewnętrznych zależności. Zdejmuje polskie końcówki fleksyjne (nominalne,
   przymiotnikowe, czasownikowe, imiesłowowe) stosując listę wzorców
   posortowaną malejąco po długości. Chroni wyjątki: słowa krótsze niż
   progowa długość oraz słowa funkcyjne (jest, są, być, gdy, że, itd.).

   Determinizm: 100% gwarantowany — pure Python + statyczna lista wzorców.
   Nie zależy od PYTHONHASHSEED, zewnętrznego state, ani wersji bibliotek
   systemowych poza interpreter Python.

   Jakość: WYRAŹNIE niższa niż spaCy. Naive stemmer zdejmuje końcówki
   mechanicznie, więc czasami popełnia błędy (np. "stosować" po redukcji
   "ować" → "stos" co zbiega się ze rdzeniem od "stos papierów"). Dla
   regex matchingu w leksykonie to jest akceptowalne — patterny w leksykonie
   v3.0 są pisane na stemmed formach, więc błędy stemmera są systematyczne
   i można je obejść w wzorcach.

UNIFIED API
-----------
Obie ścieżki wystawiają ten sam interfejs:

    lemmatize(text: str) -> List[str]
        Zwraca listę lemm/stemów. Jeden stem per token. Znaki interpunkcji
        i białe znaki są odrzucane (nie ma stemu "," ani " ").

    get_lemmatizer_fingerprint() -> Dict[str, Any]
        Zwraca słownik z nazwą backendu, wersją biblioteki, wersją modelu.
        Ten słownik WCHODZI do algorithm_fingerprint w run_pipeline.py,
        dzięki czemu zmiana backendu/modelu natychmiast zmienia fingerprint
        i sygnalizuje "coś się zmieniło w definicji algorytmu".

DETERMINISTYCZNOŚĆ A SHA-256 FINGERPRINT
-----------------------------------------
To jest kluczowa inwariant: dwa uruchomienia tego samego tekstu MUSZĄ dać
ten sam algorithm_fingerprint. To oznacza, że:

  1. Wersja biblioteki (`spacy.__version__`) jest w fingerprint.
  2. Wersja modelu (`nlp.meta['version']`) jest w fingerprint.
  3. Nazwa backendu ('spacy' lub 'naive_stemmer') jest w fingerprint.
  4. Dla naive_stemmer — wersja protokołu stemmera (np. 'v1.0').

Gdy użytkownik A uruchamia skill z backendem spaCy, a użytkownik B z naive
stemmerem, ich algorithm_fingerprints są RÓŻNE. To jest poprawne zachowanie —
bo pipeline logicznie rzecz biorąc jest różny. Output hash zależy od lemm,
więc też będzie różny. Ten sam użytkownik, ta sama konfiguracja → ten sam
fingerprint i ten sam output hash.
"""

from __future__ import annotations

import re
import subprocess
from typing import Any, Dict, List, Optional, Tuple

# Stała wersja protokołu naive stemmera. Zmiana tej wartości sygnalizuje,
# że zmodyfikowałeś listę końcówek lub logikę stemmingu — wymaga zmiany
# algorithm_fingerprint.
NAIVE_STEMMER_VERSION = "v1.0"

# Cache modułowy — lazy loading spaCy (uniknięcie kosztu ładowania modelu
# gdy używamy tylko naive stemmera).
_SPACY_CACHE: Dict[str, Any] = {
    'nlp': None,
    'version': None,
    'model_version': None,
    'model_name': None,
    'loaded': False,
    'load_error': None,
}

_ENV_CACHE: Dict[str, Any] = {'result': None}


# =============================================================================
# NAIVE STEMMER — LISTA KOŃCÓWEK POLSKICH
# =============================================================================

# Kluczowa strategia: lista końcówek posortowana MALEJĄCO po długości.
# Dla każdego słowa próbujemy zdjąć pierwszą pasującą — dłuższe końcówki
# mają priorytet, żeby krótsze nie zjadały fragmentów dłuższych.
#
# Przykład: "obowiązanego" ma końcówkę "anego" (5 znaków) ORAZ "ego" (3 znaki).
# Chcemy zdjąć "anego", nie tylko "ego", żeby dostać "obowiąz", nie "obowiązan".
#
# Źródła listy:
#   - Encyklopedia PWN — fleksja polska
#   - Doświadczenie autora w pracy z korpusem polskiego prawa
#   - Testy na realnych formach wyrazowych z SAOS

_POLISH_SUFFIXES_RAW = [
    # --- 8 znaków ---
    'ywającego', 'iwającego', 'ywanymi', 'owanymi',

    # --- 7 znaków ---
    'owanych', 'iwanego', 'iwanemu', 'iwszemu', 'iwszego', 'iwszymi',
    'anemu', 'anego', 'ywanej', 'ywanym', 'owanej', 'owanym', 'ywania', 'owania',
    'ejszego', 'ejszemu', 'ejszych', 'iejszego',

    # --- 6 znaków ---
    'owany', 'owana', 'owane', 'owani', 'owano',
    'ywany', 'ywana', 'ywane', 'ywani', 'ywano',
    'ionego', 'ionemu', 'ionych', 'ionymi',
    'onych', 'onymi', 'onemu', 'onego',
    'iwszy', 'iwsza', 'iwsze', 'iwszą',
    'ącego', 'ącemu', 'ących', 'ącymi', 'ejsza', 'ejsze', 'ejszą',

    # --- 5 znaków ---
    'iłby', 'łyby', 'liby', 'ałby', 'łaby', 'łoby', 'liby', 'ałoby', 'ałyby',
    'iwszy', 'łszy', 'nąwszy',
    'iony', 'iona', 'ione', 'ioni', 'iono',
    'owym', 'owej', 'owych', 'ową',
    'ejsi',
    'ącej', 'ącą', 'ając',

    # --- 4 znaki ---
    'anie', 'anym', 'anej', 'anymi', 'ania',
    'enie', 'enia', 'eniu',
    'owym', 'owej', 'ową',
    'iwaj',
    'ałem', 'ałeś', 'aliśmy', 'aliście', 'ałam', 'ałaś', 'ałby',
    'łem', 'łeś', 'łaby', 'łoby', 'łyby',
    'ymi', 'ych', 'emu', 'ego',
    'any', 'ana', 'ane', 'ani', 'ano',
    'ący', 'ąca', 'ące', 'ącą',
    'ich', 'imi', 'iej',
    'owi',

    # --- 3 znaki ---
    'ami', 'ach', 'owi', 'emu', 'ach',
    'ący', 'ąca', 'ące',
    'owo', 'owy', 'owa', 'owe',
    'ać', 'ić', 'eć', 'uć', 'nąć', 'yć',
    'ał', 'ała', 'ały', 'ało', 'ali',
    'ił', 'iła', 'iły', 'iło', 'ili',
    'em',

    # --- 2 znaki ---
    'om', 'ów', 'em', 'ie', 'ej', 'ym',
    'ji', 'ii',
    'sz', 'ić', 'ać', 'ał', 'ił',
    'ej',

    # --- 1 znak ---
    'a', 'ą', 'e', 'ę', 'i', 'o', 'u', 'y',
]


def _dedup_and_sort_by_length(suffixes: List[str]) -> List[str]:
    """
    Deduplikuje i sortuje końcówki w porządku malejącej długości.
    W przypadku równej długości — alfabetycznie, żeby kolejność była
    deterministyczna.
    """
    unique = sorted(set(suffixes), key=lambda s: (-len(s), s))
    return unique


POLISH_SUFFIXES = _dedup_and_sort_by_length(_POLISH_SUFFIXES_RAW)


# =============================================================================
# WYJĄTKI STEMMINGU
# =============================================================================

# Słowa funkcyjne — NIE są stemowane, bo są krótkie i zachowanie ich w
# oryginalnej formie jest istotne dla matchingu wzorców leksykonu.
STEMMING_EXCEPTIONS = frozenset({
    # Czasowniki modalne i pomocnicze
    'jest', 'są', 'być', 'ma', 'mam', 'masz', 'mieć', 'miał', 'miała', 'miało',
    'może', 'mogę', 'mogą', 'mógł', 'mogła', 'mogło',
    'musi', 'muszę', 'muszą',
    'chce', 'chcę', 'chcą', 'chciał', 'chciała',
    'powinien', 'powinna', 'powinno', 'powinni', 'powinny',
    # Spójniki i partykuły
    'że', 'iż', 'bo', 'ale', 'lecz', 'ani', 'lub', 'albo', 'oraz', 'czy',
    'więc', 'zatem', 'jednak', 'chyba', 'ponieważ', 'skoro',
    # Zaimki
    'się', 'ja', 'ty', 'on', 'ona', 'ono', 'my', 'wy', 'oni', 'one',
    'to', 'ten', 'ta', 'te', 'ci', 'ta',
    'który', 'która', 'które', 'którzy',
    'czyli',
    # Przyimki
    'w', 'we', 'z', 'ze', 'o', 'od', 'do', 'po', 'na', 'dla', 'bez',
    'pod', 'nad', 'przy', 'przed', 'za', 'przez', 'ku', 'wobec',
    # Przysłówki i markery
    'nie', 'tak', 'już', 'jeszcze', 'znów', 'tylko', 'również', 'także',
    'bardzo', 'więcej', 'mniej', 'gdy', 'gdzie', 'kiedy', 'dlatego',
    'jeśli', 'jeżeli', 'ilekroć',
    # Spójniki warunkowe kluczowe dla KRZ
    'jeżeli', 'jeśli',
    # Wyrażenia fixed częste w prawie
    'żaden', 'żadna', 'żadne', 'każdy', 'każda', 'każde',
})

# Minimalna długość stemu — nie zdejmuj końcówki, jeśli zostałoby zbyt
# mało. Chroni przed degradacją krótkich słów typu "pod", "nad", "ale".
MIN_STEM_LENGTH = 3


# =============================================================================
# NAIVE STEMMER — IMPLEMENTACJA
# =============================================================================

def _naive_stem_word(word: str) -> str:
    """
    Redukuje słowo do stemu przez zdejmowanie końcówki fleksyjnej.

    Algorytm:
      1. Jeśli słowo jest w wyjątkach lub krótsze niż MIN_STEM_LENGTH+1,
         zwróć oryginał.
      2. Przejrzyj listę końcówek (posortowanych malejąco po długości).
      3. Znajdź pierwszą (a więc najdłuższą) końcówkę, która:
         a) pasuje do końca słowa (case-insensitive)
         b) pozostawia stem co najmniej MIN_STEM_LENGTH znaków
      4. Zdejmij ją. Jeśli żadna nie pasuje, zwróć oryginał.

    Zawsze zwraca lowercased stem. Ten sam input zawsze daje ten sam output
    (nie zależy od PYTHONHASHSEED ani time-of-day).
    """
    w = word.lower()

    # Wyjątki i krótkie słowa
    if w in STEMMING_EXCEPTIONS:
        return w
    if len(w) <= MIN_STEM_LENGTH:
        return w

    # Iteruj po liście posortowanej
    for suffix in POLISH_SUFFIXES:
        if not w.endswith(suffix):
            continue
        remaining = len(w) - len(suffix)
        if remaining < MIN_STEM_LENGTH:
            continue
        return w[:remaining]

    # Nic nie pasuje — zwróć lowercased oryginał
    return w


# Tokenizer prosty, deterministyczny: sekwencja liter (z polskimi diakrytykami).
# Interpunkcja i białe znaki są separatorami, nie tokenami.
_TOKEN_RE = re.compile(r"\w+", re.UNICODE)


def _naive_lemmatize(text: str) -> List[str]:
    """
    Stemmer-based lematyzacja całego tekstu.

    Tokenizuje tekst (tylko litery Unicode), stemuje każdy token,
    zwraca listę stemów.
    """
    tokens = _TOKEN_RE.findall(text)
    return [_naive_stem_word(tok) for tok in tokens]


# =============================================================================
# SPACY — PREFEROWANY BACKEND
# =============================================================================

def _load_spacy() -> bool:
    """
    Ładuje spacy + model pl_core_news_sm do cache modułowego.
    Zwraca True przy sukcesie, False + zapis błędu przy niepowodzeniu.
    """
    if _SPACY_CACHE['loaded']:
        return True
    if _SPACY_CACHE['load_error']:
        # Poprzednia próba nie powiodła się — nie próbuj znowu
        return False

    try:
        import spacy
        _SPACY_CACHE['version'] = spacy.__version__

        try:
            nlp = spacy.load('pl_core_news_sm', disable=['parser', 'ner'])
        except OSError as e:
            _SPACY_CACHE['load_error'] = (
                f"Model pl_core_news_sm nie jest zainstalowany. "
                f"Zainstaluj: python3 -m spacy download pl_core_news_sm. "
                f"Szczegóły: {e}"
            )
            return False

        _SPACY_CACHE['nlp'] = nlp
        _SPACY_CACHE['model_name'] = nlp.meta.get('name', 'pl_core_news_sm')
        _SPACY_CACHE['model_version'] = nlp.meta.get('version', 'unknown')
        _SPACY_CACHE['loaded'] = True
        return True

    except ImportError as e:
        _SPACY_CACHE['load_error'] = (
            f"Pakiet spacy niezainstalowany. "
            f"Zainstaluj: pip install spacy. Szczegóły: {e}"
        )
        return False


def _spacy_lemmatize(text: str) -> List[str]:
    """
    spaCy-based lematyzacja. Wymaga wcześniejszego pomyślnego _load_spacy().

    Zwraca listę `token.lemma_` dla wszystkich tokenów które są ALPHA
    (litery — pomija interpunkcję, cyfry, symbole).
    """
    nlp = _SPACY_CACHE['nlp']
    if nlp is None:
        raise RuntimeError("spaCy nie został załadowany przed wywołaniem _spacy_lemmatize")
    doc = nlp(text)
    return [tok.lemma_.lower() for tok in doc if tok.is_alpha]


# =============================================================================
# DETEKCJA ŚRODOWISKA
# =============================================================================

def detect_lemmatizer_environment(
    force: Optional[str] = None,
) -> Tuple[str, str, Dict[str, Any]]:
    """
    Wykrywa dostępny backend lematyzatora.

    Args:
        force: jeśli ustawione na 'spacy' lub 'naive_stemmer', wymusza
               konkretny backend bez sprawdzania dostępności. Przydatne do
               testów oraz deterministycznego porównania v2 vs v3 na tym
               samym backendzie.

    Returns:
        Krotka (backend_name, backend_id, metadata_dict).
        backend_name: 'spacy' lub 'naive_stemmer'
        backend_id: identyfikator wersji (np. 'spacy-3.8.14-pl_core_news_sm-3.8.0')
        metadata_dict: słownik z dodatkowymi polami dla algorithm_fingerprint
    """
    if _ENV_CACHE['result'] is not None and force is None:
        return _ENV_CACHE['result']

    # Forced path
    if force == 'spacy':
        ok = _load_spacy()
        if not ok:
            raise RuntimeError(
                f"Wymuszono spacy ale niedostępny: "
                f"{_SPACY_CACHE['load_error']}"
            )
        meta = {
            'backend': 'spacy',
            'spacy_version': _SPACY_CACHE['version'],
            'model_name': _SPACY_CACHE['model_name'],
            'model_version': _SPACY_CACHE['model_version'],
        }
        backend_id = (f"spacy-{_SPACY_CACHE['version']}-"
                      f"{_SPACY_CACHE['model_name']}-{_SPACY_CACHE['model_version']}")
        result = ('spacy', backend_id, meta)
        _ENV_CACHE['result'] = result
        return result

    if force == 'naive_stemmer':
        meta = {
            'backend': 'naive_stemmer',
            'stemmer_version': NAIVE_STEMMER_VERSION,
            'n_suffixes': len(POLISH_SUFFIXES),
            'n_exceptions': len(STEMMING_EXCEPTIONS),
        }
        backend_id = f"naive_stemmer-{NAIVE_STEMMER_VERSION}"
        result = ('naive_stemmer', backend_id, meta)
        _ENV_CACHE['result'] = result
        return result

    # Auto-detect: spróbuj spacy, fallback do naive_stemmer
    if _load_spacy():
        meta = {
            'backend': 'spacy',
            'spacy_version': _SPACY_CACHE['version'],
            'model_name': _SPACY_CACHE['model_name'],
            'model_version': _SPACY_CACHE['model_version'],
        }
        backend_id = (f"spacy-{_SPACY_CACHE['version']}-"
                      f"{_SPACY_CACHE['model_name']}-{_SPACY_CACHE['model_version']}")
        result = ('spacy', backend_id, meta)
    else:
        # Do fingerprint wchodzą TYLKO pola, które definiują algorytm (nazwa
        # backendu, wersja protokołu stemmera, liczba sufiksów i wyjątków).
        # NIE wchodzi `spacy_unavailable_reason` — to pole informacyjne, może
        # zawierać lokalne ścieżki zależne od systemu, które nie powinny
        # wpływać na fingerprint algorytmu.
        meta = {
            'backend': 'naive_stemmer',
            'stemmer_version': NAIVE_STEMMER_VERSION,
            'n_suffixes': len(POLISH_SUFFIXES),
            'n_exceptions': len(STEMMING_EXCEPTIONS),
        }
        backend_id = f"naive_stemmer-{NAIVE_STEMMER_VERSION}"
        result = ('naive_stemmer', backend_id, meta)

    _ENV_CACHE['result'] = result
    return result


# =============================================================================
# UNIFIED API
# =============================================================================

def lemmatize(text: str, force_backend: Optional[str] = None) -> List[str]:
    """
    Główne API lematyzacji. Zwraca listę lemm/stemów dla podanego tekstu.

    Args:
        text: tekst polski do lematyzacji (UTF-8 string)
        force_backend: opcjonalnie 'spacy' lub 'naive_stemmer'

    Returns:
        Lista lemm (dla spaCy) lub stemów (dla naive_stemmer), każdy
        element to jeden token ALPHA zleksykalizowany do lowercase.
    """
    backend, _, _ = detect_lemmatizer_environment(force=force_backend)
    if backend == 'spacy':
        return _spacy_lemmatize(text)
    else:
        return _naive_lemmatize(text)


def get_lemmatizer_fingerprint() -> Dict[str, Any]:
    """
    Zwraca słownik metadanych lematyzatora do włączenia w
    algorithm_fingerprint w run_pipeline.py.

    Determinizm: jeśli ta funkcja zwróci różne słowniki między uruchomieniami,
    algorithm_fingerprint też będzie różny, i output_hash również — co jest
    POPRAWNE, bo zmiana backendu to zmiana algorytmu.
    """
    _, _, meta = detect_lemmatizer_environment()
    return meta


# =============================================================================
# SELF-TEST
# =============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("lemmatize_text.py — SELF-TEST")
    print("=" * 70)

    # Detekcja środowiska
    backend, backend_id, meta = detect_lemmatizer_environment()
    print(f"\nWykryty backend: {backend}")
    print(f"Backend ID:      {backend_id}")
    print(f"Metadata:        {meta}")

    # Test 1: Determinizm naive stemmer
    print("\n--- TEST 1: Determinizm naive stemmer ---")
    text1 = "Strony obowiązane są do współdziałania."
    r1 = _naive_lemmatize(text1)
    r2 = _naive_lemmatize(text1)
    print(f"  Tekst:  {text1}")
    print(f"  Run 1:  {r1}")
    print(f"  Run 2:  {r2}")
    assert r1 == r2, f"FAIL: naive_stemmer nie-deterministyczny!"
    print(f"  [OK] bit-identyczne")

    # Test 2: Redukcja fleksyjna
    print("\n--- TEST 2: Redukcja form fleksyjnych ---")
    fleksyjne = ['obowiązany', 'obowiązana', 'obowiązani', 'obowiązane',
                 'obowiązanego', 'obowiązanemu']
    stems = [_naive_stem_word(f) for f in fleksyjne]
    print(f"  Formy:  {fleksyjne}")
    print(f"  Stemy:  {stems}")
    unique_stems = set(stems)
    print(f"  Unikalnych stemów: {len(unique_stems)} "
          f"(idealnie: 1, OK: ≤2)")
    assert len(unique_stems) <= 2, \
        f"Za dużo stemów ({unique_stems}) — lista końcówek niekompletna"
    print(f"  [OK] redukcja działa")

    # Test 3: Wyjątki są nietknięte
    print("\n--- TEST 3: Wyjątki (słowa funkcyjne) ---")
    exceptions_test = ['jest', 'są', 'że', 'nie', 'się', 'i', 'oraz', 'gdy']
    for w in exceptions_test:
        stem = _naive_stem_word(w)
        assert stem == w.lower(), \
            f"Wyjątek '{w}' został zestemowany do '{stem}'"
    print(f"  Słowa {exceptions_test} zachowane w oryginalnej formie [OK]")

    # Test 4: Krótkie słowa nietknięte
    print("\n--- TEST 4: Ochrona krótkich słów (< MIN_STEM_LENGTH+1) ---")
    krótkie = ['do', 'za', 'na', 'pod', 'ale', 'lub']
    for w in krótkie:
        stem = _naive_stem_word(w)
        assert stem == w.lower(), \
            f"Krótkie słowo '{w}' zestemowane do '{stem}'"
    print(f"  Krótkie słowa zachowane [OK]")

    # Test 5: Unified API
    print("\n--- TEST 5: Unified API `lemmatize()` ---")
    out = lemmatize("Podatnik obowiązany jest złożyć deklarację.")
    print(f"  Lematyzacja: {out}")
    assert isinstance(out, list)
    assert all(isinstance(x, str) for x in out)
    print(f"  [OK] Zwraca List[str]")

    # Test 6: get_lemmatizer_fingerprint
    print("\n--- TEST 6: Fingerprint dla SHA-256 algorithm_fingerprint ---")
    fp = get_lemmatizer_fingerprint()
    print(f"  Fingerprint: {fp}")
    assert 'backend' in fp
    assert isinstance(fp['backend'], str)
    print(f"  [OK] Zawiera pole 'backend'")

    # Test 7: Determinizm fingerprint
    fp1 = get_lemmatizer_fingerprint()
    fp2 = get_lemmatizer_fingerprint()
    assert fp1 == fp2, "Fingerprint niestabilny między wywołaniami!"
    print(f"  [OK] Fingerprint stabilny między wywołaniami")

    print("\n" + "=" * 70)
    print("SELF-TEST ZAKOŃCZONY POMYŚLNIE")
    print("=" * 70)
