#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gtmo_pure_dse.py — PureGTMO_DSE v10.0 (CANONICAL Φ⁹ = F³ × K⁶)
=================================================================

Obliczanie pełnej przestrzeni fazowej Φ⁹ = F³ × K⁶ z embeddingów.
Wersja wyrównana ŚCIŚLE z project_knowledge (dokumenty źródłowe GTMØ):
  - "Fundamentalne założenia przestrzeni reprezentacyjnej GTMØ Φ⁹..."
  - GTMO_Full_F3_Architecture.md (pełny 4-warstwowy pipeline F³)
  - GTMO_Phi12_Rozszerzenie.docx (definicja K⁶ i statusu ρ)

==============================================================================
KLUCZOWE POPRAWKI WZGLĘDEM v9.2:
==============================================================================

1. **PRZYWRÓCONA INWERSJA w Weierstrass_E**  (W_E(1-x), nie W_E(x))
   Project knowledge (cytat): "### 3.4. Warstwa Weierstrass dla E — z INWERSJĄ
   (1 − E_raw). To istotny element: funkcja Weierstrassa liczona jest na 1-x,
   nie na x." Inwersja realizuje antysymetrię D-E (kontinuum chaos-porządek).

2. **E_julia per-embedding z sigmoid-projekcją**
   Canonical: dla każdego embeddingu e_i liczymy z_0 = σ(mean(e[:d/2])) +
   i·σ(mean(e[d/2:])), iterujemy Julię, escape rate = 1/(n+1), potem średnia
   po próbkach. v9.2 używał pojedynczego z_0 = D+iS, co nie odpowiada spec.

3. **E_tv z przełącznikiem n≤10 / n>10**
   Canonical: n≤10 (tryb „morfemu", sekwencja ma sens) → sequential TV,
   n>10 (tryb „dokumentu", kolejność arbitralna) → centroid-spread + redukcja
   przy niskiej wariancji.

4. **DODANO pełne K⁶** przez `_julia_directions(x,y)` i `compute_K6(D,S,E)`
   g: [0,1]³ → K⁶, g(D,S,E) = (θ_D, φ_D, θ_S, φ_S, θ_E, φ_E):
       oś D: z_0 = S + iE → (θ_D, φ_D) + diagnostyka ρ_D, escaped_D
       oś S: z_0 = D + iE → (θ_S, φ_S) + diagnostyka ρ_S, escaped_S
       oś E: z_0 = D + iS → (θ_E, φ_E) + diagnostyka ρ_E, escaped_E
   c = c_base · (1 + α · (x+y)/2), c_base = -0.8 + 0.156i
   θ = arccos(Im(z_n)/|z_n|) ∈ [0,π], φ = arg(z_n) ∈ [0,2π)
   ρ = (1/n_escape) · log(|z_n|/|z_0|) — diagnostyczne, nie wchodzi do K⁶.

5. **DODANO extract_Phi9(embeddings)** zwracający pełne F³ × K⁶.
   Zachowano extract_DSE(embeddings) dla kompatybilności wstecz z pipeline.

==============================================================================
UWAGI O DETERMINIZMIE I NORMALIZACJI:
==============================================================================
  - Brak wywołań np.random, random, ani innych RNG.
  - MD5-based embeddingi z embed_text.py są deterministyczne.
  - Wejściowe embeddingi są L2-znormalizowane (wymagane przez założenie
    sfery jednostkowej → d_max=2 w D_raw).
  - Ten sam tekst → te same (D,S,E,K⁶) niezależnie od uruchomienia.

==============================================================================
STAŁE GTMØ (zgodne z kanoniczną specyfikacją):
==============================================================================
  W_D:    a=0.5, b=7, N=15, ε=0.01, λ=1.0
  W_S:    a=0.6, b=5, N=15, ε_mod=0.1, λ_mod=0.3
  W_E:    a=0.5, b=7, N=12, ε_mod=0.1, λ_mod=0.3 (Z INWERSJĄ)
  τ_D=0.10, τ_S=0.15, τ_E=0.20 (temperatury Boltzmann consensus)
  Julia: R=4, N_max=1000, c_base=-0.8+0.156i
  K⁶: α=0.1 (modulacja c w zależności od (x,y) startowego punktu)

Autor: Claude (Anthropic) & Grzegorz Skuza
Wersja: v10.0 CANONICAL Φ⁹
Data: 2026-04-20
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import numpy as np


# =============================================================================
# STAŁE KANONICZNE (zgodne z project_knowledge)
# =============================================================================

# --- D (Determinacja) ---
WEIERSTRASS_D_A = 0.5
WEIERSTRASS_D_B = 7
WEIERSTRASS_D_N = 15
WEIERSTRASS_D_EPSILON = 0.01
WEIERSTRASS_D_LAMBDA = 1.0
CONSENSUS_TAU_D = 0.10

# --- S (Stabilność) ---
WEIERSTRASS_S_A = 0.6
WEIERSTRASS_S_B = 5
WEIERSTRASS_S_N = 15
WEIERSTRASS_S_EPSILON_MOD = 0.1
WEIERSTRASS_S_LAMBDA_MOD = 0.3
WEIERSTRASS_S_LAMBDA = 1.0  # w formule S_raw = exp(-λ·σ²)
CONSENSUS_TAU_S = 0.15

# --- E (Entropia/Dynamika) ---
WEIERSTRASS_E_A = 0.5
WEIERSTRASS_E_B = 7
WEIERSTRASS_E_N = 12
WEIERSTRASS_E_EPSILON_MOD = 0.1
WEIERSTRASS_E_LAMBDA_MOD = 0.3
CONSENSUS_TAU_E = 0.20

# --- Próg przełączania E_tv (tryb morfemu vs. dokumentu) ---
E_TV_MORPHEME_DOCUMENT_THRESHOLD = 10

# --- Julia set parameters ---
JULIA_C_PARAMS: List[complex] = [
    complex(-0.8, 0.156),     # c₁ — klasyczny (bazowy)
    complex(-0.7, 0.27),      # c₂ — rabbit-adjacent
    complex(-0.123, 0.745),   # c₃ — Douady rabbit
    complex(-0.75, 0.11),     # c₄ — seahorse valley
    complex(-0.4, 0.6),       # c₅ — inny region
]
JULIA_ESCAPE_RADIUS = 4.0
JULIA_MAX_ITERATIONS = 1000

# --- K⁶ (Przestrzeń kierunkowa) ---
K6_C_BASE = complex(-0.8, 0.156)          # Bazowy parametr Julii dla K⁶
K6_ALPHA = 0.1                            # Modulacja c przez (x+y)/2
K6_ESCAPE_RADIUS = 4.0
K6_MAX_ITERATIONS = 1000

# --- Liczba bloków dla fallbacku pojedynczego wektora ---
SINGLE_VECTOR_N_BLOCKS = 16


# =============================================================================
# STRUKTURA WYNIKU K⁶
# =============================================================================

@dataclass
class K6Result:
    """
    Wynik obliczenia K⁶ zgodnie z kanoniczną specyfikacją GTMØ.

    Formalnie K⁶ zawiera tylko 6 kątów (θ_D, φ_D, θ_S, φ_S, θ_E, φ_E).
    Wartości ρ (escape rate) oraz flagi `escaped_*` i liczby iteracji
    są przechowywane diagnostycznie — nie wchodzą do formalnej definicji
    przestrzeni kierunkowej, ale są niezbędne do interpretacji (np. gdy
    punkt leży w zbiorze Julii, brak ucieczki ⇒ kąty są konwencjonalnie
    zerowe i escaped=False).
    """
    # Kąty K⁶ (część formalna)
    theta_D: float
    phi_D: float
    theta_S: float
    phi_S: float
    theta_E: float
    phi_E: float

    # Diagnostyka (NIE część K⁶, ale część K⁹ jeśli rozszerzamy do Φ¹²)
    rho_D: float
    rho_S: float
    rho_E: float

    # Flagi ucieczki (False ⇒ punkt w zbiorze Julii dla danego przekroju)
    escaped_D: bool
    escaped_S: bool
    escaped_E: bool

    # Liczba iteracji do ucieczki (0 jeśli brak ucieczki)
    n_escape_D: int
    n_escape_S: int
    n_escape_E: int

    def to_array_k6(self) -> np.ndarray:
        """Zwraca czyste K⁶ jako wektor 6D (bez ρ i flag)."""
        return np.array([
            self.theta_D, self.phi_D,
            self.theta_S, self.phi_S,
            self.theta_E, self.phi_E,
        ], dtype=np.float64)

    def to_array_k9(self) -> np.ndarray:
        """Zwraca K⁹ jako wektor 9D (kąty + ρ) — rozszerzenie Φ¹²."""
        return np.array([
            self.theta_D, self.phi_D, self.rho_D,
            self.theta_S, self.phi_S, self.rho_S,
            self.theta_E, self.phi_E, self.rho_E,
        ], dtype=np.float64)

    def to_dict(self) -> Dict[str, float]:
        """Pełna serializacja do słownika (dla JSON)."""
        return {
            'theta_D': float(self.theta_D), 'phi_D': float(self.phi_D),
            'theta_S': float(self.theta_S), 'phi_S': float(self.phi_S),
            'theta_E': float(self.theta_E), 'phi_E': float(self.phi_E),
            'rho_D': float(self.rho_D), 'rho_S': float(self.rho_S),
            'rho_E': float(self.rho_E),
            'escaped_D': bool(self.escaped_D),
            'escaped_S': bool(self.escaped_S),
            'escaped_E': bool(self.escaped_E),
            'n_escape_D': int(self.n_escape_D),
            'n_escape_S': int(self.n_escape_S),
            'n_escape_E': int(self.n_escape_E),
        }


# =============================================================================
# GŁÓWNA KLASA
# =============================================================================

class PureGTMO_DSE:
    """
    Canonical GTMØ Φ⁹ extractor.

    Oblicza pełną 9-wymiarową reprezentację fazową Φ⁹ = F³ × K⁶
    z macierzy embeddingów tokenów [n_tokenów, dim].

    API:
      extract_DSE(embeddings)  → {'D','S','E'}  (kompatybilność wstecz)
      extract_Phi9(embeddings) → {'D','S','E', ...kąty K⁶..., diagnostyka}

    Pipeline dla każdej osi F³ (D,S,E):
        Raw → Weierstrass(δ) → Consensus(C) → Fuzja Ω = √(W · C)

    Pipeline dla K⁶:
        F³ → 3 przekroje zespolone → iteracja Julii z α-modulacją c →
             (θ, φ) z punktu ucieczki + diagnostyczne ρ
    """

    def __init__(
        self,
        normalize_embeddings: bool = True,
        k6_alpha: float = K6_ALPHA,
        k6_c_base: complex = K6_C_BASE,
        verbose: bool = False,
    ):
        """
        Args:
            normalize_embeddings: L2-normalizacja wejścia do sfery jednostkowej
                (wymagana przez d_max=2 w D_raw). Domyślnie True.
            k6_alpha: parametr α modulacji c w K⁶ (c = c_base · (1 + α·(x+y)/2)).
                Domyślnie 0.1 (łagodna modulacja zachowująca charakter dynamiki).
            k6_c_base: bazowy parametr Julii dla K⁶. Domyślnie -0.8 + 0.156i.
            verbose: czy drukować informację inicjalizacyjną.
        """
        self.normalize_embeddings = normalize_embeddings
        self.k6_alpha = float(k6_alpha)
        self.k6_c_base = complex(k6_c_base)

        if verbose:
            print("[PureGTMO_DSE v10.0 — CANONICAL Φ⁹ = F³ × K⁶]")
            print("  F³ pipeline: Raw → Weierstrass → Consensus → Ω")
            print(f"    W_E Z INWERSJĄ (W_E(1-x)) — zgodnie z project_knowledge")
            print("    E_julia per-embedding (sigmoid projection)")
            print("    E_tv switch: n≤10 sequential / n>10 centroid-spread")
            print(f"  K⁶ mapping: c_base={self.k6_c_base}, α={self.k6_alpha}")
            print(f"  L2 normalization: {normalize_embeddings}")

    # -------------------------------------------------------------------------
    # POMOCNICZE: normalizacja, sigmoid
    # -------------------------------------------------------------------------

    def _normalize(self, embeddings: np.ndarray) -> np.ndarray:
        """
        L2-normalizacja do sfery jednostkowej.

        Dla embeddingów z HerBERT/char_ngram normalizacja zapewnia, że
        max odległość między dowolnymi dwoma wektorami wynosi dokładnie 2
        (średnica sfery jednostkowej). To jest założenie używane w D_raw.
        """
        if not self.normalize_embeddings:
            return embeddings.astype(np.float64, copy=False)

        arr = np.asarray(embeddings, dtype=np.float64)
        if arr.ndim == 1:
            norm = np.linalg.norm(arr)
            if norm > 0.0:
                return arr / norm
            return arr

        norms = np.linalg.norm(arr, axis=1, keepdims=True)
        # Zabezpieczenie przed dzieleniem przez zero (jeśli jakiś wiersz
        # jest zerowy — nie powinno się zdarzyć, ale dla stabilności)
        safe_norms = np.where(norms > 0.0, norms, 1.0)
        return arr / safe_norms

    @staticmethod
    def _sigmoid(x: float) -> float:
        """
        Numerycznie stabilny sigmoid: 1/(1+exp(-x)).
        Rozdzielamy przypadki x≥0 i x<0 aby uniknąć przepełnienia dla
        skrajnych wartości (embeddingi mogą mieć wartości ±10 i więcej).
        """
        if x >= 0.0:
            z = math.exp(-x)
            return 1.0 / (1.0 + z)
        else:
            z = math.exp(x)
            return z / (1.0 + z)

    # -------------------------------------------------------------------------
    # WARSTWA 2: WEIERSTRASS TRANSFORMS
    # -------------------------------------------------------------------------
    # Funkcja Weierstrassa: W(x) = Σₙ₌₀^N aⁿ · cos(bⁿ · π · x)
    # Perturbacja: X_W = x + λ · ε · W(x) / W_max
    # Normalizacja: W_max = 1/(1-a) (granica szeregu geometrycznego dla
    # amplitudy maksymalnej, gdy wszystkie cosinusy dają +1 jednocześnie
    # — teoretyczna górna granica W(x)).
    # -------------------------------------------------------------------------

    def _weierstrass_D(self, x: float) -> float:
        """
        Transformacja Weierstrassa dla D (BEZ inwersji).
        W_D(x) = Σₙ₌₀^15 (0.5)ⁿ · cos(7ⁿ · π · x)
        D_W = x + λ · ε · W_D(x),  λ=1.0, ε=0.01
        """
        W_D = 0.0
        for n in range(WEIERSTRASS_D_N + 1):
            W_D += (WEIERSTRASS_D_A ** n) * math.cos(
                (WEIERSTRASS_D_B ** n) * math.pi * x
            )

        delta_D = WEIERSTRASS_D_EPSILON * W_D
        D_W = x + WEIERSTRASS_D_LAMBDA * delta_D
        # Obcięcie do [0,1] — wartość musi pozostać w przestrzeni fazowej
        if D_W < 0.0:
            D_W = 0.0
        elif D_W > 1.0:
            D_W = 1.0
        return D_W

    def _weierstrass_S(self, x: float) -> float:
        """
        Transformacja Weierstrassa dla S (z normalizacją przez W_max).
        W_S(x) = Σₙ₌₀^15 (0.6)ⁿ · cos(5ⁿ · π · x)
        S_W = x + λ_mod · ε_mod · W_S(x)/W_max,  λ_mod=0.3, ε_mod=0.1
        W_max = 1/(1-0.6) = 2.5
        """
        # Clip do [0,1] — S_raw może być nieznacznie poza z powodu exp()
        if x < 0.0:
            x = 0.0
        elif x > 1.0:
            x = 1.0

        W_S = 0.0
        for n in range(WEIERSTRASS_S_N + 1):
            W_S += (WEIERSTRASS_S_A ** n) * math.cos(
                (WEIERSTRASS_S_B ** n) * math.pi * x
            )

        W_S_max = 1.0 / (1.0 - WEIERSTRASS_S_A)  # = 2.5
        W_S_norm = W_S / W_S_max

        delta_S = WEIERSTRASS_S_EPSILON_MOD * W_S_norm
        S_W = x + WEIERSTRASS_S_LAMBDA_MOD * delta_S

        if S_W < 0.0:
            S_W = 0.0
        elif S_W > 1.0:
            S_W = 1.0
        return S_W

    def _weierstrass_E(self, x: float) -> float:
        """
        Transformacja Weierstrassa dla E — **Z INWERSJĄ** (zgodnie z
        canonical project_knowledge § 3.4).

        Kluczowa własność GTMØ: D i E tworzą kontinuum chaos-porządek
        (antysymetria). Perturbacja E działa ODWROTNIE do D — liczymy
        Weierstrass na (1-x), a nie na x:

            x' = 1 - E_raw
            W_E(x') = Σₙ₌₀^12 (0.5)ⁿ · cos(7ⁿ · π · x')
            δ_E = ε_mod · W_E(x') / W_max
            E_W = E_raw + λ_mod · δ_E

        Parametry: a=0.5, b=7, N=12, ε_mod=0.1, λ_mod=0.3
        W_max = 1/(1-0.5) = 2.0
        """
        if x < 0.0:
            x = 0.0
        elif x > 1.0:
            x = 1.0

        # *** INWERSJA *** — to jest kluczowa poprawka względem v9.2
        x_inverted = 1.0 - x

        W_E = 0.0
        for n in range(WEIERSTRASS_E_N + 1):
            W_E += (WEIERSTRASS_E_A ** n) * math.cos(
                (WEIERSTRASS_E_B ** n) * math.pi * x_inverted
            )

        W_E_max = 1.0 / (1.0 - WEIERSTRASS_E_A)  # = 2.0
        W_E_norm = W_E / W_E_max

        delta_E = WEIERSTRASS_E_EPSILON_MOD * W_E_norm
        # E_W bazuje na oryginalnym x (niezmiennym), modulowanym o δ
        # liczone na 1-x — to jest kanoniczna antysymetria
        E_W = x + WEIERSTRASS_E_LAMBDA_MOD * delta_E

        if E_W < 0.0:
            E_W = 0.0
        elif E_W > 1.0:
            E_W = 1.0
        return E_W

    # -------------------------------------------------------------------------
    # WYMIAR D (DETERMINACJA) — 4-warstwowy pipeline
    # -------------------------------------------------------------------------

    def compute_D(self, embeddings: np.ndarray) -> float:
        """
        D = Ω_D = √(D_W · C_D)

        Warstwy:
          1. D_raw = 1 - (mean_distance / max_distance),  max_distance = 2
             gdzie mean_distance = średnia odległość od centroidu klastra
          2. D_W = Weierstrass(D_raw)
          3. C_D = exp(-σ_D / τ_D),  σ_D = std({D_W^(i)})
             gdzie D_W^(i) = indywidualna determinacja dla i-tego embeddingu
          4. Ω_D = √(D_W · C_D)

        Interpretacja: D mierzy geometryczną kohezję (skupienie) embeddingów
        wokół centroidu. Wysokie D ⇒ tekst semantycznie jednoznaczny.
        """
        if embeddings.ndim == 1:
            return self._compute_D_single(embeddings)

        # === Warstwa 1: D_raw ===
        centroid = np.mean(embeddings, axis=0)
        distances_to_centroid = np.linalg.norm(embeddings - centroid, axis=1)
        mean_distance = float(np.mean(distances_to_centroid))
        max_distance = 2.0  # sfera jednostkowa: max odległość = średnica

        D_raw = 1.0 - (mean_distance / max_distance)
        if D_raw < 0.0:
            D_raw = 0.0
        elif D_raw > 1.0:
            D_raw = 1.0

        # === Warstwa 2: Weierstrass D_W ===
        D_W = self._weierstrass_D(D_raw)

        # === Warstwa 3: Consensus C_D ===
        # Dla każdego embeddingu liczymy jego indywidualną D_W, a potem
        # mierzymy rozrzut σ_D tej próbki
        D_W_individual = np.empty(len(embeddings), dtype=np.float64)
        for i in range(len(embeddings)):
            dist_i = float(distances_to_centroid[i])
            D_raw_i = 1.0 - (dist_i / max_distance)
            if D_raw_i < 0.0:
                D_raw_i = 0.0
            elif D_raw_i > 1.0:
                D_raw_i = 1.0
            D_W_individual[i] = self._weierstrass_D(D_raw_i)

        sigma_D = float(np.std(D_W_individual))
        C_D = float(math.exp(-sigma_D / CONSENSUS_TAU_D))

        # === Warstwa 4: Fuzja Ω_D ===
        product = D_W * C_D
        if product < 0.0:
            product = 0.0
        Omega_D = math.sqrt(product)
        if Omega_D > 1.0:
            Omega_D = 1.0
        return Omega_D

    def _compute_D_single(self, vec: np.ndarray) -> float:
        """
        Fallback dla pojedynczego wektora — dzielimy wektor na bloki
        i traktujemy bloki jako „pseudo-embeddingi". To jest proteza,
        niezalecana dla pipeline legalnego — skill zawsze przekazuje
        macierze wielu tokenów.
        """
        dim = len(vec)
        block_size = dim // SINGLE_VECTOR_N_BLOCKS
        if block_size == 0:
            # Wektor za krótki — zwróć D=0.5 jako neutralną
            return 0.5
        blocks = np.array([
            vec[i * block_size:(i + 1) * block_size]
            for i in range(SINGLE_VECTOR_N_BLOCKS)
        ])
        return self.compute_D(blocks)

    # -------------------------------------------------------------------------
    # WYMIAR S (STABILNOŚĆ) — 4-warstwowy pipeline
    # -------------------------------------------------------------------------

    def compute_S(self, embeddings: np.ndarray) -> float:
        """
        S = Ω_S = √(S_W · C_S)

        Warstwy:
          1. S_raw = exp(-λ_S · σ²_spatial)  ← UŻYWA KWADRATÓW odległości
             σ²_spatial = (1/n) · Σᵢ ‖eᵢ - centroid‖²
          2. S_W = Weierstrass_S(S_raw)
          3. C_S = exp(-σ_S / τ_S),  σ_S = std({S_W^(i)})
             S_raw^(i) = exp(-λ_S · dᵢ²) per embedding
          4. Ω_S = √(S_W · C_S)
        """
        if embeddings.ndim == 1:
            return self._compute_S_single(embeddings)

        if len(embeddings) < 3:
            return self._compute_S_simple(embeddings)

        # === Warstwa 1: S_raw ===
        centroid = np.mean(embeddings, axis=0)
        distances_sq = np.sum((embeddings - centroid) ** 2, axis=1)
        sigma_sq_spatial = float(np.mean(distances_sq))

        # Zabezpieczenie przed overflow gdy σ² bardzo duża (choć dla
        # L2-znormalizowanych wektorów σ² ∈ [0, 4])
        exponent_raw = -WEIERSTRASS_S_LAMBDA * sigma_sq_spatial
        if exponent_raw < -700.0:  # pod floor float64
            S_raw = 0.0
        else:
            S_raw = math.exp(exponent_raw)

        # === Warstwa 2: Weierstrass S_W ===
        S_W = self._weierstrass_S(S_raw)

        # === Warstwa 3: Consensus C_S ===
        S_W_individual = np.empty(len(embeddings), dtype=np.float64)
        for i in range(len(embeddings)):
            dist_sq_i = float(distances_sq[i])
            exponent_i = -WEIERSTRASS_S_LAMBDA * dist_sq_i
            if exponent_i < -700.0:
                S_raw_i = 0.0
            else:
                S_raw_i = math.exp(exponent_i)
            S_W_individual[i] = self._weierstrass_S(S_raw_i)

        sigma_S = float(np.std(S_W_individual))
        C_S = float(math.exp(-sigma_S / CONSENSUS_TAU_S))

        # === Warstwa 4: Fuzja Ω_S ===
        product = S_W * C_S
        if product < 0.0:
            product = 0.0
        Omega_S = math.sqrt(product)
        if Omega_S > 1.0:
            Omega_S = 1.0
        return Omega_S

    def _compute_S_single(self, vec: np.ndarray) -> float:
        """Fallback dla pojedynczego wektora przez podział na bloki."""
        dim = len(vec)
        block_size = dim // SINGLE_VECTOR_N_BLOCKS
        if block_size == 0:
            return 0.5
        blocks = np.array([
            vec[i * block_size:(i + 1) * block_size]
            for i in range(SINGLE_VECTOR_N_BLOCKS)
        ])
        return self.compute_S(blocks)

    def _compute_S_simple(self, embeddings: np.ndarray) -> float:
        """Fallback dla za małej liczby próbek (<3) — brak consensusu."""
        centroid = np.mean(embeddings, axis=0)
        distances_sq = np.sum((embeddings - centroid) ** 2, axis=1)
        sigma_sq = float(np.mean(distances_sq))
        exponent = -WEIERSTRASS_S_LAMBDA * sigma_sq
        if exponent < -700.0:
            S_raw = 0.0
        else:
            S_raw = math.exp(exponent)
        return self._weierstrass_S(S_raw)

    # -------------------------------------------------------------------------
    # WYMIAR E (ENTROPIA/DYNAMIKA) — 4-warstwowy pipeline z INWERSJĄ
    # -------------------------------------------------------------------------

    def compute_E(
        self,
        embeddings: np.ndarray,
        D: float,
        S: float,
    ) -> float:
        """
        E = Ω_E = √(E_W · C_E)

        Warstwy:
          1. E_raw = w_tv · E_tv + w_julia · E_julia
             - E_tv: total variation (switch n≤10 / n>10)
             - E_julia: Julia escape per-embedding (sigmoid projection)
             - wagi adaptacyjne zależne od D
          2. E_W = Weierstrass_E(E_raw) ← Z INWERSJĄ W_E(1-x)
          3. C_E = exp(-σ_E / τ_E) z Multi-Julia consensus
             (5 parametrów c, z_0 = D+iS)
          4. Ω_E = √(E_W · C_E)
        """
        if embeddings.ndim == 1:
            return self._compute_E_single(embeddings, D, S)

        # === Warstwa 1: E_raw (TV + Julia per-embedding) ===
        E_tv = self._compute_total_variation(embeddings)
        E_julia_base = self._compute_E_julia_from_embeddings(
            embeddings, JULIA_C_PARAMS[0]
        )

        # Wagi adaptacyjne — canonical:
        # D > 0.7: dominuje Julia (dynamika punktu fazowego)
        # D < 0.4: dominuje TV (zmienność sekwencyjna)
        # 0.4 ≤ D ≤ 0.7: interpolacja liniowa
        if D > 0.7:
            w_tv, w_julia = 0.3, 0.7
        elif D < 0.4:
            w_tv, w_julia = 0.7, 0.3
        else:
            t = (D - 0.4) / 0.3  # t ∈ [0, 1]
            w_tv = 0.7 - 0.4 * t
            w_julia = 0.3 + 0.4 * t

        E_raw = w_tv * E_tv + w_julia * E_julia_base
        if E_raw < 0.0:
            E_raw = 0.0
        elif E_raw > 1.0:
            E_raw = 1.0

        # === Warstwa 2: Weierstrass E_W (z INWERSJĄ) ===
        E_W = self._weierstrass_E(E_raw)

        # === Warstwa 3: Multi-Julia Consensus C_E ===
        # Canonical: z_0 = D + iS, iterujemy dla 5 różnych c,
        # obliczamy alternatywne E_c_W, std z tego → σ_E
        E_values_multi = np.empty(len(JULIA_C_PARAMS), dtype=np.float64)
        for j, c_param in enumerate(JULIA_C_PARAMS):
            # Dla consensus używamy SKALARNEGO escape rate z (D,S) — to
            # mierzy wpływ wyboru parametru c na dynamikę przy tym samym
            # punkcie fazowym
            E_julia_c = self._compute_julia_escape_scalar(D, S, c_param)
            E_c_raw = w_tv * E_tv + w_julia * E_julia_c
            if E_c_raw < 0.0:
                E_c_raw = 0.0
            elif E_c_raw > 1.0:
                E_c_raw = 1.0
            E_values_multi[j] = self._weierstrass_E(E_c_raw)

        sigma_E = float(np.std(E_values_multi))
        C_E = float(math.exp(-sigma_E / CONSENSUS_TAU_E))

        # === Warstwa 4: Fuzja Ω_E ===
        product = E_W * C_E
        if product < 0.0:
            product = 0.0
        Omega_E = math.sqrt(product)
        if Omega_E > 1.0:
            Omega_E = 1.0
        return Omega_E

    def _compute_E_single(
        self,
        vec: np.ndarray,
        D: float,
        S: float,
    ) -> float:
        """Fallback dla pojedynczego wektora przez podział na bloki."""
        dim = len(vec)
        block_size = dim // SINGLE_VECTOR_N_BLOCKS
        if block_size == 0:
            return 0.5
        blocks = np.array([
            vec[i * block_size:(i + 1) * block_size]
            for i in range(SINGLE_VECTOR_N_BLOCKS)
        ])
        return self.compute_E(blocks, D, S)

    def _compute_total_variation(self, embeddings: np.ndarray) -> float:
        """
        Total Variation z przełącznikiem canonical:
          n ≤ 10: tryb „morfemu" (sekwencja ma sens)
                  E_tv = 1 - exp(-3 · TV_sequential)
          n > 10: tryb „dokumentu" (kolejność arbitralna)
                  m = mean(‖e_i - centroid‖)
                  E_tv = 1 - exp(-2 · m)
                  + redukcja o połowę jeśli rozrzut zbyt regularny

        Embeddingi muszą być już L2-znormalizowane (jest to zapewnione
        przez extract_DSE/extract_Phi9 w głównej pętli).
        """
        n = len(embeddings)
        if n < 2:
            return 0.0

        # Re-normalizacja na wypadek rozproszenia numerycznego
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        safe_norms = np.where(norms > 1e-10, norms, 1.0)
        emb_norm = embeddings / safe_norms

        if n <= E_TV_MORPHEME_DOCUMENT_THRESHOLD:
            # === Tryb morfemu: sequential TV ===
            diffs = emb_norm[1:] - emb_norm[:-1]
            distances = np.linalg.norm(diffs, axis=1)
            TV = float(np.mean(distances))
            E_tv = 1.0 - math.exp(-3.0 * TV)
        else:
            # === Tryb dokumentu: centroid-spread ===
            centroid = np.mean(emb_norm, axis=0)
            distances_from_c = np.linalg.norm(emb_norm - centroid, axis=1)
            m = float(np.mean(distances_from_c))
            std_dist = float(np.std(distances_from_c))
            E_tv = 1.0 - math.exp(-2.0 * m)

            # Redukcja o połowę jeśli rozrzut zbyt regularny
            # (małe std względem mean ⇒ punkty na równej „skorupie" wokół
            # centroidu ⇒ brak prawdziwej dynamiki, tylko rotacja).
            # Próg 0.1 · m: jeśli std < 10% mean, traktujemy jako zbyt
            # regularne i obcinamy E_tv.
            if m > 1e-10 and std_dist < 0.1 * m:
                E_tv = E_tv * 0.5

        if E_tv < 0.0:
            E_tv = 0.0
        elif E_tv > 1.0:
            E_tv = 1.0
        return E_tv

    def _compute_E_julia_from_embeddings(
        self,
        embeddings: np.ndarray,
        c: complex,
    ) -> float:
        """
        Canonical E_julia: per-embedding sigmoid projection.

        Dla każdego embeddingu e_i:
          1. Rzutowanie do ℂ:
                x = σ(mean(e[:d/2]))
                y = σ(mean(e[d/2:]))
                z_0 = x + i·y
          2. Iteracja Julii z_{n+1} = z_n² + c, R=4, N_max=1000
          3. Jeśli |z_n| > R: E_julia^(i) = 1/(n+1)
             W przeciwnym razie: E_julia^(i) = 0

        E_julia = mean(E_julia^(i))

        Uwaga: embeddingi wejściowe są już L2-znormalizowane, więc
        mean(e[:d/2]) ma typowo małą amplitudę (~0.01-0.1), dlatego
        sigmoid daje x,y blisko 0.5 dla embeddingów „neutralnych"
        i odchyla się dla embeddingów z wyraźnym bias w jedną stronę.
        """
        n_emb = len(embeddings)
        if n_emb == 0:
            return 0.0

        dim = embeddings.shape[1]
        half = dim // 2

        escape_rates = np.zeros(n_emb, dtype=np.float64)

        for i in range(n_emb):
            e = embeddings[i]
            # Projekcja przez sigmoid(mean(połówek))
            mean_first = float(np.mean(e[:half]))
            mean_second = float(np.mean(e[half:]))
            x = self._sigmoid(mean_first)
            y = self._sigmoid(mean_second)
            z = complex(x, y)

            # Iteracja Julii
            escaped = False
            for k in range(JULIA_MAX_ITERATIONS):
                if abs(z) > JULIA_ESCAPE_RADIUS:
                    # Canonical: E_julia^(i) = 1/(n+1)
                    escape_rates[i] = 1.0 / (k + 1)
                    escaped = True
                    break
                z = z * z + c
            # Jeśli nie uciekło → escape_rates[i] pozostaje 0.0

        E_julia = float(np.mean(escape_rates))
        if E_julia < 0.0:
            E_julia = 0.0
        elif E_julia > 1.0:
            E_julia = 1.0
        return E_julia

    def _compute_julia_escape_scalar(
        self,
        D: float,
        S: float,
        c: complex,
    ) -> float:
        """
        Skalarny Julia escape dla consensus C_E.

        Punkt startowy: z_0 = D + i·S (ten sam dla wszystkich c).
        Escape rate: (1/n_escape) · log(|z_n|/|z_0|), normalizowane przez tanh.

        Używane TYLKO w Multi-Julia consensus (warstwa 3 dla E), gdzie mierzymy
        jak bardzo wartość E zmienia się przy różnych parametrach c, przy
        stałym punkcie fazowym. To jest miara wrażliwości E na wybór dynamiki.
        """
        z0 = complex(D, S)
        z = z0

        for n in range(JULIA_MAX_ITERATIONS):
            if abs(z) > JULIA_ESCAPE_RADIUS:
                n_escape = n + 1
                abs_z0 = abs(z0)
                if abs_z0 > 1e-10:
                    log_ratio = math.log(abs(z) / abs_z0)
                    E_julia = (1.0 / n_escape) * log_ratio
                else:
                    E_julia = 1.0 / n_escape
                # Normalizacja do [0,1] przez tanh
                return float(math.tanh(E_julia))
            z = z * z + c

        # Brak ucieczki → punkt w zbiorze Julii → E = 0 (porządek)
        return 0.0

    # -------------------------------------------------------------------------
    # PRZESTRZEŃ KIERUNKOWA K⁶
    # -------------------------------------------------------------------------

    def _julia_directions(
        self,
        x: float,
        y: float,
    ) -> Tuple[float, float, float, bool, int]:
        """
        Obliczenie pary kątów (θ, φ) dla jednego przekroju K⁶.

        Canonical (project_knowledge § 2):
          1. z_0 = x + i·y
          2. c = c_base · (1 + α · (x+y)/2)
          3. Iteruj z_{n+1} = z_n² + c
             - do |z_n| > R (ucieczka) → wyciągnij kąty z punktu ucieczki
             - do N_max iteracji (brak ucieczki) → punkt w zbiorze Julii

        W momencie ucieczki (|z_n| > R):
          φ = arg(z_n) ∈ [0, 2π)    — azymut
          θ = arccos(Im(z_n)/|z_n|) ∈ [0, π]  — polarny
          ρ = (1/n_escape) · log(|z_n|/|z_0|)  — diagnostyczne tempo

        Zwraca: (θ, φ, ρ, escaped, n_escape)
        """
        z0 = complex(x, y)
        abs_z0 = abs(z0)

        # α-modulacja c — zależy od startowego punktu
        c = self.k6_c_base * (1.0 + self.k6_alpha * (x + y) / 2.0)

        z = z0

        for n in range(K6_MAX_ITERATIONS):
            abs_z = abs(z)
            if abs_z > K6_ESCAPE_RADIUS:
                n_escape = n + 1

                # φ = arg(z) ∈ [0, 2π)
                # math.atan2 zwraca (-π, π]; konwertujemy do [0, 2π)
                phi = math.atan2(z.imag, z.real)
                if phi < 0.0:
                    phi += 2.0 * math.pi

                # θ = arccos(Im(z)/|z|) ∈ [0, π]
                # Obcięcie argumentu arccos do [-1, 1] dla stabilności num.
                arg_arccos = z.imag / abs_z
                if arg_arccos < -1.0:
                    arg_arccos = -1.0
                elif arg_arccos > 1.0:
                    arg_arccos = 1.0
                theta = math.acos(arg_arccos)

                # ρ diagnostyczne
                if abs_z0 > 1e-10:
                    rho = (1.0 / n_escape) * math.log(abs_z / abs_z0)
                else:
                    # z_0 ≈ 0: trajektoria zaczyna blisko zera, log rozbiega
                    # Konwencja: ρ = 1/n_escape (bez logarytmu)
                    rho = 1.0 / n_escape

                return (theta, phi, float(rho), True, n_escape)

            z = z * z + c

        # Brak ucieczki — punkt w zbiorze Julii
        # Konwencja: θ=φ=0, ρ=0, escaped=False, n_escape=0
        # (K⁶ formalnie niezdefiniowane dla punktów w Julii, zerujemy jako
        # umowa; escaped=False sygnalizuje ten stan dla interpretacji)
        return (0.0, 0.0, 0.0, False, 0)

    def compute_K6(self, D: float, S: float, E: float) -> K6Result:
        """
        Pełna przestrzeń kierunkowa K⁶ = (θ_D,φ_D) × (θ_S,φ_S) × (θ_E,φ_E).

        Canonical mapowanie g: [0,1]³ → K⁶:
          Oś D (przekrój S-E):  z_0 = S + i·E → (θ_D, φ_D)
          Oś S (przekrój D-E):  z_0 = D + i·E → (θ_S, φ_S)
          Oś E (przekrój D-S):  z_0 = D + i·S → (θ_E, φ_E)

        Każda para kątów pochodzi z Julia escape z α-modulowanym c.

        K⁶ topologicznie: S² × S² × S² (trzy sfery).
        Interpretacja: F³ mówi GDZIE jest stan semantyczny, K⁶ mówi
        W KTÓRĄ STRONĘ ewoluuje w nieliniowej dynamice.
        """
        # Oś D: przekrój S-E, z_0 = S + iE
        theta_D, phi_D, rho_D, esc_D, nE_D = self._julia_directions(S, E)

        # Oś S: przekrój D-E, z_0 = D + iE
        theta_S, phi_S, rho_S, esc_S, nE_S = self._julia_directions(D, E)

        # Oś E: przekrój D-S, z_0 = D + iS
        theta_E, phi_E, rho_E, esc_E, nE_E = self._julia_directions(D, S)

        return K6Result(
            theta_D=theta_D, phi_D=phi_D,
            theta_S=theta_S, phi_S=phi_S,
            theta_E=theta_E, phi_E=phi_E,
            rho_D=rho_D, rho_S=rho_S, rho_E=rho_E,
            escaped_D=esc_D, escaped_S=esc_S, escaped_E=esc_E,
            n_escape_D=nE_D, n_escape_S=nE_S, n_escape_E=nE_E,
        )

    # -------------------------------------------------------------------------
    # PUBLICZNE API: EKSTRAKCJA F³ I Φ⁹
    # -------------------------------------------------------------------------

    def extract_DSE(self, embeddings: np.ndarray) -> Dict[str, float]:
        """
        Ekstrakcja F³ = [D, S, E] ∈ [0,1]³ z macierzy embeddingów.

        To jest publiczne API używane przez pipeline skilla (run_pipeline.py).
        Zachowane dla kompatybilności wstecznej — zwraca tylko 3 wartości.

        Args:
            embeddings: macierz [n_tokenów, dim] lub pojedynczy wektor [dim].
                Dla macierzy: każdy wiersz to embedding tokenu.

        Returns:
            {'D': float ∈ [0,1], 'S': float ∈ [0,1], 'E': float ∈ [0,1]}
        """
        embeddings = self._normalize(np.asarray(embeddings, dtype=np.float64))

        D = self.compute_D(embeddings)
        S = self.compute_S(embeddings)
        E = self.compute_E(embeddings, D, S)

        return {'D': D, 'S': S, 'E': E}

    def extract_Phi9(self, embeddings: np.ndarray) -> Dict[str, float]:
        """
        Ekstrakcja pełnej przestrzeni Φ⁹ = F³ × K⁶ z embeddingów.

        Zwraca 9 współrzędnych fazowych + 9 wartości diagnostycznych:
          F³: D, S, E
          K⁶: theta_D, phi_D, theta_S, phi_S, theta_E, phi_E
          Diagnostyka: rho_D, rho_S, rho_E, escaped_D, escaped_S, escaped_E,
                       n_escape_D, n_escape_S, n_escape_E

        Args:
            embeddings: macierz [n_tokenów, dim] lub pojedynczy wektor [dim].

        Returns:
            dict z pełną reprezentacją Φ⁹ + diagnostyką.
        """
        # Najpierw F³ (obliczenia z embeddingów)
        dse = self.extract_DSE(embeddings)

        # Potem K⁶ z wartości F³ (mapowanie deterministyczne [0,1]³ → K⁶)
        k6 = self.compute_K6(dse['D'], dse['S'], dse['E'])

        # Scalanie w pełny słownik Φ⁹
        phi9 = {
            'D': dse['D'],
            'S': dse['S'],
            'E': dse['E'],
        }
        phi9.update(k6.to_dict())
        return phi9

    def extract_Phi9_structured(
        self,
        embeddings: np.ndarray,
    ) -> Dict[str, object]:
        """
        Wariant `extract_Phi9` zwracający strukturę z oddzielnymi
        komponentami F³, K⁶ i diagnostyki. Wygodniejszy do użycia
        w kodzie (unika ręcznego rozpakowywania słownika płaskiego).

        Returns:
            {
              'F3': {'D', 'S', 'E'},
              'K6': {'theta_D', 'phi_D', 'theta_S', 'phi_S', 'theta_E', 'phi_E'},
              'K6_diag': {'rho_D', 'rho_S', 'rho_E',
                          'escaped_D', 'escaped_S', 'escaped_E',
                          'n_escape_D', 'n_escape_S', 'n_escape_E'},
            }
        """
        dse = self.extract_DSE(embeddings)
        k6 = self.compute_K6(dse['D'], dse['S'], dse['E'])

        return {
            'F3': {'D': dse['D'], 'S': dse['S'], 'E': dse['E']},
            'K6': {
                'theta_D': float(k6.theta_D), 'phi_D': float(k6.phi_D),
                'theta_S': float(k6.theta_S), 'phi_S': float(k6.phi_S),
                'theta_E': float(k6.theta_E), 'phi_E': float(k6.phi_E),
            },
            'K6_diag': {
                'rho_D': float(k6.rho_D),
                'rho_S': float(k6.rho_S),
                'rho_E': float(k6.rho_E),
                'escaped_D': bool(k6.escaped_D),
                'escaped_S': bool(k6.escaped_S),
                'escaped_E': bool(k6.escaped_E),
                'n_escape_D': int(k6.n_escape_D),
                'n_escape_S': int(k6.n_escape_S),
                'n_escape_E': int(k6.n_escape_E),
            },
        }


# =============================================================================
# SELF-TEST (deterministyczny, bez zewnętrznych zależności)
# =============================================================================

def _self_test() -> None:
    """
    Podstawowy self-test bez zależności zewnętrznych (bez HerBERT, bez
    plików z dysku). Generuje deterministyczne macierze embeddingów
    z kanonicznych nasion MD5 i sprawdza:
      - extract_DSE zwraca wartości w [0,1]
      - extract_Phi9 zwraca wszystkie oczekiwane klucze
      - K⁶ kąty są w poprawnych zakresach (θ ∈ [0,π], φ ∈ [0,2π))
      - Ten sam input → ten sam output (determinizm)
    """
    import hashlib

    def _deterministic_matrix(seed: str, n: int, dim: int) -> np.ndarray:
        """Generuje macierz n×dim deterministycznie z seeda MD5."""
        bytes_needed = n * dim * 8  # 8 bajtów na float64
        byte_stream = b''
        counter = 0
        while len(byte_stream) < bytes_needed:
            h = hashlib.md5(f"{seed}_{counter}".encode('utf-8')).digest()
            byte_stream += h
            counter += 1
        # Konwersja pierwszych n*dim*4 bajtów na int32, potem skala do [-1,1]
        arr_int = np.frombuffer(byte_stream[:n * dim * 4], dtype=np.int32)
        arr_float = arr_int.astype(np.float64) / (2.0 ** 31)
        return arr_float.reshape(n, dim)

    print("=" * 60)
    print("PureGTMO_DSE v10.0 — SELF-TEST")
    print("=" * 60)

    extractor = PureGTMO_DSE(normalize_embeddings=True, verbose=True)

    # Test 1: Klastrowana macierz (wysokie D, wysokie S)
    mat_clustered = _deterministic_matrix("CLUSTERED_TIGHT", n=30, dim=64)
    # Dodajemy wspólny centroid aby zwiększyć D
    common_center = np.ones(64) * 0.5
    mat_clustered = mat_clustered * 0.1 + common_center

    print("\n--- TEST 1: Klastrowana (tight cluster) ---")
    phi9_1 = extractor.extract_Phi9_structured(mat_clustered)
    print(f"  F³: D={phi9_1['F3']['D']:.4f} "
          f"S={phi9_1['F3']['S']:.4f} "
          f"E={phi9_1['F3']['E']:.4f}")
    print(f"  K⁶: θ_D={phi9_1['K6']['theta_D']:.4f} "
          f"φ_D={phi9_1['K6']['phi_D']:.4f}")
    print(f"       θ_S={phi9_1['K6']['theta_S']:.4f} "
          f"φ_S={phi9_1['K6']['phi_S']:.4f}")
    print(f"       θ_E={phi9_1['K6']['theta_E']:.4f} "
          f"φ_E={phi9_1['K6']['phi_E']:.4f}")
    print(f"  Diag: escaped=({phi9_1['K6_diag']['escaped_D']}, "
          f"{phi9_1['K6_diag']['escaped_S']}, "
          f"{phi9_1['K6_diag']['escaped_E']})")

    # Test 2: Rozproszona macierz (niskie D)
    mat_spread = _deterministic_matrix("SPREAD_WIDE", n=30, dim=64)
    # Bez dodawania wspólnego centroidu — punkty na całej sferze

    print("\n--- TEST 2: Rozproszona (wide spread) ---")
    phi9_2 = extractor.extract_Phi9_structured(mat_spread)
    print(f"  F³: D={phi9_2['F3']['D']:.4f} "
          f"S={phi9_2['F3']['S']:.4f} "
          f"E={phi9_2['F3']['E']:.4f}")
    print(f"  K⁶: θ_D={phi9_2['K6']['theta_D']:.4f} "
          f"φ_D={phi9_2['K6']['phi_D']:.4f}")

    # Test 3: Determinizm
    print("\n--- TEST 3: Determinizm (2× ten sam input) ---")
    phi9_3a = extractor.extract_Phi9_structured(mat_clustered)
    phi9_3b = extractor.extract_Phi9_structured(mat_clustered)
    keys_f3 = ['D', 'S', 'E']
    keys_k6 = ['theta_D', 'phi_D', 'theta_S', 'phi_S', 'theta_E', 'phi_E']
    same_f3 = all(phi9_3a['F3'][k] == phi9_3b['F3'][k] for k in keys_f3)
    same_k6 = all(phi9_3a['K6'][k] == phi9_3b['K6'][k] for k in keys_k6)
    print(f"  F³ identyczne: {same_f3}")
    print(f"  K⁶ identyczne: {same_k6}")
    assert same_f3, "NARUSZENIE DETERMINIZMU: F³ różni się między wywołaniami!"
    assert same_k6, "NARUSZENIE DETERMINIZMU: K⁶ różni się między wywołaniami!"

    # Test 4: Zakresy
    print("\n--- TEST 4: Walidacja zakresów ---")
    for phi9, name in [(phi9_1, 'clustered'), (phi9_2, 'spread')]:
        f3, k6 = phi9['F3'], phi9['K6']
        for k, v in f3.items():
            assert 0.0 <= v <= 1.0, f"F³.{k}={v} poza [0,1] ({name})"
        for axis in ['D', 'S', 'E']:
            theta = k6[f'theta_{axis}']
            phi = k6[f'phi_{axis}']
            assert 0.0 <= theta <= math.pi + 1e-9, \
                f"θ_{axis}={theta} poza [0,π] ({name})"
            assert 0.0 <= phi < 2.0 * math.pi + 1e-9, \
                f"φ_{axis}={phi} poza [0,2π) ({name})"
    print("  Wszystkie wartości w kanonicznych zakresach [OK]")

    # Test 5: Backward compat
    print("\n--- TEST 5: extract_DSE (backward compat) ---")
    dse = extractor.extract_DSE(mat_clustered)
    assert set(dse.keys()) == {'D', 'S', 'E'}, \
        f"extract_DSE zwraca złe klucze: {dse.keys()}"
    print(f"  Klucze: {sorted(dse.keys())} [OK]")
    print(f"  D={dse['D']:.4f} S={dse['S']:.4f} E={dse['E']:.4f}")

    # Test 6: Pojedynczy wektor (fallback)
    print("\n--- TEST 6: Pojedynczy wektor (fallback) ---")
    single = _deterministic_matrix("SINGLE_VEC", n=1, dim=64).flatten()
    dse_single = extractor.extract_DSE(single)
    print(f"  D={dse_single['D']:.4f} S={dse_single['S']:.4f} "
          f"E={dse_single['E']:.4f}")
    for k, v in dse_single.items():
        assert 0.0 <= v <= 1.0, f"DSE.{k}={v} poza [0,1]"

    print("\n" + "=" * 60)
    print("SELF-TEST ZAKOŃCZONY POMYŚLNIE")
    print("=" * 60)


if __name__ == "__main__":
    _self_test()
