# Bazy patentowe do analizy FTO

Ten dokument opisuje bazy patentowe używane w analizie FTO. Dla każdej bazy podano: URL, zakres terytorialny, składnię wyszukiwania, format wyników i ograniczenia.

**Zasada nadrzędna:** wszystkie wyniki z tych baz muszą być pobrane realnym wyszukiwaniem (web_search / web_fetch). NIE wolno cytować patentów „z pamięci" modelu.

## Spis treści

1. [Bazy podstawowe (must-have dla EU)](#bazy-podstawowe)
2. [Bazy rozszerzające (zależnie od jurysdykcji)](#bazy-rozszerzajace)
3. [Bazy klasyfikacyjne i pomocnicze](#bazy-klasyfikacyjne)
4. [Strategia wyszukiwania multibazowa](#strategia-multibazowa)
5. [Limity i ograniczenia](#limity)

---

## Bazy podstawowe (must-have dla EU) <a id="bazy-podstawowe"></a>

### 1. Espacenet (EPO) — primary database

- **URL główny:** `https://worldwide.espacenet.com/`
- **URL wyszukiwarki:** `https://worldwide.espacenet.com/patent/search`
- **URL klasyfikacji CPC:** `https://worldwide.espacenet.com/patent/cpc-browser`
- **Operator:** European Patent Office (EPO)
- **Zakres:** Globalny — ponad 140 mln dokumentów patentowych z >100 urzędów patentowych
- **Co dostajesz:** bibliografia, abstrakt, claimy, pełny opis (dla większości EP/US/DE/FR/GB), rodzina patentowa, cytowania, status prawny (legal events)

**Składnia wyszukiwania:**
- Smart Search (uproszczona): `oil drain plug AND sealing ring`
- Advanced Search (CQL):
  - `ti = "drain plug" AND ab = "sealing"` — w tytule i abstrakcie
  - `cpc = "F16J15/02"` — po klasie CPC
  - `pa = "ElringKlinger"` — po właścicielu (patent assignee)
  - `in = "Mueller"` — po wynalazcy
  - `pd within "2000-2024"` — po dacie publikacji
  - Kombinacje: `(ti = "gasket" OR ti = "seal") AND cpc = "F16J15/06" AND pd within "2010-2024"`

**Jak pobierać przez web_fetch:**
- Stabilny URL dokumentu: `https://worldwide.espacenet.com/patent/search/family/<family_id>/publication/<publication_number>?q=<query>`
- Alternatywnie: `https://worldwide.espacenet.com/patent/search?q=<query>` zwraca stronę wyników do parsowania

**Status prawny (KLUCZOWE dla FTO):**
- Zakładka „Legal events" pokazuje aktualny status w każdej jurysdykcji
- Statusy istotne dla FTO:
  - `IN FORCE` lub `B1` z aktywnym opłaceniem — patent obowiązuje
  - `LAPSED` / `EXPIRED` — patent wygasł (z powodu nieopłacenia lub upływu terminu)
  - `WITHDRAWN` — patent wycofany
  - `REVOKED` — patent unieważniony w postępowaniu sprzeciwowym

### 2. DEPATISnet (DPMA) — bazy niemieckie

- **URL:** `https://depatisnet.dpma.de/DepatisNet/depatisnet?action=einsteiger`
- **URL English version:** `https://depatisnet.dpma.de/DepatisNet/depatisnet?action=einsteiger&switchToLang=en`
- **Operator:** Deutsches Patent- und Markenamt (DPMA)
- **Zakres:** Niemcy + większość zbiorów światowych przez interface niemiecki
- **Co dostajesz:** pełny tekst DE patentów (DE, GM = Gebrauchsmuster), bibliografia globalna, fulltext w wielu językach

**Składnia wyszukiwania (Expert Mode):**
- `TI = Dichtring AND TI = Ablassschraube` — niemieckie tytuły
- `IC = F16J15` — IPC class
- `CPC = F16J15/06` — CPC class
- `PA = ElringKlinger*` — wildcards
- `PD >= 2010-01-01 AND PD <= 2024-12-31` — zakres dat

**Wskazówka praktyczna:** dla rynku DE/AT/CH zawsze szukaj zarówno EP, jak i DE. DE patenty narodowe (nie-EP) są często pomijane, a w mechanice/automotive Niemcy mają największe portfolio.

### 3. Google Patents — najlepsza wyszukiwarka semantyczna

- **URL:** `https://patents.google.com/`
- **Zakres:** USPTO + EPO + WIPO + DPMA + JPO + CNIPA + KIPO (>100 mln dokumentów)
- **Co dostajesz:** fulltext patentów (z OCR dla starszych dokumentów), automatyczne tłumaczenia, citation graph, similar patents

**Składnia wyszukiwania:**
- Free text: `oil drain plug copper sealing ring`
- Filtry URL (bardzo wygodne do automatyzacji):
  - `https://patents.google.com/?q=copper+sealing+ring&oq=copper+sealing+ring`
  - `https://patents.google.com/?q=(oil+drain+plug)&assignee=ElringKlinger&country=DE,EP&before=publication:20240101&after=publication:20000101`
- Cluster code (CPC) jako parametr: `&cpc=F16J15/06`

**Specjalne zastosowanie:** Google Patents świetnie radzi sobie z **wyszukiwaniem podobnych patentów** („Find similar"), co jest przydatne na etapie eksploracji obszaru technicznego.

### 4. WIPO PATENTSCOPE

- **URL:** `https://patentscope.wipo.int/search/en/search.jsf`
- **Operator:** World Intellectual Property Organization
- **Zakres:** Zgłoszenia PCT + kolekcje krajowe (~70 urzędów)
- **Co dostajesz:** PCT applications, wielojęzyczne wyszukiwanie, automatyczne tłumaczenia

**Składnia wyszukiwania:**
- Field-specific: `EN_TI:(drain plug seal) AND IC:(F16J15) AND DP:[2010 TO 2024]`
- Cross-lingual: `EN_AB:(sealing ring) OR DE_AB:(Dichtring) OR FR_AB:(joint d'étanchéité)`

**Kiedy używać:** zawsze gdy produkt może mieć zgłoszenie PCT (czyli właściciel rozważa walidację w wielu krajach). Niekoniecznie potrzebne dla bardzo lokalnych patentów (np. PL-only).

### 5. UPRP e-Wyszukiwarka — patenty polskie

- **URL:** `https://ewyszukiwarka.pue.uprp.gov.pl/search/simple-search`
- **Operator:** Urząd Patentowy Rzeczypospolitej Polskiej
- **Zakres:** PL patenty, wzory użytkowe, wzory przemysłowe, znaki towarowe
- **Co dostajesz:** dokumenty polskie, status prawny, opłaty

**Składnia:**
- Pole „Tytuł": słowa kluczowe po polsku
- Pole „Klasyfikacja": IPC class
- Pole „Numer prawa wyłącznego": dla konkretnego patentu

**Kiedy używać:** zawsze gdy produkt będzie sprzedawany w Polsce. Polskie patenty narodowe (poza walidacjami EP) są stosunkowo nieliczne, ale dla niektórych domen (np. polski przemysł chemiczny, biotech) — istotne.

---

## Bazy rozszerzające (zależnie od jurysdykcji) <a id="bazy-rozszerzajace"></a>

### USPTO (USA) — jeśli eksport do USA

- **Patent Public Search:** `https://ppubs.uspto.gov/pubwebapp/external.html`
- **Bulk Data:** `https://data.uspto.gov/bulkdata/datasets`
- **PatentsView:** `https://patentsview.org/`
- **Składnia (Patent Public Search):** podobna do Espacenet, ale używa USPC i CPC jednocześnie

**Uwaga:** USA mają specyfikę — patent provisional, continuation, divisional. Patent może być „in force" w USA, ale ten sam wynalazek może już być wygasły w EU.

### UK IPO — Wielka Brytania (po Brexicie osobno)

- **URL:** `https://www.ipo.gov.uk/p-ipsum/`
- **Zakres:** UK patenty (od 2010 niezależne od EPO w aspekcie egzekucji)

### JPO (Japonia) i KIPRIS (Korea)

- **JPO:** `https://www.j-platpat.inpit.go.jp/`
- **KIPRIS:** `https://www.kipris.or.kr/khome/main.do`
- **Kiedy:** import komponentów z Japonii/Korei lub eksport do tych krajów

### Lens.org — łączenie patentów z literaturą naukową

- **URL:** `https://www.lens.org/`
- **Co daje:** API i bulk download, łączenie patentów z publikacjami naukowymi i sekwencjami biologicznymi
- **Kiedy:** dla domen, gdzie patent literacy pokrywa się z literaturą naukową (chem, bio, AI)

---

## Bazy klasyfikacyjne i pomocnicze <a id="bazy-klasyfikacyjne"></a>

### WIPO IPC Publication Platform

- **URL:** `https://www.wipo.int/classifications/ipc/ipcpub`
- **Zastosowanie:** sprawdzenie znaczenia konkretnej klasy IPC, hierarchia klas, definicje

### CPC Scheme Browser (EPO/USPTO)

- **URL:** `https://www.cooperativepatentclassification.org/cpcSchemeAndDefinitions/table`
- **Zastosowanie:** CPC ma więcej szczegółów niż IPC (~250 tys. klas vs ~70 tys.), zwykle używana w Espacenet i USPTO

### EUIPO TMview i DesignView

- **TMview:** `https://www.tmdn.org/tmview/`
- **DesignView:** `https://www.tmdn.org/tmdsview-web/`
- **Zastosowanie:** dla scenariusza E (wzór przemysłowy) i F (znak towarowy) — wymagana weryfikacja niezależnie od patentów

---

## Strategia wyszukiwania multibazowa <a id="strategia-multibazowa"></a>

### Sekwencja zalecana dla typowego FTO (rynek EU + automotive)

**Faza 1: Eksploracja (cel: zrozumieć krajobraz patentowy)**

1. Google Patents — wyszukiwanie szerokie po słowach kluczowych w EN
2. Espacenet — to samo, ale po CPC; zobacz wyniki w trybie „CPC" w lewej kolumnie

**Faza 2: Pogłębione wyszukiwanie po klasach**

3. Espacenet po wybranych klasach CPC (3–6 klas z `ipc-cpc-classes.md`) + filtr po dacie (ostatnie 20–25 lat)
4. DEPATISnet po niemieckich słowach kluczowych (dla automotive zawsze!)
5. WIPO PATENTSCOPE po PCT-only patentach

**Faza 3: Lokalne weryfikacje**

6. UPRP — dla rynku polskiego
7. (opcjonalnie) USPTO, JPO, KIPRIS — dla innych rynków docelowych

**Faza 4: Analiza top wyników**

8. Dla każdego z 10–20 top wyników: web_fetch dokumentu patentowego z Espacenet lub Google Patents
9. Claim mapping wg `risk-scenarios.md`
10. Weryfikacja statusu prawnego (legal events)

### Praktyczny przepis na zapytania web_search

```
# Eksploracyjne (Google Patents)
"oil drain plug copper sealing ring" site:patents.google.com
"crush washer drain plug" site:patents.google.com inurl:patent

# Zawężone do właściciela
ElringKlinger drain plug seal patent site:patents.google.com

# Espacenet
"drain plug" "sealing" site:worldwide.espacenet.com

# Klasy CPC
F16J15/06 drain plug site:worldwide.espacenet.com
```

### Logowanie wyszukiwań

Każde zapytanie zapisuj w `searches.json`:

```json
{
  "searches": [
    {
      "id": 1,
      "database": "Espacenet",
      "query": "ti=\"drain plug\" AND ti=\"seal\" AND cpc=\"F16J15/06\"",
      "date": "2026-05-14",
      "hits_count": 47,
      "url": "https://worldwide.espacenet.com/...",
      "notes": "Filtered to last 25 years"
    }
  ]
}
```

---

## Limity i ograniczenia <a id="limity"></a>

### Ograniczenia techniczne web_search/web_fetch

- Espacenet często zwraca JavaScript-rendered pages, które web_fetch może parsować niepełnie. Wtedy spróbuj URL-i typu `https://worldwide.espacenet.com/patent/search?q=<query>` (zwraca podstawowe metadane) lub pobierz z Google Patents (zwykle czystsze HTML).
- Niektóre bazy (KIPRIS, DPMAconnectPlus) wymagają tokena/rejestracji — w środowisku Claude'a są niedostępne.
- Limity rate-limitingu: dla intensywnego wyszukiwania (>20 zapytań/godz.) baza może odrzucać kolejne queries.

### Ograniczenia merytoryczne

- **Status prawny w bazach nie jest aktualizowany w czasie rzeczywistym.** Espacenet INPADOC ma opóźnienie 1–3 miesiące. Dla decyzji wysokiego ryzyka — weryfikacja u rzecznika patentowego z dostępem do EP Register na żywo.
- **Patenty wygasłe ≠ domena publiczna w całej rodzinie.** Patent EP może być wygasły, ale jego krajowa kontynuacja w DE może być nadal aktywna (rzadkie, ale zdarza się przy SPC dla farmaceutyków).
- **Patenty po sprzeciwie:** patent może być „granted", ale jednocześnie w trakcie opozycji (opposition period 9 mies. po grant). Sprawdzaj zakładkę „Opposition" w EP Register.

### Czego NIE da się sprawdzić z tych baz

- **Umowy licencyjne** — nie są publiczne. Patent może być „in force", ale objęty cross-licensingiem.
- **Pending litigation** — niektóre kraje publikują (USA: PACER), ale nie wszystkie.
- **Patent pools** — np. MPEG, Wi-Fi — wymaga osobnej weryfikacji u operatora pulu.
- **Trade secrets** — z definicji niepubliczne, nie da się ich „wyszukać" w bazie.

---

## Skrócona ściąga: który URL użyć kiedy

| Cel | Baza pierwszego wyboru | URL pomocniczy |
|-----|------------------------|----------------|
| Pierwsze wyszukiwanie semantyczne | Google Patents | patents.google.com |
| Patenty europejskie (EP) | Espacenet | worldwide.espacenet.com |
| Patenty niemieckie (DE) | DEPATISnet | depatisnet.dpma.de |
| Patenty polskie (PL) | UPRP | ewyszukiwarka.pue.uprp.gov.pl |
| PCT / międzynarodowe | PATENTSCOPE | patentscope.wipo.int |
| Status prawny EP | EP Register | register.epo.org |
| Klasyfikacja CPC | EPO CPC Browser | worldwide.espacenet.com/patent/cpc-browser |
| Klasyfikacja IPC | WIPO IPC | wipo.int/classifications/ipc/ipcpub |
| Wzory przemysłowe UE | EUIPO DesignView | tmdn.org/tmdsview-web |
| Znaki towarowe UE | EUIPO TMview | tmdn.org/tmview |
