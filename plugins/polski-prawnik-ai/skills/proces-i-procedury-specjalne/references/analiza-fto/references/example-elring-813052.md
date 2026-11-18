# Worked Example — Analiza FTO dla uszczelki Elring 813.052 / BMW 11 13 7 546 275

## ⚠️ UWAGA — DO JAKIEGO CELU SŁUŻY TEN DOKUMENT

Ten plik jest **wzorem formatowania i tonu** dla Claude'a, który będzie generować raporty FTO. Pokazuje, jak powinna wyglądać struktura, jak prowadzić argumentację, jakim językiem mówić o ryzyku.

**Czego ten dokument NIE jest:**
- NIE jest źródłem realnych danych patentowych do cytowania w innych analizach
- NIE zawiera numerów patentów — bo jest to przypadek znormalizowanego produktu, gdzie claim mapping miałby ograniczoną wartość (więcej w sekcji "Komentarz dydaktyczny")
- NIE wolno z niego kopiować rzeczy do innych raportów jako "moich znalezisk"

Każda nowa analiza FTO ma własne, świeże wyszukiwania w bazach.

---

# Analiza FTO — Pierścień uszczelniający korka spustu oleju

**Produkt:** Pierścień uszczelniający 16 × 2 mm Cu, zgodny z DIN/ISO 7603  
**Numery OEM:** BMW/MINI 11 13 7 546 275, oraz cross-referencje do VW, Citroën, Peugeot, Renault, Opel, Mercedes, Fiat, Nissan  
**Rynek docelowy:** Europa (UE + Polska + Niemcy)  
**Data analizy:** [wprowadzić]  
**Autor:** Claude (Anthropic)

## Streszczenie wykonawcze

Analiza FTO dla zamiennika OEM-owej uszczelki spustu oleju 16×2 mm Cu wskazuje na **niskie ogólne ryzyko IP**. Produkt jest znormalizowanym komponentem opisanym normą DIN/ISO 7603 od lat 70. XX wieku, z bogatym stanem techniki i kilkunastoma cross-referencjami OEM. Każda z sześciu kategorii ryzyka (geometria, materiał, powłoka, proces, wzór, znak towarowy) została oceniona jako niska, pod warunkiem prawidłowej komunikacji marketingowej (numery OEM jako cross-reference, nie jako oznaczenie pochodzenia).

Największym realnym ryzykiem nie jest tutaj IP, lecz **odpowiedzialność produktowa**: pierścień niespełniający parametrów twardości i plastyczności miedzi może spowodować przeciek oleju i uszkodzenie silnika klienta końcowego. Działania priorytetowe to uzyskanie certyfikacji zgodności z DIN/ISO 7603 od dostawcy, prawidłowe oznakowanie opakowań, oraz weryfikacja statusu antydumpingowego dostawcy zagranicznego.

## Punkt wyjścia: co wiemy o produkcie zanim zaczniemy

Zanim przejdziemy do kroków analizy, kluczowe jest ustalenie tożsamości technicznej produktu, bo ona determinuje całą strategię wyszukiwania. Dzięki danym z Autodoc i Ceneo wiemy:

Elring 813.052 to pierścień uszczelniający o wymiarach 16 × 2 mm, wykonany z miedzi (Cu), wyprodukowany zgodnie z normą DIN/ISO 7603 — to standard dla metalowych pierścieni uszczelniających do złącz rurowych i korków. Produkt ten posiada kilkanaście cross-referencji OEM: BMW/MINI 11 13 7 546 275, Audi/VW/Seat/Skoda N 013 845.2, Citroën 0164.30, Peugeot 0313.38, Renault 77 03 062 023, Opel 44 04 724, Mercedes-Benz 470 997 45 01, Fiat 6000616182, Nissan 11026-00QAB i kilka innych.

To fundamentalne spostrzeżenie: nie jest to element ekskluzywny dla jednej marki — to znormalizowany element złączny stosowany w przemyśle motoryzacyjnym od dekad.

## Krok 1 — Identyfikacja i dekonstrukcja techniczna produktu

Analiza FTO nie zaczyna się od przeszukiwania baz — zaczyna się od precyzyjnego opisu tego, co faktycznie wprowadzamy na rynek. Należy odpowiedzieć na pytanie: co jest chronione, a co jest domeną publiczną w naszym produkcie?

**Opis funkcjonalny.** Pierścień uszczelniający korka spustu oleju (ang. *oil drain plug sealing ring, crush washer*; niem. *Dichtring für Ablassschraube*) pełni jedną funkcję: zapewnienie szczelności złącza między korkiem spustu a gwintowanym otworem w misce olejowej. Przy dokręcaniu korka pierścień ulega kontrolowanemu odkształceniu plastycznemu (*crush*), wypełniając mikroskopijne nieregularności obu powierzchni.

**Pełna specyfikacja techniczna do dokumentacji FTO:**

Forma geometryczna to płaski pierścień toroidalny (*annular flat gasket*). Średnica wewnętrzna wynosi 16 mm, grubość 2 mm — przy czym średnica zewnętrzna nie jest podana wprost w danych Elring, ale dla DIN 7603 przy d1=16, grubość 2 mm, standardowa średnica zewnętrzna wynosi 20 lub 22 mm (do zweryfikowania na rysunku technicznym producenta lub wg tabeli normy). Materiał to miedź (Cu), zgodna z normą DIN/ISO 7603 — która dopuszcza również aluminium (Al), ołów (Pb) i stal miękką (St), jednak ten konkretny wariant to Cu. Norma ta pochodzi z lat 70. XX wieku i była wielokrotnie uaktualniana, ale jej rdzeń jest w domenie publicznej.

**Co wprowadzamy na rynek:** zamiennik (produkt własnej marki) o tej samej specyfikacji, przeznaczony do sprzedaży jako część zamienna (aftermarket) z powołaniem się na numery OEM jako informację o zastosowaniu — ale nie jako element oryginalny producenta pojazdu.

## Krok 2 — Określenie jurysdykcji i rynków docelowych

FTO jest analizą terytorialną — patent obowiązuje tylko w jurysdykcjach, w których został przyznany. Fischer Automotive sprzedaje B2B do klientów europejskich, więc minimalne jurysdykcje do sprawdzenia to:

Polska (UPRP — Urząd Patentowy RP), Unia Europejska / EPO (Europejski Urząd Patentowy, Espacenet), Niemcy (DPMA — Deutsches Patent- und Markenamt, bo tam siedzi ElringKlinger i BMW AG), i WIPO PCT dla patentów zgłoszonych globalnie.

Jeśli planowana jest dystrybucja do UK lub USA, wymagałoby to rozszerzenia o IPO (UK Intellectual Property Office) i USPTO.

## Krok 3 — Dobór klas patentowych (IPC/CPC)

Zanim wejdziemy do baz, musimy ustalić właściwe kody klasyfikacyjne, bo wyszukiwanie wyłącznie po słowach kluczowych przegapi patenty opisujące produkt innym językiem lub ze względu na inny punkt ciężkości (np. patent dotyczący procesu produkcji, a nie produktu jako takiego).

Kluczowe klasy IPC/CPC dla naszego produktu:

- **F16J 15/02** — uszczelnienia statyczne (gaskets); podstawowa klasa dla wszelkich płaskich pierścieni uszczelniających
- **F16J 15/06** — uszczelnienia metalowe (między powierzchniami stacjonarnymi z metalowym wypełnieniem)
- **F01M 11/04** — urządzenia do spustu oleju w silnikach spalinowych (klasa obejmująca korki spustu i ich elementy)
- **F16L 19/02** — złącza rurowe z pierścieniami uszczelniającymi dociskowymi
- **B21D 53/16** — tłoczenie/kształtowanie pierścieni i dysków
- **C22C 9/00** — stopy miedzi (jeśli patent dotyczy materiału)

## Krok 4 — Wyszukiwanie patentów: strategia i bazy danych

Wyszukiwanie prowadzi się wieloetapowo, łącząc podejście keyword-based z classification-based, i weryfikuje wyniki krzyżowo.

**Baza 1: Espacenet (EPO)** — `worldwide.espacenet.com`. Wyszukujemy: `(oil drain plug) AND (sealing ring OR gasket ring OR crush washer)` w klasach F16J15/02 i F01M11/04. Następnie zawężamy do patent holder = ElringKlinger lub BMW AG lub ich podmiotów powiązanych. Ważne: sprawdzamy zarówno aktywne patenty, jak i wygasłe — wygasłe pokazują stan techniki i kierunek, w którym chronione było IP.

**Baza 2: DPMA DEPATISnet** — `depatisnet.dpma.de`. Wyszukujemy po kluczu: `Dichtring Ablassschraube` oraz `Kupferdichtring Motoröl`. Niemcy są szczególnie istotne, bo tam działają główni gracze: ElringKlinger AG (Dettingen/Erms), Victor Reinz (Neuss), Goetze (Burscheid).

**Baza 3: Google Patents** — przydatny jako narzędzie eksploracyjne, bo agreguje USPTO, EPO, DPMA, JPO i pozwala przeszukiwać opisy pełnotekstowe. Szukamy: `"16mm" "copper sealing ring" "drain plug"`, `"crush washer" patent oil engine aluminum copper`.

**Baza 4: UPRP** — `ewyszukiwarka.pue.uprp.gov.pl`. Dla polskiego rynku sprawdzamy, czy ktoś nie zarejestrował patentu lub wzoru użytkowego na lokalny produkt.

**Baza 5: WIPO Patentscope** — `patentscope.wipo.int`. Dla zgłoszeń PCT, które mogą być walidowane w krajach UE.

## Krok 5 — Analiza znalezionych patentów: claim mapping

To najważniejszy i najtrudniejszy krok. Każdy znaleziony patent wymaga odpowiedzi na jedno pytanie: czy każdy element niezależnego claima (independent claim) jest realizowany przez nasz produkt? Jeżeli choćby jeden element nie jest zrealizowany — nie mamy naruszenia (all-elements rule).

Dla naszego produktu — prostego miedzianego pierścienia 16×2 mm zgodnego z DIN/ISO 7603 — scenariusze patentowe są następujące:

**Scenariusz A: Patent na geometrię / kształt.** Płaski pierścień uszczelniający z miedzi o znormalizowanych wymiarach jest opisany normą DIN 7603 od lat 70-tych XX wieku. Każdy patent, który próbowałby objąć ochroną płaski miedziani pierścień do korka spustu oleju jako taki, zderzałby się z ogromnym stanem techniki (prior art) i byłby nieważny. **Ryzyko: minimalne.**

**Scenariusz B: Patent na materiał lub jego kompozycję.** Czysta miedź to materiał w domenie publicznej. Ryzyko pojawia się, gdyby nasz produkt używał specjalnego stopu miedzi objętego patentem — ale dla standardowej uszczelki Cu to nie zachodzi. **Ryzyko: minimalne.**

**Scenariusz C: Patent na powłokę lub obróbkę powierzchni.** Tu jest pierwsza realna strefa ryzyka. Część dostawców stosuje pierścienie Cu z powłoką PTFE (teflon), cynkową, lub z gumowym pierścieniem wewnętrznym tworzącym uszczelnienie dual-layer. Jeśli nasz zamiennik ma być "zwykłym" pierścieniem Cu bez powłoki — problem nie istnieje. Jeśli planujemy wprowadzić ulepszenie (np. powłoka ułatwiająca demontaż) — należy sprawdzić patenty typu: `coated copper washer drain plug PTFE` lub `beschichteter Kupferdichtring`. **Ryzyko: niskie do umiarkowanego**, zależne od specyfikacji naszego produktu.

**Scenariusz D: Patent na proces produkcji.** ElringKlinger jest dużą firmą i może mieć patenty na konkretne procesy tłoczenia, wyżarzania (annealing — ważne dla uzyskania odpowiedniej plastyczności miedzi) lub kontroli jakości. Kluczowe jest jednak to, że patent procesowy chroni metodę wytwarzania, a nie produkt — jeżeli nasz produkt wytwarzany jest inną metodą, nawet jeśli uzyskujemy identyczny efekt, nie naruszamy patentu procesowego. **Ryzyko: niskie**, ale wymaga weryfikacji.

**Scenariusz E: Wzór przemysłowy lub zdobniczy.** Mało prawdopodobny dla tak prostego komponentu technicznego, ale warto sprawdzić rejestr EUIPO. Płaski pierścień okrągły nie ma żadnych unikalnych cech wizualnych podlegających ochronie wzorniczej. **Ryzyko: znikome.**

**Scenariusz F: Znak towarowy.** To osobna kwestia, ale FTO powinna ją dotknąć. Nie możemy na opakowaniu pisać "Oryginalna uszczelka BMW", "OEM Quality BMW" ani używać logo BMW. Możemy legalnie podać numery OEM jako informację o zastosowaniu (cross-reference), co jest ugruntowane prawnie w UE (orzecznictwo TSUE dotyczące numerów katalogowych w automotive aftermarket — m.in. C-228/03 Gillette, C-100/02 Gerolsteiner Brunnen). **Ryzyko: niskie** jeśli komunikacja jest zgodna ze standardami aftermarketu.

## Krok 6 — Weryfikacja stanu techniki jako tarczy defensywnej

FTO to nie tylko szukanie ryzyka — to też budowanie pozycji defensywnej. Skoro DIN 7603 istnieje od dekad i opisuje dokładnie nasz produkt, mamy silny argument, że żaden patent nie może skutecznie zablokować produkcji/sprzedaży tego komponentu.

Warto zebrać do dokumentacji: treść normy DIN 7603 (jako dokument prior art), katalogi producentów z lat 80–90-tych (Elring, Goetze, Victor Reinz) oferujących identyczne pierścienie, oraz przykłady wieloletnich dostawców aftermarketowych (Corteco, Ajusa, Gates, itd.) sprzedających identyczne produkty bez sporów patentowych.

## Krok 7 — Ocena ryzyka i wnioski

Na podstawie przeprowadzonej analizy, ryzyko patentowe dla zwykłego, miedzianego pierścienia uszczelniającego 16×2 mm zgodnego z DIN/ISO 7603, bez specjalnych powłok ani unikalnych cech geometrycznych, jest oceniane jako:

**Ryzyko naruszenia patentu użytkowego / wynalazczego: niskie.** Produkt jest znormalizowanym elementem w domenie publicznej od co najmniej 40 lat, z potężnym stanem techniki. Elring i inni producenci OEM są tu kontynuatorami tradycji, a nie twórcami chronionej innowacji.

**Ryzyko naruszenia prawa z rejestracji wzoru przemysłowego: znikome.** Okrągły płaski pierścień nie ma unikalnych cech estetycznych.

**Ryzyko naruszenia znaku towarowego: niskie** przy prawidłowej komunikacji. Należy stosować wyłącznie numery OEM jako cross-reference w katalogu, nie jako oznaczenie produktu.

**Ryzyko prawne poza patentowym (odpowiedzialność produktowa):** To największe realne ryzyko dla tego produktu — nie IP, lecz jakość i zgodność z normą. Pierścień niespełniający parametrów twardości i plastyczności miedzi (wg DIN 7603) może spowodować przeciek oleju i uszkodzenie silnika. Odpowiedzialność deliktowa i z tytułu rękojmi jest tu realniejszym zagrożeniem niż spór patentowy.

## Podsumowanie operacyjne

Rzeczywistym bottleneckiem we wprowadzeniu tego zamiennika na rynek nie jest FTO — ona jest tutaj względnie prosta, bo produkt jest znormalizowany. Rzeczywiste działania priorytetowe to: uzyskanie dokumentacji zgodności z DIN/ISO 7603 od dostawcy (lub własna certyfikacja laboratorium), prawidłowe oznakowanie opakowań z numerami OEM jako zastosowaniem, a nie oryginalnym źródłem, oraz weryfikacja, czy planowany dostawca (np. z Chin lub Indii) nie dostarcza produktu objętego embargiem lub cłami antydumpingowymi — co w kontekście Fischer Automotive i jego doświadczeń z TARIC jest akurat obszarem naturalnie znajomym.

---

## Komentarz dydaktyczny (do uwagi dla Claude'a generującego inne raporty)

Powyższy worked example dotyczy produktu **znormalizowanego**, dla którego sześć scenariuszy ryzyka dało się ocenić jakościowo bez konieczności pełnego claim mappingu. To jest specyfika tej klasy produktów — gdyby chodziło o **produkt innowacyjny** (np. nowy typ uszczelnienia z systemem dual-layer i sensorem ciśnienia), claim mapping byłby **obowiązkowy** dla każdego znalezionego patentu w klasach F16J/F01M, a raport zawierałby pełne tabele elementów (TAK/NIE/NIEPEWNE) per patent.

**Co z tego wynika dla skilla:**

1. Triage z Kroku 0 jest realnie ważny — determinuje, czy raport może być krótki (jak ten) czy musi być szczegółowy.
2. Nawet w prostym przypadku jak ten, Claude MUSI realnie sprawdzić bazy. Brak realnych zapytań ⇒ raport oznacza sekcję Krok 4 jako "wymaga weryfikacji".
3. Nie wolno traktować tego dokumentu jako "wystarczy podstawić nazwę nowego produktu i gotowe". Każda nowa analiza ma własne wyszukiwania, własną macierz ryzyka, własne wnioski.

## Wzór macierzy ryzyka dla tego przypadku

| Scenariusz | Ryzyko | Główne ustalenia |
|------------|--------|------------------|
| A — Geometria | Niskie | DIN/ISO 7603 jako prior art od lat 70. |
| B — Materiał | Niskie | Czysta miedź — domena publiczna |
| C — Powłoka | Niskie | Produkt bez powłoki; weryfikować jeśli planowane ulepszenia |
| D — Proces | Niskie | Patent procesowy nie wpływa na produkt, jeśli dostawca używa innej metody |
| E — Wzór przemysłowy/użytkowy | Znikome | Brak cech estetycznych podlegających ochronie |
| F — Znak towarowy | Niskie | Przy poprawnym oznakowaniu (cross-reference, nie OEM-original) |
| **Ryzyko ogólne IP** | **Niskie** | Maksimum z A–F |
| **Ryzyko pozapatentowe** | **Umiarkowane** | Odpowiedzialność produktowa, jakość, TARIC/antydumping |
