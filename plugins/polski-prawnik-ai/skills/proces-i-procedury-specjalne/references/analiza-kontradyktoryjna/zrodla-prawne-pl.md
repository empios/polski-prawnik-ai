# Mapa Polskich i Unijnych Źródeł Prawnych

> Praktyczny katalog baz prawnych, z których pochodzą weryfikowalne URL-e do cytowania. Dla każdego źródła: zakres merytoryczny, wzorzec URL, strategie wyszukiwania, ograniczenia.

> **Złota zasada powtórzona:** URL-e nigdy nie są konstruowane „z głowy". Zawsze pochodzą z odpowiedzi narzędzia (`web_search`, `web_fetch`) lub z dedykowanego skilla (`/szukaj-orzeczen`, `/saos-search`).

---

## Spis treści

1. ISAP — Internetowy System Aktów Prawnych
2. SAOS — System Analizy Orzeczeń Sądowych
3. orzeczenia.nsa.gov.pl — baza sądów administracyjnych
4. Trybunał Konstytucyjny — baza wyroków TK
5. EUR-Lex — prawo Unii Europejskiej
6. CURIA — baza orzeczeń TSUE
7. HUDOC — baza orzeczeń ETPC
8. Inne źródła pomocnicze
9. Strategia wyszukiwania w przypadku trudności
10. Cheat-sheet zapytań

---

## 1. ISAP — Internetowy System Aktów Prawnych

### Przegląd
**Adres:** https://isap.sejm.gov.pl/

**Operator:** Kancelaria Sejmu RP

**Zakres:** Pełna baza polskich aktów prawnych (kodeksy, ustawy, rozporządzenia, umowy międzynarodowe, akty resortowe). **Oficjalne źródło** treści ustaw — każde cytowanie polskiego przepisu powinno odsyłać do ISAP.

**Charakter:** publiczny, bezpłatny, bez konieczności logowania.

### Wzorzec URL

| Typ linku | Wzorzec | Przykład |
|-----------|---------|----------|
| Strona aktu (DocDetails) | `https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU{rok_pozycja}` | `https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093` (k.c.) |
| Tekst aktu (PDF) | `https://isap.sejm.gov.pl/isap.nsf/download.xsp/WDU{rok_pozycja}/{...}/D{...}.pdf` | (z poziomu strony DocDetails) |

**Identyfikator WDU:** wynika z numeru Dziennika Ustaw, nie z numeru artykułu. Np. Dz.U. 1964 nr 16 poz. 93 → `WDU19640160093`.

**Identyfikator MP:** dla Monitora Polskiego — `WMP...`.

### Najczęściej cytowane akty (do szybkiego użycia)

| Akt | Wpis w Dz.U. | URL strony aktu |
|-----|--------------|-----------------|
| Konstytucja RP | Dz.U. 1997 nr 78 poz. 483 | `WDU19970780483` |
| Kodeks cywilny | Dz.U. 1964 nr 16 poz. 93 | `WDU19640160093` |
| Kodeks postępowania cywilnego | Dz.U. 1964 nr 43 poz. 296 | `WDU19640430296` |
| Kodeks karny | Dz.U. 1997 nr 88 poz. 553 | `WDU19970880553` |
| Kodeks postępowania karnego | Dz.U. 1997 nr 89 poz. 555 | `WDU19970890555` |
| Kodeks postępowania administracyjnego | Dz.U. 1960 nr 30 poz. 168 | `WDU19600300168` |
| PPSA | Dz.U. 2002 nr 153 poz. 1270 | `WDU20021531270` |
| Kodeks pracy | Dz.U. 1974 nr 24 poz. 141 | `WDU19740240141` |
| Kodeks spółek handlowych | Dz.U. 2000 nr 94 poz. 1037 | `WDU20000941037` |
| Kodeks rodzinny i opiekuńczy | Dz.U. 1964 nr 9 poz. 59 | `WDU19640090059` |

**Uwaga:** powyższa tabela ma charakter **referencyjny do wstępnej weryfikacji**. Nawet dla tych powszechnie znanych aktów **wykonaj** `web_search` lub `web_fetch` przed osadzeniem URL-a w raporcie. Wpisy w Dz.U. mogą się zmieniać (tekst jednolity), a numery pozycji ewoluują w czasie.

### Strategie wyszukiwania

**Zapytanie web_search dla aktu, którego pozycji w Dz.U. nie znasz:**
```
"ustawa Kodeks cywilny site:isap.sejm.gov.pl"
"Prawo zamówień publicznych ustawa site:isap.sejm.gov.pl"
"ustawa o ochronie konkurencji i konsumentów site:isap.sejm.gov.pl"
```

**Zapytanie web_search dla aktu znanego z pozycji w Dz.U.:**
```
"Dz.U. 2024 poz. 412 site:isap.sejm.gov.pl"
```

### Weryfikacja treści: API ELI, nie front ISAP
Front `isap.sejm.gov.pl` stoi za WAF-em Imperva Incapsula — kod odpowiedzi zależy od WAF-a, nie od aktu (zmyślony `WDU20259999999` potrafi dostać 200). Treść i metadane aktu daje API Sejmu: `https://api.sejm.gov.pl/eli/acts/DU/{rok}/{poz}` (404 = pozycja nie istnieje), tekst ujednolicony: `…/text/U/{plik}.pdf`, tekst ogłoszony: `…/text.html`. Uwaga: `text.html` aktu bazowego to brzmienie **pierwotne** (dla k.c. — z 1964 r.), nie obowiązujące. Robi to za Ciebie `scripts/walidacja_cytowan.py`.

### Ograniczenia
- Linki ISAP wskazują na **akt jako całość**, nie na konkretny artykuł. Czytelnik musi sam odnaleźć artykuł w tekście. Mimo to link do ISAP jest standardem akceptowanym w polskim środowisku prawniczym.
- Wyszukiwarka ISAP czasem zwraca redakcje archiwalne. Zawsze sprawdź, czy pobrany URL prowadzi do **aktualnej** wersji aktu (lub wersji obowiązującej w istotnym dla sprawy momencie).

---

## 2. SAOS — System Analizy Orzeczeń Sądowych

### Przegląd
**Adres:** https://www.saos.org.pl/

**API:** https://www.saos.org.pl/api/ (publiczne, bez autoryzacji)

**Operator:** Fundacja ePaństwo

**Zakres:** Agregator orzeczeń ze wszystkich polskich sądów: powszechnych (rejonowe, okręgowe, apelacyjne), Sądu Najwyższego, sądów administracyjnych (NSA, WSA), Trybunału Konstytucyjnego, Krajowej Izby Odwoławczej. **Główne źródło** dla orzecznictwa SN, sądów powszechnych, TK, KIO.

**Charakter:** publiczny, bezpłatny.

### Wzorzec URL

| Typ linku | Wzorzec | Przykład |
|-----------|---------|----------|
| Strona orzeczenia | `https://www.saos.org.pl/judgments/{id}` | `https://www.saos.org.pl/judgments/123456` |
| API — pojedyncze orzeczenie | `https://www.saos.org.pl/api/judgments/{id}` | (zwraca JSON) |
| API — wyszukiwanie | `https://www.saos.org.pl/api/search/judgments` | (parametry: `phrase`, `keywords`, `signature`, `dateFrom`, `dateTo`...) |

**Identyfikator wewnętrzny:** numeryczny ID nadawany przez SAOS, niezależny od sygnatury sądowej. **Nie da się** wyprowadzić z sygnatury — trzeba pobrać przez wyszukiwanie lub API.

### Strategie wyszukiwania

**Bezpośrednio przez skill `saos-search` (preferowane, jeżeli sygnatura znana):**
```
/saos-search "III CZP 21/20"
/saos "I CSK 234/17"
```

**Przez web_search (gdy skill niedostępny):**
```
"III CZP 21/20 site:saos.org.pl"
"sygnatura I CSK 234/17 SAOS uchwała"
```

**Przez API (programatically):**
```python
import requests
r = requests.get(
    "https://www.saos.org.pl/api/search/judgments",
    params={"phrase": "swoboda umów", "judgmentTypes": "SENTENCE", "pageSize": 10}
)
```

### Pokrycie

| Rodzaj sądu | Pokrycie SAOS |
|-------------|---------------|
| Sąd Najwyższy | Bardzo wysokie — większość uchwał i wyroków publikowanych |
| Trybunał Konstytucyjny | Wysokie |
| Sądy apelacyjne | Wysokie (większość spraw publikowanych) |
| Sądy okręgowe | Średnie (selektywne publikacje) |
| Sądy rejonowe | Niskie |
| Krajowa Izba Odwoławcza (KIO) | Wysokie |
| NSA, WSA | Pokrywają się z orzeczeniami.nsa.gov.pl, ale często **lepiej** szukać bezpośrednio na orzeczeniach.nsa.gov.pl |

### Ograniczenia
- Przy przeciążeniu SAOS zwraca stronę **„Przerwa techniczna” z kodem 200** dla dowolnego adresu (także API). Kod 200 z SAOS nie potwierdza niczego — liczy się JSON z polem `data` (walidator traktuje inną odpowiedź jako `NIEROZSTRZYGNIETE`)
- API SAOS może zwracać `null` zamiast pustej tablicy w niektórych polach — używaj `|| []` lub `|| {}` w JS przy parsowaniu (znana cecha API)
- Tryb `--mode keywords` w API dopasowuje tylko **redakcyjne tagi** (haseł), **nie** treść pełnotekstową. Dla wyszukiwania konkretnych przepisów (np. *„art. 471 k.c."*) używaj **pełnotekstowego** wyszukiwania w cudzysłowach
- Domena `saos.org.pl` musi być w `allowed_domains` środowiska (jest)

---

## 3. orzeczenia.nsa.gov.pl — baza sądów administracyjnych

### Przegląd
**Adres:** https://orzeczenia.nsa.gov.pl/

**Operator:** Naczelny Sąd Administracyjny (oficjalna baza sądownictwa administracyjnego)

**Zakres:** **Wszystkie** orzeczenia NSA i 16 wojewódzkich sądów administracyjnych (WSA). Ponad 427 000 orzeczeń. **Najlepsze** źródło dla orzecznictwa administracyjnego.

**Charakter:** publiczny, bezpłatny.

### Wzorzec URL

| Typ linku | Wzorzec | Przykład |
|-----------|---------|----------|
| Strona orzeczenia | `https://orzeczenia.nsa.gov.pl/doc/{hash}` | `https://orzeczenia.nsa.gov.pl/doc/A8B9C0D1E2F3` |
| Strona wyszukiwarki | `https://orzeczenia.nsa.gov.pl/cbo/search` | (formularz) |

**Identyfikator hash:** alfanumeryczny, generowany dla każdego dokumentu. Nie da się wyprowadzić z sygnatury.

### Strategie wyszukiwania

**Bezpośrednio przez skill `szukaj-orzeczen --source nsa`:**
```
/szukaj-orzeczen "decyzja administracyjna" --source nsa
```

**Przez web_search:**
```
"II FSK 542/19 site:orzeczenia.nsa.gov.pl"
"sygnatura III SA/Wa 1234/22"
```

### Specyfika sygnatur

Sądy administracyjne stosują charakterystyczne sygnatury, które same wskazują rodzaj sprawy:

| Wzorzec | Znaczenie |
|---------|-----------|
| `I OSK ...`, `II OSK ...` | NSA, izba ogólnoadministracyjna |
| `I FSK ...`, `II FSK ...` | NSA, izba finansowa (sprawy podatkowe) |
| `I GSK ...`, `II GSK ...` | NSA, izba gospodarcza |
| `III SA/Wa ...` | WSA w Warszawie |
| `I SA/Kr ...` | WSA w Krakowie (izba SA — sprawy administracyjne) |
| `III SA/Po ...` | WSA w Poznaniu |

Pełen katalog wydziałów: https://orzeczenia.nsa.gov.pl/

### Ograniczenia
- Wyszukiwarka pełnotekstowa działa, ale strategia wyszukiwania zoptymalizowana pod sygnatury. Dla wyszukiwań tematycznych skill `/szukaj-orzeczen --source nsa` daje lepsze rezultaty
- Domena `orzeczenia.nsa.gov.pl` jest w `allowed_domains`

---

## 4. Trybunał Konstytucyjny — baza wyroków TK

### Przegląd
**Adres podstawowy:** https://trybunal.gov.pl/

**Zakres:** Wyroki, postanowienia i orzeczenia Trybunału Konstytucyjnego.

### Strategie wyszukiwania

**Wyroki TK są zazwyczaj w SAOS** — sprawdź najpierw tam:
```
/saos-search "K 50/13"
```

**Bezpośrednio na stronie TK:**
```
"K 50/13 site:trybunal.gov.pl"
```

### Specyfika sygnatur TK

| Wzorzec | Rodzaj sprawy |
|---------|---------------|
| `K ...` | Kontrola konstytucyjności na wniosek |
| `P ...` | Pytanie prawne sądu |
| `SK ...` | Skarga konstytucyjna |
| `Pp ...` | Spór kompetencyjny |
| `Tw ...` | Postępowanie tymczasowe |

---

## 5. EUR-Lex — prawo Unii Europejskiej

### Przegląd
**Adres:** https://eur-lex.europa.eu/

**Operator:** Urząd Publikacji UE

**Zakres:** **Pełna** baza prawa UE — traktaty, rozporządzenia, dyrektywy, decyzje, orzeczenia TSUE, opinie Rzecznika Generalnego, zalecenia.

**Wersje językowe:** wszystkie języki urzędowe UE, w tym polski.

### Wzorzec URL

| Typ linku | Wzorzec | Przykład |
|-----------|---------|----------|
| Akt prawny (PL) | `https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:{celex_id}` | `https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32016R0679` (RODO) |
| Akt prawny (zawsze pierwsza wersja) | `https://eur-lex.europa.eu/eli/reg/2016/679/oj` | (alternatywny format ELI) |

**Identyfikator CELEX:** strukturalny kod identyfikacyjny (np. `32016R0679` = sektor 3, rok 2016, typ R = rozporządzenie, numer 0679). **Nie da się** zgadnąć — pobieraj z `web_search`.

### Najczęściej cytowane akty UE (CELEX dla orientacji)

| Akt | CELEX | Krótko |
|-----|-------|--------|
| Traktat o UE (TUE) | `12012M/TXT` | wersja skonsolidowana |
| Traktat o funkcjonowaniu UE (TFUE) | `12012E/TXT` | wersja skonsolidowana |
| Karta Praw Podstawowych UE | `12012P/TXT` | |
| Rozporządzenie Bruksela I bis (1215/2012) | `32012R1215` | jurysdykcja w sprawach cywilnych |
| Rozporządzenie Rzym I (593/2008) | `32008R0593` | prawo właściwe — zobowiązania umowne |
| Rozporządzenie Rzym II (864/2007) | `32007R0864` | prawo właściwe — zobowiązania pozaumowne |
| RODO (679/2016) | `32016R0679` | ochrona danych |
| Dyrektywa 93/13/EWG | `31993L0013` | klauzule abuzywne w umowach konsumenckich |
| Dyrektywa 2019/771 | `32019L0771` | sprzedaż konsumencka |

**Tabela referencyjna — i tak wykonaj `web_search` przed osadzeniem URL-a w raporcie.**

### Strategie wyszukiwania

**Zapytanie web_search:**
```
"Rozporządzenie 2016/679 RODO site:eur-lex.europa.eu"
"Bruksela I bis 1215/2012 site:eur-lex.europa.eu"
"dyrektywa 93/13/EWG klauzule abuzywne site:eur-lex.europa.eu"
"CELEX 32016R0679"
```

### Weryfikacja treści: CELLAR, nie front EUR-Lex
Front `eur-lex.europa.eu` odpowiada automatom 202 z pustą treścią (challenge WAF-a) — także dla prawdziwego RODO. Treść daje CELLAR: `https://publications.europa.eu/resource/celex/{CELEX}` z nagłówkami `Accept: application/xhtml+xml` (dla starszych aktów `text/html` albo `application/pdf`) i `Accept-Language: pol`; 404 „Resource … not found” = CELEX nie istnieje. Do raportu nadal linkuj EUR-Lex (`url_do_raportu` z walidatora).

### Ograniczenia
- Wersja językowa (`/PL/`, `/EN/`, `/DE/`) — zawsze cytuj polską wersję dla raportu w języku polskim
- Akty często mają wiele wersji (oryginalna, skonsolidowana). Cytuj **wersję skonsolidowaną** (najnowszą) dla bieżących argumentacji, **wersję obowiązującą w momencie zdarzenia** dla argumentacji o zdarzeniach przeszłych

---

## 6. CURIA — baza orzeczeń TSUE

### Przegląd
**Adres:** https://curia.europa.eu/

**Zakres:** Orzeczenia Trybunału Sprawiedliwości UE i Sądu (General Court): wyroki, postanowienia, opinie Rzecznika Generalnego.

### Wzorzec URL

| Typ linku | Wzorzec |
|-----------|---------|
| Strona sprawy | `https://curia.europa.eu/juris/document/document.jsf?text=&docid={N}&...&lang=PL` |
| Format ECLI | `https://curia.europa.eu/juris/document/document.jsf?docid={N}` |

**Alternatywnie:** wiele orzeczeń TSUE jest dostępnych również na **EUR-Lex** — często wygodniej.

### Identyfikator ECLI

Każde orzeczenie TSUE ma identyfikator ECLI w formacie `ECLI:EU:C:YYYY:NNN` (Trybunał) lub `ECLI:EU:T:YYYY:NNN` (Sąd).

Przykład:
- Sprawa C-415/93 Bosman → `ECLI:EU:C:1995:463`
- Sprawa C-311/18 Schrems II → `ECLI:EU:C:2020:559`

### Strategie wyszukiwania

```
"C-415/93 Bosman site:curia.europa.eu"
"C-415/93 Bosman site:eur-lex.europa.eu"
"ECLI:EU:C:2020:559 Schrems II"
```

---

## 7. HUDOC — baza orzeczeń ETPC

### Przegląd
**Adres:** https://hudoc.echr.coe.int/

**Operator:** Europejski Trybunał Praw Człowieka

**Zakres:** Wszystkie wyroki, postanowienia i decyzje ETPC.

### Wzorzec URL

```
https://hudoc.echr.coe.int/eng?i=001-{numer}
```

### Strategie wyszukiwania

```
"Application no. 12345/89 ETPC site:hudoc.echr.coe.int"
"Hatton v. United Kingdom hudoc"
```

### Wersje językowe
HUDOC zawiera wyroki w językach urzędowych ETPC (angielskim i francuskim). Polskie tłumaczenia części wyroków dostępne na stronach Ministerstwa Sprawiedliwości.

---

## 8. Inne źródła pomocnicze

### Krajowy Rejestr Sądowy (KRS)

**Adres:** https://wyszukiwarka-krs.ms.gov.pl/

**Zastosowanie:** weryfikacja istnienia, formy prawnej, organów reprezentacji podmiotu wskazanego jako strona postępowania. Przydatne dla ataku na **legitymację bierną**.

### Centralna Ewidencja i Informacja o Działalności Gospodarczej (CEIDG)

**Adres:** https://prod.ceidg.gov.pl/

**Zastosowanie:** weryfikacja przedsiębiorców osób fizycznych.

### Geoportal i KW Online

**Adresy:** https://geoportal.gov.pl/, https://przegladarka-ekw.ms.gov.pl/

**Zastosowanie:** sprawy nieruchomościowe — weryfikacja stanu prawnego.

### Rządowe Centrum Legislacji

**Adres:** https://www.rcl.gov.pl/

**Zastosowanie:** projekty ustaw w toku, uzasadnienia projektów. Wartościowe przy argumentacji *ratio legis* — pokazanie, jak ustawodawca rozumiał przepis w trakcie prac legislacyjnych.

### Komentarze online (Lex, Legalis, C.H. Beck)

**Charakter:** komercyjne, dostępne za subskrypcją. Linki nie zawsze działają dla niezalogowanych użytkowników.

**Strategia:** jeżeli pełnomocnik ma dostęp — link do Lex/Legalis. Jeżeli nie — cytowanie w czystym tekście z odniesieniem do tytułu komentarza.

---

## 9. Strategia wyszukiwania w przypadku trudności

Kiedy `web_search` zwraca nieprzydatne wyniki, zastosuj sekwencję:

### Krok 1: Zawęź do konkretnej domeny
```
[zapytanie] site:saos.org.pl
[zapytanie] site:isap.sejm.gov.pl
[zapytanie] site:eur-lex.europa.eu
```

### Krok 2: Spróbuj cudzysłowów dla precyzyjnego dopasowania
```
"III CZP 21/20"
"art. 471 k.c."
"ECLI:EU:C:2020:559"
```

### Krok 3: Spróbuj alternatywnych formatów sygnatury
```
"III CZP 21/20"
"III CZP 21 / 20"
"III CZP 21/2020"
"sygnatura III CZP 21/20"
"uchwała 7 sędziów III CZP 21/20"
```

### Krok 4: Wyszukaj poprzez tezę, jeżeli sygnatura zawodzi
Czasem dokument znajduje się szybciej przez frazę z tezy niż przez sygnaturę:
```
"swoboda umów uchwała 7 sędziów wrzesień 2020 SAOS"
```

### Krok 5: Web_fetch wyszukiwarki bazy
Jeżeli wszystko zawiedzie, pobierz stronę wyszukiwarki bazy (np. SAOS, EUR-Lex) i przeanalizuj wyniki:
```
web_fetch("https://www.saos.org.pl/search?phrase=III+CZP+21%2F20")
```

### Krok 6: Jeżeli weryfikacja zawiodła
Zacytuj w czystym tekście, oznacz w sekcji Źródła jako *„(referencja niezweryfikowana)"*. Patrz `standardy-cytowan.md` § 9.

---

## 10. Cheat-sheet zapytań do najczęstszych operacji

### Akt prawny polski

```
[nazwa aktu] site:isap.sejm.gov.pl
"Dz.U. [rok] poz. [numer] site:isap.sejm.gov.pl"
```

### Wyrok / uchwała SN

```
"[sygnatura np. III CZP 21/20] site:saos.org.pl"
[sygnatura] uchwała SN site:saos.org.pl
```

### Orzeczenie NSA / WSA

```
"[sygnatura np. II FSK 542/19] site:orzeczenia.nsa.gov.pl"
```

### Wyrok TSUE

```
"C-[numer]/[rok] [nazwa sprawy] site:eur-lex.europa.eu"
"ECLI:EU:C:[rok]:[numer]"
```

### Akt UE

```
"Rozporządzenie [numer]/[rok] site:eur-lex.europa.eu"
"CELEX [identyfikator] site:eur-lex.europa.eu"
```

### Doktryna

```
"[autor] [tytuł]"
"komentarz do art. [X] k.c. [autor]"
```

---

## 11. Tabela podsumowująca priorytetów źródeł

| Typ dokumentu | Pierwszy wybór | Drugi wybór | Trzeci wybór |
|---------------|----------------|-------------|--------------|
| Polski akt prawny | ISAP | RCL | OpenSejm |
| Polskie orzeczenie SN | SAOS | strona SN | LEX/Legalis (subskrypcja) |
| Orzeczenie sądu powszechnego | SAOS | strona sądu | LEX/Legalis |
| Orzeczenie TK | SAOS | trybunal.gov.pl | LEX/Legalis |
| Orzeczenie KIO | SAOS | UZP | LEX/Legalis |
| Orzeczenie NSA/WSA | orzeczenia.nsa.gov.pl | SAOS | LEX/Legalis |
| Akt prawa UE | EUR-Lex | (jedyne wiarygodne źródło) | — |
| Orzeczenie TSUE | EUR-Lex | CURIA | komentarze |
| Orzeczenie ETPC | HUDOC | wersje polskie MS | komentarze |
| Doktryna | autoryzowane wydania | repozytoria akademickie | google scholar |

**Priorytet pierwszego wyboru** odzwierciedla nie tylko jakość źródła, ale również stabilność URL-a — linki do ISAP, SAOS i EUR-Lex są stabilne w czasie.
