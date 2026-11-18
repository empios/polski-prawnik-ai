# Szablon raportu FTO (DOCX)

Ten dokument definiuje strukturę raportu FTO, który generuje skill. Skrypt `scripts/generate_fto_report.py` przyjmuje JSON-a zawierającego wszystkie poniższe sekcje i tworzy DOCX z konsekwentnym formatowaniem (Aptos, A4, marginesy standard).

## Struktura JSON-a wejściowego do skryptu

```json
{
  "metadata": {
    "tytul": "Analiza FTO — [Nazwa produktu]",
    "produkt": "...",
    "klient": "...",
    "data": "2026-05-14",
    "autor": "Claude (Anthropic) z udziałem [imię użytkownika, jeśli podane]",
    "wersja": "1.0",
    "klauzula": "Niniejsza analiza ma charakter doradczy i nie zastępuje opinii rzecznika patentowego."
  },
  "executive_summary": "Tekst streszczenia — 1/2 do 1 strony.",
  "punkt_wyjscia": "Opis tego, co wiemy o produkcie przed rozpoczęciem analizy. Specyfikacja techniczna, OEM cross-references, normy.",
  "kroki": {
    "krok_1_identyfikacja": {
      "funkcja": "...",
      "forma": "...",
      "materialy": "...",
      "wymiary": "...",
      "interfejsy": "...",
      "normy": "...",
      "cross_references": "...",
      "cechy_nowe": "..."
    },
    "krok_2_jurysdykcje": {
      "rynki_docelowe": ["Polska", "UE", "Niemcy"],
      "uzasadnienie": "..."
    },
    "krok_3_klasy_ipc_cpc": {
      "wybrane_klasy": ["F16J 15/02", "F16J 15/06", "F01M 11/04"],
      "uzasadnienie": "..."
    },
    "krok_4_wyszukiwanie": {
      "podsumowanie": "Tekst opisowy strategii i wyników",
      "log_wyszukiwan": [
        {
          "baza": "Espacenet",
          "query": "...",
          "data": "2026-05-14",
          "trafienia": 47,
          "url": "https://...",
          "notatki": "..."
        }
      ]
    },
    "krok_5_claim_mapping": {
      "analizowane_patenty": [
        {
          "numer": "EP 1234567 B1",
          "tytul": "...",
          "wlasciciel": "...",
          "data_zgloszenia": "...",
          "status": "IN FORCE / EXPIRED / LAPSED",
          "url": "https://...",
          "niezalezny_claim": "Cytat lub parafraza claimu 1",
          "tabela_elementow": [
            {"element": "A. ...", "realizowany": "TAK", "uwagi": "..."},
            {"element": "B. ...", "realizowany": "NIE", "uwagi": "..."}
          ],
          "wniosek": "Naruszenie wykluczone / Strefa ryzyka / Wymaga weryfikacji"
        }
      ]
    },
    "krok_6_prior_art": {
      "normy_techniczne": ["DIN 7603 (1971)", "ISO 7603"],
      "katalogi_historyczne": ["..."],
      "wygasle_patenty": ["..."],
      "podsumowanie": "Tekst opisowy"
    },
    "krok_7_ocena_ryzyka": {
      "macierz_ryzyka": [
        {"scenariusz": "A — Geometria", "ryzyko": "Niskie", "uwagi": "..."},
        {"scenariusz": "B — Materiał", "ryzyko": "Niskie", "uwagi": "..."},
        {"scenariusz": "C — Powłoka", "ryzyko": "Niskie", "uwagi": "..."},
        {"scenariusz": "D — Proces", "ryzyko": "Niskie", "uwagi": "..."},
        {"scenariusz": "E — Wzór przem./uż.", "ryzyko": "Znikome", "uwagi": "..."},
        {"scenariusz": "F — Znak towarowy", "ryzyko": "Niskie", "uwagi": "..."},
        {"scenariusz": "Ryzyko pozapatentowe", "ryzyko": "Umiarkowane", "uwagi": "Odpowiedzialność produktowa, zgodność z DIN 7603"}
      ],
      "wnioski": "Tekst syntezy"
    }
  },
  "rekomendacje": [
    "Uzyskać dokumentację zgodności z normą DIN/ISO od dostawcy",
    "Oznakować opakowanie zgodnie z zasadami cross-reference (numery OEM jako zastosowanie, nie jako pochodzenie)",
    "Zweryfikować status TARIC/antydumping dla dostawcy zagranicznego"
  ],
  "ograniczenia_analizy": {
    "bazy_przeszukane": ["Espacenet", "DEPATISnet", "Google Patents"],
    "bazy_nieprzeszukane": ["USPTO (poza zakresem rynkowym)", "JPO", "KIPRIS"],
    "uwagi": "Tekst o tym, co model zrobił i czego nie zrobił"
  }
}
```

## Struktura DOCX (kolejność stron i sekcji)

### 1. Strona tytułowa (1 strona)

- **Nagłówek:** "Analiza Czystości Patentowej (FTO)"
- **Podtytuł:** Nazwa produktu
- **Pola:** Klient, Data, Wersja, Autor
- **Klauzula zastrzeżenia:** "Niniejszy dokument ma charakter doradczy i nie zastępuje opinii rzecznika patentowego. Decyzje biznesowe oparte na tej analizie powinny być potwierdzone przez wykwalifikowanego specjalistę IP."

### 2. Streszczenie wykonawcze (Executive Summary, 1/2–1 strona)

Najważniejsze wnioski w 3–5 akapitach:
- Co analizowano
- Jakie jurysdykcje pokryto
- Główne wnioski dotyczące ryzyka (per scenariusz A–F)
- Główne rekomendacje
- Co WYMAGA weryfikacji rzecznikiem patentowym

### 3. Punkt wyjścia: co wiemy o produkcie

Sekcja opisowa, jeden śródtytuł, prose. Zawiera:
- Identyfikację techniczną
- Numery OEM cross-references
- Normy techniczne
- Wszelkie istotne fakty wejściowe

### 4. Kroki analizy (numerowane sekcje 1–7)

Każdy krok = osobny śródtytuł poziomu Heading 2.

#### Krok 1 — Identyfikacja i dekonstrukcja techniczna produktu

Tabela z parametrami + opis prozą.

#### Krok 2 — Jurysdykcje i rynki docelowe

Lista jurysdykcji + uzasadnienie + powiązanych baz patentowych.

#### Krok 3 — Klasy IPC/CPC

Tabela wybranych klas z opisem.

#### Krok 4 — Wyszukiwanie patentów

Opis strategii + tabela logu wyszukiwań.

#### Krok 5 — Claim mapping

Dla każdego analizowanego patentu:
- Pole bibliograficzne (numer, tytuł, właściciel, status)
- Tabela elementów claim z weryfikacją
- Wniosek

#### Krok 6 — Prior art jako tarcza defensywna

Lista dokumentów stanu techniki.

#### Krok 7 — Ocena ryzyka i wnioski

Macierz ryzyka (tabela A–F + pozapatentowe).

### 5. Rekomendacje operacyjne

Numerowana lista konkretnych działań.

### 6. Ograniczenia analizy

Sekcja jawnie deklarująca:
- Które bazy realnie przeszukano
- Czego NIE zrobiono i dlaczego
- Co wymaga rzecznikiem patentowym

### 7. Aneks A — Log wyszukiwań

Pełna tabela wszystkich zapytań do baz patentowych (data, baza, query, trafienia, URL).

### 8. Aneks B — Stan techniki

Lista źródeł prior art (normy, katalogi, wygasłe patenty z URL-ami).

### 9. Aneks C — Tabele claim-element (jeżeli wykonano claim mapping)

Pełne tabele wszystkich analizowanych patentów.

### 10. Disclaimer / Klauzula końcowa

Pełny tekst klauzuli.

## Konwencje formatowania

- Czcionka tekstu głównego: **Aptos 11pt**
- Czcionka nagłówków: **Aptos Display, semibold**
- Marginesy: **2.5 cm góra/dół, 2 cm lewy/prawy**
- Numeracja stron: **w stopce, prawa strona**
- Hiperlink-i: **niebieskie, podkreślone** (URL-e do dokumentów patentowych w bazach)
- Tabele: **siatka 1pt szara**, nagłówek pogrubiony

## Zasady wypełniania (DO PRZESTRZEGANIA)

1. **Nie wstawiaj zmyślonych numerów patentowych.** Jeśli claim mapping nie został wykonany, sekcja Krok 5 powinna zawierać tekst: "W ramach tej analizy nie przeprowadzono pełnego claim mappingu — wymaga to dostępu do pełnotekstowych dokumentów patentowych. Lista potencjalnie kolizyjnych patentów do dalszej analizy znajduje się w Aneksie A (log wyszukiwań)."

2. **Każdy patent w Aneksie A musi mieć URL.** Jeśli nie da się go odzyskać z wyszukiwania, oznacz "URL niedostępny — wymaga ręcznej weryfikacji w bazie X".

3. **Macierz ryzyka MUSI być wypełniona dla wszystkich 6 scenariuszy + pozapatentowe.** Jeśli scenariusz nie został oceniony, wpisz "Nieoceniony — wymaga dodatkowej analizy" zamiast pomijać.

4. **Sekcja "Ograniczenia analizy" jest obowiązkowa.** Zawsze deklaruj jawnie, czego model nie zrobił.
