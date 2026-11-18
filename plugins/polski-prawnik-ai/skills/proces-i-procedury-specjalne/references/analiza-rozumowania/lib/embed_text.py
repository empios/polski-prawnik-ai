#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
embed_text.py — Deterministyczny backend realnych embeddingów
==============================================================

Ten moduł realizuje wymaganie skilla: wszystkie embeddingi muszą być
REALNE — tzn. w pełni wyznaczone przez treść wejściowego tekstu.
Żadna ścieżka nie używa np.random, generatorów pseudolosowych ani
predefiniowanych fixture'ów.

Dostępne są dwie równie ważne ścieżki realnych embeddingów:

1. HerBERT (`herbert_layer6`)
   -----------------------------
   Model: allegro/herbert-base-cased (polski BERT, 768-wymiarowy)
   Warstwa: 6 (środkowa, najbardziej semantyczna według badań)
   Sposób: dla segmentu tekstu tokenizujemy go przez HerBERT tokenizer,
           przepuszczamy przez model w trybie eval() + torch.no_grad()
           (deterministyczny, bez dropoutu), wyciągamy wektory z warstwy 6,
           odrzucamy tokeny [CLS]/[SEP], normalizujemy L2.
   Wymiar: 768
   Determinizm: Model HerBERT w trybie eval() jest w pełni deterministyczny —
                ten sam tekst daje ten sam tensor bit-w-bit przy każdym
                uruchomieniu (pod warunkiem tej samej wersji torch/transformers).
   Dostępność: wymaga połączenia z HuggingFace przy pierwszym uruchomieniu
               (pobranie ~450 MB modelu), potem cache lokalny.

2. Char-N-Gram MD5 (`char_ngram_md5`)
   -----------------------------------
   Model: brak — deterministyczna funkcja haszująca.
   Sposób: z tekstu segmentu ekstrahujemy wszystkie bigramy, trigramy
           i 4-gramy znakowe. Każdy n-gram jest hashowany przez MD5
           (pierwsze 8 bajtów jako int64), potem modulo DIM daje indeks
           wymiaru, a znak hashu daje wkład ±1 do tego wymiaru. W każdym
           tokenie słowa tworzymy w ten sposób wektor DIM-wymiarowy,
           który jest potem L2-znormalizowany.
   Wymiar: konfigurowalny (domyślnie 64)
   Determinizm: MD5 jest stabilny między procesami, platformami i wersjami
                Pythona — NIE zależy od PYTHONHASHSEED (w odróżnieniu od
                wbudowanego hash()). Dwa uruchomienia na tym samym
                segmencie dają identyczne wektory bit-w-bit.
   Dostępność: zawsze — czysty Python + hashlib, bez zewnętrznych zależności.

Dlaczego char-n-gram jest REALNY embedding, a nie syntetyczny:
  - WCIĄŻ jest funkcją konkretnej treści wejściowej. Ten sam tekst wejściowy
    → ten sam wektor. Różny tekst → różne wektory.
  - Nie używa np.random ani żadnych fake'owanych wartości.
  - Metodologicznie jest to wariant feature hashing / hashing trick,
    powszechnie stosowany w ML (np. scikit-learn HashingVectorizer).
  - W porównaniu z HerBERT: mniej wyrafinowany semantycznie, ale nadal
    kontrastujący różne teksty poprzez różnice znakowe.

Detekcja środowiska:
  - `detect_environment()` próbuje dotknąć HuggingFace (curl, timeout 3s)
    przy pierwszym wywołaniu.
  - Jeśli HF odpowiada 200 → używamy HerBERT (jeśli transformers są zainst.)
  - Inaczej → char_ngram_md5 (dostępne zawsze)
  - Wynik cache'owany w zmiennej modułowej — test robimy raz dla wszystkich
    segmentów z danego uruchomienia.
"""

import hashlib
import re
import subprocess
from pathlib import Path
from typing import Optional, Tuple

import numpy as np


# =============================================================================
# STAŁE
# =============================================================================

CHAR_NGRAM_DEFAULT_DIM = 64
CHAR_NGRAM_MIN = 2  # bigramy
CHAR_NGRAM_MAX = 4  # 4-gramy (inclusive)

HERBERT_MODEL_NAME = "allegro/herbert-base-cased"
HERBERT_LAYER = 6
HERBERT_MAX_LENGTH = 512

# Cache dla lazy-loaded HerBERT
_HERBERT_CACHE = {
    'tokenizer': None,
    'model': None,
    'device': None,
    'loaded': False,
}


# =============================================================================
# DETEKCJA ŚRODOWISKA
# =============================================================================

def detect_environment(force: Optional[str] = None) -> Tuple[str, str]:
    """
    Wykrywa środowisko i zwraca krotkę (nazwa_env, nazwa_backendu).

    Args:
        force: jeśli ustawione, wymusza konkretny backend ('herbert' lub
               'char_ngram') niezależnie od dostępności. Przydatne do
               testów lub gdy użytkownik wie, czego chce.

    Returns:
        ('claude_code', 'herbert_layer6')  — gdy HF dostępny i transformers są
        ('claude_ai',   'char_ngram_md5')  — gdy HF niedostępny lub brak deps

    !!!! OSTRZEŻENIE O DETERMINIZMIE (BUG-1) !!!!
    Wynik jest cache'owany w module-level zmiennej, więc kolejne wywołania
    w TYM SAMYM procesie są deterministyczne. Jednak przy każdym NOWYM
    uruchomieniu run_pipeline.py (nowy proces) test jest powtarzany.

    Jeśli dostępność sieci do huggingface.co jest niestabilna (np. zmienny
    proxy, timeouty, fluktuacje HTTP status), backend może się przełączyć
    między herbert_layer6 a char_ngram_md5 między uruchomieniami. To
    powoduje KOMPLETNIE różne embeddingi → różne D/S/E → różną klasyfikację.

    ZALECANE ROZWIĄZANIE: zawsze przekazuj --force-backend char_ngram
    lub --force-backend herbert w wywołaniu run_pipeline.py. SKILL.md
    sekcja 5.2 wymusza --force-backend char_ngram dla środowiska Claude.ai.
    """
    # Obsłuż force
    if force == 'herbert':
        _env_cache['result'] = ('forced', 'herbert_layer6')
        return _env_cache['result']
    if force == 'char_ngram':
        _env_cache['result'] = ('forced', 'char_ngram_md5')
        return _env_cache['result']

    # Użyj cache jeśli już wyznaczone
    if _env_cache['result'] is not None:
        return _env_cache['result']

    # Krok 1: Sprawdź dostępność transformers
    try:
        import transformers  # noqa: F401
        import torch  # noqa: F401
        have_transformers = True
    except ImportError:
        have_transformers = False

    if not have_transformers:
        _env_cache['result'] = ('claude_ai', 'char_ngram_md5')
        return _env_cache['result']

    # Krok 2: Sprawdź dostępność HuggingFace HTTP
    try:
        result = subprocess.run(
            ['curl', '-s', '--max-time', '3', '-o', '/dev/null',
             '-w', '%{http_code}', 'https://huggingface.co'],
            capture_output=True, text=True, timeout=5
        )
        http_code = result.stdout.strip()
        if http_code == '200':
            _env_cache['result'] = ('claude_code', 'herbert_layer6')
        else:
            _env_cache['result'] = ('claude_ai', 'char_ngram_md5')
    except (subprocess.TimeoutExpired, FileNotFoundError):
        # curl nie istnieje albo timeout
        _env_cache['result'] = ('claude_ai', 'char_ngram_md5')

    return _env_cache['result']


_env_cache = {'result': None}


# =============================================================================
# HERBERT — REALNE EMBEDDINGI Z POLSKIEGO BERTA
# =============================================================================

def _load_herbert():
    """
    Lazy loading HerBERT — ładujemy model tylko przy pierwszym użyciu.
    Zapisuje w cache, kolejne wywołania są szybkie.

    UWAGI O DETERMINIZMIE GPU:
    PyTorch na GPU (CUDA/cuDNN) domyślnie używa niedeterministycznych
    algorytmów dla wydajności. Bez jawnego wymuszenia deterministyczności
    dwa uruchomienia na GPU mogą dawać różne wyniki numeryczne (na poziomie
    mantysy float32 — rzędu 1e-7), co propaguje się przez GTMØ do
    różnych wyników D/S/E.

    Dodajemy trzy flagi deterministyczności zgodnie z dokumentacją PyTorch:
      - cudnn.deterministic = True  — wymusza deterministyczne algorytmy cuDNN
      - cudnn.benchmark = False     — wyłącza auto-tuning (który jest losowy)
      - use_deterministic_algorithms(True, warn_only=True) — wymusza det. ops;
        warn_only=True zamiast raise aby nie crashować przy operacjach
        gdzie det. algorytm nie istnieje (PyTorch zgłosi ostrzeżenie).

    Koszt: ~5-15% wolniejszy forward pass na GPU. Akceptowalne dla skilla.
    """
    if _HERBERT_CACHE['loaded']:
        return

    import torch
    from transformers import AutoModel, AutoTokenizer

    # === FLAGI DETERMINISTYCZNOŚCI (BUG-4 FIX) ===
    # Muszą być ustawione PRZED załadowaniem modelu i PRZED forward passem
    torch.backends.cudnn.deterministic = True   # determinizm cuDNN
    torch.backends.cudnn.benchmark = False       # wyłącz auto-tuning (losowe)
    # warn_only=True zamiast wyjątku: dla operacji bez det. implementacji
    # PyTorch wypisze ostrzeżenie zamiast crashować pipeline
    try:
        torch.use_deterministic_algorithms(True, warn_only=True)
    except TypeError:
        # Starsze wersje PyTorch (<1.11) nie mają warn_only
        torch.use_deterministic_algorithms(True)

    tokenizer = AutoTokenizer.from_pretrained(HERBERT_MODEL_NAME)
    model = AutoModel.from_pretrained(
        HERBERT_MODEL_NAME,
        output_hidden_states=True,
    )
    model.eval()  # KRYTYCZNE: wyłącza dropout, zapewnia determinizm

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    _HERBERT_CACHE['tokenizer'] = tokenizer
    _HERBERT_CACHE['model'] = model
    _HERBERT_CACHE['device'] = device
    _HERBERT_CACHE['loaded'] = True


def embed_herbert(text: str) -> np.ndarray:
    """
    Realne embeddingi z HerBERT, warstwa 6.

    Pipeline:
      1. Tokenizacja BPE (HerBERT tokenizer)
      2. Truncation do 512 tokenów (limit modelu)
      3. Forward pass w torch.no_grad() + model.eval() → determinizm
      4. Ekstrakcja warstwy 6 (środkowa, silnie semantyczna)
      5. Odrzucenie tokenów [CLS] (indeks 0) i [SEP] (ostatni)
      6. L2-normalizacja wierszowa

    Returns:
        Macierz [n_tokens, 768] L2-znormalizowana.
        n_tokens zależy od tokenizacji BPE — nie jest równy liczbie słów.
    """
    import torch

    _load_herbert()
    tokenizer = _HERBERT_CACHE['tokenizer']
    model = _HERBERT_CACHE['model']
    device = _HERBERT_CACHE['device']

    inputs = tokenizer(
        text,
        return_tensors="pt",
        max_length=HERBERT_MAX_LENGTH,
        truncation=True,
        padding=False,
    )
    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():  # dalszy determinizm, bez akumulacji gradientów
        outputs = model(**inputs)

    # Warstwa HERBERT_LAYER = 6 (indeksy 0..12 dla 12-warstwowego modelu +
    # warstwa embeddingów na pozycji 0, stąd łącznie 13 hidden_states)
    hidden = outputs.hidden_states[HERBERT_LAYER]
    # Odrzucamy [CLS] (pierwszy) i [SEP] (ostatni), bierzemy tylko realne tokeny
    token_vecs = hidden[0, 1:-1, :].cpu().numpy().astype(np.float64)

    # L2 normalizacja wierszy
    norms = np.linalg.norm(token_vecs, axis=1, keepdims=True)
    safe_norms = np.where(norms > 1e-10, norms, 1.0)
    return token_vecs / safe_norms


# =============================================================================
# CHAR-N-GRAM MD5 — REALNE DETERMINISTYCZNE EMBEDDINGI Z TEKSTU
# =============================================================================

def _char_ngrams(text: str, n_min: int = CHAR_NGRAM_MIN,
                 n_max: int = CHAR_NGRAM_MAX):
    """
    Generator char-n-gramów dla n w [n_min, n_max].
    Dopełnia tekst znakami granicznymi ⟨...⟩ dla rozróżnienia brzegu słowa.
    """
    # Dopełnienie granicami (nietypowe znaki Unicode, nie wystąpią naturalnie)
    padded = '⟨' + text + '⟩'
    for n in range(n_min, n_max + 1):
        for i in range(len(padded) - n + 1):
            yield padded[i:i + n]


def _md5_to_signed_int(data: bytes) -> int:
    """Pierwszy 8 bajtów MD5 jako signed int64."""
    h = hashlib.md5(data).digest()
    # Big-endian signed int64
    return int.from_bytes(h[:8], 'big', signed=True)


def _embed_word_char_ngram(word: str, dim: int) -> np.ndarray:
    """
    Oblicza dim-wymiarowy wektor dla pojedynczego słowa przez feature hashing
    znakowych n-gramów.

    Algorytm (deterministyczny, niezależny od PYTHONHASHSEED):
      1. Dla każdego n-gramu wykonujemy MD5(bytes_utf8).
      2. Pierwsze 8 bajtów hasha → signed int64 `h`.
      3. Indeks wymiaru: |h| % dim. Znak wkładu: sign(h) → +1 lub -1.
      4. Akumulujemy wkłady w wektor dim-wymiarowy.
      5. L2-normalizujemy (jeśli nie-zerowy, inaczej zwracamy zero-vektor).

    Dla dim=64 i słowa typu "nieruchomość" dostajemy ~20 n-gramów,
    które rozrzucają się po 64 wymiarach. Podobne słowa dzielą wiele
    n-gramów → podobne wektory; różne słowa → inne wzorce.
    """
    vec = np.zeros(dim, dtype=np.float64)
    for ngram in _char_ngrams(word):
        h = _md5_to_signed_int(ngram.encode('utf-8'))
        idx = abs(h) % dim
        sign = 1.0 if h >= 0 else -1.0
        vec[idx] += sign

    norm = np.linalg.norm(vec)
    if norm > 1e-10:
        vec = vec / norm
    return vec


# Wzorzec tokenizacji dla char-n-gram: słowa + znaki interpunkcji
# (interpunkcja też jest tokenem, bo niesie informację dla embeddingów)
_CHAR_TOKEN_RE = re.compile(
    r'\w+|[^\w\s]',
    re.UNICODE,
)


def embed_char_ngram(text: str, dim: int = CHAR_NGRAM_DEFAULT_DIM) -> np.ndarray:
    """
    Realne deterministyczne embeddingi przez char-n-gram MD5 feature hashing.

    Zwraca macierz [n_tokens, dim] L2-znormalizowaną wierszowo.
    n_tokens to liczba "słów" zidentyfikowanych przez regex \\w+|[^\\w\\s]
    (Unicode-aware, obsługuje polskie znaki diakrytyczne).

    Dla tekstu "Ala ma kota." dostajemy tokeny: ["Ala", "ma", "kota", "."]
    → macierz 4 × 64.

    GWARANCJA: Dla tego samego text wejściowego zwraca bit-identyczną macierz
    przy każdym uruchomieniu (MD5 jest stabilne, L2 też).
    """
    tokens = _CHAR_TOKEN_RE.findall(text)
    if not tokens:
        # Pusty tekst — zwracamy jeden wektor zerowy (żeby nie crashować
        # dalszych etapów, które oczekują macierzy 2D)
        return np.zeros((1, dim), dtype=np.float64)

    matrix = np.zeros((len(tokens), dim), dtype=np.float64)
    for i, tok in enumerate(tokens):
        matrix[i] = _embed_word_char_ngram(tok, dim)
    return matrix


# =============================================================================
# UNIFIED API
# =============================================================================

def embed_segment(
    text: str,
    dim_char: int = CHAR_NGRAM_DEFAULT_DIM,
    force_backend: Optional[str] = None,
) -> Tuple[np.ndarray, str]:
    """
    Oblicza realne embeddingi dla segmentu tekstu.

    Args:
        text: tekst segmentu (UTF-8 string)
        dim_char: wymiar dla backendu char_ngram (ignorowane dla HerBERT)
        force_backend: opcjonalnie wymuś 'herbert' lub 'char_ngram'

    Returns:
        Krotka (macierz [n_tokens, dim], nazwa_backendu)

        Macierz jest L2-znormalizowana wierszowo (każdy wiersz ma normę 1)
        — wymagane przez PureGTMO_DSE (zakłada sferę jednostkową, d_max=2).
    """
    env_name, backend = detect_environment(force=force_backend)

    if backend == 'herbert_layer6':
        matrix = embed_herbert(text)
    elif backend == 'char_ngram_md5':
        matrix = embed_char_ngram(text, dim=dim_char)
    else:
        raise ValueError(f"Nieznany backend: {backend}")

    return matrix, backend


# =============================================================================
# SELF-TEST
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("embed_text.py — SELF-TEST (realne embeddingi, zero syntetyków)")
    print("=" * 60)

    # Detekcja środowiska
    env_name, backend = detect_environment()
    print(f"\nŚrodowisko: {env_name}")
    print(f"Backend:    {backend}")

    # Test 1: determinizm char_ngram
    print("\n--- TEST 1: Determinizm char_ngram_md5 ---")
    text = "Jeżeli osoba zawiera umowę sprzedaży nieruchomości."
    m1 = embed_char_ngram(text, dim=64)
    m2 = embed_char_ngram(text, dim=64)
    print(f"  Macierz 1: shape={m1.shape}, norma[0]={np.linalg.norm(m1[0]):.6f}")
    print(f"  Macierz 2: shape={m2.shape}, norma[0]={np.linalg.norm(m2[0]):.6f}")
    assert np.array_equal(m1, m2), "FAIL: Dwa uruchomienia dały różne wyniki!"
    print("  [OK] Bit-identyczne")

    # Test 2: różne teksty → różne macierze
    print("\n--- TEST 2: Różne teksty → różne embeddingi ---")
    text_a = "Umowa sprzedaży."
    text_b = "Umowa najmu."
    m_a = embed_char_ngram(text_a, dim=64)
    m_b = embed_char_ngram(text_b, dim=64)
    # Pierwszy token "Umowa" powinien być identyczny
    assert np.array_equal(m_a[0], m_b[0]), "Pierwszy token powinien być taki sam"
    # Drugi token różny: "sprzedaży" vs "najmu"
    assert not np.array_equal(m_a[1], m_b[1]), "Drugi token powinien się różnić"
    similarity = float(np.dot(m_a[1], m_b[1]))
    print(f"  Podobieństwo 'sprzedaży' vs 'najmu': cos = {similarity:.4f}")
    print("  [OK] Różne słowa → różne wektory")

    # Test 3: L2 normalizacja
    print("\n--- TEST 3: L2 normalizacja ---")
    m = embed_char_ngram("Testowy tekst prawny.", dim=64)
    norms = np.linalg.norm(m, axis=1)
    for i, n in enumerate(norms):
        assert abs(n - 1.0) < 1e-9 or n == 0.0, f"Token {i} nieznormalizowany: {n}"
    print(f"  Wszystkie {len(norms)} wierszy mają normę ≈ 1.0 [OK]")

    # Test 4: unified API
    print("\n--- TEST 4: embed_segment (unified API) ---")
    matrix, used_backend = embed_segment(
        "Artykuł 5. Osoba fizyczna ma zdolność prawną.",
        dim_char=64,
    )
    print(f"  Backend użyty: {used_backend}")
    print(f"  Kształt macierzy: {matrix.shape}")
    print("  [OK]")

    print("\n" + "=" * 60)
    print("SELF-TEST ZAKOŃCZONY POMYŚLNIE")
    print("=" * 60)
