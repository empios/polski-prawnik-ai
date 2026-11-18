---
name: analiza-fto
description: "Skill do analizy FTO (Freedom to Operate / Czystość Patentowa) w polskim i europejskim kontekście B2B. Używaj, gdy użytkownik chce sprawdzić czy nowy produkt narusza cudze patenty, ocenić ryzyko IP przed wprowadzeniem na rynek, zbudować strategię obronną z prior art, zmapować claimy na produkt, ocenić ryzyko zamiennika/aftermarketu, lub przygotować raport FTO dla zarządu albo działu prawnego. Triggeruje się na: '/analiza-fto', '/fto', 'freedom to operate', 'czystość patentowa', 'badanie patentowe', 'czy mogę wprowadzić ten produkt', 'czy narusza patent', 'patent clearance', 'zamiennik OEM', 'aftermarket patent', 'prior art', 'mapowanie claimów'. Triggeruje się też gdy użytkownik wrzuca specyfikację produktu (OEM, karta katalogowa, CAD) i pyta czy może go produkować lub sprzedawać. NIE używaj dla: analizy umów (/analiza-umow), wyszukiwania orzeczeń (/szukaj-orzeczen), analizy logicznej (/analiza-rozumowania), oceny patentowalności własnego wynalazku (to patentability assessment, nie FTO)."
---

# Analiza FTO — Freedom to Operate

## Czym jest FTO i czego ten skill NIE robi

FTO (Freedom to Operate, pol. analiza czystości patentowej) to ocena ryzyka, że wprowadzenie konkretnego produktu na konkretny rynek naruszy cudze prawa wyłączne — głównie patenty, ale też wzory przemysłowe, wzory użytkowe i znaki towarowe. FTO **nie** jest oceną zdolności patentowej własnego rozwiązania (patentability assessment), nie jest analizą ważności cudzego patentu (validity opinion) i nie zastępuje opinii rzecznika patentowego.

Wynik FTO to dokument doradczy. Nawet najlepsza analiza FTO nie eliminuje ryzyka — minimalizuje je, kwantyfikuje i daje podstawy do decyzji biznesowej. Skill ten generuje materiał, który następnie powinien zostać zweryfikowany przez rzecznika patentowego przed decyzją produkcyjną o wysokim ryzyku.

## ⛔ NAJWAŻNIEJSZA ZASADA: ZERO TOLERANCJI DLA HALUCYNACJI PATENTOWYCH

W kontekście FTO halucynacja modelu jest szczególnie groźna, ponieważ:
1. Wygenerowany "patent" z fikcyjnym numerem może doprowadzić do błędnej decyzji biznesowej (wstrzymanie produktu na podstawie nieistniejącego patentu, lub odwrotnie — pominięcie realnego ryzyka).
2. Numery patentów mają deterministyczną strukturę (np. `EP 1 234 567 B1`, `US 9,876,543 B2`, `PL 234 567`) — generowanie ich „z pamięci" jest fabrykowaniem dowodów prawnych.
3. Brak wyniku wyszukiwania jest poprawnym i ważnym wynikiem FTO. NIE wolno go „uzupełniać" sfabrykowanymi przykładami.

**Zasady operacyjne:**

- Każdy numer patentu w raporcie MUSI pochodzić z realnego zapytania do realnej bazy. Jeśli nie wykonano wyszukiwania, w raporcie zapisuje się: „Nie przeprowadzono wyszukiwania w bazie X w ramach tej analizy".
- Każde stwierdzenie typu „znaleziono N patentów" MUSI być opatrzone: nazwą bazy, query, datą wyszukiwania, URL-em wyników (jeżeli stabilny).
- Jeśli web_search/web_fetch nie zwróciło wyników lub baza jest niedostępna, raport zapisuje to wprost: „Bazę X przeszukano w dniu [data] zapytaniem [query] — zero trafień" lub „Baza X niedostępna z tego środowiska — wymaga ręcznej weryfikacji".
- Przykłady patentów z worked example w `references/` służą jako WZÓR formatowania, NIE jako rzeczywiste źródło. Nie wolno cytować ich jako znalezisk własnego wyszukiwania.
- Cytowane fragmenty claimów MUSZĄ być rzeczywistym tekstem z pobranego dokumentu patentowego (przez web_fetch). Parafrazowanie jest dozwolone, ale wymaga oznaczenia źródła.

Jeśli środowisko nie pozwala na realne wyszukiwanie (brak narzędzi sieciowych, ograniczenia domenowe), skill powinien WYRAŹNIE poinformować użytkownika: „Nie mogę wykonać wyszukiwań patentowych w tym środowisku — wygeneruję szablon FTO z pytaniami badawczymi, które trzeba odpowiedzieć ręcznie".

## Workflow — siedem kroków analizy FTO

### Krok 0 — Triage wstępny i ustalenie skali analizy

Zanim zaczniesz cokolwiek wyszukiwać, zadaj sobie pytanie: **jaki to typ produktu i jaka jest jego nowość**?

- **Produkt znormalizowany** (zgodny z DIN/ISO/EN, w produkcji od dekad, wiele równolegle działających producentów aftermarket): FTO jest względnie prosty, ryzyko IP zwykle niskie, główne ryzyko jest pozapatentowe (jakość, znaki towarowe, odpowiedzialność produktowa). Worked example w `references/example-elring-813052.md` to taki przypadek.
- **Produkt innowacyjny lub niszowy** (mało graczy, niedawno wprowadzony, znacząca przewaga techniczna): FTO wymaga głębokiego claim mappingu, sprawdzenia rodzin patentowych, weryfikacji statusu prawnego — to znacznie poważniejsza analiza.
- **Produkt z funkcjonalnością cyfrową** (oprogramowanie, AI, IoT, software-defined component): dodaj klasy IPC G06 i sprawdź patenty algorytmiczne oraz US patenty (w UE software-as-such nie jest patentowalne, ale CII — computer-implemented inventions — tak).

W raporcie zawsze ZAPISUJ wynik tego triage'u jako jawnie nazwany scenariusz, bo wpływa on na głębokość kolejnych kroków.

### Krok 1 — Identyfikacja i dekonstrukcja techniczna produktu

To krok, na którym Claude inwestuje **najwięcej czasu**. Słaba dekonstrukcja techniczna = słabe wyszukiwanie = bezwartościowy FTO.

**Co należy ustalić i zapisać:**

1. **Funkcja** — co produkt robi (jednym zdaniem, w formie czasownikowej).
2. **Forma** — geometria, wymiary, materiał, struktura. Każdy parametr z jednostką.
3. **Zasada działania** — jaki mechanizm fizyczny/chemiczny/elektroniczny realizuje funkcję. Tu pojawiają się słowa kluczowe do wyszukiwania.
4. **Interfejsy** — z czym produkt się łączy, jak jest mocowany, jakie sygnały/medium przepływa.
5. **Normy** — które normy techniczne produkt spełnia (DIN, ISO, EN, IEC, ASTM). Normy = prior art w domenie publicznej.
6. **Cross-referencje OEM** — wszystkie numery katalogowe producentów pojazdów/urządzeń. Pozwalają zidentyfikować historyczne źródła.
7. **Cechy "nowe"** — czy produkt zawiera jakikolwiek element wykraczający poza normę: powłokę, dodatkową warstwę, niestandardowy materiał, sensor, kod, geometrię. **To są strefy ryzyka.**

Jeżeli użytkownik dał URL produktu (np. iparts.pl, autodoc.pl, ceneo.pl) — **użyj `web_fetch` do pobrania strony i wyciągnięcia danych**. Jeżeli dał numer OEM, sprawdź u producenta lub w katalogu aftermarketu. Jeżeli dał plik PDF/CAD — odczytaj go skillem pdf-reading.

**Zapisz w raporcie jako "Punkt wyjścia: co wiemy o produkcie zanim zaczniemy"** — to bardzo ważne, bo dalsza analiza buduje na tej deklaracji.

### Krok 2 — Określenie jurysdykcji i rynków docelowych

Patent jest prawem terytorialnym. Patent EP nie chroni w USA, patent US nie chroni w UE, patent niemiecki ważny tylko w Niemczech (nawet jako część EP, jeśli walidowany tylko tam).

**Zapytaj użytkownika** (jeśli nie powiedział): gdzie produkt będzie sprzedawany. Domyślnie dla użytkowników z Polski/Fischer Automotive zakładaj minimum:
- Polska (UPRP)
- UE (EPO przez Espacenet)
- Niemcy (DPMA przez DEPATISnet — szczególnie ważne dla automotive)
- WIPO PCT (zgłoszenia międzynarodowe)

Rozszerzaj o UK (IPO), USA (USPTO), Japonia (JPO), Korea (KIPRIS), Chiny (CNIPA przez Espacenet) tylko jeśli klient eksportuje do tych rynków.

**Uwaga praktyczna:** „eksportujemy do UE" oznacza w praktyce konieczność sprawdzenia EPO + każdego rynku, gdzie patent EP mógł zostać walidowany. Espacenet pokazuje walidacje przez tzw. „patent family" i „legal events" — sprawdzaj te zakładki.

### Krok 3 — Dobór klas patentowych (IPC/CPC)

Wyszukiwanie wyłącznie po słowach kluczowych jest niewystarczające, ponieważ:
- Patenty są często celowo pisane „dziwnym" językiem, żeby ukryć zakres
- Patent procesowy używa innego słownictwa niż produktowy
- Tłumaczenia patentów (de/fr/jp) używają różnych terminów

Dlatego **musisz** wybrać 3–6 klas IPC/CPC, które obejmują domenę techniczną produktu. Pełna mapa klas pod typowe domeny → patrz `references/ipc-cpc-classes.md`.

Najczęstsze klasy w portfelu Fischer Automotive (motoryzacja, części zamienne, mechanika):
- `F01–F04` — silniki, pompy, turbiny
- `F16` — części maszyn (łożyska, uszczelnienia, sprzęgła, hamulce)
- `B21–B23` — obróbka metali, tłoczenie, walcowanie
- `C22` — stopy metali
- `B62D` — pojazdy mechaniczne (nadwozia, układy kierownicze)

W przypadku wątpliwości użyj wyszukiwarki klas: https://www.wipo.int/classifications/ipc/ipcpub lub https://worldwide.espacenet.com/patent/cpc-browser

### Krok 4 — Wyszukiwanie patentów: strategia wielobazowa

To krok, w którym używasz `web_search` i `web_fetch` w sposób systematyczny. Pełna lista baz, ich URL-i, składni zapytań i limitów → patrz `references/databases.md`.

**Minimalny zestaw baz dla rynku europejskiego:**

1. **Espacenet (EPO)** — `https://worldwide.espacenet.com/` — globalny katalog, rodziny patentowe, status prawny
2. **DEPATISnet (DPMA)** — `https://depatisnet.dpma.de/` — wszystko niemieckie, pełen tekst DE
3. **Google Patents** — `https://patents.google.com/` — fulltext z USPTO/EPO/DPMA/JPO, najlepsza wyszukiwarka semantyczna
4. **WIPO PATENTSCOPE** — `https://patentscope.wipo.int/` — zgłoszenia PCT, wielojęzyczność
5. **UPRP e-Wyszukiwarka** — `https://ewyszukiwarka.pue.uprp.gov.pl/` — polskie patenty i wzory użytkowe

**Strategia wyszukiwania (per baza):**

Wyszukuj 3-warstwowo:
- **Warstwa 1 — keyword:** angielskie i niemieckie słowa kluczowe (oryginalny język patentu w EU), 2–3 zapytania
- **Warstwa 2 — classification:** wybrane klasy IPC/CPC (z Kroku 3), zawęź do ostatnich 25 lat (typowa długość ochrony to 20 lat + przedłużenia SPC)
- **Warstwa 3 — assignee/applicant:** nazwy znanych graczy w branży (np. ElringKlinger, Victor Reinz, Goetze dla uszczelnień samochodowych)

**Dokumentuj każde zapytanie** w pliku roboczym `searches.json` zawierającym: base, query, date, hits_count, url_to_results. To trafi do raportu jako Aneks A.

**Sygnalizacja braku dostępu:** jeśli `web_search` nie zwraca wyników dla danej bazy, NIE zmyślaj patentów. Zapisz: "Espacenet niedostępny z tego środowiska — wymaga ręcznej weryfikacji rzecznikiem patentowym".

### Krok 5 — Analiza znalezionych patentów: claim mapping

Najtrudniejszy i najbardziej czasochłonny krok. Dla każdego potencjalnie kolizyjnego patentu (max. top 10–20 z wyszukiwania) wykonaj **claim mapping**.

**Zasada all-elements rule:**
Niezależny claim (independent claim) wymienia elementy A, B, C, D. Twój produkt narusza ten claim WYŁĄCZNIE WTEDY, gdy realizuje WSZYSTKIE elementy A, B, C, D. Jeśli choćby jeden element brakuje — nie ma naruszenia.

**Procedura per patent:**

1. `web_fetch` dokumentu patentowego (preferuj Espacenet lub Google Patents — mają stabilne URL-e)
2. Wyciągnij **niezależne claimy** (zwykle Claim 1, czasem 11, 21, ...; zależne claimy są węższe od niezależnych)
3. Rozłóż każdy niezależny claim na elementy konstytutywne (numerowana lista a, b, c, ...)
4. Dla każdego elementu zaznacz: czy nasz produkt go realizuje (TAK / NIE / NIEPEWNE / IRRELEVANT)
5. Wniosek: jeśli choć jeden element = NIE — patent nie jest naruszany. Jeśli wszystkie = TAK lub NIEPEWNE — strefa ryzyka, eskaluj.

**Zapisz w raporcie tabelę claim-element vs. produkt** dla każdego patentu o znaczącym ryzyku. To jest „dowód roboczy" analizy.

**Specjalne kategorie ryzyka** — patrz `references/risk-scenarios.md`:
- Scenariusz A: patent na geometrię/kształt
- Scenariusz B: patent na materiał/kompozycję
- Scenariusz C: patent na powłokę lub obróbkę powierzchni
- Scenariusz D: patent na proces produkcji
- Scenariusz E: wzór przemysłowy lub użytkowy
- Scenariusz F: znak towarowy (osobna kategoria, ale FTO powinien jej dotknąć)

### Krok 6 — Weryfikacja stanu techniki jako tarczy defensywnej

Prior art to nie tylko narzędzie do unieważniania cudzych patentów — to także **tarcza obronna** w razie sporu. Jeśli możesz wykazać, że identyczne rozwiązanie istniało przed datą zgłoszenia patentu kolizyjnego, masz fundamentalny argument w obronie.

**Co zbierać do dokumentacji obronnej:**

1. **Normy techniczne** (DIN, ISO, EN, ASTM) z datami publikacji wersji historycznych — to publicznie dostępna domena techniczna
2. **Katalogi producentów aftermarket** z lat 70–90 (Elring, Goetze, Victor Reinz, Corteco, Ajusa) — często dostępne w bibliotekach przemysłowych lub archiwach
3. **Wygasłe patenty** w tej samej domenie (Espacenet pokazuje status "lapsed" / "expired") — patent wygasły 20 lat temu = domena publiczna
4. **Publikacje naukowe i techniczne** — Lens.org łączy patenty z literaturą naukową
5. **Wcześniejsze ujawnienia własne** (np. udział w targach, publikacje firmowe, instrukcje obsługi) — ważne jeśli klient sam wprowadzał produkt wcześniej

W raporcie sekcja **„Prior Art — tarcza defensywna"** to nie jest dodatek — to równoprawna część analizy ryzyka.

### Krok 7 — Ocena ryzyka i wnioski

Na koniec konsolidujesz wszystko w skwantyfikowanej ocenie ryzyka. Stosuj **trzystopniową skalę** dla każdej kategorii ryzyka:

- **Niskie** — produkt jest w domenie publicznej, claim mapping nie wykazał konfliktów, prior art mocny
- **Umiarkowane** — znaleziono potencjalnie kolizyjne patenty, ale claim mapping pokazuje brak co najmniej jednego elementu, lub patenty są bliskie wygaśnięcia, lub są kwestionowalne pod względem ważności
- **Wysokie** — istnieje co najmniej jeden aktywny patent, którego niezależne claimy są realizowane przez produkt w pełni; lub stan prawny niejasny i wymaga weryfikacji rzecznikiem patentowym

**Kategorie ryzyka do oceny:**

1. Patent użytkowy/wynalazczy
2. Wzór przemysłowy (EUIPO + krajowe)
3. Wzór użytkowy (DE Gebrauchsmuster, PL wzór użytkowy)
4. Znak towarowy (EUIPO + krajowe)
5. **Ryzyko pozapatentowe** — odpowiedzialność produktowa, zgodność z normami, ryzyko regulatoryjne (TARIC, REACH, CE) — to często NAJWIĘKSZE realne ryzyko, większe niż patentowe

**Operacyjne rekomendacje** — co konkretnie zrobić przed wprowadzeniem produktu:

- Dokumentacja zgodności z normami
- Prawidłowe oznakowanie OEM jako cross-reference, nie jako oznaczenie pochodzenia
- Weryfikacja dostawcy (cła antydumpingowe, embargo, REACH)
- Ewentualnie: opinia rzecznika patentowego dla obszarów wysokiego ryzyka

## Generowanie raportu DOCX

Po zakończeniu analizy wygeneruj raport DOCX, używając szablonu z `references/report-template.md`. Strukturę raportu odzwierciedlają następujące sekcje (zachowaj kolejność):

1. **Strona tytułowa** — produkt, klient, data, autor (Claude + ewentualnie nazwisko zlecającego), klauzula zastrzeżenia
2. **Streszczenie wykonawcze (Executive Summary)** — pół strony, główne wnioski i rekomendacje
3. **Punkt wyjścia: co wiemy o produkcie** — fakty wejściowe (z Kroku 1)
4. **Kroki 1–7** — w numerowanych sekcjach
5. **Macierz ryzyka** — tabela z kategoriami ryzyka i ocenami
6. **Rekomendacje operacyjne** — co konkretnie zrobić przed wprowadzeniem produktu
7. **Aneks A: Log wyszukiwań** — wszystkie zapytania, daty, bazy, liczby trafień
8. **Aneks B: Stan techniki** — lista dokumentów prior art (normy, katalogi, wygasłe patenty)
9. **Aneks C: Claim mapping (jeśli wykonano)** — tabele dla każdego analizowanego patentu
10. **Klauzula zastrzeżenia (Disclaimer)** — że to nie zastępuje opinii rzecznika patentowego

Wygeneruj raport poprzez wywołanie `scripts/generate_fto_report.py` z plikiem JSON zawierającym wszystkie zebrane dane. Skrypt zapisuje raport w `/mnt/user-data/outputs/`.

## Sygnał honesty: jak komunikować ograniczenia

Po wygenerowaniu raportu **zawsze** poinformuj użytkownika, jakie ograniczenia ma ta analiza:

- Jakie bazy zostały realnie przeszukane, a jakie nie (i dlaczego)
- Czy claim mapping został wykonany pełnotekstowo, czy tylko na podstawie tytułu/abstraktu
- Czy status prawny patentów został zweryfikowany aktualnie, czy tylko na podstawie daty zgłoszenia
- Czy potrzebna jest weryfikacja przez rzecznika patentowego dla obszarów wysokiego ryzyka

Ta końcowa nota jest częścią profesjonalnego standardu FTO. Klient musi wiedzieć, co model zrobił, a czego nie zrobił.

## Pliki referencyjne

Przed rozpoczęciem analizy przeczytaj minimum:
- `references/databases.md` — pełna lista baz patentowych z URL-ami i składnią
- `references/ipc-cpc-classes.md` — mapa klas IPC/CPC pod domeny techniczne
- `references/risk-scenarios.md` — 6 scenariuszy ryzyka A–F
- `references/report-template.md` — szkielet raportu DOCX
- `references/example-elring-813052.md` — pełny worked example (uszczelka Elring/BMW) jako wzór formatowania

Skrypt:
- `scripts/generate_fto_report.py` — generator DOCX raportu
