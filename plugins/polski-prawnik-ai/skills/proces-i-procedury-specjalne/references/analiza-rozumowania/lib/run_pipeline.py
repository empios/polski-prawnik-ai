#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_pipeline.py — Orkiestrator pipeline'u /analiza-rozumowania
================================================================

Ten plik jest zawsze wywoływany z Bash'a przy każdym uruchomieniu skilla.
Nie ma żadnej ścieżki omijającej — skill zawsze uruchamia Python na
realnych embeddingach realnego tekstu.

Pipeline jest jednokierunkowy i sekwencyjny:

    Tekst wejściowy (UTF-8)
           │
           ▼  hash_utils.sha256_canonical_input_text
    INPUT HASH — SHA-256 kanonicznie znormalizowanego tekstu
           │
           ▼  segment_text.segment_legal_text
    Segmentacja na jednostki argumentacyjne
           │
           ▼  embed_text.embed_segment (realny backend)
    Macierze embeddingów [n_tokenów, dim] L2-znormalizowane
           │
           ▼  gtmo_pure_dse.PureGTMO_DSE.extract_Phi9_structured
    Φ⁹ = F³ × K⁶ dla każdego segmentu
           │
           ▼  Progi adaptacyjne + bramka GTMØ
    gate ∈ {PASS, NIEROZSTRZYGALNY, ENTYM_SUSPECTED, IMPL_SUSPECTED}
           │
           ▼  classify_segment.classify_all_segments
    Klasyfikacja leksykonowa (signal-first)
           │
           ▼  Walidacja spójności + per-segment SHA-256
    segment_hash policzone dla każdego segmentu
           │
           ▼  ALGORITHM FINGERPRINT + OUTPUT HASH
    Pełny JSON z metadanymi hashowymi

Cztery poziomy SHA-256 w wyjściu:

  1. input_hash           — kanoniczny SHA-256 tekstu wejściowego
                            (normalizacja EOL, strip białych znaków)
  2. algorithm_fingerprint — SHA-256 wszystkich stałych GTMØ + wersji
                            (detekcja "cichych" zmian algorytmu)
  3. segment_hash[i]      — SHA-256 każdego segmentu
                            (weryfikacja per-segment)
  4. output_hash          — SHA-256 całego wyniku
                            (globalny fingerprint determinizmu)

Uruchomienie tego samego tekstu na tej samej wersji kodu → wszystkie
cztery hashe identyczne. To jest obiektywny, weryfikowalny dowód
determinizmu — każdy może sprawdzić lokalnie.

Progi adaptacyjne (wyznaczane z rozkładu D, S, E bieżącego dokumentu):
    D_thresh = max(percentyl(D, PERC_D), ABS_D_MIN)
    S_thresh = max(percentyl(S, PERC_S), ABS_S_MIN)
    E_thresh = percentyl(E, PERC_E)

Bramka (applied per segment):
    D < D_thresh  → NIEROZSTRZYGALNY  (segment zbyt heterogeniczny)
    S < S_thresh  → ENTYM_SUSPECTED   (wewnętrzna niespójność)
    E > E_thresh  → IMPL_SUSPECTED    (wysoka entropia = implikatura?)
    inaczej       → PASS
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np

# Pipeline dzieli odpowiedzialność na moduły — importujemy z tego samego katalogu
LIB_DIR = Path(__file__).parent
sys.path.insert(0, str(LIB_DIR))

from embed_text import embed_segment, detect_environment  # noqa: E402
from lemmatize_text import (  # noqa: E402
    detect_lemmatizer_environment,
    get_lemmatizer_fingerprint,
)
from gtmo_pure_dse import PureGTMO_DSE  # noqa: E402
import gtmo_pure_dse as gtmo_module  # noqa: E402
from segment_text import Segment, segment_legal_text  # noqa: E402
from classify_segment import classify_all_segments  # noqa: E402
from hash_utils import (  # noqa: E402
    sha256_canonical_input_text,
    compute_algorithm_fingerprint,
    compute_segment_hash,
    compute_output_hash,
)


# =============================================================================
# WERSJA I PROGI
# =============================================================================

PIPELINE_VERSION = 'v11.0'  # v3.0 of skill — lematyzator + nowy klasyfikator
GTMO_VERSION = 'v10.0'  # rdzeń GTMØ nietknięty

# Progi adaptacyjne (percentyle) — zmień ostrożnie, zmiana → zmiana
# algorithm_fingerprint i tym samym wszystkich hashów wynikowych.
PERC_D_NIEROZSTRZYGALNY = 10   # D poniżej 10. percentyla → NIEROZSTRZYGALNY
PERC_S_ENTYM = 15              # S poniżej 15. percentyla → ENTYM_SUSPECTED
PERC_E_IMPL = 85               # E powyżej 85. percentyla → IMPL_SUSPECTED

ABS_D_MIN = 0.40               # Bezwzględne minimum D (safety floor)
ABS_S_MIN = 0.30               # Bezwzględne minimum S (safety floor)

CHAR_NGRAM_DIM = 64

DOMAINS = ['civil', 'criminal', 'administrative', 'constitutional', 'auto']


# =============================================================================
# ALGORITHM FINGERPRINT
# =============================================================================

def _build_algorithm_constants() -> Dict[str, Any]:
    """
    Zbiera wszystkie stałe definiujące algorytm GTMØ + progi pipeline'u.

    Zmiana dowolnej wartości w tym słowniku zmienia algorithm_fingerprint,
    co jest sygnałem "coś w definicji algorytmu zostało zmienione".
    Fingerprint pozwala porównać wersje i natychmiast wykryć rozbieżności.
    """
    return {
        # --- GTMØ: D ---
        'WEIERSTRASS_D_A': gtmo_module.WEIERSTRASS_D_A,
        'WEIERSTRASS_D_B': gtmo_module.WEIERSTRASS_D_B,
        'WEIERSTRASS_D_N': gtmo_module.WEIERSTRASS_D_N,
        'WEIERSTRASS_D_EPSILON': gtmo_module.WEIERSTRASS_D_EPSILON,
        'WEIERSTRASS_D_LAMBDA': gtmo_module.WEIERSTRASS_D_LAMBDA,
        'CONSENSUS_TAU_D': gtmo_module.CONSENSUS_TAU_D,

        # --- GTMØ: S ---
        'WEIERSTRASS_S_A': gtmo_module.WEIERSTRASS_S_A,
        'WEIERSTRASS_S_B': gtmo_module.WEIERSTRASS_S_B,
        'WEIERSTRASS_S_N': gtmo_module.WEIERSTRASS_S_N,
        'WEIERSTRASS_S_EPSILON_MOD': gtmo_module.WEIERSTRASS_S_EPSILON_MOD,
        'WEIERSTRASS_S_LAMBDA_MOD': gtmo_module.WEIERSTRASS_S_LAMBDA_MOD,
        'WEIERSTRASS_S_LAMBDA': gtmo_module.WEIERSTRASS_S_LAMBDA,
        'CONSENSUS_TAU_S': gtmo_module.CONSENSUS_TAU_S,

        # --- GTMØ: E ---
        'WEIERSTRASS_E_A': gtmo_module.WEIERSTRASS_E_A,
        'WEIERSTRASS_E_B': gtmo_module.WEIERSTRASS_E_B,
        'WEIERSTRASS_E_N': gtmo_module.WEIERSTRASS_E_N,
        'WEIERSTRASS_E_EPSILON_MOD': gtmo_module.WEIERSTRASS_E_EPSILON_MOD,
        'WEIERSTRASS_E_LAMBDA_MOD': gtmo_module.WEIERSTRASS_E_LAMBDA_MOD,
        'CONSENSUS_TAU_E': gtmo_module.CONSENSUS_TAU_E,
        'E_TV_MORPHEME_DOCUMENT_THRESHOLD':
            gtmo_module.E_TV_MORPHEME_DOCUMENT_THRESHOLD,

        # --- Julia (dla E_raw i multi-consensus) ---
        'JULIA_C_PARAMS': gtmo_module.JULIA_C_PARAMS,
        'JULIA_ESCAPE_RADIUS': gtmo_module.JULIA_ESCAPE_RADIUS,
        'JULIA_MAX_ITERATIONS': gtmo_module.JULIA_MAX_ITERATIONS,

        # --- K⁶ ---
        'K6_C_BASE': gtmo_module.K6_C_BASE,
        'K6_ALPHA': gtmo_module.K6_ALPHA,
        'K6_ESCAPE_RADIUS': gtmo_module.K6_ESCAPE_RADIUS,
        'K6_MAX_ITERATIONS': gtmo_module.K6_MAX_ITERATIONS,

        # --- Pipeline progi ---
        'PERC_D_NIEROZSTRZYGALNY': PERC_D_NIEROZSTRZYGALNY,
        'PERC_S_ENTYM': PERC_S_ENTYM,
        'PERC_E_IMPL': PERC_E_IMPL,
        'ABS_D_MIN': ABS_D_MIN,
        'ABS_S_MIN': ABS_S_MIN,
        'CHAR_NGRAM_DIM': CHAR_NGRAM_DIM,

        # --- Wersja ---
        'pipeline_version': PIPELINE_VERSION,
        'gtmo_version': GTMO_VERSION,

        # --- Lematyzator (v3.0) ---
        # Pole 'lemmatizer' zawiera metadane backendu lematyzatora
        # (spacy+model LUB naive_stemmer). Zmiana backendu automatycznie
        # zmienia algorithm_fingerprint, co sygnalizuje użytkownikowi,
        # że algorytm klasyfikacji się zmienił.
        'lemmatizer': get_lemmatizer_fingerprint(),
    }


# =============================================================================
# BRAMKA GTMØ I PROGI ADAPTACYJNE
# =============================================================================

def compute_adaptive_thresholds(phi9_list: List[Dict]) -> Dict[str, float]:
    """
    Wyznacza progi bramki GTMØ z rozkładu F³ w bieżącym dokumencie.

    Strategia adaptacyjna: zamiast stałych progów, bierzemy percentyle
    rozkładu D/S/E widocznych w TYM konkretnym dokumencie. Dzięki temu
    bramka działa sensownie zarówno dla dokumentów jednorodnych (mała
    wariancja progów), jak i silnie zróżnicowanych (szeroki rozrzut).

    Safety floor: progi nie mogą zejść poniżej ABS_D_MIN/ABS_S_MIN,
    co zapobiega patologii „dokument jednorodny → próg ~0 → wszystko PASS".
    """
    if not phi9_list:
        return {
            'D_thresh': ABS_D_MIN,
            'S_thresh': ABS_S_MIN,
            'E_thresh': 1.0,
        }

    D_vals = np.array([p['F3']['D'] for p in phi9_list])
    S_vals = np.array([p['F3']['S'] for p in phi9_list])
    E_vals = np.array([p['F3']['E'] for p in phi9_list])

    D_thresh = max(
        float(np.percentile(D_vals, PERC_D_NIEROZSTRZYGALNY)),
        ABS_D_MIN,
    )
    S_thresh = max(
        float(np.percentile(S_vals, PERC_S_ENTYM)),
        ABS_S_MIN,
    )
    E_thresh = float(np.percentile(E_vals, PERC_E_IMPL))

    return {
        'D_thresh': round(D_thresh, 8),
        'S_thresh': round(S_thresh, 8),
        'E_thresh': round(E_thresh, 8),
        'D_percentiles': {
            'p10': round(float(np.percentile(D_vals, 10)), 6),
            'p50': round(float(np.percentile(D_vals, 50)), 6),
            'p90': round(float(np.percentile(D_vals, 90)), 6),
        },
        'S_percentiles': {
            'p15': round(float(np.percentile(S_vals, 15)), 6),
            'p50': round(float(np.percentile(S_vals, 50)), 6),
        },
        'E_percentiles': {
            'p85': round(float(np.percentile(E_vals, 85)), 6),
            'p50': round(float(np.percentile(E_vals, 50)), 6),
        },
    }


def apply_gate(seg: Segment, thresholds: Dict[str, float]) -> str:
    """
    Nakłada bramkę GTMØ na segment.

    Kolejność sprawdzeń jest istotna:
      1. Najpierw D (NIEROZSTRZYGALNY ma najwyższy priorytet — segment
         zbyt heterogeniczny, nie ma sensu patrzeć dalej)
      2. Potem S (niska stabilność → ENTYM_SUSPECTED)
      3. Wreszcie E (wysoka entropia → IMPL_SUSPECTED)
      4. Jeśli żaden warunek nie zadziała → PASS
    """
    if not seg.phi9 or 'F3' not in seg.phi9:
        return 'NIEROZSTRZYGALNY'

    D = seg.phi9['F3']['D']
    S = seg.phi9['F3']['S']
    E = seg.phi9['F3']['E']

    if D < thresholds['D_thresh']:
        return 'NIEROZSTRZYGALNY'
    if S < thresholds['S_thresh']:
        return 'ENTYM_SUSPECTED'
    if E > thresholds['E_thresh']:
        return 'IMPL_SUSPECTED'
    return 'PASS'


# =============================================================================
# WALIDACJA SPÓJNOŚCI
# =============================================================================

def _check_consistency(
    segments: List[Segment],
    domain: str,
) -> List[Dict[str, Any]]:
    """
    Sprawdza globalną spójność klasyfikacji w dokumencie.

    Zasady:
      1. Jeżeli dokument zawiera jednocześnie analogię i a contrario,
         oznacz jako METHODOLOGICAL_CONFLICT_CANDIDATE — te techniki
         dają przeciwne rozstrzygnięcia na tej samej normie.
      2. W domenie karnej analogia jest co do zasady niedopuszczalna
         na niekorzyść oskarżonego — flaga ERROR.
      3. Ciąg ≥3 segmentów IMPL_CONV pod rząd → ARGUMENTATION_GAP.

    Sprawdzenia są heurystyczne (pattern-based), nie korzystają z pełnej
    logiki predykatów. Konflikty są flagowane jako CANDIDATE i wymagają
    weryfikacji przez użytkownika.
    """
    issues = []
    categories = [
        seg.classification.get('primary_kategoria', 'BRAK')
        for seg in segments
    ]

    # Konflikt analogia vs. a contrario
    if 'PRA_CONTR' in categories and 'PRA_SIMILE' in categories:
        contr_ids = [s.id for s in segments
                     if s.classification.get('primary_kategoria') == 'PRA_CONTR']
        simile_ids = [s.id for s in segments
                      if s.classification.get('primary_kategoria') == 'PRA_SIMILE']
        issues.append({
            'type': 'METHODOLOGICAL_CONFLICT_CANDIDATE',
            'description': (
                f'Dokument zawiera zarówno a contrario (seg. {contr_ids}) '
                f'jak i analogię (seg. {simile_ids}). Wymaga weryfikacji, '
                f'czy dotyczą tej samej normy.'
            ),
            'severity': 'WARNING',
        })

    # Domena karna: analogia jest niedopuszczalna
    if domain == 'criminal' and 'PRA_SIMILE' in categories:
        simile_ids = [s.id for s in segments
                      if s.classification.get('primary_kategoria') == 'PRA_SIMILE']
        issues.append({
            'type': 'DOMAIN_WARNING_CRIMINAL_ANALOGY',
            'description': (
                f'Domena karna: analogia (seg. {simile_ids}) jest co do zasady '
                f'niedopuszczalna na niekorzyść oskarżonego (zakaz analogii '
                f'in malam partem, nullum crimen sine lege stricta).'
            ),
            'severity': 'ERROR',
        })

    # Długi ciąg IMPL_CONV = luka argumentacyjna
    max_run = 0
    current_run = 0
    for cat in categories:
        if cat == 'IMPL_CONV':
            current_run += 1
            max_run = max(max_run, current_run)
        else:
            current_run = 0

    if max_run >= 3:
        issues.append({
            'type': 'ARGUMENTATION_GAP',
            'description': (
                f'Ciąg {max_run} kolejnych segmentów bez sygnałów leksykonowych. '
                f'Możliwa duża luka argumentacyjna lub sekcja opisowa.'
            ),
            'severity': 'INFO',
        })

    return issues


# =============================================================================
# GŁÓWNY PIPELINE
# =============================================================================

def run_analysis(
    text: str,
    domain: str = 'auto',
    verbose: bool = False,
    force_backend: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Główny pipeline skilla /analiza-rozumowania.

    Zwraca kompletny dict JSON-serializowalny z:
      - meta (środowisko, hashes, timestamp)
      - thresholds (progi adaptacyjne z percentylami)
      - gate_summary (zliczenia gate)
      - segments (lista segmentów z Φ⁹, gate, classification, segment_hash)
      - consistency_issues
      - summary (zagregowane statystyki)
    """
    t_start = time.time()

    def log(msg: str) -> None:
        if verbose:
            print(f'[pipeline] {msg}', file=sys.stderr)

    # --- Etap 0: Hash tekstu wejściowego ---
    input_hash = sha256_canonical_input_text(text)
    log(f'Etap 0: input_hash={input_hash[:16]}...')

    # --- Etap 0b: Algorithm fingerprint ---
    algorithm_constants = _build_algorithm_constants()
    algo_fingerprint = compute_algorithm_fingerprint(algorithm_constants)
    log(f'Etap 0b: algorithm_fingerprint={algo_fingerprint[:16]}...')

    # --- Etap 1: Detekcja środowiska ---
    env_name, backend = detect_environment(force=force_backend)
    log(f'Etap 1: env={env_name}, embed_backend={backend}')

    # --- Etap 1b: Detekcja lematyzatora (NOWE w v3.0) ---
    lemma_backend, lemma_id, lemma_meta = detect_lemmatizer_environment()
    log(f'Etap 1b: lemmatizer={lemma_backend} ({lemma_id})')

    # --- Etap 2: Segmentacja ---
    segments = segment_legal_text(text)
    log(f'Etap 2: Segmentów: {len(segments)}')

    if not segments:
        return _empty_result(text, input_hash, algo_fingerprint, env_name, backend)

    # --- Etap 3-4: Embeddingi + GTMØ Φ⁹ dla każdego segmentu ---
    log('Etap 3-4: Embeddingi + GTMØ Φ⁹...')
    gtmo = PureGTMO_DSE(verbose=False)
    phi9_list: List[Dict] = []

    for seg in segments:
        # Embeddingi: [n_tokenów, dim], L2-znormalizowane
        embedding_matrix, used_backend = embed_segment(
            seg.text,
            dim_char=CHAR_NGRAM_DIM,
            force_backend=force_backend,
        )
        seg.embeddings_shape = tuple(embedding_matrix.shape)
        seg.backend = used_backend

        # GTMØ: pełne Φ⁹ = F³ × K⁶
        phi9_structured = gtmo.extract_Phi9_structured(embedding_matrix)
        seg.phi9 = phi9_structured
        phi9_list.append(phi9_structured)

        f3 = phi9_structured['F3']
        log(f'  [{seg.id:02d}] D={f3["D"]:.4f} S={f3["S"]:.4f} E={f3["E"]:.4f} '
            f'n_tok={seg.n_tokens} shape={seg.embeddings_shape}')

    # --- Etap 5: Progi adaptacyjne ---
    log('Etap 5: Progi adaptacyjne...')
    thresholds = compute_adaptive_thresholds(phi9_list)
    log(f'  D_thresh={thresholds["D_thresh"]:.4f} '
        f'S_thresh={thresholds["S_thresh"]:.4f} '
        f'E_thresh={thresholds["E_thresh"]:.4f}')

    # --- Etap 6: Bramkowanie ---
    log('Etap 6: Bramkowanie...')
    gate_counts = {'PASS': 0, 'NIEROZSTRZYGALNY': 0,
                   'ENTYM_SUSPECTED': 0, 'IMPL_SUSPECTED': 0}
    for seg in segments:
        seg.gate = apply_gate(seg, thresholds)
        gate_counts[seg.gate] = gate_counts.get(seg.gate, 0) + 1
        log(f'  [{seg.id:02d}] gate={seg.gate}')

    # --- Etap 7: Klasyfikacja leksykonowa ---
    log('Etap 7: Klasyfikacja leksykonowa...')
    leksykon_path = LIB_DIR / 'leksykon.json'
    classify_all_segments(segments, leksykon_path)

    for seg in segments:
        cat = seg.classification.get('primary_kategoria', 'BRAK')
        cert = seg.classification.get('certainty', '?')
        n_sig = len(seg.classification.get('signals', []))
        log(f'  [{seg.id:02d}] {cat} ({cert}) | sygnałów={n_sig}')

    # --- Etap 8: Walidacja spójności ---
    log('Etap 8: Walidacja spójności...')
    consistency_issues = _check_consistency(segments, domain)
    log(f'  Issues: {len(consistency_issues)}')

    # --- Etap 9: Per-segment SHA-256 ---
    log('Etap 9: Per-segment hashes...')
    for seg in segments:
        seg.segment_hash = compute_segment_hash(
            segment_text=seg.text,
            phi9_structured=seg.phi9,
            gate=seg.gate,
            classification=seg.classification,
        )

    # --- Etap 10: Zliczanie typów wnioskowań ---
    reasoning_types: Dict[str, int] = {}
    for seg in segments:
        rt = seg.classification.get('reasoning_type', 'BRAK')
        reasoning_types[rt] = reasoning_types.get(rt, 0) + 1

    # --- Etap 11: Budowa wyniku ---
    t_elapsed = round(time.time() - t_start, 4)
    timestamp = datetime.now(timezone.utc).isoformat(timespec='seconds')

    result = {
        'meta': {
            'pipeline_version': PIPELINE_VERSION,
            'gtmo_version': GTMO_VERSION,
            'environment': env_name,
            'backend': backend,
            'lemmatizer_backend': lemma_backend,
            'lemmatizer_id': lemma_id,
            'domain': domain,
            'timestamp_utc': timestamp,
            'elapsed_sec': t_elapsed,
            'char_ngram_dim': CHAR_NGRAM_DIM if 'char_ngram' in backend else None,
            # Hashes:
            'input_hash': input_hash,
            'algorithm_fingerprint': algo_fingerprint,
            # output_hash dodamy za chwilę (musi być ostatni, bo go obejmuje)
        },
        'thresholds': thresholds,
        'gate_summary': gate_counts,
        'segments': [_serialize_segment(seg) for seg in segments],
        'consistency_issues': consistency_issues,
        'summary': {
            'total_segments': len(segments),
            'pass': gate_counts['PASS'],
            'nierozstrzygalny': gate_counts['NIEROZSTRZYGALNY'],
            'entym_suspected': gate_counts['ENTYM_SUSPECTED'],
            'impl_suspected': gate_counts['IMPL_SUSPECTED'],
            'reasoning_type_counts': reasoning_types,
            'zakotwiczone': sum(
                1 for seg in segments
                if seg.classification.get('certainty') == 'ZAKOTWICZONA'
            ),
            'gaps_total': sum(
                len(seg.classification.get('gaps', []))
                for seg in segments
            ),
            'brak_sygnalow': sum(
                1 for seg in segments
                if seg.classification.get('certainty') == 'BRAK_SYGNAŁÓW'
            ),
        },
    }

    # --- Etap 12: Output hash (ostatni krok — obejmuje wszystko inne) ---
    output_hash = compute_output_hash(result)
    result['meta']['output_hash'] = output_hash
    log(f'Etap 12: output_hash={output_hash[:16]}...')

    return result


def _empty_result(
    text: str,
    input_hash: str,
    algo_fingerprint: str,
    env_name: str,
    backend: str,
) -> Dict[str, Any]:
    """Wynik dla pustego / nierozpoznawalnego tekstu."""
    timestamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    result = {
        'error': 'Tekst jest pusty lub nie zawiera rozpoznawalnych segmentów.',
        'meta': {
            'pipeline_version': PIPELINE_VERSION,
            'gtmo_version': GTMO_VERSION,
            'environment': env_name,
            'backend': backend,
            'timestamp_utc': timestamp,
            'input_hash': input_hash,
            'algorithm_fingerprint': algo_fingerprint,
        },
        'segments': [],
        'summary': {},
    }
    result['meta']['output_hash'] = compute_output_hash(result)
    return result


def _serialize_segment(seg: Segment) -> Dict[str, Any]:
    """Serializuje Segment do dict JSON-serializowalnego."""
    return {
        'id': seg.id,
        'text': seg.text,
        'char_start': seg.char_start,
        'char_end': seg.char_end,
        'n_tokens': seg.n_tokens,
        'source_type': seg.source_type,
        'meta_marker': seg.meta_marker,
        'backend': seg.backend,
        'embeddings_shape': list(seg.embeddings_shape) if seg.embeddings_shape else None,
        'phi9': seg.phi9,
        'gate': seg.gate,
        'classification': seg.classification,
        'segment_hash': seg.segment_hash,
    }


# =============================================================================
# CLI
# =============================================================================

def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            'Analiza rozumowania w polskim tekście prawnym przez GTMØ '
            '(Φ⁹ = F³ × K⁶) + leksykon sygnałów logicznych + bramka adaptacyjna.'
        ),
    )

    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument('--text', type=str,
                             help='Tekst do analizy jako argument CLI')
    input_group.add_argument('--file', type=str,
                             help='Ścieżka do pliku .txt (UTF-8)')
    input_group.add_argument('--stdin', action='store_true',
                             help='Czytaj tekst ze standardowego wejścia')

    parser.add_argument('--domain', type=str, default='auto', choices=DOMAINS,
                        help='Domena prawna (wpływa na walidację spójności)')
    parser.add_argument('--output', type=str, default=None,
                        help='Ścieżka do pliku wyjściowego JSON '
                             '(domyślnie: stdout)')
    parser.add_argument('--verbose', action='store_true',
                        help='Wypisuj postęp pipeline na stderr')
    parser.add_argument('--pretty', action='store_true',
                        help='Formatuj JSON z indentacją 2 spacje')
    parser.add_argument('--force-backend', type=str, default=None,
                        choices=['herbert', 'char_ngram'],
                        help='Wymuś backend embeddingów')

    args = parser.parse_args()

    # Odczytaj tekst wejściowy
    if args.text:
        text = args.text
    elif args.file:
        file_path = Path(args.file)
        if not file_path.exists():
            print(f'[BŁĄD] Plik nie istnieje: {file_path}', file=sys.stderr)
            sys.exit(1)
        text = file_path.read_text(encoding='utf-8')
    else:  # args.stdin
        text = sys.stdin.read()

    if not text.strip():
        print('[BŁĄD] Tekst jest pusty.', file=sys.stderr)
        sys.exit(1)

    # Uruchom pipeline
    result = run_analysis(
        text=text,
        domain=args.domain,
        verbose=args.verbose,
        force_backend=args.force_backend,
    )

    # Serializacja JSON
    indent = 2 if args.pretty else None
    json_str = json.dumps(
        result,
        ensure_ascii=False,
        indent=indent,
        sort_keys=False,  # zachowujemy sensowną kolejność kluczy
    )

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(json_str, encoding='utf-8')
        if args.verbose:
            print(f'[OK] Zapisano wynik do: {output_path}', file=sys.stderr)
    else:
        print(json_str)


if __name__ == '__main__':
    main()
