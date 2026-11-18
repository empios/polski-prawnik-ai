---
name: prawo-zrodla-i-weryfikacja
description: >-
  Wyszukiwanie i antyhalucynacyjna weryfikacja polskiego oraz unijnego prawa i orzecznictwa
  z oficjalnych źródeł (ELI Sejmu, Dziennik Ustaw, Monitor Polski, EUR-Lex/CELLAR, SAOS, Sąd Najwyższy,
  Trybunał Konstytucyjny, CBOSA NSA/WSA, KIO, UODO, EUREKA, Portal Orzeczeń MS, Wojewódzkie Dzienniki Urzędowe,
  Centralny Rejestr Umów) wraz ze sprawdzaniem stanu prawnego na dzień (vacatio legis, stillaw) i weryfikacją
  cytatów w pismach (polish-law-checker, OKF-Legal). Używaj zawsze, gdy użytkownik pyta o brzmienie przepisu,
  szuka wyroków, sprawdza czy ustawa nadal obowiązuje, weryfikuje cytaty w piśmie/umowie lub śledzi wdrożenie
  dyrektywy UE.
---

# Źródła Prawa, Orzecznictwo i Weryfikacja Antyhalucynacyjna

Moduł integruje oficjalne konektory i walidatory na licencjach **MIT** oraz **Apache-2.0**:
- **Zunifikowany serwer MCP `polski-prawnik-ai-mcp`** (`prawnik-mcp` MIT + `legal-cite-pl` Apache-2.0 + `stillaw` MIT)
- **Skrypty CLI bez zależności** (`jamarpl21/prawo-pl-eli` MIT + `appliedai-pl/polish-law-checker` MIT + `GSkuza/AI-Legal-SkillsPL` MIT)
- **Standard antyhalucynacyjny OKF-Legal** (`apiotrowski-afk/okf-legal` Apache-2.0)

---

## Żelazna Reguła Antyhalucynacyjna

1. **NIGDY nie cytuj przepisów prawa polskiego ani unijnego z pamięci modelu.** Każdy artykuł, ustęp, paragraf, adres publikacyjny (`Dz.U.`) i tekst jednolity musi pochodzić z wywołania narzędzia MCP lub skryptu CLI w bieżącej sesji.
2. **NIGDY nie podawaj sygnatur wyroków ani linków URL z pamięci.** Każda sygnatura (np. `I CSK 123/24`, `II FSK 456/25`) musi pochodzić z wyniku wyszukiwania (`search_legal`, `get_legal_document`, `saos.py`, `cbosa.py`, `orzeczenia_ms.py`).
3. **Zawsze uwzględniaj oś czasu (`as_of` / `na_dzien`) oraz `lead_in`:** punkt lub litera wyliczenia ma sens wyłącznie wraz z wprowadzeniem do wyliczenia (np. *„Nie uważa się za koszty uzyskania przychodów:”*).

---

## 1. Narzędzia serwera MCP (`polski-prawnik-ai-mcp`)

Gdy serwer MCP jest aktywny, korzystaj w pierwszej kolejności z jego narzędzi:

| Narzędzie MCP | Zastosowanie | Przykład wywołania |
|---|---|---|
| `verify_article` | Dosłowne brzmienie artykułu PL/UE z najnowszego tekstu jednolitego lub na wskazany dzień (`na_dzien="RRRR-MM-DD"`), z obsługą PDF przez `eli2md` | `verify_article(citation="art. 385¹ KC")`, `verify_article(citation="art. 28 ust. 3 RODO")` |
| `stillaw_check` | Deterministyczna weryfikacja, czy akt prawny nadal obowiązuje (`current`, `superseded`, `vacatio_legis`, `undetermined`) z analizą przepisów końcowych nowelizacji | `stillaw_check(reference="DU/1964/93", as_of="2026-11-18")` |
| `search_legal` | Wyszukiwanie ustaw (ELI), aktów UE (Cellar) oraz orzeczeń (SAOS, SN, TK, KIO, UODO, EUREKA, CBOSA) | `search_legal(query="odstąpienie od umowy", kinds=["statute", "judgment"], live=True)` |
| `get_legal_document` | Pobranie pełnego tekstu przepisu lub uzasadnienia wyroku z metadanymi i `snapshot_id` | `get_legal_document(document_id="eli:DU/2014/827", locator="art. 27", as_of="2026-09-20")` |
| `list_act_versions` | Oś czasu wszystkich tekstów jednolitych i ustaw zmieniających dla danego aktu | `list_act_versions(document_id="eli:DU/1964/93")` |
| `check_citations` | Walidacja tabeli twierdzeń (`claims`) i dowodów (`evidence`) przed wydaniem opinii lub pisma | `check_citations(claims=[...], evidence=[...])` |

---

## 2. Skrypty CLI dla wszystkich źródeł państwowych (Python stdlib)

Do źródeł nieobjętych korpusem MCP (np. **Portal Orzeczeń Sądów Powszechnych MS**, **16 Wojewódzkich Dzienników Urzędowych — prawo miejscowe**, **Centralny Rejestr Umów JSFP**) lub do masowej weryfikacji plików używaj skryptów z katalogu `scripts/`:

| Źródło / Zadanie | Skrypt CLI | Dokumentacja API |
|---|---|---|
| **ELI Sejmu (Dz.U. i M.P.)** | [eli.py](./scripts/eli.py) | [api-eli.md](./references/api-eli.md) |
| **Weryfikator cytowań w całym piśmie (.docx/.md/.pdf/.txt)** | [eli_checker.py](./scripts/eli_checker.py) | `python scripts/eli_checker.py cites <plik>` |
| **Walidator treści cytowań (ELI + CELLAR + SAOS)** | [walidacja_cytowan.py](./scripts/walidacja_cytowan.py) | [standardy-cytowan.md](./references/standardy-cytowan.md) |
| **Prawo UE i TSUE (EUR-Lex / CELLAR SPARQL & REST)** | [eurlex.py](./scripts/eurlex.py) | [api-eurlex.md](./references/api-eurlex.md) |
| **SAOS (Sądy powszechne, SN, TK, KIO)** | [saos.py](./scripts/saos.py) | [api-saos.md](./references/api-saos.md) |
| **CBOSA (Sądy administracyjne NSA i 16 WSA)** | [cbosa.py](./scripts/cbosa.py) | [api-cbosa.md](./references/api-cbosa.md) |
| **Portal Orzeczeń Sądów Powszechnych MS (`orzeczenia.ms.gov.pl`)** | [orzeczenia_ms.py](./scripts/orzeczenia_ms.py) | [api-orzeczenia-ms.md](./references/api-orzeczenia-ms.md) |
| **Decyzje Prezesa UODO (`orzeczenia.uodo.gov.pl`)** | [uodo.py](./scripts/uodo.py) | [api-uodo.md](./references/api-uodo.md) |
| **Wojewódzkie Dzienniki Urzędowe (16 województw — prawo miejscowe)** | [edzienniki.py](./scripts/edzienniki.py) | [api-edzienniki.md](./references/api-edzienniki.md) |
| **Centralny Rejestr Umów JSFP (`rejestrumow.gov.pl`)** | [rejestrumow.py](./scripts/rejestrumow.py) | [api-rejestrumow.md](./references/api-rejestrumow.md) |
| **Śledzenie relacji i transpozycji prawa UE -> PL** | [eu_law_identify.py](./scripts/eu_tracker/eu_law_identify.py) | [source-map.md](./references/eu-pl-law-tracker/source-map.md) |
| **Tematyczny raport orzeczniczy SAOS/NSA** | [szukaj_orzeczen.py](./scripts/szukaj_orzeczen/szukaj_orzeczen.py) | [searching-orzeczenia.md](./references/searching-orzeczenia.md) |

---

## 3. Referencje i Standardy (Progressive Disclosure)

Otwieraj pliki referencyjne wyłącznie wtedy, gdy wymaga tego zadanie:
- **Zasady prawidłowego cytowania polskich przepisów i publikatorów:** [citing-polish-law.md](./references/citing-polish-law.md) oraz [standardy-cytowan.md](./references/standardy-cytowan.md)
- **Mapa źródeł prawa polskiego i unijnego:** [zrodla-prawne-pl.md](./references/zrodla-prawne-pl.md) oraz [fetching-isap-sejm.md](./references/fetching-isap-sejm.md)
- **Profil antyhalucynacyjny OKF-Legal (`ratio decidendi` vs `obiter dicta`, relacje kierunkowe):** [okf-legal-spec.md](./references/okf-legal-spec.md) i [okf-directed-reason.md](./references/okf-directed-reason.md)
- **Śledzenie zmian prawa UE i polskiej adaptacji/transpozycji:** [polish-adaptation-checklist.md](./references/eu-pl-law-tracker/polish-adaptation-checklist.md) oraz [legal-reliability-rules.md](./references/eu-pl-law-tracker/legal-reliability-rules.md)

---

## 4. Procedura Weryfikacji Gotowego Pisma lub Opinii

Gdy użytkownik prosi o sprawdzenie pisma procesowego, opinii lub umowy pod kątem poprawności powołanych przepisów i wyroków:
1. Wyodrębnij wszystkie powołane przepisy i sygnatury (`python scripts/eli_checker.py cites <plik>` lub do pliku `cytowania.json`).
2. Dla każdego przepisu zweryfikuj:
   - aktualny adres tekstu jednolitego (`verify_article` / `eli.py`),
   - czy po dacie tekstu jednolitego weszły w życie nowelizacje lub czy oczekują w *vacatio legis* (`stillaw_check`),
   - czy przepis nie został uchylony lub uznany za niekonstytucyjny przez TK.
3. Dla każdego wyroku zweryfikuj istnienie sygnatury, datę, sąd oraz czy przypisana teza rzeczywiście wynika z uzasadnienia (`walidacja_cytowan.py` / `get_legal_document` — uwaga: nigdy nie przypisuj sądowi stanowiska strony zreferowanego w części historycznej uzasadnienia!).
4. Zwróć tabelaryczny raport weryfikacji ze statusem każdego cytatu: `✅ ZWERYFIKOWANE`, `⚠️ ZMIANA / VACATIO LEGIS`, `❌ BŁĄD / NIE ISTNIEJE`.
