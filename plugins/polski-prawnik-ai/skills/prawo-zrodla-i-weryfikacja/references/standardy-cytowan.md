# Standardy Cytowań Inline — Reguły Obowiązkowe

> Pełne reguły cytowania źródeł prawnych w analizach opposing counsel. Złota zasada: **NIGDY nie wymyślaj URL-a**. Każdy hiperlink musi pochodzić ze zweryfikowanej odpowiedzi narzędzia.

---

## 1. Filozofia cytowania inline

Każde twierdzenie prawne musi być **traceable** do swojego źródła. Cytowania należą **inline** — bezpośrednio w zdaniu, w którym pojawia się referencja prawna — nie odraczane do przypisu lub sekcji końcowej.

**To nie jest opcjonalne:** sekcja Źródła na końcu raportu **nie zastępuje** linków inline. Oba elementy muszą istnieć, ale link inline jest **podstawowy**.

### Dlaczego inline

Czytelnik raportu — zazwyczaj zapracowany prawnik — musi mieć możliwość kliknięcia na każdą referencję prawną i przejścia do źródła **bez opuszczania zdania, które właśnie czyta**. Analiza gęsta zweryfikowanymi linkami inline jest dramatycznie bardziej wiarygodna niż analiza, która odsyła do końcówki dokumentu.

### Cytuj agresywnie inline

Za każdym razem, gdy wspominasz orzeczenie, akt prawny, dyrektywę, rozporządzenie — nawet mimochodem — pobierz link **natychmiast** przez wyszukiwanie i wstaw do tekstu. Hybrydowy tryb (preferencja użytkownika) oznacza:

- **Wszystkie kluczowe podstawy ataku** mają linki inline
- **Drugorzędne wzmianki** mogą pozostać w czystym tekście, jeżeli niepotrzebnie wydłużyłyby zdanie — z konsolidacją w sekcji Źródła na końcu
- Sekcja Źródła **zawsze** istnieje, niezależnie od gęstości linków inline

---

## 2. Złota zasada: NIGDY nie wymyślaj URL-a

To **najważniejsza zasada** w całym workflow cytowania.

URL-e baz prawnych zawierają **wewnętrzne identyfikatory** (numer pozycji ISAP, identyfikator CELEX, hash NSA, ID SAOS), których **nie można** zgadnąć ani skonstruować z numeru wyroku czy artykułu. URL, który wygląda wiarygodnie, ale ma błędny identyfikator, prowadzi do innego dokumentu albo donikąd — a przez WAF-y baz (ISAP, EUR-Lex) i strony serwisowe (SAOS) często i tak odpowiada kodem 200, więc „link działa” nic nie mówi. **Jest to gorsze niż brak linku** — czytelnik ufa analizie, klika, trafia w cudzy wyrok albo martwy link i traci zaufanie do całości.

### Reguła jest absolutna

**Każdy hiperlink musi pochodzić ze zweryfikowanej odpowiedzi narzędzia.** Zanim cokolwiek zalinkujesz, musiałeś wywołać narzędzie (`web_search`, `web_fetch`) i otrzymać odpowiedź zawierającą URL danego dokumentu. Skopiuj-wklej ten URL. Nie modyfikuj go, nie konstruuj z wzorca, nie „popraw" identyfikatora.

**Jedyny dopuszczony wyjątek:** pole `url_do_raportu` z wyniku `scripts/walidacja_cytowan.py` z werdyktem `ZWERYFIKOWANE` lub `DO_OCENY`. Walidator buduje ten adres z identyfikatora, który API (ELI, CELLAR, SAOS) potwierdziło treścią dokumentu — identyfikator nie jest zgadnięty, tylko sprawdzony. Dotyczy to także CELEX wyprowadzonego z sygnatury TSUE: walidator uznaje go dopiero, gdy pobrany wyrok ma tę sygnaturę w oznaczeniu sprawy.

### Lista praktyk **ZAKAZANYCH**

| Zakazane | Powód |
|----------|-------|
| Konstruowanie URL przez podstawienie identyfikatora w znanym wzorcu | Identyfikatory wewnętrzne nie są deterministyczną pochodną widocznych danych |
| Linkowanie artykułu do dokumentu URL całej ustawy zamiast konkretnej pozycji | Czytelnik klika oczekując konkretnego artykułu |
| Reuse URL-a z jednego dokumentu dla innego dokumentu | Każdy dokument ma własny identyfikator |
| Linkowanie wyroku do strony z wyszukiwarką zamiast bezpośredniego dokumentu | Strona wyszukiwarki nie pokazuje wyroku, tylko formularz |
| Tworzenie linków typu „eur-lex.../CELEX:zgadnijId" | Identyfikator CELEX nie jest wyprowadzalny z numeru sprawy |
| Wstawianie URL-a, którego nie zwróciło żadne narzędzie | Wszystko, co nie pochodzi z weryfikacji, jest fabrykacją |

### Co robić, gdy weryfikacja zawiedzie

Jeżeli `web_search` lub `web_fetch` nie zwróci działającego URL-a:

1. **Spróbuj alternatywnego zapytania** (zob. sekcja 4 poniżej)
2. **Spróbuj alternatywnej bazy** (np. SAOS zamiast orzeczenia.nsa.gov.pl, lub odwrotnie)
3. Jeżeli nadal brak — **zacytuj w czystym tekście**, dodając w sekcji Źródła oznaczenie *„(referencja niezweryfikowana)"*

Czysty tekst bez linku jest **uczciwy** — czytelnik widzi, że referencja nie została maszynowo zweryfikowana. To znacznie lepsze niż link prowadzący donikąd.

---

## 3. Zalecane źródła dla różnych typów dokumentów

| Typ referencji | Źródło podstawowe | Format URL |
|----------------|-------------------|-----------|
| Polska ustawa / kodeks (treść aktu) | ISAP — Internetowy System Aktów Prawnych | `https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU{YYYYNNNNN}` |
| Konstytucja RP | ISAP | `https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970780483` |
| Orzeczenie SN | SAOS | `https://www.saos.org.pl/judgments/{id}` |
| Orzeczenie sądu powszechnego | SAOS | `https://www.saos.org.pl/judgments/{id}` |
| Orzeczenie Trybunału Konstytucyjnego | SAOS lub baza TK | `https://www.saos.org.pl/judgments/{id}` lub `https://trybunal.gov.pl/...` |
| Orzeczenie Krajowej Izby Odwoławczej | SAOS | `https://www.saos.org.pl/judgments/{id}` |
| Orzeczenie NSA | orzeczenia.nsa.gov.pl | `https://orzeczenia.nsa.gov.pl/doc/{hash}` |
| Orzeczenie WSA | orzeczenia.nsa.gov.pl | `https://orzeczenia.nsa.gov.pl/doc/{hash}` |
| Akt prawa UE (rozporządzenie, dyrektywa) | EUR-Lex | `https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:{celex_id}` |
| Orzeczenie TSUE | EUR-Lex / CURIA | `https://eur-lex.europa.eu/...` lub `https://curia.europa.eu/...` |
| Orzeczenie ETPC | HUDOC | `https://hudoc.echr.coe.int/...` |
| Doktryna (artykuły, monografie) | wyszukiwanie internetowe | URL z wyników `web_search` |

**Pełna mapa źródeł z wzorcami zapytań:** patrz `zrodla-prawne-pl.md`.

---

## 4. Workflow cytowania — krok po kroku

### Faza A: Przed pisaniem raportu (przygotowanie)

Podczas analizy materiału prowadź **roboczą listę** wszystkich aktów prawnych i orzeczeń, które będziesz cytował. Lista powinna mieć format:

```
[ ] art. 471 k.c.
[ ] art. 6 k.c.
[ ] art. 233 § 1 k.p.c.
[ ] uchwała SN 7 sędziów z 25.09.2020 r., III CZP 21/20
[ ] wyrok TSUE z 14.12.1995 r., C-415/93 Bosman
[ ] dyrektywa 93/13/EWG o klauzulach abuzywnych
```

**Wsadowo zweryfikuj** wszystkie pozycje **przed** rozpoczęciem pisania. Wykonaj `web_search` lub `web_fetch` dla każdej pozycji równolegle — to jednorazowy nakład, który pozwoli wstawiać linki w trakcie pisania bez przerywania toku.

### Faza B: W trakcie pisania (osadzanie)

Gdy w zdaniu pojawia się referencja prawna, **wstaw link inline natychmiast**. Format:

```markdown
Zgodnie z [art. 471 k.c.](URL_z_ISAP) odpowiedzialność kontraktowa wymaga...

Sąd Najwyższy w [uchwale 7 sędziów z 25 września 2020 r., III CZP 21/20](URL_z_SAOS) rozstrzygnął...

[Rozporządzenie (UE) 2016/679 (RODO)](URL_z_EUR-Lex), w art. 6 ust. 1 lit. f, dopuszcza...
```

### Faza C: Gdy mid-sentence brakuje URL-a

Jeżeli w trakcie pisania uświadamiasz sobie, że potrzebujesz linku, którego nie zweryfikowałeś — **nie zgaduj**. Dokończ akapit, zostaw placeholder `[do zweryfikowania]`, następnie wsadowo wykonaj weryfikację dla wszystkich placeholderów. Wstaw linki — albo, jeżeli weryfikacja zawiedzie, pozostaw czysty tekst z dopiskiem *„(referencja niezweryfikowana)"* w sekcji Źródła.

---

## 5. Format cytowań — wzorce dla typów źródeł

### Polska ustawa / kodeks

**Wzorzec referencji w tekście:**
> Zgodnie z [art. 471 k.c.](URL), dłużnik obowiązany jest do naprawienia szkody...

**Pełna nazwa aktu** przy pierwszym wystąpieniu:
> Ustawa z dnia 23 kwietnia 1964 r. — Kodeks cywilny ([Dz.U. 1964 nr 16 poz. 93 ze zm.](URL))

**Skrót w kolejnych wystąpieniach:**
> art. 471 k.c., art. 6 k.c., art. 65 k.c.

### Orzeczenie sądu polskiego

**Wzorzec pełny:**
> [Wyrok Sądu Najwyższego z 14 lutego 2003 r., IV CKN 1771/00](URL_SAOS)

> [Uchwała 7 sędziów Sądu Najwyższego z 25 września 2020 r., III CZP 21/20](URL_SAOS)

> [Wyrok Naczelnego Sądu Administracyjnego z 12 marca 2021 r., II FSK 542/19](URL_NSA)

> [Wyrok Wojewódzkiego Sądu Administracyjnego w Warszawie z 7 czerwca 2022 r., III SA/Wa 1234/22](URL_NSA)

**Charakterystyczne komponenty:**
- Pełna nazwa sądu (przy pierwszym wystąpieniu) lub skrót (SN, NSA, WSA, TK, KIO)
- Data wydania w formacie *„DD miesiąca YYYY r."*
- Sygnatura zgodnie z konwencją sądu

### Orzeczenie TSUE

**Wzorzec:**
> [Wyrok TSUE z 14 grudnia 1995 r., C-415/93 Bosman](URL_EUR-Lex)

> [Wyrok TSUE z 16 lipca 2020 r., C-311/18 Schrems II](URL_EUR-Lex)

**Charakterystyczne komponenty:**
- *„Wyrok TSUE z..."* (lub *„Postanowienie..."*)
- Numer sprawy w konwencji *„C-XXX/YY"*, *„T-XXX/YY"* lub *„F-XXX/YY"*
- Krótka nazwa sprawy (jeżeli znana)

### Akt prawa UE

**Wzorzec rozporządzenia:**
> [Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2016/679](URL_EUR-Lex) (RODO)

**Wzorzec dyrektywy:**
> [Dyrektywa Rady 93/13/EWG z dnia 5 kwietnia 1993 r. w sprawie nieuczciwych warunków w umowach konsumenckich](URL_EUR-Lex)

### Doktryna

**Wzorzec książki:**
> Z. Radwański, A. Olejniczak, *Zobowiązania — część ogólna*, wyd. 14, Warszawa 2020, s. [nr]

**Wzorzec komentarza:**
> [P. Machnikowski (red.), *Kodeks cywilny. Komentarz*, wyd. 11, Warszawa 2024](URL — jeżeli dostępne online), komentarz do art. 471, nb. [X]

**Wzorzec artykułu:**
> [J. Kowalski, *Tytuł artykułu*, „Państwo i Prawo" 2024, nr 3, s. [zakres]](URL)

**Uwaga:** Doktryna zazwyczaj nie ma publicznego URL-a. Cytuj w czystym tekście, jeżeli URL nie jest dostępny.

---

## 6. Sekcja Źródła — format konsolidacji

Na końcu **każdej** analizy umieść sekcję Źródła zawierającą **wszystkie** powołane pozycje, pogrupowane.

### Wzorzec sekcji

```markdown
## Źródła

### Orzecznictwo

**Sąd Najwyższy:**
- [Uchwała 7 sędziów SN z 25 września 2020 r., III CZP 21/20](URL) — Polska
- [Wyrok SN z 14 lutego 2003 r., IV CKN 1771/00](URL) — Polska
- Wyrok SN z 12 czerwca 2018 r., I CSK 234/17 — Polska *(referencja niezweryfikowana)*

**Trybunał Konstytucyjny:**
- [Wyrok TK z 18 grudnia 2014 r., K 50/13](URL) — Polska

**Sądy administracyjne:**
- [Wyrok NSA z 12 marca 2021 r., II FSK 542/19](URL) — Polska

**TSUE:**
- [Wyrok TSUE z 14 grudnia 1995 r., C-415/93 Bosman](URL) — Unia Europejska

### Ustawodawstwo

**Polska:**
- [Ustawa z 23 kwietnia 1964 r. — Kodeks cywilny](URL) (art. 6, art. 65, art. 471, art. 5)
- [Ustawa z 17 listopada 1964 r. — Kodeks postępowania cywilnego](URL) (art. 6, art. 232, art. 233 § 1)

**Unia Europejska:**
- [Rozporządzenie (UE) 2016/679 (RODO)](URL) — UE

### Doktryna

- Z. Radwański, A. Olejniczak, *Zobowiązania — część ogólna*, wyd. 14, Warszawa 2020 — Polska
```

### Reguły porządku w sekcji Źródła

1. **Grupowanie pierwszego stopnia:** Orzecznictwo / Ustawodawstwo / Doktryna
2. **Grupowanie drugiego stopnia (orzecznictwo):** według sądu (SN, TK, NSA/WSA, TSUE, ETPC)
3. **Grupowanie drugiego stopnia (ustawodawstwo):** Polska / UE / inne
4. **Sortowanie wewnątrz grupy:** chronologicznie malejąco (najnowsze pierwsze) lub alfabetycznie według sygnatury, w zależności od specyfiki
5. **Oznaczenie jurysdykcji:** każdy wpis kończy się dopiskiem *„— Polska / UE / RE"* etc.
6. **Oznaczenie niezweryfikowanych:** dopisek *„(referencja niezweryfikowana)"* na końcu wpisu
7. **Cytowane przepisy** z wieloma artykułami: zbiorczo z listą artykułów w nawiasie

---

## 7. Workflow weryfikacji URL — szczegóły techniczne

### Wyszukiwanie referencji w polskich bazach

**Polskie ustawy (ISAP):**

```
Zapytanie web_search:
"art. 471 kodeks cywilny ISAP site:isap.sejm.gov.pl"
"ustawa Kodeks cywilny site:isap.sejm.gov.pl"
"Dz.U. 1964 nr 16 poz. 93 site:isap.sejm.gov.pl"
```

**Orzeczenia SN, sądów powszechnych, TK, KIO (SAOS):**

```
Zapytanie web_search:
"III CZP 21/20 site:saos.org.pl"
"sygnatura I CSK 234/17 SAOS"
```

Lub bezpośrednio przez SAOS API (jeżeli dostępne — patrz skill `saos-search`):

```
/saos-search "III CZP 21/20"
```

**Orzeczenia NSA i WSA:**

```
Zapytanie web_search:
"II FSK 542/19 site:orzeczenia.nsa.gov.pl"
```

Lub bezpośrednio przez skill `szukaj-orzeczen --source nsa`.

**Orzeczenia TSUE i akty UE (EUR-Lex):**

```
Zapytanie web_search:
"C-415/93 Bosman site:eur-lex.europa.eu"
"CELEX 62016CJ0311 site:eur-lex.europa.eu"
"Rozporządzenie 2016/679 site:eur-lex.europa.eu"
```

### Walidacja treści cytowania (nie kodu HTTP)

**Kod HTTP nie jest dowodem.** Wcześniejsza wersja skilla sprawdzała `HEAD → 200` i myliła się w obie strony:

| Przypadek | Co odpowiada front | Co z tego wynikało |
|-----------|--------------------|--------------------|
| Zmyślony akt `WDU20259999999` w ISAP | 200 (strona WAF-a Incapsula) | zmyślony akt „zweryfikowany” |
| Prawdziwy Kodeks cywilny w ISAP | 403 (ten sam WAF, inny dzień) | prawdziwy akt odrzucony |
| RODO `CELEX:32016R0679` w EUR-Lex | 202 (challenge WAF-a, pusta treść) | prawdziwe źródło odrzucone |
| SAOS w czasie przeciążenia | 200 „Przerwa techniczna” dla każdego adresu | każde zmyślone ID „zweryfikowane” |
| Istniejący wyrok z cudzą sygnaturą lub tezą | 200 | błędne przypisanie „zweryfikowane” |

Dlatego `scripts/walidacja_cytowan.py` (v2) w ogóle nie odpytuje frontów ISAP ani EUR-Lex:

| Źródło w raporcie | Skąd walidator bierze treść | Co sprawdza |
|-------------------|-----------------------------|-------------|
| Akt PL (ISAP / Dz.U. / M.P.) | `api.sejm.gov.pl/eli/acts/{DU|MP}/{rok}/{poz}` — metadane + **tekst ujednolicony ISAP** (aktualny); tekst ogłoszony jako brzmienie pierwotne | istnienie pozycji, Dz.U. (także t.j. z referencji ELI), tytuł / skrót (k.c., k.p.c., Konstytucja RP…), data aktu, czy artykuł istnieje i nie jest uchylony, cytat dosłownie w tym artykule |
| Akt lub orzeczenie UE (EUR-Lex) | CELLAR: `publications.europa.eu/resource/celex/{CELEX}` z `Accept-Language: pol` (XHTML → HTML → PDF) | istnienie CELEX, numer aktu i data w tytule, sygnatura w **oznaczeniu sprawy** („W sprawie C-…”), rodzaj i data wyroku, cytat (dla aktów — w artykule) |
| Orzeczenie PL w SAOS | `saos.org.pl/api/judgments/{id}` albo wyszukiwanie po sygnaturze | sygnatura, data, sąd / izba, rodzaj (wyrok / postanowienie / uchwała), cytat w treści |
| orzeczenia.nsa.gov.pl | strona dokumentu CBOSA (parsowana) | sygnatura, data, sąd, rodzaj, cytat |
| Inne domeny (TK, CURIA, HUDOC, doktryna) | GET strony | tylko obecność oznaczeń i dosłowny cytat; bez cytatu najwyżej `DO_OCENY` |

**Porównanie cytatu jest dosłowne.** Normalizowane są wyłącznie warianty znaków (cudzysłowy „” / "", myślniki, twarde spacje, indeksy górne `442¹` / `442^1`). Zmiana słowa, przestawienie albo cytat z innego artykułu to `NIEZGODNE` — z najbliższym fragmentem źródła w raporcie walidacji. Różnica wyłącznie w interpunkcji lub wielkości liter to `DO_OCENY` z dokładnym brzmieniem źródła w `cytat.fragment_zrodla` — przepisz je do raportu. Pominięcia oznaczaj `(…)` / `[…]`, wstawki redakcyjne `[x]`; fragmenty muszą wystąpić w źródle w tej samej kolejności.

**Teza nie jest cytatem.** Parafraza tezy orzeczenia nie da się sprawdzić dosłownie — walidator zwraca `DO_OCENY` i `teza.fragmenty_do_oceny` (najbliższe fragmenty uzasadnienia). Przeczytaj je: jeśli teza z nich wynika — zacytuj właściwy fragment dosłownie; jeśli nie — usuń tezę.

**Brzmienie temporalne.** Dla aktów PL podstawą jest tekst ujednolicony (stan w polu `wersja_tekstu`). Cytat zgodny tylko z tekstem pierwotnym daje `DO_OCENY` z `cytat.zgodny_z_wersja` — rozstrzygnij, które brzmienie stosuje się do zdarzeń w sprawie, i napisz to w raporcie (pole `brzmienie: "pierwotne"` przełącza podstawę porównania).

Uruchomienie i obsługa werdyktów: `SKILL.md`, Krok 6. Każdy wynik zawiera `dowod` — endpointy, kody HTTP i SHA-256 pobranej treści — więc weryfikację można odtworzyć.

Jeżeli walidator zwraca `NIEROZSTRZYGNIETE`, **nie wstawiaj linku**: cytuj czystym tekstem i oznacz w sekcji Źródła z powodem z pola `komunikat`.

---

## 8. Cytowanie własne (ze skilli ekosystemu)

Jeżeli w sesji wcześniej uruchomiono skill `/szukaj-orzeczen` lub `/saos-search`, plik wynikowy `saos_judgments_*.json` zawiera **zweryfikowane** URL-e do orzeczeń. **Używaj** tego pliku jako źródła — pozycje pochodzą z bezpośredniej komunikacji z API SAOS i orzeczenia.nsa.gov.pl.

```python
import json

with open("saos_judgments_2025-XX-XX.json") as f:
    judgments = json.load(f)

for j in judgments:
    print(f"Sygnatura: {j['signature']}, URL: {j['url']}")
```

---

## 9. Wymagana praktyka raportowania luk weryfikacji

Jeżeli weryfikacja kluczowej referencji zawiodła (np. nie udało się znaleźć linku do landmark wyroku SN, na którym opiera się cała linia ataku), **zapisz to w sekcji Źródła**:

```markdown
- Wyrok SN 7 sędziów z 25 września 2020 r., III CZP 21/20 — Polska *(referencja niezweryfikowana — wyszukiwanie w SAOS i web_search nie zwróciło bezpośredniego linku)*
```

Ta deklaracja:
1. **Chroni wiarygodność** — czytelnik widzi, że nie ukrywasz luki
2. **Sygnalizuje pełnomocnikowi**, że przed użyciem cytatu w piśmie procesowym **musi sam zweryfikować** sygnaturę

---

## 10. Przykład pełny — fragment raportu z cytowaniami inline

```markdown
### 3.2. Powód błędnie utożsamia odpowiedzialność deliktową z kontraktową

*Kategoria: Błąd prawny lub nadinterpretacja*

**WADA:** Pozew opiera roszczenie na [art. 471 k.c.](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093),
podczas gdy stosunek zobowiązaniowy między stronami nie został wykazany. Powód
nie wskazał ani umowy, ani nie powołał się na delikt — porusza się w próżni.

**ZNACZENIE PRAWNE:** Odpowiedzialność kontraktowa wymaga istnienia ważnego
zobowiązania. Bez wykazania tego zobowiązania, podstawa roszczenia jest pusta.
Sąd Najwyższy w [wyroku z 14 lutego 2003 r., IV CKN 1771/00](https://www.saos.org.pl/judgments/XXXXX)
konsekwentnie wymaga ścisłego rozróżnienia podstaw odpowiedzialności. Co więcej,
przy kwalifikacji deliktowej roszczenie uległoby przedawnieniu zgodnie z
[art. 442¹ § 1 k.c.](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093)
(termin trzyletni od dowiedzenia się o szkodzie).

**REAKCJA SĄDU:** Sąd zapyta pełnomocnika powoda wprost: „Jaką umowę pan
wskazuje?" Brak odpowiedzi w materiale oznacza, że powód nie zniósł ciężaru
dowodu z [art. 6 k.c.](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093) —
sąd nie ma podstawy do uwzględnienia roszczenia.

**ŹRÓDŁO W MATERIALE:** Pozew, § 14–17 (k. 5–6). W żadnym z czterech opisanych
dokumentów (k. 22, 28, 31, 35) nie znajduje się oświadczenie woli pozwanego
o zawarciu umowy.
```

---

## 11. Self-check przed dostarczeniem

Przed wygenerowaniem ostatecznych plików zweryfikuj:

- [ ] Każdy artykuł ustawy ma link inline (lub jest w czystym tekście z odpowiednią adnotacją)
- [ ] Każde orzeczenie ma link inline (lub jest w czystym tekście z odpowiednią adnotacją)
- [ ] `walidacja_cytowan.py` uruchomiony na wszystkich referencjach (z deklaracjami: Dz.U./CELEX/sygnatura/data/sąd/artykuł, cytaty dosłownie z raportu)
- [ ] Każdy link w raporcie ma werdykt `ZWERYFIKOWANE` (lub rozstrzygnięte `DO_OCENY`); żaden link nie pochodzi z cytowania `NIEROZSTRZYGNIETE`, `NIEZGODNE` ani `NIE_ISTNIEJE`
- [ ] Każdy cytat w cudzysłowie przypisany źródłu przeszedł porównanie dosłowne
- [ ] Sekcja Źródła zawiera **każdą** pozycję cytowaną w tekście
- [ ] Sekcja Źródła grupuje pozycje na: orzecznictwo / ustawodawstwo / doktryna
- [ ] Każda pozycja w sekcji Źródła ma oznaczenie jurysdykcji
- [ ] Niezweryfikowane referencje są jawnie oznaczone
- [ ] **Nie ma żadnego URL-a, który nie pochodzi ze zweryfikowanej odpowiedzi narzędzia**

Ostatnia pozycja jest **niezbywalna**. Naruszenie tej zasady kompromituje całą wiarygodność raportu i — w skrajnym przypadku — naraża pełnomocnika na konsekwencje zawodowe.
