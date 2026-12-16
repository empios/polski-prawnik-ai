---
name: proces-i-procedury-specjalne
description: >-
  Pisma procesowe, kontradyktoryjna analiza argumentacji (opposing counsel / stress-test pism i wyroków),
  analiza struktury rozumowania prawniczego, abdukcja dowodowa (hipotezy konkurencyjne i macierz dowodów),
  ustalanie właściwości sądu (KPC) i reżimu wniosku/pisma (KPC vs KPA vs PPSA vs Ordynacja podatkowa vs UDIP),
  oraz procedury specjalne: kredyty frankowe CHF, ZUS i ubezpieczenia społeczne, USC, prawo cudzoziemców,
  postępowania podatkowe i karnoskarbowe, arbitraż i Konwencja Nowojorska, analiza czystości patentowej FTO.
---

# Proces, Kontradyktoryjność, Macierz Dowodów i Procedury Specjalne

Moduł łączy zaawansowane narzędzia procesowe i analityczne na licencji **MIT**:
- **AI-Legal-SkillsPL** (`GSkuza/AI-Legal-SkillsPL`, MIT — `analiza-kontradyktoryjna`, `analiza-rozumowania`, `legal-abduction`, `analiza-fto`)
- **Lawpowers PL** (`crankshift/lawpowers`, MIT — właściwość sądu, reżim proceduralny, sprawy frankowe, ZUS, USC, cudzoziemcy, skarbowe, arbitraż)
- **Procedury weryfikacyjne `prawnik-mcp`** (`LK-Technology/prawnik-mcp`, MIT — szablony pism i kontrola zastosowania prawa `reviewer_prompt`)

---

## 1. Kontradyktoryjna Analiza Argumentacji (*Opposing Counsel* / *Stress-Test*)

Gdy użytkownik prosi o zaatakowanie pisma przeciwnika procesowego, przetestowanie własnego projektu pozwu/apelacji lub znalezienie podstaw apelacji/kasacji od wyroku:
1. Otwórz referencje:
   - [references/analiza-kontradyktoryjna/szesc-czesci-analizy.md](./references/analiza-kontradyktoryjna/szesc-czesci-analizy.md)
   - [references/analiza-kontradyktoryjna/kategorie-atakow.md](./references/analiza-kontradyktoryjna/kategorie-atakow.md)
   - [references/analiza-kontradyktoryjna/katalog-bledow-prawnych.md](./references/analiza-kontradyktoryjna/katalog-bledow-prawnych.md)
   - [references/analiza-kontradyktoryjna/tryby-i-scenariusze.md](./references/analiza-kontradyktoryjna/tryby-i-scenariusze.md)
2. Przeprowadź 6-częściową analizę bez dyplomatycznych złagodzeń:
   - **Sekcja 1: Główna teoria ataku** (pojedynczy punkt, na którym argument stoi lub upada).
   - **Sekcja 2: Zrekonstruowana argumentacja przeciwnika** (*steel-manned, then X-rayed*).
   - **Sekcja 3: Pierwszorzędne linie ataku** (1. Błąd prawny/nadinterpretacja, 2. Luki dowodowe, 3. Błędy logiczne i kauzalne, 4. Sprzeczność wewnętrzna, 5. Oparcie na samym twierdzeniu, 6. Słabość proceduralna — prekluzja, ciężar dowodu art. 6 KC, legitymacja).
   - **Sekcja 4: „Gdybym był sędzią”** (perspektywa sceptycznego składu orzekającego i pytanie, na które pełnomocnik nie ma dobrej odpowiedzi).
   - **Sekcja 5: Strikes chirurgiczne** (3–5 jedno- lub dwuzdaniowych ciosów na mowę końcową).
   - **Sekcja 6: Co ten argument próbuje ukryć** (przemilczane fakty i pominięte zarzuty).
3. Zweryfikuj każde cytowanie skryptem [scripts/analiza-kontradyktoryjna/walidacja_cytowan.py](./scripts/analiza-kontradyktoryjna/walidacja_cytowan.py) lub narzędziami MCP `verify_article` / `check_citations`.

---

## 2. Abdukcja Prawnicza, Macierz Dowodów i Struktura Rozumowania

- **Hipotezy konkurencyjne stanu faktycznego i macierz dowodowa (`legal-abduction`):**
  - Gdy sprawa wymaga uporządkowania materiału dowodowego, oceny luk w dowodach i wpływu wycofania lub zmiany faktu na wcześniejsze wnioski: otwórz [references/legal-abduction/SKILL.md](./references/legal-abduction/SKILL.md) oraz [references/legal-abduction/references/workflow.md](./references/legal-abduction/references/workflow.md).
  - Narzędzie CLI: `python references/legal-abduction/la.py --help`.
- **Analiza struktury rozumowania i sylogizmu prawniczego (`analiza-rozumowania`):**
  - Otwórz [references/analiza-rozumowania/SKILL.md](./references/analiza-rozumowania/SKILL.md) (segmentacja wypowiedzi normatywnych, wykrywanie luk między przesłanką a subsumpcją).
- **Analiza czystości patentowej (*Freedom to Operate* — `analiza-fto`):**
  - Otwórz [references/analiza-fto/SKILL.md](./references/analiza-fto/SKILL.md) oraz [references/analiza-fto/references/risk-scenarios.md](./references/analiza-fto/references/risk-scenarios.md).

---

## 3. Właściwość Sądu, Reżim Pisma i Procedury Specjalne

Przed sporządzeniem pozwu, wniosku lub środka zaskarżenia otwórz odpowiednią referencję z katalogu `references/procedury/`:

| Obszar proceduralny | Plik referencyjny |
|---|---|
| **Ustalenie właściwości rzeczowej, miejscowej i funkcjonalnej sądu (art. 16–46 KPC)** | [references/procedury/determining-pl-jurisdiction.md](./references/procedury/determining-pl-jurisdiction.md) |
| **Dobór reżimu pisma/wniosku (KPC vs KPA vs PPSA vs Ordynacja podatkowa vs UDIP)** | [references/procedury/determining-pl-request-regime.md](./references/procedury/determining-pl-request-regime.md) |
| **Sprawy frankowe (kredyty indeksowane/denominowane CHF, TSUE, teoria dwóch kondykcji, zarzut zatrzymania)** | [references/procedury/applying-frankowicze-case-law.md](./references/procedury/applying-frankowicze-case-law.md) |
| **Procedury ZUS i odwołania do sądu ubezpieczeń społecznych (art. $477^8$–$477^{16}$ KPC)** | [references/procedury/applying-zus-procedures.md](./references/procedury/applying-zus-procedures.md) |
| **Urząd Stanu Cywilnego (USC — akty stanu cywilnego, transkrypcja, sprostowanie)** | [references/procedury/applying-usc-procedures.md](./references/procedury/applying-usc-procedures.md) |
| **Prawo o cudzoziemcach (zezwolenia na pobyt, pracę, ochrona międzynarodowa, powroty, Schengen 90/180)** | [references/procedury/applying-cudzoziemcy-procedures.md](./references/procedury/applying-cudzoziemcy-procedures.md) · [references/migrant-pl/routes.md](./references/migrant-pl/routes.md) |
| **e-Doręczenia, EZD RP i weryfikacja podpisów elektronicznych (XAdES / PAdES / CAdES)** | [references/procedury/e-doreczenia-ezd-rp.md](./references/procedury/e-doreczenia-ezd-rp.md) |
| **Procedury podatkowe i karnoskarbowe (Ordynacja podatkowa, KKS, czynny żal art. 16 KKS)** | [references/procedury/applying-skarbowy-procedures.md](./references/procedury/applying-skarbowy-procedures.md) |
| **Uznawanie i stwierdzanie wykonalności wyroków sądów polubownych (Konwencja Nowojorska 1958, art. 1212–1217 KPC)** | [references/procedury/applying-new-york-convention.md](./references/procedury/applying-new-york-convention.md) |
| **Regulaminy sądów arbitrażowych (SA KIG, Lewiatan, ICC, VIAC)** | [references/procedury/fetching-arbitration-rules.md](./references/procedury/fetching-arbitration-rules.md) |

---

## 4. Gotowe Procedury Operacyjne i Kontrola Druga (`references/procedury-mcp/`)

- **Kontrola zastosowania prawa (*Second-Pass Reviewer*):** [references/procedury-mcp/reviewer_prompt.md](./references/procedury-mcp/reviewer_prompt.md)
- **Odpowiedź na wezwanie do zapłaty:** [references/procedury-mcp/payment_demand_response.md](./references/procedury-mcp/payment_demand_response.md)
- **Roszczenie konsumenckie / odstąpienie / rękojmia:** [references/procedury-mcp/consumer_claim.md](./references/procedury-mcp/consumer_claim.md)
- **Skarga do Prezesa UODO (RODO):** [references/procedury-mcp/gdpr_complaint.md](./references/procedury-mcp/gdpr_complaint.md)
- **Zawiadomienie Prezesa UOKiK:** [references/procedury-mcp/uokik_notice.md](./references/procedury-mcp/uokik_notice.md)
- **Badanie interpretacji podatkowych EUREKA:** [references/procedury-mcp/tax_ruling_research.md](./references/procedury-mcp/tax_ruling_research.md)

---

## 5. Wyspecjalizowane Profile Redaktorów Procesowych (`../../agents/`)

W katalogu `agents/` pluginu dostępne są szczegółowe wzorce struktury pism i listy kontrolne dla poszczególnych ról procesowych (MIT — `crankshift/lawpowers`):
- **Pozwy cywilne, gospodarcze i skargi do WSA:** [law-pl-claim-drafter.md](../../agents/law-pl-claim-drafter.md)
- **Odpowiedzi na pozew, sprzeciwy i zarzuty od nakazu zapłaty:** [law-pl-response-drafter.md](../../agents/law-pl-response-drafter.md)
- **Apelacje, zażalenia i skargi kasacyjne:** [law-pl-appeal-drafter.md](../../agents/law-pl-appeal-drafter.md)
- **Wnioski procesowe (zabezpieczenie, dowody, zwolnienie od kosztów, przywrócenie terminu):** [law-pl-motion-drafter.md](../../agents/law-pl-motion-drafter.md)
- **Wnioski administracyjne i dostęp do informacji publicznej (KPA / UDIP):** [law-pl-request-drafter.md](../../agents/law-pl-request-drafter.md)
- **Zawiadomienia o podejrzeniu popełnienia przestępstwa i prywatne akty oskarżenia (KPK):** [law-pl-criminal-complaint-drafter.md](../../agents/law-pl-criminal-complaint-drafter.md)
- **Windykacja polubowna i sądowa:** [law-pl-debt-collector.md](../../agents/law-pl-debt-collector.md)
- **Postępowanie egzekucyjne i skargi na czynności komornika:** [law-pl-enforcement-agent.md](../../agents/law-pl-enforcement-agent.md)
- **Prawo rodzinne i opiekuńcze (rozwód, alimenty, kontakty, władza rodzicielska):** [law-pl-family-drafter.md](../../agents/law-pl-family-drafter.md)
- **Prawo spadkowe (stwierdzenie nabycia spadku, dział spadku, zachowek):** [law-pl-inheritance-drafter.md](../../agents/law-pl-inheritance-drafter.md)
- **Prawo pracy (odwołanie od wypowiedzenia, mobbing, godziny nadliczbowe):** [law-pl-labor-drafter.md](../../agents/law-pl-labor-drafter.md)
- **Spory konsumenckie i reklamacje:** [law-pl-consumer-drafter.md](../../agents/law-pl-consumer-drafter.md)
- **Opinie prawne i memoranda (*Legal Memo*):** [law-pl-legal-memo.md](../../agents/law-pl-legal-memo.md)
- **Analiza legislacyjna i wykładnia przepisów:** [law-pl-legislation-analyst.md](../../agents/law-pl-legislation-analyst.md)
- **Sądownictwo polubowne (arbitraż):** [law-pl-arbitration-agent.md](../../agents/law-pl-arbitration-agent.md)
- **Redakcja kontraktów i zgodność RODO:** [law-pl-contract-drafter.md](../../agents/law-pl-contract-drafter.md) · [law-pl-rodo-compliance.md](../../agents/law-pl-rodo-compliance.md)
