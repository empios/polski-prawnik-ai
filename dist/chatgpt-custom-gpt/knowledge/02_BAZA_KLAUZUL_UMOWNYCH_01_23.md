# Baza Klauzul Umownych KTZR (Kategorie 01–23)


---

<!-- Źródło: 01-oznaczenie-stron.md -->

---
type: Klauzula
title: Oznaczenie stron i reprezentacja
tags: [komparycja, reprezentacja, KRS, NIP, pełnomocnictwo, forma-prawna]
contract_types: [wszystkie]
risk_level: wysoki
mandatory_for: [wszystkie]
requires: []
timestamp: 2026-06-27
---

# Oznaczenie stron i reprezentacja

## Kiedy stosować i na co uważać

Każda umowa IT musi jednoznacznie identyfikować strony i potwierdzać, że osoby podpisujące mają do tego umocowanie. Braki w tym zakresie mogą prowadzić do nieważności umowy lub problemów z egzekucją.

### ⚠️ Red flags

Brak numeru KRS/NIP. Osoba podpisująca bez wskazania podstawy umocowania. Dane stron niekompletne lub nieaktualne. Brak wskazania formy prawnej (sp. z o.o., S.A., JDG).

### Klauzula wzorcowa (generyczny IT)

> Niniejsza Umowa zostaje zawarta pomiędzy: [Pełna nazwa], z siedzibą w [adres], wpisaną do rejestru przedsiębiorców KRS pod nr [numer], NIP: [numer], REGON: [numer], reprezentowaną przez: [imię i nazwisko] — [stanowisko], na podstawie [odpisu KRS / pełnomocnictwa z dnia ___], zwaną dalej „Zleceniodawcą”.


---

<!-- Źródło: 02-preambuly.md -->

---
type: Klauzula
title: Preambuły i oświadczenia stron
tags: [preambuła, oświadczenia, ugoda, charakter-umowy, zważywszy-że, definicja-zamknięta]
contract_types: [ugoda, body-leasing, NDA, licencyjna, usługi-księgowe]
risk_level: średni
mandatory_for: [ugoda]
requires: [03-definicje.md]
timestamp: 2026-06-27
---

# Preambuły i oświadczenia stron

## Zasada długości preambuły

**Co do zasady preambuła ma być zwięzła.** W prostych B2B, NDA, cesji, umowach o świadczenie usług — preambuła nie jest konieczna albo ogranicza się do oświadczenia o charakterze umowy (par. 1 ust. 1) bez bloku „ZWAŻYWSZY, ŻE".

**Wyjątek — historia stron rozpisana:** w **ugodach (art. 917 KC) i porozumieniach kończących spór** preambuła może (i często powinna) być rozpisana — bo czyni zrozumiałym **przedmiot wzajemnych ustępstw**. W bloku „ZWAŻYWSZY, ŻE: A. … G." osadzasz:
- chronologię stosunku stron (od kiedy, na jakiej podstawie),
- zdarzenie wywołujące spór (pismo, data, treść roszczenia),
- stanowiska stron co do podstawy prawnej sporu (neutralnie — „Strony przyjęły rozbieżne stanowiska co do…"),
- intencję polubownego zakończenia.

**Reguła operacyjna dla ugód:** dokumentujesz fakty (daty, numery przesyłek, wysokość roszczeń) — **nie ocenę**. „Zamawiający kontynuował publikację" zamiast „Zamawiający bezprawnie naruszał wizerunek". Druga strona musi to podpisać — preambuła nie może czytać się jak pozew.

**Test redakcyjny dla preambuły ugody:**
- czy każdy punkt A./B./C. wnosi fakt potrzebny do zrozumienia ustępstw w klauzulach merytorycznych? Jeśli nie — usuń;
- czy język jest neutralny (do podpisania przez obie strony), a nie polemiczny (jak w wezwaniu do zapłaty)?
- czy odesłania do przepisów ograniczyłeś do tych z funkcją prawną (np. art. 81 ust. 1 PrAut przy odwołaniu zgody na wizerunek)? Odesłanie do art. 917 KC daj w klauzule końcowej, nie w preambule.

## Anti-patterns w preambułach (do unikania)

### 1. Backdoor'em aktywujące klauzule poprzedniej umowy

> ❌ *„…po jej wygaśnięciu Strony kontynuowały współpracę bez zachowania formy pisemnej, **jednak kierując się treścią w zakresie praw i obowiązków Stron**;"*

W ugodzie kończącej spór, fraza *„kierując się treścią"* dawałaby drugiej stronie argument, że konkretna klauzula wygasłej umowy (np. dotycząca przejścia praw autorskich) obowiązywała także w spornym okresie — czyli odwrotnie do intencji klienta wnoszącego ugodę.

**Poprawka — wariant najczystszy:**
> ✅ *„…po jej wygaśnięciu Strony kontynuowały współpracę bez zachowania formy pisemnej."*

Patrz: `style-redakcyjny.md` → W8 (Nie aktywuj backdoor'em klauzul z wygasłych umów).

### 2. „Cofnięcie zgody" bez wcześniejszego potwierdzenia, że zgoda była

W preambule ugody dotyczącej dóbr osobistych (np. wizerunku) pkt w formie *„[Strona] cofnęła zgodę"* zakłada, że zgoda była wcześniej udzielona. Jeśli wcześniejszy pkt potwierdzający udzielenie zgody został usunięty — kolejny pkt staje się logicznie zawieszony i daje drugiej stronie argument, że *„skoro nie było formalnej zgody, to nie ma czego cofać → wszystkie wcześniejsze działania były bez podstawy → ugoda jest ich zalegalizowaniem."*

**Dwie ścieżki naprawy:**

1. **Wrócić pkt potwierdzający w wersji łagodnej:**
> ✅ *„C. w okresie współpracy Materiały były rozpowszechniane za wiedzą [Strony];"*

Słowo *„zgoda"* zastąpione *„wiedzą"* — neutralne, nie potwierdza formalnej zgody, a zachowuje logikę kolejnego punktu.

2. **Przeformułować pkt na oświadczenie braku zgody:**
> ✅ *„D. pismem z dnia [data] [Strona] **oświadczyła brak zgody** na dalsze rozpowszechnianie swojego wizerunku przez [Drugą Stronę] po dniu [data];"*

Eliminuje słowo *„cofnęła"* (nie wymaga wcześniejszej formalnej zgody) i jest spójne z autonomią reżimu wizerunku (art. 81 ust. 1 PrAut — oświadczenie woli na przyszłość, ex nunc).

### 3. Przyznanie faktów spornych w preambule

Preambuła ma dokumentować *fakty bezsporne* (chronologia, pisma, daty, kwoty), nie *oceny prawne* czy *interpretacje*. Każdy element typu *„Strony zgodnie potwierdzają, że…"* przy kwestii spornej — to potencjalne źródło problemu w przyszłym sporze. Przed wysłaniem stosuj filtr: *„czy każdy fakt z preambuły wnosi do logiki ugody, czy może być wykorzystany przeciwko klientowi w przyszłości?"*

## Technika: definicja jako zbiór zamknięty

Gdy preambuła wprowadza definicję pojęcia używanego później w klauzulach (*„Materiały"*, *„Projekt"*, *„Usługi"*, *„Roszczenia"*), warto **zawężać zakres na poziomie definicji**, a nie powtarzać zawężenia w każdej klauzule.

**Anti-pattern (zbiór otwarty czasowo):**
> ❌ *„…nagrania wykładów zawierające wizerunek [Strony] są udostępniane słuchaczom kursów odpłatnie… (dalej: „Materiały");"*

*„Materiały"* obejmują też nagrania powstające PO zawarciu ugody — czyli druga strona może argumentować, że ugoda dotyczy także nowych utrwaleń.

**Pattern (zbiór zamknięty):**
> ✅ *„…**nagrania utrwalone w toku tej współpracy**, zawierające wizerunek [Strony], są udostępniane słuchaczom kursów odpłatnie… (dalej: „Materiały");"*

Fraza *„utrwalone w toku tej współpracy"* (lub równoważne: *„utrwalone do dnia [X]"*, *„powstałe w okresie [Y]"*) **zamyka kalendarz**. Definicja staje się zbiorem zamkniętym, niezależnie od dalszego biegu zdarzeń.

**Korzyść:** wszystkie późniejsze klauzule używające zdefiniowanego pojęcia (np. § zgoda na korzystanie, § obowiązek usunięcia, § wynagrodzenie za korzystanie poza okresem przejściowym, § wygaśnięcie, § RODO) **automatycznie dziedziczą zawężenie**. Nie trzeba powtarzać w każdej z nich, że dotyczą *„tylko istniejących"*.

**Komplement:** dla pełnej szczelności warto dodatkowo wprowadzić w klauzulach materialnych **klauzulę autonomii zakresowej** (typowo w § 2 dla ugód wizerunkowych), wykluczającą rozszerzanie zakresu zgody na nowe wykorzystania:

> *„Porozumienie nie obejmuje zgody na utrwalanie ani wykorzystywanie wizerunku Wykonawcy w jakichkolwiek nowych materiałach powstających po dniu zawarcia Porozumienia."*

Razem (zawężenie definicji + klauzula autonomii) zamykają zarówno kalendarz, jak i zakres przedmiotowy.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Strony zgodnie oświadczają, że: (i) Umowa jest umową o świadczenie usług zawartą między przedsiębiorcami, której przedmiotem jest wyłącznie wykonanie określonych czynności prawnych oraz faktycznych na rzecz Usługobiorcy przez Specjalistów; (ii) Umowa nie kreuje stosunku pracy w rozumieniu art. 22 § 1 Kodeksu pracy; (iii) Specjaliści są niezależnymi przedsiębiorcami (B2B) lub osobami współpracującymi z Usługodawcą na podstawie umów cywilnoprawnych i żadne z postanowień Umowy nie wyłącza ich samodzielności zawodowej.

> Umowa ma charakter ramowy. Prawa i obowiązki Stron w odniesieniu do konkretnych Usług określają Zamówienia, które po obustronnym podpisaniu stają się integralną częścią Umowy.

### Umowa licencyjno-doradcza

> ZWAŻYWSZY, ŻE: A. Licencjodawca jest organizacją posiadającą specjalistyczną wiedzę, doświadczenie oraz sprawdzone metody działania w zakresie tworzenia i prowadzenia jednostek biznesowych w [___] sektorze. [...] D. Licencjobiorca jest zainteresowany uzyskaniem licencji na korzystanie z Know-how Licencjodawcy oraz otrzymywaniem wsparcia doradczego.

### Umowa o usługi księgowe

> Strony oświadczają, że Zleceniobiorca posiada uprawnienia niezbędne do usługowego prowadzenia ksiąg rachunkowych oraz posiada ważne ubezpieczenie od odpowiedzialności cywilnej za szkody wyrządzone w związku z prowadzoną działalnością.

### NDA IT (KTZR)

> Zawarcie niniejszej Umowy nie stanowi zobowiązania żadnej ze Stron do zawarcia umowy głównej dotyczącej Projektu ani do kontynuowania rozmów oraz negocjacji.

### Udostępnienie lokalu

> Udostępnienie lokalu [Korzystającemu] na mocy niniejszej Umowy nie jest umową najmu ani dzierżawy w rozumieniu przepisów Kodeksu cywilnego ani nie podlega przepisom ustawy z dnia 21 czerwca 2001 r. o ochronie praw lokatorów.


---

<!-- Źródło: 03-definicje.md -->

---
type: Klauzula
title: Definicje
tags: [definicje, słownik, Utwór, Informacje-Poufne, Know-how, Wada, Specjalista, Timesheet]
contract_types: [wszystkie]
risk_level: wysoki
mandatory_for: [wszystkie]
requires: []
timestamp: 2026-06-27
---

# Definicje

## Kiedy stosować i na co uważać

Słownik pojęć kluczowych eliminuje ryzyko rozbieżnych interpretacji. W umowach IT szczególnie ważne są definicje techniczne (API, środowisko produkcyjne, kod źródłowy) oraz prawne (Utwór, Informacje Poufne, Wada).

Definicje do ponownego użycia (z wariantami i pułapkami) są w `references/slownik-pojec.md`; tu zostają przykłady z konkretnych typów umów.

### ⚠️ Red flags

Brak definicji kluczowych terminów używanych w umowie. Definicje wewnętrznie sprzeczne. Użycie pojęć technicznych bez wyjaśnienia (np. „API”, „SLA” w umowie z nietechnicznym kontrahentem).

### Klauzula wzorcowa (generyczny IT)

> „Utwór” — każdy rezultat pracy Wykonawcy stanowiący utwór w rozumieniu ustawy z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, w tym kod źródłowy, dokumentacja techniczna, oprogramowanie, projekty graficzne. „Wada” — niezgodność działania Oprogramowania ze Specyfikacją, przy czym Strony wyróżniają: Wadę Krytyczną (uniemożliwia korzystanie), Wadę Istotną (ogranicza funkcjonalność), Wadę Kosmetyczną (nie wpływa na działanie).

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> „Specjalista” — osoba fizyczna prowadząca działalność gospodarczą lub współpracująca z Usługodawcą na podstawie umowy cywilnoprawnej, delegowana, wskazana lub „skojarzona” do świadczenia Usług na rzecz Usługobiorcy; Specjalista nie jest pracownikiem ani Usługodawcy, ani Usługobiorcy.

> „Timesheet” — miesięczna ewidencja czasu świadczonych Usług, zatwierdzana przez obie Strony, której wzór stanowi Załącznik nr 2.

> „Utwór” — każdy rezultat pracy Specjalisty stanowiący utwór w rozumieniu ustawy z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, w tym kod źródłowy, dokumentacja techniczna, oprogramowanie.

### NDA IT (KTZR)

> „Informacje Poufne” oznaczają wszelkie informacje techniczne, technologiczne, handlowe, finansowe, prawne i organizacyjne posiadające wartość gospodarczą, przekazane przez Stronę Ujawniającą — niezależnie od formy przekazu oraz niezależnie od tego, czy zostały wyraźnie oznaczone jako poufne.

> W razie jakiejkolwiek wątpliwości co do charakteru danej informacji, uznaje się ją za Informację Poufną.

### Umowa licencyjno-doradcza

> „Know-how" — poufny, istotny i zidentyfikowany zbiór nieopatentowanych informacji praktycznych, posiadających wartość gospodarczą, wynikających z wiedzy i doświadczenia Licencjodawcy, obejmujący w szczególności model działania jednostki biznesowej w danym segmencie rynku [...] stanowiące tajemnicę przedsiębiorstwa Licencjodawcy w rozumieniu art. 11 ust. 2 Ustawy o zwalczaniu nieuczciwej konkurencji.

> „Siła Wyższa" — zdarzenie zewnętrzne, niemożliwe do przewidzenia i niemożliwe do zapobiegnięcia, takie jak wojna, klęski żywiołowe, strajki o zasięgu ogólnokrajowym, akty władzy państwowej, które uniemożliwia jednej ze Stron wykonanie jej zobowiązań.

### Umowa ramowa współpracy prowizyjnej

> Klientem w rozumieniu niniejszej Umowy Ramowej jest podmiot, z którym Zleceniodawca zawrze Umowę [___] za pośrednictwem usług świadczonych przez Partnera. Klientem nie jest: podmiot z którym Zleceniodawca nawiązał współpracę lub kontakt przed otrzymaniem informacji o tym podmiocie od Partnera.

### Platforma aukcyjna / marketplace B2B

> „Aukcja" — usługa świadczona przez Administratora Portalu, w ramach której Sprzedający oferuje określone usługi lub towary, a Licytanci składają wiążące deklaracje nabycia za postulowaną cenę; kończy się przybiciem albo wykupieniem w trybie Kup Teraz.

> „Licytant / Kupujący" — Użytkownik Abonamentu składający ofertę nabycia w ramach Aukcji; Kupującym staje się z chwilą wygrania Aukcji.

> „Sprzedający" — Użytkownik Abonamentu będący inicjatorem Aukcji, deklarujący zawarcie umowy na warunkach opisanych w jej treści.

> „Użytkownik Abonamentu" — Użytkownik Portalu, który nabył odpłatną usługę abonamentową (Plan Abonamentowy) uprawniającą do pełnego dostępu do zasobów i funkcji Portalu; wyróżnia się od zwykłego Użytkownika posiadaniem aktywnego Abonamentu.

> „Plan Abonamentowy" — odpłatna usługa abonamentowa określająca zakres dostępu do zasobów Portalu (moduły funkcjonalne, możliwość organizacji Aukcji); do korzystania z pełnych zasobów Portalu wymagany jest aktywny Plan Abonamentowy.


---

<!-- Źródło: 04-przedmiot-umowy.md -->

---
type: Klauzula
title: Przedmiot umowy
tags: [przedmiot, zakres-usług, T&M, fixed-price, body-leasing, charakter-cywilnoprawny, art-22-KP]
contract_types: [wszystkie]
risk_level: wysoki
mandatory_for: [wszystkie]
requires: [03-definicje.md]
timestamp: 2026-06-27
---

# Przedmiot umowy

## Kiedy stosować i na co uważać

Precyzyjny opis tego, co jest świadczone i w jakim modelu. Umowa powinna jednoznacznie wskazywać charakter prawny relacji — szczególnie ważne w kontekście ochrony przed przekwalifikowaniem na stosunek pracy (art. 22 § 1 KP) lub zarzutem nielegalnego pośrednictwa pracy.

### ⚠️ Red flags

Ogólnikowy opis typu „usługi informatyczne” bez konkretyzacji. Brak wskazania modelu współpracy (T&M / fixed price / body leasing). Brak zastrzeżenia o charakterze cywilnoprawnym relacji.

### Klauzula wzorcowa (generyczny IT)

> Przedmiotem Umowy jest świadczenie przez Wykonawcę na rzecz Zamawiającego usług informatycznych w modelu Time & Materials, polegających na [opis zakresu]. Umowa jest umową o świadczenie usług zawartą między przedsiębiorcami i nie kreuje stosunku pracy w rozumieniu art. 22 § 1 Kodeksu pracy.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Usługodawca zobowiązuje się do świadczenia na rzecz Usługobiorcy usług informatycznych za pośrednictwem Specjalistów, zgodnie z poszczególnymi Zamówieniami.

### Umowa ramowa przewozu

> Niniejsza umowa ramowa określa zasady współpracy Stron w zakresie świadczenia przez Przewoźnika na rzecz Zamawiającego usług przewozowych na warunkach określonych w Regulaminie Przewozów i w zamówieniach składanych na podstawie niniejszej umowy.

### Umowa o usługi księgowe

> Zleceniodawca zleca, a Zleceniobiorca zobowiązuje się do odpłatnego świadczenia kompleksowych usług księgowych i kadrowo-płacowych na rzecz Zleceniodawcy, zgodnie z obowiązującymi przepisami prawa, w szczególności z ustawą z dnia 29 września 1994 r. o rachunkowości.

### Cesja

> Cedent dokonuje niniejszym przelewu (cesji) Roszczeń opisanych w § 1 wraz z wszelkimi związanymi z nimi prawami i roszczeniami na Cesjonariusza, a Cesjonariusz Roszczenia te przyjmuje.

### Umowa licencyjno-doradcza

> Przedmiotem Umowy jest: (a) udzielenie przez Licencjodawcę odpłatnej, niewyłącznej licencji na korzystanie z Know-how; (b) świadczenie przez Licencjodawcę Usług Doradczych.

### Udostępnienie lokalu — przedmiot

Stosowany gdy wykonawca/specjalista jest delegowany do wykonywania pracy w miejscu wskazanym przez zlecającego i wymaga zapewnienia miejsca zakwaterowania lub lokalu roboczego. Strony: [Udostępniający] — podmiot zapewniający lokal; [Korzystający] — podmiot delegowany.

> W celu umożliwienia [Korzystającemu] należytej realizacji przedmiotu Umowy głównej [Udostępniający] przyznaje [Korzystającemu], na czas trwania Umowy głównej, nieodpłatne udostępnienie do używania [opis lokalu / powierzchni / pomieszczeń] położonego pod adresem [___].

### Udostępnienie lokalu — charakter prawny (użyczenie, nie najem)

> Udostępnienie lokalu [Korzystającemu] następuje nieodpłatnie, wyłącznie w celu wykonywania Umowy głównej i na czas jej trwania. Strony nie zawierają umowy najmu ani dzierżawy; do udostępnienia stosuje się przepisy o użyczeniu (art. 710 i n. KC). [Korzystający] nie nabywa żadnych praw do lokalu ani znajdujących się w nim rzeczy, poza prawem do ich nieodpłatnego używania zgodnie z przeznaczeniem. Termin i sposób wydania lokalu po zakończeniu Umowy głównej określa § [___].

Do § [___] użyj klauzuli zwrotu lokalu z [18-zwrot-materialow.md](18-zwrot-materialow.md#udostępnienie-lokalu).

⚠️ Nazwa umowy nie przesądza o jej kwalifikacji. Zapis ogranicza ryzyko przekwalifikowania na najem (art. 659 KC), o ile udostępnienie jest rzeczywiście nieodpłatne i funkcjonalnie związane z umową główną. **Nie wyłącza natomiast ustawy o ochronie praw lokatorów** (t.j. Dz. U. z 2023 r. poz. 725): lokatorem jest także osoba używająca lokalu na podstawie innego tytułu niż własność, więc również biorący w użyczenie (art. 2 ust. 1 pkt 1 u.o.p.l.). Rozstrzyga sposób korzystania:

- **lokal roboczy** (biuro, warsztat, magazyn): ustawa nie ma zastosowania, bo nie jest to lokal służący zaspokajaniu potrzeb mieszkaniowych (art. 2 ust. 1 pkt 4 u.o.p.l.);
- **zakwaterowanie w mieszkaniu**: trzeba ocenić ochronę lokatorską (m.in. art. 14–17 u.o.p.l.) i tryb egzekucji z art. 1046 KPC; np. wyroków nakazujących opróżnienie lokalu nie wykonuje się od 1 listopada do 31 marca, jeżeli nie wskazano lokalu do przekwaterowania (art. 16 u.o.p.l., z wyjątkami z art. 17);
- **nocleg w obiekcie krótkotrwałego pobytu** (hotel, pensjonat): ustawa nie obejmuje pomieszczeń przeznaczonych do krótkotrwałego pobytu (art. 2 ust. 1 pkt 4 u.o.p.l.); liczy się rzeczywisty charakter zakwaterowania, nie sama nazwa obiektu. Przy delegowaniu to zwykle bezpieczniejsza forma niż udostępnienie mieszkania.

Użyczający może żądać zwrotu przed terminem, jeżeli lokal stanie się mu potrzebny z powodów nieprzewidzianych przy zawarciu umowy (art. 716 KC).


---

<!-- Źródło: 05-obowiazki-stron.md -->

---
type: Klauzula
title: Obowiązki stron
tags: [obowiązki, zamawiający, wykonawca, dostępy, środowisko-testowe, opóźnienia, autonomia-specjalisty]
contract_types: [B2B-IT, body-leasing, usługi-księgowe, licencyjna]
risk_level: wysoki
mandatory_for: [B2B-IT, body-leasing]
requires: [04-przedmiot-umowy.md, 07-terminy-kamienie-milowe.md]
timestamp: 2026-06-27
---

# Obowiązki stron

## Kiedy stosować i na co uważać

Precyzyjne określenie kto co robi, kto co dostarcza i jakie są zależności. W IT często problemem jest brak określenia obowiązków zamawiającego (dostarczenie środowiska, danych, dostępów), co później generuje spory o opóźnienia.

### ⚠️ Red flags

Obowiązki określone tylko po stronie wykonawcy. Brak konsekwencji za opóźnienia zamawiającego. Brak wskazania osoby kontaktowej/decyzyjnej. Niejasny podział odpowiedzialności za infrastrukturę.

### Klauzula wzorcowa (generyczny IT)

> Zamawiający zobowiązuje się do: (a) udostępnienia Wykonawcy środowiska testowego w terminie 5 Dni Roboczych od podpisania Zamówienia; (b) wyznaczenia osoby decyzyjnej upoważnionej do odbioru prac; (c) udzielania odpowiedzi na pytania Wykonawcy w terminie 3 Dni Roboczych. Opóźnienie Zamawiającego w realizacji powyższych obowiązków przesuwa terminy realizacji o czas trwania opóźnienia.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Usługobiorca zapewnia Specjaliście niezbędny dostęp do sprzętu, systemów i dokumentacji, chyba że Zamówienie stanowi inaczej.

> Zakres bieżących poleceń dotyczących organizacji pracy Specjalisty może być wskazywany przez Usługobiorcę, z tym zastrzeżeniem, że Specjalista zachowuje autonomię w doborze metod i narzędzi realizacji Usług.

### Umowa o usługi księgowe

> Zleceniobiorca zobowiązuje się do bieżącej weryfikacji otrzymywanych od Zleceniodawcy dokumentów pod względem formalnym i rachunkowym oraz do informowania Zleceniodawcy o stwierdzonych brakach, wadach lub nieprawidłowościach w terminie [___] Dni Roboczych od ich stwierdzenia.

> Zleceniodawca zobowiązuje się do terminowego dostarczania Zleceniobiorcy kompletnych i rzetelnych dokumentów księgowych, odzwierciedlających rzeczywisty przebieg operacji gospodarczych.

### Umowa licencyjno-doradcza

> Zobowiązanie Licencjodawcy do świadczenia Usług Doradczych jest zobowiązaniem starannego działania, a nie zobowiązaniem rezultatu.

### Umowa współpracy operacyjnej (B2B)

> Zleceniobiorca zobowiązuje się do składania, nie rzadziej niż raz na kwartał sprawozdania ze swej działalności.

### Umowa ramowa współpracy prowizyjnej

> Partner oświadcza, że wszystkie czynności i obowiązki związane z realizowaniem przedmiotu Umowy będą wykonywane osobiście przez Partnera lub przez osoby wskazane przez niego i zaakceptowane pisemnie przez Zleceniodawcę.


---

<!-- Źródło: 06-wynagrodzenie.md -->

---
type: Klauzula
title: Wynagrodzenie i rozliczenia
tags: [wynagrodzenie, T&M, timesheet, prowizja, waloryzacja, GUS, abonament, pre-paid, VAT]
contract_types: [B2B-IT, body-leasing, ramowa-prowizja, przewóz, platforma-aukcyjna]
risk_level: wysoki
mandatory_for: [B2B-IT, body-leasing]
requires: [07-terminy-kamienie-milowe.md]
timestamp: 2026-06-27
---

# Wynagrodzenie i rozliczenia

## Kiedy stosować i na co uważać

Modele cenowe, terminy płatności, waloryzacja, prowizje.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Wynagrodzenie Usługodawcy ustalane jest w modelu „Time & Materials”, tj. jako iloczyn rzeczywiście przepracowanych godzin i stawki godzinowej określonej w Zamówieniu. Podstawą rozliczenia jest Timesheet. Brak zastrzeżeń Usługobiorcy w terminie 5 Dni Roboczych od przedłożenia uznaje się za akceptację Timesheet.

> Wynagrodzenie obejmuje wszelkie koszty Usługodawcy, w tym wynagrodzenie Specjalisty, składki i podatki oraz przeniesienie autorskich praw majątkowych.

### Umowa ramowa przewozu

> Strony ustalają cenę usługi przewozowej za [jednostkę rozliczeniową, np. jeden przejazd, kurs albo osobę w danym okresie] w wysokości [___] zł brutto, zgodnie z cennikiem stanowiącym Załącznik nr [_]. Zmiana ceny wymaga porozumienia stron. Zapłata należności nastąpi przelewem w terminie 14 dni od daty wystawienia faktury.

### Umowa ramowa współpracy prowizyjnej

> Prowizja będzie wypłacana proporcjonalnie do otrzymywanych przez Zleceniodawcę płatności od Klienta. Warunkiem powstawania kolejnych transz należności Partnera z tytułu Prowizji będą kolejne transze płatności otrzymywane przez Zleceniodawcę.

### Umowa rezerwacyjna (nieruchomości)

> Cena podlegać będzie corocznej waloryzacji na podstawie oficjalnego wskaźnika inflacji ogłaszanego przez Prezesa GUS w styczniu każdego roku.

### Cesja

> Przelew roszczeń następuje nieodpłatnie.

### Platforma aukcyjna — abonament płatny z góry (pre-paid)

> Zryczałtowane opłaty abonamentowe pobierane są z góry od Użytkownika za dany miesiąc kalendarzowy, przed uzyskaniem dostępu do zasobów Portalu — na podstawie faktury VAT wystawionej przez Administratora. Użytkownik uzyskuje dostęp od pierwszego do ostatniego dnia miesiąca, w którym nastąpił zakup Abonamentu; w przypadku zakupu w trakcie miesiąca dostęp przysługuje wyłącznie do końca tego miesiąca bez prawa do proporcjonalnego zwrotu.

⚠️ W profesjonalnej relacji B2B można co do zasady ustalić ryczałtową opłatę za rozpoczęty miesiąc bez proporcjonalnego zwrotu; wymaga to wyraźnego zastrzeżenia, jak w klauzuli powyżej. Osobno trzeba uregulować rozliczenia przy niewykonaniu usługi z przyczyn leżących po stronie Administratora i przy zakończeniu umowy. W umowach z konsumentami oraz z przedsiębiorcami będącymi osobami fizycznymi, o których mowa w art. 385⁵ KC, postanowienie wymaga oceny pod kątem abuzywności (art. 385¹ KC).

### Platforma aukcyjna — prowizja zachowana przy niewykonaniu transakcji

> Administratorowi Portalu przysługuje pełne wynagrodzenie prowizyjne w przypadku gdy: (a) Aukcja nie dojdzie do skutku z przyczyn leżących po stronie Użytkownika; (b) pomimo skutecznego zakończenia Aukcji Strony nie zawrą umowy będącej jej przedmiotem; (c) którakolwiek ze Stron odstąpi od umowy zawartej w wyniku Aukcji lub ją wypowie. Ciężar wykazania, że przyczyna leży po stronie Administratora, spoczywa na Użytkowniku.

## Kwantyfikacja wsparcia i prac dodatkowych

Częste źródło sporu: co mieści się w abonamencie, a co jest pracą dodatkową. Zamiast „rozsądne wsparcie" — próg liczbowy.

> Wynagrodzenie za Usługę obejmuje udostępnienie funkcji [Produktu], dokumentacji już sporządzonej oraz informacji, którymi Wykonawca dysponuje. **Czynności wykonywane ręcznie w wymiarze przekraczającym [2] godziny miesięcznie** rozlicza się odrębnie, według stawki ustalonej przez Strony, a gdy Strony jej nie ustalą — w wysokości **[•] PLN netto za każdą rozpoczętą godzinę**.

Trzy elementy, które czynią klauzulę skuteczną: **co jest w cenie** (wyliczone rodzajowo) · **próg** (liczba godzin/miesiąc) · **stawka domyślna** na wypadek braku uzgodnienia. Bez trzeciego elementu spór wraca przy pierwszym przekroczeniu progu.

Analogicznie koszty audytu: rutynowy — na koszt żądającego; **audyt po naruszeniu zawinionym przez drugą stronę — na jej koszt**. Zob. `references/checklist-dpa-art28.md`.


---

<!-- Źródło: 07-terminy-kamienie-milowe.md -->

---
type: Klauzula
title: Terminy i kamienie milowe
tags: [terminy, harmonogram, odbiór, UAT, kamienie-milowe, wada-krytyczna, milczący-odbiór]
contract_types: [B2B-IT, wdrożenie, body-leasing]
risk_level: wysoki
mandatory_for: [wdrożenie]
requires: [10-kary-umowne.md]
timestamp: 2026-06-27
---

# Terminy i kamienie milowe

## Kiedy stosować i na co uważać

Harmonogram realizacji, procedura odbioru i konsekwencje opóźnień. W projektach IT opóźnienia są normą — umowa powinna przewidywać mechanizm ich obsługi zamiast udawać, że nie wystąpią.

### ⚠️ Red flags

Brak procedury odbioru. Nieokreślony termin na testy/UAT. Brak rozróżnienia kategorii wad. Odbiór uzależniony wyłącznie od decyzji zamawiającego bez terminów. Brak mechanizmu milczącego odbioru.

### Klauzula wzorcowa (generyczny IT)

> Wykonawca dostarczy Oprogramowanie zgodnie z Harmonogramem stanowiącym Załącznik nr 2. Zamawiający przeprowadzi testy akceptacyjne (UAT) w terminie 10 Dni Roboczych od dostarczenia. Brak zgłoszenia Wad w tym terminie oznacza odbiór bez zastrzeżeń. W przypadku zgłoszenia Wad Krytycznych, Wykonawca usunie je w terminie 5 Dni Roboczych. Zgłoszenie Wad Kosmetycznych nie wstrzymuje odbioru.


---

<!-- Źródło: 08-prawa-autorskie-ip.md -->

---
type: Klauzula
title: Prawa autorskie / Własność intelektualna
tags: [prawa-autorskie, IP, pola-eksploatacji, prawa-zależne, open-source, copyleft, licencja, AI-generowane, wizerunek, white-label]
contract_types: [B2B-IT, body-leasing, wdrożenie, licencyjna, NDA, maintenance]
risk_level: krytyczny
mandatory_for: [B2B-IT, body-leasing, wdrożenie]
requires: [03-definicje.md, 06-wynagrodzenie.md]
timestamp: 2026-06-27
---

# Prawa autorskie / Własność intelektualna

## Kiedy stosować i na co uważać

Kto jest właścicielem rezultatów pracy, na jakich polach eksploatacji, kiedy następuje przeniesienie. To najczęściej niedostatecznie uregulowany obszar w umowach IT — a jednocześnie najdroższy w skutkach.

### ⚠️ Red flags

Brak wskazania pól eksploatacji (przeniesienie nieskuteczne — art. 41 ust. 2 PrAut). Brak uregulowania praw do komponentów open-source / third-party. Moment przeniesienia nieokreślony. Brak przeniesienia prawa do wykonywania praw zależnych. Klauzula licencyjna zamiast przeniesienia bez uzasadnienia biznesowego. Szeroka klauzula „przenosi prawa do wszystkich rezultatów" bez rozróżnienia utwór / nie-utwór — przy wytworach zdeterminowanych technicznie lub wygenerowanych przez AI przeniesienie bywa **bezprzedmiotowe** (nie ma czego przenieść).

> **Zanim ocenisz pola eksploatacji** — sprawdź, czy wytwór w ogóle jest utworem: `references/baza-wiedzy/15-ochrona-utworu-test.md` (test dwustopniowy, decyzyjnik dla kodu/GUI/baz danych/wytworu AI). Rezultat nie-utwór wymaga alternatywnego tytułu (tajemnica przedsiębiorstwa, zobowiązanie umowne), nie przeniesienia praw autorskich.

> **Kod tworzony z użyciem AI** — test wkładu twórczego, dokumentowanie, zapewnienie twórczego charakteru i roszczenia osób trzecich: `24-kod-z-ai.md`.

## ⭐ Dwie zasady KTZR przy przenoszeniu praw

Obowiązują **zawsze**, gdy reprezentujemy stronę **nabywającą** prawa. Przy stronie zbywającej odwracamy je świadomie (zawężamy katalog, wyceniamy nowe pola odrębnie).

### Zasada 1 — pola eksploatacji wymieniaj maksymalnie szeroko

Umowa obejmuje **wyłącznie pola wyraźnie w niej wymienione** (art. 41 ust. 2 PrAut). Pole pominięte zostaje przy twórcy — i nie da się go „dorozumieć" z celu umowy. Dlatego katalog budujemy **wyczerpująco, nie przykładowo**, z opisem sposobu korzystania (nie tylko nazwą ustawową) i z odniesieniem do nośników oraz technik nieznanych z nazwy.

Nie wystarcza lista czterech haseł („utrwalanie, zwielokrotnianie, modyfikowanie, rozpowszechnianie") — pełny katalog niżej.

### Zasada 2 — klauzula nowych pól eksploatacji

Umowa **nie może** obejmować pól nieznanych w chwili jej zawarcia (art. 41 ust. 4 PrAut) — takie postanowienie jest w tym zakresie bezskuteczne. Rozwiązanie: nie przenosimy praw na przyszłe pola, tylko **zobowiązujemy zbywcę do ich przeniesienia na wezwanie** (konstrukcja zobowiązaniowa, nie rozporządzająca), z terminem i bez dodatkowego wynagrodzenia.

Dlaczego „bez dodatkowego wynagrodzenia" trzeba napisać **wprost**: twórcy przysługuje odrębne wynagrodzenie za korzystanie na każdym odrębnym polu, **chyba że umowa stanowi inaczej** (art. 45 PrAut). Milczenie umowy = ryzyko roszczenia o dopłatę za każde pole.

> **Klauzula wzorcowa — nowe pola eksploatacji**
>
> Gdyby w przyszłości powstały pola eksploatacji inne niż wymienione w ust. [2], [Zbywca] **zobowiązuje się** przenieść na [Nabywcę] autorskie prawa majątkowe w zakresie tych pól **bez dodatkowego wynagrodzenia**. Zobowiązanie podlega wykonaniu na pisemne wezwanie, w ciągu [7] dni od jego doręczenia.

Przy audycie: brak tej klauzuli w umowie nabywcy praw → flaga 🟡 (za 5 lat nowy kanał dystrybucji wymaga renegocjacji z twórcą, często z pozycji słabszej). Klauzula skonstruowana jako **przeniesienie** na przyszłe pola (nie zobowiązanie) → 🟠, bo w tym zakresie bezskuteczna.

### Klauzula wzorcowa (generyczny IT)

> Wykonawca przenosi na Zamawiającego autorskie prawa majątkowe do wszystkich Utworów powstałych w wykonaniu Umowy, z chwilą zapłaty wynagrodzenia za dany okres rozliczeniowy, na następujących polach eksploatacji: (a) utrwalanie i zwielokrotnianie; (b) wprowadzanie do pamięci komputera i sieci; (c) modyfikowanie i opracowywanie; (d) rozpowszechnianie. Przeniesienie obejmuje również prawo do wykonywania praw zależnych. Wynagrodzenie za przeniesienie praw jest wliczone w stawkę.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Z chwilą zaakceptowania Timesheetu Usługodawca przenosi na Usługobiorcę całość autorskich praw majątkowych do Utworów, bez ograniczeń czasowych i terytorialnych, na polach eksploatacji: (a) utrwalanie i zwielokrotnianie; (b) wprowadzanie do pamięci komputera oraz sieci; (c) modyfikowanie, tłumaczenie, opracowywanie; (d) rozpowszechnianie; (e) obrót oryginałem i egzemplarzami.

> Usługodawca przenosi na Usługobiorcę prawo do wykonywania i zezwalania osobom trzecim na wykonywanie zależnych praw autorskich do Utworów.

> Usługodawca oświadcza, że zawarł ze Specjalistami umowy zapewniające przeniesienie autorskich praw majątkowych w zakresie niezbędnym do wykonania ust. 1 i 2, a Specjaliści nie zachowują żadnych praw wyłącznych do Utworów.

> Usługodawca gwarantuje, że Utwory są oryginalne, wolne od wad prawnych i roszczeń osób trzecich.

### Umowa licencyjno-doradcza

> Licencjodawca udziela Licencjobiorcy odpłatnej, niewyłącznej, niezbywalnej i nieprzenoszalnej licencji, bez prawa do udzielania sublicencji, na korzystanie z Know-how.

> Udzielenie Licencji nie przenosi na Licencjobiorcę żadnych praw własności intelektualnej do Know-how. Licencjobiorca nie jest uprawniona do modyfikowania, adaptowania, dekompilowania, odtwarzania kodu źródłowego ani tworzenia opracowań bez uprzedniej pisemnej zgody Licencjodawcy.

⚠️ W zakresie, w jakim Know-how obejmuje programy komputerowe: bezwzględny zakaz dekompilacji jest nieważny co do dekompilacji dla interoperacyjności — art. 75 ust. 3 PrAut jest semiimperatywny (art. 58 § 1 KC). Dla Know-how niebędącego programem komputerowym pełny zakaz modyfikacji może być skuteczny.

### NDA IT (KTZR)

> Niniejsza Umowa nie przenosi na Stronę Otrzymującą żadnych praw własności intelektualnej, licencji, patentów, znaków towarowych ani innych uprawnień. Udostępnienie Informacji Poufnych nie stanowi udzielenia licencji.

### Zgoda na wizerunek (umowa o pracę)

> Dobrowolnie wyrażam zgodę na nieodpłatne wykorzystanie i rozpowszechnianie mojego wizerunku dla celów marketingowych Spółki [...] bez ograniczeń terytorialnych oraz czasowych, pod warunkiem że po zakończeniu stosunku zatrudnienia obejmuje ona wyłącznie materiały opublikowane przed dniem ustania stosunku pracy.

### Gwarancja czystości IP i zakaz odtwarzania kodu (umowa wdrożeniowa / maintenance IT)

> Wykonawca oświadcza i gwarantuje, że: (a) przysługuje mu pełnia autorskich praw majątkowych do Utworów i jest uprawniony do ich przeniesienia bez ograniczeń; (b) Utwory są oryginalne i wolne od wad prawnych oraz roszczeń osób trzecich; (c) W przypadku gdy Wykonawca korzystał z pomocy osób trzecich, zawarł z nimi skuteczne umowy przenoszące na niego prawa do wyników ich pracy; (d) w przypadku gdy Utwory zostały wytworzone z zastosowaniem systemów sztucznej inteligencji, udział twórczy człowieka w wykonaniu Utworu jest wystarczający do uznania efektów za utwór w rozumieniu ustawy o prawie autorskim i prawach pokrewnych.

> Wykonawca zobowiązuje się do bezwzględnego powstrzymania się od jakiegokolwiek wykorzystywania, kopiowania, odtwarzania (w tym inżynierii wstecznej), dekompilacji, modyfikowania lub tworzenia utworów zależnych na bazie Oprogramowania, jego kodów źródłowych, logiki działania lub architektury — na rzecz własną lub osób trzecich. Zakaz ma charakter bezterminowy i dotyczy całości, jak i jakiejkolwiek części Oprogramowania.

### Zakaz komponentów copyleft (umowy IT — ochrona kodu produkcyjnego)

> Komponenty Open Source mogą być wykorzystywane wyłącznie na licencjach permisywnych niewymagających ujawnienia kodu pochodnego (w szczególności MIT, BSD, Apache 2.0). Zakazane jest stosowanie komponentów na licencjach copyleft nakładających obowiązek udostępnienia kodu źródłowego dzieł pochodnych (w szczególności GPL, LGPL, AGPL). Naruszenie zobowiązuje Wykonawcę do naprawienia szkody Zamawiającego w pełnej wysokości, w tym kosztów zastąpienia wadliwych komponentów i obsługi prawnej.

### Pełne przeniesienie praw z zachowaniem pól eksploatacji i praw zależnych (maintenance IT)

> Z chwilą odbioru Utworu oraz zapłaty wynagrodzenia na Zamawiającego przechodzą wszelkie autorskie prawa majątkowe do Utworu. Przeniesienie obejmuje wszystkie znane w chwili przeniesienia pola eksploatacji, w tym: (a) utrwalanie i zwielokrotnianie techniką cyfrową; (b) wprowadzanie do pamięci komputera i sieci; (c) modyfikowanie, adaptowanie, tłumaczenie; (d) rozpowszechnianie, w tym w modelu SaaS i chmurowym; (e) publiczne udostępnianie w sieciach; (f) wdrażanie w systemach AI i uczeniu maszynowym. Przeniesienie następuje bez ograniczeń terytorialnych i czasowych.

> Wraz z przeniesieniem autorskich praw majątkowych Wykonawca przenosi prawo do wykonywania i zezwalania na wykonywanie zależnych praw autorskich, w tym modyfikacji, lokalizacji, kompilacji i opracowań udostępnianych pod marką Zamawiającego bez wskazywania Wykonawcy jako twórcy (model white-label). Dla Utworów stanowiących program komputerowy zastosowanie znajduje art. 77 PrAut, wyłączający sprzeciw wobec modyfikacji i nadzór autorski.

> Na pisemne wezwanie Zamawiającego Wykonawca zobowiązuje się zawrzeć umowę przenoszącą autorskie prawa majątkowe do Utworów na każde nowe pole eksploatacji, które stanie się znane po dacie zawarcia Umowy — bez prawa do dodatkowego wynagrodzenia, w terminie 14 dni od wezwania.

⚠️ Zobowiązanie do zawarcia umowy na **przyszłe pola eksploatacji** może być kwestionowane na podstawie art. 41 ust. 4 PrAut — umowa może obejmować wyłącznie pola znane w chwili zawarcia; nieważność klauzuli grozi z art. 58 § 1 KC. Bezpieczniejsza alternatywa: zostawić warunki (cenę i zakres) do negocjacji na moment, gdy nowe pole stanie się znane.

### ⭐ Pełna klauzula IP z wyczerpującym katalogiem pól (umowa zlecenia / ramowa)

Wzorzec do stosowania po stronie **nabywcy praw**. Realizuje obie zasady KTZR: wyczerpujący katalog pól + zobowiązanie do przeniesienia na nowe pola.

> **§ [X]. Materiały i prawa autorskie**
>
> 1. Gdy rezultatem danego zlecenia ma być utwór w rozumieniu ustawy z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, w propozycji wskazuje się: a) rodzaj materiału objętego zamówieniem; b) zakres, w jakim Zleceniodawca będzie z niego korzystał; c) zasady nabycia praw inne niż przewidziane w ust. 2, o ile Strony tak postanowią.
>
> 2. Zleceniobiorca przenosi na Zleceniodawcę — z chwilą wydania materiału oraz uiszczenia wynagrodzenia — autorskie prawa majątkowe do utworów powstałych przy realizacji przyjętego zlecenia, **bez ograniczeń czasowych i terytorialnych**, w zakresie następujących pól eksploatacji:
>    a) **utrwalanie i zwielokrotnianie** utworu każdą techniką oraz w każdym formacie — w szczególności drukarską, reprograficzną, cyfrową, a także zapisem magnetycznym i optycznym — bez względu na system, standard i rodzaj nośnika, w tym wytwarzanie egzemplarzy utworu;
>    b) **wprowadzanie do pamięci komputera** oraz pozostałych urządzeń, a także przechowywanie, również przy użyciu usług przetwarzania w chmurze, i umieszczanie utworu w sieciach teleinformatycznych;
>    c) **publiczne udostępnianie** utworu w sposób pozwalający każdemu uzyskać do niego dostęp w wybranym przez siebie miejscu i czasie, w szczególności w serwisach społecznościowych, w serwisach służących publikacji wideo, na stronach internetowych i w aplikacjach mobilnych, a także w komunikacji elektronicznej;
>    d) **publiczne wykonanie i wystawienie, wyświetlenie oraz odtworzenie, a także nadawanie i reemitowanie** — również drogą satelitarną, w sieciach kablowych oraz w sieciach teleinformatycznych;
>    e) **wprowadzanie do obrotu, użyczenie i najem** egzemplarzy utworu albo jego oryginału;
>    f) **wykorzystanie całości utworu oraz dowolnych jego fragmentów**, zarówno odrębnie, jak i w zestawieniu z innymi utworami, w szczególności w materiałach audiowizualnych i multimedialnych;
>    g) **wykorzystanie na potrzeby informacyjne, promocyjne, reklamowe i marketingowe** Zleceniodawcy, także w materiałach opracowywanych przez podmioty działające na jego rzecz.
>
> 3. Jeżeli w przyszłości pojawią się **nowe pola eksploatacji** inne niż wskazane w ust. 2, Zleceniobiorca zobowiązuje się przenieść na Zleceniodawcę — na jego pisemne żądanie i **bez dodatkowego wynagrodzenia** — autorskie prawa majątkowe do utworów na tych polach, w ciągu [7] dni od doręczenia żądania.
>
> 4. Kwota przewidziana w [załączniku cenowym] dla właściwej kategorii usługi zawiera w sobie zapłatę z tytułu przeniesienia autorskich praw majątkowych **na wszystkich polach eksploatacji wymienionych w ust. 2 i 3**.
>
> 5. Z chwilą przeniesienia praw Zleceniodawca uzyskuje od Zleceniobiorcy **zezwolenie na wykonywanie zależnego prawa autorskiego**, obejmujące sporządzanie opracowań, skrótów, modyfikacji i adaptacji utworu oraz korzystanie z nich i rozporządzanie nimi; Zleceniobiorca **przenosi również własność nośników**, na których materiał został wydany.
>
> 6. Zleceniobiorca przyjmuje na siebie obowiązek **powstrzymania się od wykonywania wobec Zleceniodawcy autorskich praw osobistych** do utworów, o których mowa w ust. 2, w zakresie, w jakim utrudniałoby to korzystanie z nich w sposób przewidziany Umową — dotyczy to zwłaszcza prawa nadzoru nad sposobem korzystania z utworu — oraz **upoważnia Zleceniodawcę do rozpowszechniania tych utworów bez wskazywania autorstwa**.
>
> 7. W razie wydania Zleceniodawcy materiału, do którego nie stosuje się ust. 2, Zleceniodawcy przysługuje licencja **niewyłączna**, nieograniczona terytorialnie, upoważniająca do korzystania z materiału w zakresie niezbędnym do osiągnięcia celu, w jakim materiał ten powstał. Zapłata należna **Zleceniobiorcy** z tytułu udzielenia tej licencji mieści się w wynagrodzeniu przewidzianym w [załączniku cenowym].
>
> 8. W materiałach o charakterze promocyjnym **wizerunek lub głos** Zleceniobiorcy mogą być rozpowszechniane wyłącznie na podstawie osobnej, dobrowolnej zgody, wskazującej zakres i sposób takiego wykorzystania.

**Trzy elementy, które ratują tę klauzulę w praktyce:**

- **ust. 5** — samo przeniesienie praw majątkowych **nie daje** prawa do modyfikacji: prawa zależne wymagają odrębnego zezwolenia (art. 2 PrAut). Bez tego nabywca nie może legalnie zrobić skrótu ani adaptacji. Dochodzi przeniesienie własności nośnika — odrębne od praw (art. 52 PrAut).
- **ust. 6** — praw osobistych **nie da się przenieść ani zrzec** (art. 16 PrAut), więc konstruujemy: zobowiązanie do niewykonywania + upoważnienie do rozpowszechniania bez oznaczania autorstwa. Formuła „przenosi prawa osobiste" byłaby nieważna.
- **ust. 1 lit. c + ust. 7** — rozdzielenie: materiał **zamówiony** (przeniesienie z ust. 2) vs materiał **przekazany przy okazji** (licencja niewyłączna). Bez tego rozdziału albo nabywca nie ma nic do materiałów pobocznych, albo klauzula obejmuje wszystko i staje się nadmierna.

**Formalności, o których nie wolno zapomnieć:** przeniesienie praw i licencja wyłączna wymagają **formy pisemnej pod rygorem nieważności** (art. 53 i art. 67 ust. 5 PrAut) — mail nie wystarcza. Zob. `baza-wiedzy/15-ochrona-utworu-test.md`.

> **Wskazówka:** przy dopasowaniu tej klauzuli sprawdź odesłania między ustępami według `workflows/weryfikacja-spojnosci-odeslan.md`, a uprawnienie do wynagrodzenia za licencję zweryfikuj względem ról stron (kto udziela licencji, kto płaci). R11 stosuj przy przytaczaniu fragmentów dokumentu jako dosłownych cytatów.


---

<!-- Źródło: 09-poufnosc.md -->

---
type: Klauzula
title: Poufność
tags: [poufność, NDA, informacje-poufne, tajemnica-przedsiębiorstwa, breach-notification, wykluczenia, 72h]
contract_types: [NDA, body-leasing, licencyjna, ramowa, B2B-IT]
risk_level: wysoki
mandatory_for: [NDA]
requires: [03-definicje.md, 18-zwrot-materialow.md]
timestamp: 2026-06-27
---

# Poufność

## Kiedy stosować i na co uważać

Ochrona informacji poufnych obu stron. W IT obejmuje kod źródłowy, architekturę systemów, dane klientów, know-how technologiczny. Może być w umowie głównej lub jako osobne NDA.

### ⚠️ Red flags

Brak definicji informacji poufnych. Brak okresu obowiązywania po zakończeniu umowy. Obowiązek poufności tylko jednostronny. Brak wyłączeń (informacje publiczne, uzyskane niezależnie, wymagane prawem). Brak kary umownej — trudna egzekucja.

### Klauzula wzorcowa (generyczny IT)

> Strona Otrzymująca zobowiązuje się do: (a) zachowania Informacji Poufnych w ścisłej tajemnicy; (b) wykorzystywania ich wyłącznie w celu realizacji Umowy; (c) ujawniania ich wyłącznie osobom, których udział jest niezbędny, pod warunkiem zobowiązania ich do poufności. Obowiązek poufności obowiązuje przez okres trwania Umowy oraz 3 lata po jej wygaśnięciu. Kara umowna za naruszenie: [kwota] PLN za każdy przypadek.

## Klauzule z umów KTZR

### NDA IT (KTZR)

> Strona Otrzymująca zobowiązuje się do: zachowania Informacji Poufnych w ścisłej tajemnicy; wykorzystywania ich wyłącznie w celu realizacji Projektu; zastosowania co najmniej takiej samej staranności przy ochronie, z jaką chroni własne informacje poufne — jednak nie mniejszej niż należyta staranność wymagana od profesjonalisty.

> Zobowiązanie do zachowania poufności obowiązuje przez 5 (pięć) lat od dnia zakończenia Projektu lub rozmów między Stronami — niezależnie od przyczyny zakończenia współpracy.

> Za Informacje Poufne nie uznaje się informacji, które: (a) są publicznie dostępne w sposób inny niż w wyniku naruszenia Umowy; (b) były w posiadaniu Strony Otrzymującej przed ich ujawnieniem; (c) zostały niezależnie opracowane; (d) uzyskane od osoby trzeciej bez obowiązku poufności; (e) muszą być ujawnione na podstawie przepisów prawa. Ciężar dowodu wyłączeń spoczywa na Stronie Otrzymującej.

> Niezwłoczne — nie później niż w ciągu 72 godzin — pisemne powiadomienie Strony Ujawniającej o każdym przypadku nieuprawnionego ujawnienia, utraty, kradzieży lub uzasadnionym podejrzeniu naruszenia poufności.

> ⚠️ **Przy łączeniu z klauzulą Poufność techniczna** (sekcja poniżej): stosuj termin 24-godzinny jako lex specialis — usuń termin 72-godzinny z wersji końcowej, aby uniknąć sprzeczności.

### Body Leasing IT (KTZR)

> Usługodawca zobowiązuje się do zawarcia ze Specjalistami odrębnych umów o zachowaniu poufności (NDA) w zakresie co najmniej równoważnym z niniejszym paragrafem, przed przystąpieniem Specjalisty do świadczenia Usług.

### Umowa ramowa współpracy prowizyjnej

> Wszelkie informacje przekazane przez Zleceniodawcę w jakiejkolwiek formie, niezależnie od opatrzenia ich klauzulą „Informacje poufne”, stanowią informacje poufne i nie będą (również po okresie obowiązywania Umowy) użyte przez Partnera do innego celu niż należyta realizacja Umowy.

### Umowa licencyjno-doradcza

> Licencjobiorca zobowiązuje się do zachowania w ścisłej tajemnicy wszelkich Informacji Poufnych zarówno w trakcie trwania Umowy, jak i bezterminowo po jej zakończeniu.

### Poufność techniczna (IT — kod źródłowy, dane dostępowe, infrastruktura)

> Informacje Poufne obejmują w szczególności: (a) dane techniczne — kod źródłowy, architekturę systemów, loginy, hasła, certyfikaty SSL, klucze API, parametry środowiskowe; (b) dane operacyjne — bazy danych, warunki handlowe, know-how procesowe; (c) dane finansowe — obroty, marże, koszty operacyjne; (d) plany biznesowe — projekty nowych modułów, strategie rozwoju. W razie wątpliwości co do charakteru danej informacji domniemywa się, że stanowi Informację Poufną.

> Strona Otrzymująca nie jest uprawniona do kopiowania, eksportowania, pobierania ani przechowywania poza infrastrukturą Strony Ujawniającej żadnych danych, kodu źródłowego ani innych Informacji Poufnych. Zakaz obejmuje wszelkie formy i nośniki, w tym pliki lokalne, nośniki zewnętrzne, usługi chmurowe i prywatne repozytoria. Dozwolone są wyłącznie zatwierdzone kopie zapasowe.

> W przypadku powzięcia podejrzenia o nieuprawnionym dostępie do Informacji Poufnych, ich utraty lub ujawnienia, Strona Otrzymująca zobowiązuje się powiadomić Stronę Ujawniającą w formie dokumentowej nie później niż w ciągu 24 godzin od powzięcia informacji. Brak terminowego poinformowania traktowany jest jako odrębne naruszenie poufności.

> Strona Ujawniająca ma prawo do bieżącego monitorowania aktywności Strony Otrzymującej w zakresie korzystania z udostępnionych zasobów, w tym przeglądania logów i przeprowadzania audytów bezpieczeństwa.

> Obowiązki z niniejszego paragrafu wiążą przez cały okres obowiązywania Umowy oraz przez 10 lat od daty jej zakończenia, niezależnie od przyczyny. Dla informacji stanowiących tajemnicę przedsiębiorstwa w rozumieniu art. 11 ust. 2 u.z.n.k. obowiązek poufności jest bezterminowy.

## Zobowiązanie jednostronne (NDA składane, nie zawierane)

Odmiana używana, gdy poufność ma chronić **tylko jedną stronę** i nie ma potrzeby negocjowania dwustronnej umowy: usługodawca (kancelaria, doradca, wykonawca) **składa oświadczenie** adresatowi na etapie rozmów wstępnych. Szybsze niż NDA wzajemne, bo nie wymaga negocjacji — i psychologicznie łatwiejsze przy pozyskiwaniu klienta.

Cechy konstrukcyjne, które trzeba zachować:

> **Retroaktywność.** Ochroną objęte są Informacje Poufne ujawnione po dniu złożenia zobowiązania, **a także te udostępnione wcześniej**, w szczególności w korespondencji prowadzonej przed tym dniem.

> **Brak zobowiązania do kontraktowania.** Żadna ze Stron nie jest wskutek złożenia zobowiązania zobligowana do zawarcia umowy ani do prowadzenia dalszych rozmów. Zobowiązanie **nie skutkuje przejściem jakichkolwiek praw do przedsięwzięcia, z którym wiążą się Informacje Poufne, ani nie oznacza udzielenia licencji.**

> **Nieodwołalność.** Składającemu **nie przysługuje prawo jednostronnego odwołania ani zawężenia** niniejszego zobowiązania.

> **Skuteczność wobec następcy.** Zobowiązanie wiąże także następcę prawnego Adresata — w tym spółkę powstałą w wyniku przekształcenia, jak również podmiot powołany przez Adresata do prowadzenia przedsięwzięcia, z którym wiążą się Informacje Poufne — ze skutkiem od dnia zawiadomienia [kanał].

> **Rola przy danych osobowych.** Jeżeli Informacje Poufne zawierają dane osobowe, Składający przetwarza takie dane **jako odrębny administrator** i czyni to wyłącznie dla celu wskazanego w pkt [•]. Poza tym celem Składający nie korzysta z nich na własne potrzeby.

Ostatnia klauzula jest ważna: doradca analizujący cudzy projekt zwykle **nie jest procesorem** — jest odrębnym administratorem. Wpisanie tego wprost oszczędza sporu o umowę powierzenia (zob. `references/checklist-dpa-art28.md` — kwalifikacja ról).

### Zakres Informacji Poufnych przy projekcie IT/AI

Katalog wart skopiowania, bo pokrywa to, co strony zwykle pomijają:

> architektura rozwiązania, kod źródłowy, specyfikacje oraz dokumentacja techniczna, **w tym sposób wdrożenia i ustawienia integracji** z systemami zewnętrznymi · wykorzystywane modele wraz z parametrami ich działania, **w tym treść poleceń kierowanych do modeli (promptów)**, logika przetwarzania oraz reguły analityczne · dane powierzone przez kontrahentów · **dane identyfikujące klientów i kontrahentów**, ustalone warunki handlowe, stawki oraz model rozliczeń · plany produktowe, model biznesowy i informacje finansowe · rezultaty prac badawczo-rozwojowych, prototypy oraz wyniki testów · **sam fakt prowadzenia rozmów, jak również ich treść**.

Dwa elementy rzadko spotykane, a cenne: **prompty jako informacja poufna** (przy produktach AI to realne know-how) oraz **sam fakt rozmów** (chroni przed wyciekiem informacji o negocjacjach).

### ⚠️ Klauzula AI w NDA — zakaz karmienia modeli

Klauzula, której brak w większości NDA sprzed 2025 r., a która dziś jest niezbędna:

> Strona Otrzymująca może wprowadzać Informacje Poufne do narzędzi opartych na sztucznej inteligencji **tylko w takim przypadku, gdy dostawca danego narzędzia wyłączył wykorzystywanie przekazywanych mu danych do trenowania modeli**. Strona Otrzymująca **nie trenuje na Informacjach Poufnych modeli własnych**.

Bez tego zapisu wklejenie cudzej dokumentacji do publicznego chatbota nie narusza NDA wprost — a faktycznie wynosi informację poza kontrolę stron. Konstrukcja jest dwuczłonowa: (1) narzędzia cudze — tylko z wyłączonym treningiem, (2) modele własne — zakaz bezwarunkowy. Odpowiednik po stronie umowy powierzenia → `references/checklist-dpa-art28.md`, klauzula A1.

### Tajemnica zawodowa (gdy składającym jest radca prawny / adwokat)

> Wszystko, czego Składający dowiedział się w związku z udzielaniem pomocy prawnej, pozostaje objęte **tajemnicą zawodową radcy prawnego**, o której mowa w art. 3 ust. 3–5 ustawy o radcach prawnych. Tajemnica ta **nie jest ograniczona terminem, a radca prawny nie może być z niej zwolniony**. Niniejsze zobowiązanie w żaden sposób nie zawęża ochrony płynącej z tajemnicy zawodowej.

Relacja jest jednokierunkowa: NDA **dokłada** ochronę, nigdy jej nie zawęża. Wyjątki od poufności muszą wprost obejmować ujawnienia wymagane prawem (w tym AML), obronę przed roszczeniami klienta i postępowanie dyscyplinarne — z powiadomieniem przed ujawnieniem, o ile nie jest zakazane.

Zwrot materiałów **nie obejmuje** dokumentacji zachowywanej na podstawie przepisów lub zasad wykonywania zawodu (akta sprawy, dokumentacja rozliczeniowa, dokumentacja do obrony przed roszczeniami) — ta pozostaje objęta poufnością.


---

<!-- Źródło: 10-kary-umowne.md -->

---
type: Klauzula
title: Kary umowne
tags: [kary-umowne, non-solicitation, naruszenie-poufności, cap, miarkowanie, art-484-KC, odszkodowanie-uzupełniające]
contract_types: [NDA, body-leasing, licencyjna, ramowa-prowizja, B2B-IT]
risk_level: wysoki
mandatory_for: [NDA, body-leasing]
requires: [09-poufnosc.md, 13-non-solicitation.md]
timestamp: 2026-06-27
---

# Kary umowne

## Kiedy stosować i na co uważać

Zryczałtowane odszkodowanie za naruszenia — łatwiejsze w egzekucji niż dochodzenie szkody na zasadach ogólnych. W IT najczęściej za: naruszenie poufności, non-solicitation, opóźnienia, naruszenie SLA.

### ⚠️ Red flags

Kary tylko na jedną stronę. Brak capów na kary (kumulacja może przekroczyć wartość umowy). Brak zastrzeżenia prawa do odszkodowania uzupełniającego. Kary rażąco wygórowane (sąd może miarkować — art. 484 § 2 KC). Kary za opóźnienie bez uwzględnienia opóźnień zamawiającego.

### Klauzula wzorcowa (generyczny IT)

> Wykonawca zapłaci Zamawiającemu karę umowną w wysokości: (a) 10% wynagrodzenia brutto za każdy dzień opóźnienia w realizacji Kamienia Milowego, nie więcej niż 30% wynagrodzenia za dany Kamień Milowy; (b) [kwota] PLN za każdy przypadek naruszenia poufności; (c) równowartość 12-miesięcznego wynagrodzenia Specjalisty za naruszenie zakazu solicytacji. Zamawiającemu przysługuje prawo dochodzenia odszkodowania uzupełniającego na zasadach ogólnych.

## Klauzule z umów KTZR

### NDA IT (KTZR)

> Strona naruszająca zobowiązana jest do zapłaty kary umownej w wysokości [___] PLN za każdy przypadek naruszenia. Zapłata kary umownej nie wyłącza prawa do dochodzenia odszkodowania uzupełniającego na zasadach ogólnych.

### Body Leasing IT (KTZR)

> W przypadku naruszenia zakazu non-solicitation Usługobiorca zapłaci karę umowną w wysokości równowartości 12-miesięcznego wynagrodzenia brutto danego Specjalisty.

### Umowa ramowa współpracy prowizyjnej

> W przypadku naruszenia obowiązków poufności Partner zapłaci Zleceniodawcy karę umowną w wysokości [___] zł za każdy ujawniony przypadek naruszenia.

### Umowa licencyjno-doradcza

> W przypadku naruszenia postanowień dotyczących ochrony własności intelektualnej lub poufności, Licencjobiorca zapłaci karę umowną w wysokości [kwota] PLN za każdy przypadek naruszenia. Naliczenie kary umownej nie wyłącza prawa Licencjodawcy do dochodzenia odszkodowania przewyższającego wartość kar umownych na zasadach ogólnych.


---

<!-- Źródło: 11-odpowiedzialnosc.md -->

---
type: Klauzula
title: Odpowiedzialność i limity
tags: [odpowiedzialność, cap, szkody-pośrednie, SLA, uptime, maintenance, DSA, hosting, art-14-usdde]
contract_types: [B2B-IT, body-leasing, usługi-księgowe, maintenance, platforma, hosting]
risk_level: krytyczny
mandatory_for: [B2B-IT]
requires: [10-kary-umowne.md, 07-terminy-kamienie-milowe.md]
timestamp: 2026-06-27
---

# Odpowiedzialność i limity

## Kiedy stosować i na co uważać

Cap odpowiedzialności, wyłączenia, ubezpieczenie. Bez tego punktu odpowiedzialność jest nieograniczona — co przy projektach IT może oznaczać wielokrotność wartości umowy.

### ⚠️ Red flags

Brak limitu odpowiedzialności (= nieograniczona). Asymetryczny cap (tylko jedna strona chroniona). Brak wyłączenia szkód pośrednich. Wyłączenie rękojmi bez podstawy. Cap zbyt niski względem ryzyka projektu.

### Klauzula wzorcowa (generyczny IT)

> Całkowita odpowiedzialność Wykonawcy z tytułu Umowy jest ograniczona do kwoty równej wynagrodzeniu netto wypłaconemu Wykonawcy w okresie ostatnich 12 miesięcy. Ograniczenie nie dotyczy szkód wyrządzonych umyślnie, naruszenia poufności oraz naruszenia praw własności intelektualnej. Żadna ze Stron nie ponosi odpowiedzialności za szkody pośrednie, utracone korzyści ani utratę danych — chyba że szkoda wynikła z działania umyślnego Strony (art. 473 § 2 KC).

## Klauzule z umów KTZR

### Umowa o usługi księgowe

> Zleceniobiorca ponosi pełną odpowiedzialność odszkodowawczą za wszelkie szkody poniesione przez Zleceniodawcę, w tym zapłacone odsetki za zwłokę, nałożone kary, grzywny, sankcje oraz koszty postępowań. Odpowiedzialność nie jest w żaden sposób ograniczona.

> Zleceniobiorca oświadcza, że posiada ubezpieczenie OC z tytułu wykonywania usług księgowych na sumę gwarancyjną nie niższą niż [___] PLN. Zobowiązuje się do utrzymywania nieprzerwanego ubezpieczenia przez cały okres obowiązywania umowy.

### Umowa ramowa przewozu

> Zamawiający nie ponosi odpowiedzialności za ewentualną szkodę, którą może wyrządzić Pasażer Przewoźnikowi w zw. z realizacją umowy.

### Udostępnienie lokalu

> Zleceniobiorca ponosi pełną odpowiedzialność za wszelkie szkody powstałe w lokalu z jego winy, winy osób, którym umożliwił przebywanie w lokalu. Zleceniodawca nie ponosi żadnej odpowiedzialności za rzeczy Zleceniobiorcy wniesione do lokalu.

### Umowa współpracy operacyjnej (B2B)

> Zleceniobiorca ponosi pełną odpowiedzialność względem Zleceniodawcy oraz osób trzecich za prawidłowe i terminowe wykonywanie obowiązków. Usługi Zleceniobiorca może wykonać przy pomocy osób trzecich — w takiej sytuacji ponosi odpowiedzialność za ich działania jak za własne.

### SLA — gwarantowana dostępność systemu i czasy reakcji (maintenance IT)

> Wykonawca gwarantuje dostępność Systemu (Uptime) na poziomie nie niższym niż [___]% w skali miesiąca kalendarzowego, mierzoną przez zewnętrzny system monitorujący, z interwałami nie dłuższymi niż 5 minut. Do czasu niedostępności nie wlicza się: (a) zaplanowanych okien serwisowych uzgodnionych z co najmniej 48-godzinnym wyprzedzeniem, łącznie nie więcej niż [___] godziny miesięcznie; (b) zdarzeń stanowiących siłę wyższą; (c) awarii infrastruktury niezwiązanych z działaniem ani zaniechaniem Wykonawcy — przy czym ciężar wykazania braku związku spoczywa na Wykonawcy.

> Wykonawca zobowiązuje się do obsługi zgłoszeń zgodnie z poniższą kategoryzacją:
> - **Wada Krytyczna** (całkowita niedostępność lub kluczowych modułów): czas reakcji do [___] h (24/7/365), czas naprawy do [___] h;
> - **Wada Istotna** (błąd ograniczający funkcjonalność, niepowodujący zatrzymania procesów): czas reakcji do [___] h (Dni Robocze), czas naprawy do [___] h (Dni Robocze);
> - **Wada Kosmetyczna** (drobny błąd nieistotny dla logiki biznesowej): czas reakcji do [___] h (Dni Robocze), czas naprawy do [___] Dni Roboczych.

> W przypadku niedotrzymania parametrów SLA Zamawiający ma prawo do proporcjonalnego obniżenia wynagrodzenia za dany miesiąc o wartość odpowiadającą procentowemu udziałowi czasu niedostępności przekraczającego dopuszczalny próg — niezależnie od kar umownych.

> Wykonawca ponosi odpowiedzialność za działania i zaniechania osób, którymi posługuje się przy realizacji Umowy (w tym podwykonawców i współpracowników), jak za działania i zaniechania własne.

### Platforma aukcyjna — wyłączenie odpowiedzialności pośrednika (art. 14 u.ś.u.d.e.)

> Administrator Portalu nie ponosi odpowiedzialności za zachowania Użytkowników w ramach Portalu ani za niewykonanie lub nienależyte wykonanie przez nich umów zawartych za pośrednictwem Portalu. Administrator nie ponosi w szczególności odpowiedzialności za: jakość, bezpieczeństwo lub legalność usług oferowanych w Aukcjach; zdolność Sprzedających do zawarcia i wykonania umowy; wypłacalność Kupujących; prawdziwość i rzetelność informacji podawanych przez Użytkowników. Portal nie jest stroną umów zawieranych między Użytkownikami i nie gwarantuje, że są oni uprawnieni do zawarcia i wykonania umowy.

⚠️ Podstawa: art. 6 DSA (Rozp. 2022/2065, hosting safe harbour) — bezpośrednio stosowany od 17.02.2024 r. DSA uchyla art. 14 u.ś.u.d.e. w zakresie przez siebie objętym (art. 89 DSA); art. 14 u.ś.u.d.e. zachowuje znaczenie pomocnicze wyłącznie poza zakresem przedmiotowym DSA. W powołaniach: wskazuj DSA jako lex posterior i lex specialis; art. 14 u.ś.u.d.e. — ewentualnie pomocniczo. Wyłączenie skuteczne pod warunkiem, że Administrator: (a) nie ma rzeczywistej wiedzy o bezprawności działań Użytkownika; (b) po uzyskaniu takiej wiedzy niezwłocznie usuwa lub blokuje dostęp do treści (termin ustawowy — nie dookreślać w klauzuli; praktyka: do 24–48 h od potwierdzenia zgłoszenia). Nie obejmuje sytuacji, gdy Portal sam aktywnie uczestniczy w transakcji lub sprawuje redakcyjną kontrolę nad treścią Aukcji.

## Indemnifikacja odwrócona (klient zwalnia dostawcę)

Standardowo indemnifikacja idzie od dostawcy do klienta (naruszenie IP, dane). Istnieje jednak sytuacja odwrotna, typowa dla **usług przetwarzających dane na polecenie klienta** (SaaS, AI, transkrypcja, marketing): to klient odpowiada za legalność tego, co poleca, a dostawca ponosi ryzyko cudzego zaniedbania.

> W granicach, na jakie zezwala prawo, Zamawiający **zwolni Wykonawcę od odpowiedzialności względem osób trzecich** i zwróci mu udokumentowane wydatki, obejmujące koszty pomocy prawnej oraz **administracyjne kary pieniężne**, jeżeli Wykonawca poniósł je wskutek uchybienia przez Zamawiającego obowiązkom wskazanym w § [•] — zwłaszcza wskutek braku podstawy prawnej [przetwarzania / nagrywania], zaniechania obowiązku informacyjnego, udostępnienia danych szerszych niż zakres uzgodniony przez Strony albo posłużenia się wynikami niezgodnie z Umową.

Towarzyszy jej klauzula rozgraniczająca kompetencje:

> Wykonawca **nie ocenia zgodności z prawem** [procesu], który stosuje Zamawiający.

Dwa zastrzeżenia przy ocenie takiej klauzuli:
- **Nie działa wobec osób, których dane dotyczą** — odpowiedzialność z art. 82 RODO pozostaje niezależna od umownego podziału ryzyka między stronami. Klauzula reguluje wyłącznie rozliczenia wewnętrzne.
- **Kary administracyjne** jako przedmiot indemnifikacji bywają sporne — organ nakłada karę na konkretny podmiot za jego własne naruszenie; umowne przerzucenie ciężaru ekonomicznego to nie to samo co przeniesienie odpowiedzialności publicznoprawnej. Zob. `baza-wiedzy/10-rodo-audyt-i-odpowiedzialnosc-administracyjna.md`.

Przy audycie: indemnifikacja odwrócona **bez limitu** to ekspozycja otwarta po stronie klienta — policz ją w rachunku ekspozycji (R12).


---

<!-- Źródło: 12-wypowiedzenie-exit.md -->

---
type: Klauzula
title: Wypowiedzenie i exit plan
tags: [wypowiedzenie, exit-plan, vendor-lock-in, kod-źródłowy, przekazanie-danych, wsparcie-przejściowe, commit-history]
contract_types: [B2B-IT, body-leasing, usługi-księgowe, maintenance, platforma]
risk_level: wysoki
mandatory_for: [maintenance]
requires: [04-przedmiot-umowy.md, 09-poufnosc.md]
timestamp: 2026-06-27
---

# Wypowiedzenie i exit plan

## Kiedy stosować i na co uważać

Warunki zakończenia współpracy i obowiązki przy wyjściu. W IT krytyczny jest exit plan — przekazanie kodu, dokumentacji, danych, haseł, migracja — bez tego zamawiający zostaje z „vendor lock-in”.

### ⚠️ Red flags

Brak możliwości wypowiedzenia (umowa na czas nieokreślony bez klauzuli exit). Asymetryczne okresy wypowiedzenia. Brak exit planu — vendor lock-in. Brak obowiązku przekazania kodu źródłowego. Brak przesłanek rozwiązania natychmiastowego.

### Klauzula wzorcowa (generyczny IT)

> Każda ze Stron może wypowiedzieć Umowę z zachowaniem [___]-dniowego okresu wypowiedzenia. Rozwiązanie natychmiastowe przysługuje w przypadku: (a) istotnego naruszenia Umowy nieusuniętego w terminie [___] dni od wezwania; (b) złożenia wniosku o upadłość; (c) zaprzestania działalności. W terminie [___] dni od zakończenia Umowy Wykonawca przekaże Zamawiającemu: całość kodu źródłowego, dokumentację techniczną, dane dostępowe, kopie danych oraz udzieli wsparcia migracyjnego w wymiarze do [___] godzin.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Każda ze Stron może wypowiedzieć Umowę z zachowaniem [___]-dniowego okresu wypowiedzenia. Rozwiązanie natychmiastowe w przypadku: istotnego naruszenia nieusuniętego w [___] dni od wezwania, złożenia wniosku o upadłość, zaprzestania działalności.

> W terminie [___] dni od zakończenia Umowy Usługodawca przekaże całość kodu źródłowego, dokumentację techniczną, dane dostępowe i kopie danych.

### Umowa ramowa przewozu

> Umowa zostaje zawarta na czas nieokreślony, z możliwością jej wypowiedzenia przez każdą ze Stron z zachowaniem jednomiesięcznego okresu wypowiedzenia, ze skutkiem na koniec miesiąca kalendarzowego.

### Umowa o usługi księgowe

> Po rozwiązaniu umowy Zleceniobiorca zobowiązany jest do wydania Zleceniodawcy wszystkich oryginałów dokumentów, ksiąg, ewidencji zarówno w formie papierowej, jak i w formie edytowalnych plików elektronicznych, w terminie 14 dni. Zleceniobiorcy nie przysługuje prawo zatrzymania dokumentacji z żadnego tytułu.

### Porozumienie o rozwiązaniu umowy zlecenia

> Strony zgodnie oświadczają, że łącząca je umowa zlecenia zostaje rozwiązana za porozumieniem stron ze skutkiem na dzień [___]. Zleceniobiorca oświadcza, że wyraża zgodę działając dobrowolnie i świadomie, z pełną świadomością konsekwencji rozwiązania umowy.

⚠️ Zdanie drugie („działając dobrowolnie i świadomie...") jest klauzulą pustą (W7) — nie zamyka zarzutów z art. 82–86 KC (wady oświadczenia woli). W nowych porozumieniach pomijaj.

### Udostępnienie lokalu — cofnięcie ze skutkiem natychmiastowym

> [Udostępniający] jest uprawniony do cofnięcia udostępnienia w każdym czasie, ze skutkiem natychmiastowym, bez podania przyczyny. [Korzystający] zobowiązany jest do opróżnienia i wydania lokalu w terminie [___] dni od doręczenia oświadczenia o cofnięciu.

### Udostępnienie lokalu — wygaśnięcie z mocy prawa (dwie przyczyny)

> Udostępnienie wygasa automatycznie z dniem rozwiązania lub wygaśnięcia Umowy głównej — bez konieczności składania odrębnego oświadczenia. [Korzystający] zobowiązany jest do opróżnienia i wydania lokalu najpóźniej w ostatnim dniu obowiązywania Umowy głównej.

> Udostępnienie wygasa automatycznie w przypadku nieobecności [Korzystającego] w lokalu trwającej nieprzerwanie dłużej niż [___] dni — bez konieczności składania odrębnych oświadczeń przez żadną ze Stron.

### Platforma aukcyjna — zawieszenie i usunięcie konta

> Administrator Portalu jest uprawniony do zawieszenia konta Użytkownika w przypadku: braku płatności abonamentu w terminie lub naruszenia postanowień Regulaminu bądź przepisów prawa.

> Administrator Portalu jest uprawniony do usunięcia konta Użytkownika w przypadku: (a) odmowy zawarcia umowy ze zwycięzcą Aukcji lub niewykonania umowy zawartej w ramach Aukcji; (b) naruszenia Regulaminu lub przepisów prawa.

> W przypadku gdy Użytkownik nie zaakceptuje zmienionego Regulaminu i złoży oświadczenie o braku akceptacji — umowa wygasa, Aukcje Użytkownika zostają automatycznie zakończone po [___] dniach od złożenia oświadczenia, a konto usunięte po [___] dniach od tego dnia.

### Kompleksowy exit plan (maintenance IT / SaaS)

> Po złożeniu oświadczenia o wypowiedzeniu lub rozwiązaniu Umowy Wykonawca jest zobowiązany do:
> 1. przekazania Zamawiającemu — w terminie 3 Dni Roboczych — pełnego dostępu do infrastruktury, w tym wszystkich danych dostępowych, certyfikatów, kluczy szyfrujących, tokenów API i haseł, z pisemnym potwierdzeniem kompletności;
> 2. przekazania — w tym samym terminie — pełnego kodu źródłowego w aktualnym stanie wraz z historią zatwierdzeń (commit history), do repozytorium wskazanego przez Zamawiającego;
> 3. przekazania kompletnej dokumentacji technicznej niezbędnej do dalszego utrzymania przez osobę trzecią — w terminie [___] Dni Roboczych.

> W okresie [___] dni od daty zakończenia Umowy Wykonawca świadczy wsparcie przejściowe na rzecz Zamawiającego lub wskazanego przez niego podmiotu, obejmujące udzielanie odpowiedzi na pytania techniczne, udział w spotkaniach roboczych i pomoc przy wdrożeniu u nowego dostawcy. Wynagrodzenie za wsparcie przejściowe jest objęte ostatnią fakturą za utrzymanie i nie stanowi podstawy do odrębnych roszczeń Wykonawcy.

> Po upływie okresu wsparcia przejściowego Wykonawca trwale i nieodwracalnie usuwa wszelkie dane, kody źródłowe i dokumentację Zamawiającego ze wszystkich urządzeń, nośników i systemów Wykonawcy oraz podmiotów powiązanych — z zastosowaniem metod uniemożliwiających odtworzenie. W terminie [___] Dni Roboczych od trwałego usunięcia danych Wykonawca przekazuje Zamawiającemu pisemne oświadczenie potwierdzające wykonanie tego obowiązku, ze wskazaniem metody usunięcia.

> Zamawiający jest uprawniony do przeprowadzenia niezależnego audytu systemów Wykonawcy w celu weryfikacji wykonania obowiązku trwałego usunięcia danych, na co Wykonawca wyraża bezwarunkową zgodę.


---

<!-- Źródło: 13-non-solicitation.md -->

---
type: Klauzula
title: Non-solicitation / Zakaz konkurencji
tags: [non-solicitation, zakaz-konkurencji, body-leasing, outsourcing, kara-umowna, podmioty-powiązane, compliance]
contract_types: [body-leasing, wdrożenie, maintenance, ramowa-prowizja]
risk_level: wysoki
mandatory_for: [body-leasing]
requires: [10-kary-umowne.md]
timestamp: 2026-06-27
---

# Non-solicitation / Zakaz konkurencji

## Kiedy stosować i na co uważać

Ochrona przed przejmowaniem pracowników/współpracowników drugiej strony. W body leasing i outsourcingu IT to kluczowy punkt — ryzyko, że zamawiający „przejmie” specjalistę z pominięciem pośrednika.

### ⚠️ Red flags

Brak klauzuli non-solicitation w umowie body leasing (=brak ochrony biznesu). Zakaz zbyt szeroki (może być uznany za nieważny). Brak kary umownej (trudna egzekucja). Okres zakazu dłuższy niż 24 miesiące (ryzyko podważenia).

### Klauzula wzorcowa (generyczny IT)

> Usługobiorca zobowiązuje się, że w okresie obowiązywania Umowy oraz przez 12 miesięcy po jej zakończeniu nie będzie, bezpośrednio ani pośrednio, zatrudniać, angażować ani składać ofert współpracy Specjalistom świadczącym Usługi na podstawie niniejszej Umowy, bez uprzedniej pisemnej zgody Usługodawcy. W przypadku naruszenia, Usługobiorca zapłaci karę umowną równą 12-krotności ostatniego miesięcznego wynagrodzenia danego Specjalisty.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> W okresie obowiązywania Umowy oraz przez [___] miesięcy od dnia jej rozwiązania, Usługobiorca zobowiązuje się do niezatrudniania, nienawiązywania współpracy B2B ani nieskładania ofert współpracy Specjalistom świadczącym usługi na podstawie Umowy.

> Zakaz nie stanowi ograniczenia działalności gospodarczej Usługobiorcy. Usługobiorca może zatrudnić Specjalistę za pisemną zgodą Usługodawcy, po uiszczeniu opłaty kompensacyjnej.

### Umowa ramowa współpracy prowizyjnej

> Partner zobowiązuje się do prowadzenia działalności w zakresie oferowania potencjalnym Klientom produktów i usług objętych przedmiotem Umowy na zasadzie wyłączności — Partner nie może oferować potencjalnym Klientom technologii i usług innych podmiotów.

### Umowa rezerwacyjna (nieruchomości)

> Właściciel udziela Spółce wyłączności na okres [___] miesięcy do prowadzenia audytów nieruchomości i negocjacji warunków umowy przedwstępnej.

### Zakaz konkurencji dostawcy IT — zakres rozszerzony (umowa wdrożeniowa / maintenance)

> ⚠️ **Okres zakazu:** zalecane max. 2 lata. Przy braku odrębnego wynagrodzenia karencyjnego i szerokim zakresie "Działalności Konkurencyjnej" — sąd może zredukować lub unieważnić (art. 58 § 2 k.c., art. 353¹ k.c.). Patrz Red flags powyżej.

> W okresie obowiązywania Umowy oraz przez [___] lat od daty jej zakończenia, niezależnie od przyczyny, Wykonawca zobowiązuje się do nieprowadzenia Działalności Konkurencyjnej oraz do powstrzymania się od działań mogących narazić interesy Zamawiającego. Działalność Konkurencyjna oznacza: (a) tworzenie, rozwijanie, wdrażanie, licencjonowanie lub sprzedaż oprogramowania funkcjonalnie tożsamego lub zbliżonego do Systemu; (b) świadczenie usług informatycznych lub doradczych na rzecz podmiotów prowadzących działalność konkurencyjną wobec Zamawiającego; (c) zakładanie, przystępowanie lub uczestniczenie w podmiotach prowadzących działalność z lit. a–b; (d) wykorzystywanie — bezpośrednio, pośrednio lub na cudzą rzecz — Systemu, jego modułów, baz danych, logiki działania, architektury lub know-how Zamawiającego.

> Zakaz konkurencji obowiązuje Wykonawcę oraz wszystkie Podmioty Powiązane. Podmiot Powiązany oznacza każdą osobę lub podmiot, w którym Wykonawca posiada udział kapitałowy lub osobowy, pełni funkcję zarządczą lub doradczą, lub na rzecz której świadczy usługi. Naruszenie zakazu przez Podmiot Powiązany traktowane jest na równi z naruszeniem przez Wykonawcę. Wynagrodzenie za zachowanie zakazu po zakończeniu Umowy uwzględnione jest w wynagrodzeniu głównym i nie stanowi podstawy do odrębnych roszczeń Wykonawcy.

### Zakaz solicytacji klientów i kontrahentów (umowa wdrożeniowa / maintenance)

> Wykonawca zobowiązuje się, przez okres [___] lat od daty zakończenia Umowy, do powstrzymania się od jakichkolwiek działań polegających na nakłanianiu pracowników, współpracowników (B2B), klientów oraz kontrahentów Zamawiającego do rozwiązania umów z Zamawiającym lub nawiązania współpracy z Wykonawcą lub podmiotami z nim powiązanymi.

### Okresowe oświadczenie o przestrzeganiu zakazu (compliance IT)

> Wykonawca składa Zamawiającemu pisemne oświadczenie o przestrzeganiu zakazu konkurencji za każdy okres rozliczeniowy, a po zakończeniu Umowy — za każdy kolejny trzymiesięczny okres obowiązywania zakazu oraz za ostatni niepełny okres, w terminie [___] dni od zakończenia danego okresu. W razie niezłożenia oświadczenia w terminie Zamawiający wezwie Wykonawcę do jego złożenia w dodatkowym terminie [7] dni, a po jego bezskutecznym upływie może żądać kary umownej określonej w § [___]. Niezłożenie oświadczenia nie wstrzymuje wymagalności wynagrodzenia za wykonane usługi. Złożenie oświadczenia niezgodnego z prawdą uprawnia Zamawiającego do rozwiązania Umowy ze skutkiem natychmiastowym oraz do żądania kary umownej określonej w § [___].

⚠️ Nie wiązać obowiązku raportowego z wstrzymaniem zapłaty: zatrzymanie wynagrodzenia za wykonane usługi rodzi spór o odsetki, m.in. na gruncie ustawy o przeciwdziałaniu nadmiernym opóźnieniom w transakcjach handlowych. Wysokość obu kar wpisać w umowie (zob. [10-kary-umowne.md](10-kary-umowne.md)).


---

<!-- Źródło: 14-rodo.md -->

---
type: Klauzula
title: Dane osobowe / RODO
tags: [RODO, DPA, administrator, procesor, art-28-RODO, EOG, data-breach, wizerunek, zgoda, art-6-RODO]
contract_types: [B2B-IT, body-leasing, platforma, hosting, SaaS]
risk_level: krytyczny
mandatory_for: [B2B-IT, SaaS, platforma]
requires: [03-definicje.md]
timestamp: 2026-06-27
---

# Dane osobowe / RODO

## Kiedy stosować i na co uważać

Określenie ról stron (administrator vs procesor), zasad przetwarzania i bezpieczeństwa danych. Od 2018 r. obowiązkowe w każdej umowie IT, gdzie dochodzi do przetwarzania danych osobowych.

### ⚠️ Red flags

Brak jakiegokolwiek uregulowania RODO. Brak DPA jako załącznika. Nieokreślone role stron. Brak zakazu transferu poza EOG. Brak procedury data breach notification. Podpowierzenie bez zgody.

### Klauzula wzorcowa (generyczny IT)

> W zakresie, w jakim Wykonawca przetwarza dane osobowe w imieniu Zamawiającego, Wykonawca działa jako Podmiot Przetwarzający w rozumieniu art. 28 RODO. Szczegółowe zasady przetwarzania określa Umowa Powierzenia Przetwarzania Danych Osobowych stanowiąca Załącznik nr [X]. Podpowierzenie wymaga uprzedniej pisemnej zgody Zamawiającego. Wykonawca nie przekazuje danych poza Europejski Obszar Gospodarczy bez zgody Zamawiającego.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> W zakresie, w jakim Specjalista uzyskuje dostęp do danych osobowych przetwarzanych przez Usługobiorcę, Strony zawierają odrębną umowę powierzenia przetwarzania danych osobowych zgodnie z art. 28 RODO, stanowiącą Załącznik nr 3.

### Zgoda na wizerunek

> Podstawą prawną przetwarzania danych osobowych jest art. 6 ust. 1 lit. a RODO (zgoda osoby, której dane dotyczą). Czas przechowywania danych: do czasu wycofania zgody lub ustania celu przetwarzania.

⚠️ Podstawę przetwarzania wizerunku należy wskazać jako **jedną** z liter art. 6 ust. 1 RODO — lit. a (zgoda) i lit. f (uzasadniony interes) wykluczają się wzajemnie dla tej samej czynności. Powołanie obu jednocześnie sprawia, że wycofanie zgody staje się bezskuteczne (administrator nadal może powoływać lit. f), co narusza art. 7 ust. 3 RODO. Dla wizerunku pracownika w celach promocyjnych właściwa jest wyłącznie **lit. a**. Jeśli przetwarzanie może być oparte na lit. f — nie pobieraj zgody.

> W dowolnym momencie może Pani/Pan wycofać zgodę poprzez zgłoszenie faktu Administratorowi. Wycofanie zgody nie wpływa na zgodność z prawem przetwarzania mającego miejsce przed jej cofnięciem.

## Klauzula informacyjna (art. 13 / 14 RODO) — nagrywanie i analiza AI

Baza dotąd pokrywała umowy między stronami; to jest dokument kierowany **do osoby, której dane dotyczą**. Wymagany zawsze przy nagrywaniu rozmów, a przy analizie AI — z dodatkowymi elementami.

**Rozdziel dwie sytuacje:** dane zbierane **od osoby** (art. 13 — rozmówca, pracownik) i dane otrzymane **od kogoś innego** (art. 14 — np. dane osoby trzeciej wspomnianej w rozmowie). Przy nagrywaniu rozmów zwykle występują obie naraz.

### Komunikat przed rozmową (wersja krótka)

> Administratorem Pani/Pana danych osobowych jest [•]. Niniejsza rozmowa jest rejestrowana, a jej zapis może podlegać automatycznej transkrypcji oraz analizie z wykorzystaniem systemów sztucznej inteligencji. Szerszą informację zamieszczono pod adresem: [•].

Komunikat musi paść **przed merytoryczną częścią** rozmowy. Samo „rozmowa może być nagrywana" nie wystarcza, gdy w grę wchodzi analiza AI — to odrębna operacja i odrębna informacja.

### Elementy klauzuli pełnej

| Blok | Treść |
|---|---|
| Administrator | oznaczenie administratora i sposób kontaktu z nim (art. 13 ust. 1 lit. a); inspektor ochrony danych, o ile został powołany (lit. b) |
| Cele i podstawy | **każdy cel opisany osobno**: utrwalenie przebiegu rozmowy oraz poczynionych ustaleń · rozpatrywanie reklamacji, a także ustalenie/dochodzenie/obrona roszczeń · badanie jakości i cele szkoleniowe · realizacja obowiązków prawnych. Do każdego z nich — wskazana podstawa z art. 6 (oraz art. 9, jeżeli ma zastosowanie) |
| Udział AI | **bez niedomówień**: zapis rozmowy jest transkrybowany, a następnie poddawany analizie językowej przez system AI; jaki jest zakres tej analizy; że rezultat pełni rolę pomocniczą i **nie stanowi jedynej przesłanki** rozstrzygnięcia |
| Czego AI nie robi | system nie rozpoznaje emocji ani nie prowadzi identyfikacji i kategoryzacji biometrycznej (o ile odpowiada to stanowi faktycznemu — a powinno) |
| Odbiorcy | podmioty świadczące usługi i przetwarzające dane na polecenie administratora (transkrypcja, hosting, model), wraz ze wskazaniem kategorii odbiorców |
| Transfery | przekazanie poza EOG — ze wskazaniem mechanizmu z rozdz. V, gdy do takiego przekazania dochodzi |
| Okresy przechowywania | **osobno dla każdej kategorii**: nagrania / transkrypcje / wyniki analiz (okresy bywają odmienne — zob. `22-monitoring-pracownikow.md`) |
| Prawa | prawo dostępu, sprostowania, usunięcia, ograniczenia przetwarzania, sprzeciwu oraz przenoszenia danych; a także wniesienie skargi do PUODO |
| Dobrowolność | informacja, czy przekazanie danych stanowi wymóg ustawowy/umowny, oraz skutki odmowy ich podania |
| Zautomatyzowane decyzje | art. 22 — czy w ogóle mają miejsce; przy odpowiedzi przeczącej należy to jasno zakomunikować |

### ⚠️ Red flags klauzuli informacyjnej

Jedna podstawa prawna „na wszystko" zamiast przypisania podstawy do celu. Brak wzmianki o AI przy rozmowie faktycznie analizowanej modelem. Jeden okres retencji dla nagrań i wyników analiz. Brak informacji dla **rozmówcy** (skupienie tylko na pracowniku). Pominięcie art. 14 przy danych osób trzecich padających w rozmowie. Klauzula wręczana po rozmowie zamiast przed.

### Powiązanie z warstwą kontraktową

Klauzula informacyjna to **obowiązek administratora**, nie procesora. Procesor (dostawca AI) zwykle zastrzega w umowie, że **nie ocenia zgodności z prawem procesu** stosowanego przez administratora i nie odpowiada za brak podstawy prawnej ani niespełnienie obowiązku informacyjnego — zob. `references/checklist-dpa-art28.md` oraz `baza-klauzul/11-odpowiedzialnosc.md` (indemnifikacja odwrócona).


---

<!-- Źródło: 15-sila-wyzsza.md -->

---
type: Klauzula
title: Siła wyższa
tags: [siła-wyższa, force-majeure, zwolnienie-z-odpowiedzialności, notyfikacja-7-dni]
contract_types: [licencyjna, ramowa, nieruchomości, B2B-IT]
risk_level: niski
mandatory_for: []
requires: [11-odpowiedzialnosc.md]
timestamp: 2026-06-27
---

# Siła wyższa

## Kiedy stosować i na co uważać

Okoliczności niezależne od stron uniemożliwiające wykonanie umowy.

## Klauzule z umów KTZR

### Umowa licencyjno-doradcza

> Żadna ze Stron nie ponosi odpowiedzialności za niewykonanie lub nienależyte wykonanie zobowiązań, w przypadku gdy zostało to spowodowane działaniem Siły Wyższej. Strona dotknięta Siłą Wyższą zobowiązana jest do pisemnego powiadomienia drugiej Strony w terminie 7 dni od zaistnienia zdarzenia.

### Umowa rezerwacyjna (nieruchomości)

> W przypadku wystąpienia nieprzewidzianych przez Strony przeszkód w realizacji umowy, umowa podlega przedłużeniu o czas wystąpienia przeszkody.


---

<!-- Źródło: 16-ugody.md -->

---
type: Klauzula
title: Ugody i porozumienia
tags: [ugoda, art-917-KC, VAT, zadośćuczynienie, odszkodowanie, wizerunek, roszczenia, cofnięcie-zgody, warunek-zawieszający]
contract_types: [ugoda, porozumienie]
risk_level: wysoki
mandatory_for: [ugoda]
requires: [02-preambuly.md, 17-postanowienia-koncowe.md]
timestamp: 2026-06-27
---

# Ugody i porozumienia

## Klauzule z umów KTZR

### Porozumienie (ugoda — wady lokalu)

> Zapłata następuje wyłącznie w celu uniknięcia dalszego sporu i nie stanowi uznania przez Sprzedających jakichkolwiek roszczeń Kupujących — ani wprost, ani w sposób dorozumiany — w tym w szczególności nie stanowi uznania długu w rozumieniu przepisów prawa cywilnego.

> Z chwilą dokonania zapłaty wszelkie roszczenia Kupujących wynikające ze zdarzeń opisanych w § 1 zostają w całości zaspokojone i wyczerpane. Spór uznaje się za całkowicie i polubownie zakończony.

> Porozumienie stanowi ugodę w rozumieniu art. 917 Kodeksu cywilnego. Każda ze Stron ponosi własne koszty jego zawarcia.

### Porozumienie o rozwiązaniu umowy zlecenia

> Strony oświadczają, że nie mają wobec siebie żadnych dalszych roszczeń wynikających z rozwiązanej umowy zlecenia.

## VAT w ugodach o mieszanych tytułach płatności

Gdy ugoda zawiera **dwa lub więcej tytułów płatności o różnym reżimie podatkowym** (typowo: odszkodowanie / zadośćuczynienie + wynagrodzenie za korzystanie z dobra niematerialnego), wymaga to świadomej decyzji co do alokacji VAT i jej zapisania w treści.

### Typowe tytuły i ich reżim VAT

| Tytuł | VAT |
|---|---|
| Odszkodowanie za szkodę majątkową (lucrum cessans, damnum emergens) | **Nie podlega** — nie jest wynagrodzeniem za świadczenie (interpr. ogólna MF + linia orzecznicza NSA) |
| Zadośćuczynienie za naruszenie dobra osobistego (wizerunek, dobre imię) | **Nie podlega** — szkoda niemajątkowa, brak ekwiwalentności świadczeń |
| Wynagrodzenie za korzystanie z wizerunku / praw autorskich / licencji w okresie objętym ugodą | **Podlega** — usługa w rozumieniu art. 8 ustawy o VAT |
| Wynagrodzenie za zrzeczenie się roszczeń / „odstępne" | **Podlega** — świadczenie usługi (zaniechania) |
| Zwrot kosztów postępowania / Pokrycie kosztów pełnomocnika | **Nie podlega** — zwrot kosztów, nie wynagrodzenie |

### Wariant redakcyjny: jednolita kwota „brutto"

> ✅ *„Zamawiający zobowiązuje się zapłacić Wykonawcy łączną kwotę [X] zł (słownie: [X słownie]) brutto, łącznie ze wszystkimi należnościami podatkowymi."*

— Zamyka furtkę interpretacyjną *„a może to było netto"*. Ryzyko VAT po stronie odbiorcy (Wykonawca dolicza sobie VAT z kwoty *brutto*, czyli liczy VAT *„w stu"*).

**Stosuj gdy:** klient (wystawca dokumentu księgowego) godzi się ponieść ryzyko, że część kwoty objętej VAT „skonsumuje" VAT należny.

### Wariant redakcyjny: rozdzielenie tytułów z alokacją

> ✅ *„Z kwoty [X] zł:
>   1) [Y] zł stanowi wynagrodzenie za korzystanie z wizerunku Wykonawcy w Okresie Przejściowym (do tej kwoty Wykonawca doliczy VAT zgodnie z obowiązującą stawką);
>   2) [Z] zł stanowi zadośćuczynienie i odszkodowanie, nie podlegające VAT."*

— Czyste, ale wymaga decyzji co do podziału (do uzgodnienia z księgowym klienta).

**Stosuj gdy:** klient chce mieć jasność i kontrolę nad reżimem VAT lub gdy stawka VAT dla części świadczenia jest niestandardowa.

### Wariant redakcyjny: odroczenie decyzji

> ✅ *„Strony uzgodnią alokację należności na poszczególne tytuły przed wystawieniem pierwszego dokumentu księgowego. Brak osobnego uzgodnienia oznacza, że pełna kwota traktowana jest jako [tytuł nie podlegający VAT / podlegający VAT]."*

**Stosuj gdy:** podpisanie ugody jest pilne, a kwestia VAT wymaga konsultacji z księgowym, której nie można przeprowadzić przed podpisaniem.

### Reguła operacyjna

Przy każdej ugodzie o płatnościach przekraczających 5 000 zł i obejmującej co najmniej jeden tytuł podlegający VAT — **zawsze konsultuj alokację z księgowym klienta** przed finalizacją tekstu. Nie ma „bezpiecznego defaultu" — wybór wariantu zależy od profilu klienta, charakteru świadczeń i relacji stron.

## Redakcyjny dylemat: „cofnięcie zgody" vs „oświadczenie braku zgody"

Przy ugodach kończących spór o naruszenie dóbr osobistych (zwłaszcza wizerunek — art. 81 PrAut) konstrukcja preambuły musi być spójna z konstrukcją prawną podstawy cofnięcia.

**„Cofnięcie zgody"** zakłada, że zgoda **była wcześniej udzielona** (formalnie lub dorozumianie). W preambule wymaga punktu potwierdzającego udzielenie zgody (lub neutralnego: *„Materiały były rozpowszechniane za wiedzą Wykonawcy"*).

**„Oświadczenie braku zgody na dalsze rozpowszechnianie"** to oświadczenie woli na przyszłość, ex nunc — nie wymaga uprzedniej zgody. Spójne z autonomią reżimu wizerunku.

### Kiedy stosować który wariant

- **„Cofnięcie zgody":** gdy mamy pisemną zgodę z poprzedniego okresu lub fakt udzielenia zgody jest bezsporny i opisany w preambule.
- **„Oświadczenie braku zgody":** gdy formalnej zgody nie było (była dorozumiana), lub gdy preambuła nie potwierdza wprost udzielenia zgody.

Patrz: `references/baza-wiedzy/11-wizerunek-a-prawa-autorskie.md` (punkt o redakcji odwołania zgody).

## Anti-pattern: dublowanie mechanizmów sankcji

W ugodach z elementem zgody warunkowej (np. zgoda na korzystanie z wizerunku/utworu) + osobnym paragrafem o wygaśnięciu — łatwo zduplikować mechanizm sankcji za niewykonanie obowiązków pieniężnych.

**Anti-pattern:**

§ 2 ust. 1 zd. 2:
> ❌ *„Zgoda jest skuteczna pod warunkiem terminowego wykonania przez Zamawiającego obowiązków z § 3, na zasadach z § 6."*

§ 6 ust. 2 pkt 1):
> *„zgoda udzielona w § 2 wygasa z dniem wygaśnięcia Porozumienia"*

**Problem:** dwa różne mechanizmy prawne robią to samo („nie zapłacisz → zgoda przepada"), ale **konstrukcyjnie niespójnie**:
- § 2: warunek zawieszający (art. 89 KC) — *„zgoda staje się skuteczna gdy warunek się ziści"*
- § 6: wygaśnięcie — *„zgoda była skuteczna, ale przestała być"*

Druga strona w sporze może wybrać tę interpretację, która jest dla niej korzystna: *„skoro zgoda jest pod warunkiem zawieszającym, to do dnia pełnej zapłaty zgody w ogóle nie ma — czyli cały okres przejściowy jest bez zgody."*

**Reguła operacyjna:**

- **Jeden mechanizm sankcji = jeden paragraf.**
- Jeśli mechanizm wygaśnięcia jest osadzony w osobnym paragrafie (§ 6) — w klauzuli zgody (§ 2) pisz ją **bez warunku**, jako czystą zgodę ograniczoną czasowo.
- Wygaśnięcie reguluje § 6, który aktywuje się przy niewykonaniu obowiązków pieniężnych — automatycznie pociąga za sobą wygaśnięcie zgody (jeśli § 6 to wprost stanowi).

**Pattern (po naprawie):**

§ 2 ust. 1:
> ✅ *„[Strona] wyraża zgodę na dalsze udostępnianie… w okresie od dnia zawarcia Porozumienia do dnia [data graniczna] włącznie (dalej: „Okres Przejściowy")."*

§ 6 ust. 2 pkt 1) (bez zmian):
> *„zgoda udzielona w § 2 wygasa z dniem wygaśnięcia Porozumienia, a [Druga Strona] zobowiązana jest do natychmiastowego zaprzestania korzystania z Materiałów"*

**Korzyść poboczna (strategiczna):** dla klienta, którego głównym celem jest **otrzymać należne świadczenie pieniężne** (a nie utrzymywać retoryczną kontrolę nad zgodą), prostsza konstrukcja bez warunku ułatwia podpisanie przez drugą stronę. Mniej powodów dla niej do oporu = szybsze podpisanie = szybsze rozliczenie.

**Reguła generalizująca:** dla każdego mechanizmu w ugodzie zadaj sobie pytanie *„czy ten sam efekt nie jest już osiągnięty w innym paragrafie?"* — jeśli tak, jeden z dwóch zapisów jest do wycięcia.


---

<!-- Źródło: 17-postanowienia-koncowe.md -->

---
type: Klauzula
title: Postanowienia końcowe
tags: [prawo-właściwe, właściwość-sądu, cesja, klauzula-salwatoryjna, forma-zmian, reklamacja, e-podpis]
contract_types: [wszystkie]
risk_level: niski
mandatory_for: [wszystkie]
requires: []
timestamp: 2026-06-27
---

# Postanowienia końcowe

## Kiedy stosować i na co uważać

Prawo właściwe, właściwość sądu, forma zmian, klauzula salwatoryjna, cesja.

## Klauzule z umów KTZR

### Body Leasing IT (KTZR)

> Umowa podlega prawu polskiemu. Wszelkie spory Strony poddają rozstrzygnięciu sądu właściwego dla siedziby [Usługodawcy/Usługobiorcy]. Zmiany Umowy wymagają formy pisemnej pod rygorem nieważności.

### Umowa ramowa przewozu

> Sądem właściwym do rozstrzygania ewentualnych sporów będzie sąd właściwy dla siedziby Zamawiającego. Umowę sporządzono w dwóch jednobrzmiących egzemplarzach, po jednym dla każdej ze Stron.

### Cesja

> W sprawach nieuregulowanych niniejszą Umową mają zastosowanie przepisy Kodeksu cywilnego, w szczególności art. 509 i następne.

⚠️ Klauzula `W sprawach nieuregulowanych` powtarza normę KC obowiązującą z mocy prawa — jest zbędna. W nowych umowach używaj zamiast niej: `Umowa podlega prawu polskiemu.` (szczególnie gdy umowa ma element transgraniczny). Pisownia: `Kodeksu cywilnego` (małą literą).

### Umowa rezerwacyjna (nieruchomości)

> Spółce przysługuje prawo cesji całości albo części praw i obowiązków wynikających z niniejszej umowy. Cesja nie wymaga zgody Właściciela.

> Strony zobowiązują się do wzajemnego informowania o wszelkich zmianach danych teleadresowych w ciągu 14 dni. W przypadku braku poinformowania, doręczenie dokonane na dotychczasowy adres uznaje się za skuteczne.

### NDA IT (KTZR)

> Żadna ze Stron nie może dokonać cesji praw lub obowiązków wynikających z Umowy bez uprzedniej pisemnej zgody drugiej Strony.

> W przypadku gdy którekolwiek z postanowień Umowy okaże się nieważne lub nieskuteczne, nie wpływa to na ważność pozostałych postanowień. Strony zobowiązują się do zastąpienia takiego postanowienia innym, które w sposób najbardziej zbliżony odzwierciedla jego cel gospodarczy.

> Umowa została sporządzona w dwóch jednobrzmiących egzemplarzach w formie pisemnej, po jednym dla każdej ze Stron. Za wyraźną pisemną zgodą obu Stron, Umowa może być również zawarta w formie elektronicznej z wykorzystaniem kwalifikowanego podpisu elektronicznego.

### Udostępnienie lokalu

> W przypadku wystąpienia sporu sądowego właściwy do rozpoznania sprawy będzie Sąd ustalony według siedziby Zleceniodawcy.

### Platforma aukcyjna — procedura reklamacyjna

> W przypadku zastrzeżeń do usług Administratora Portalu Użytkownik składa reklamację w formie pisemnej (na adres siedziby Administratora) lub elektronicznej (na wskazany adres e-mail). Reklamacja powinna zawierać co najmniej: opis zastrzeżeń, dane identyfikujące Użytkownika (login, dane korespondencyjne) oraz żądane działanie. Administrator rozpatruje reklamację w terminie 14 dni roboczych od jej otrzymania; w przypadku gdy dane zawarte w reklamacji są niewystarczające, Administrator wzywa do uzupełnienia — termin rozpatrzenia biegnie od dnia dostarczenia uzupełnienia. Odpowiedź wysyłana jest tą samą drogą co reklamacja (e-mail lub pismo).

### Platforma aukcyjna — zmiana Regulaminu i ogłoszenie zmian

> Administrator jest uprawniony do jednostronnej zmiany Regulaminu. Zmieniony Regulamin wchodzi w życie w terminie [___] dni od dnia ogłoszenia zmian w odpowiedniej sekcji Portalu. Administrator informuje Użytkowników o zmianach wiadomością e-mail na adres wskazany przy rejestracji. Zmiana wysokości opłat abonamentowych nie dotyczy Abonamentów już opłaconych przez Użytkowników.

⚠️ Drafting note: jeśli Regulamin ma się zmieniać jednostronnie, nie uzależniać zmian od porozumienia stron (np. aneksu w formie pisemnej), bo to wewnętrznie sprzeczne. Klauzula powinna wskazywać przyczyny i zakres dopuszczalnych zmian oraz sposób doręczenia nowego wzorca zgodny z art. 384 KC. Przy umowach o charakterze ciągłym, także B2B, zmieniony wzorzec wiąże, jeżeli zachowano wymagania z art. 384 KC, a druga strona nie wypowiedziała umowy w najbliższym terminie wypowiedzenia (art. 384¹ KC). Jeżeli usługa podlega rozporządzeniu P2B (2019/1150), dostawca powiadamia użytkowników biznesowych na trwałym nośniku o proponowanych zmianach co najmniej 15 dni wcześniej, a gdy zmiany wymagają dostosowań technicznych lub handlowych — z odpowiednio dłuższym wyprzedzeniem (art. 3 ust. 2, wyjątki w art. 3 ust. 4). Wobec konsumentów prawo jednostronnej zmiany bez ważnej przyczyny wskazanej w umowie jest w razie wątpliwości niedozwolone (art. 385³ pkt 10 KC); przy treściach i usługach cyfrowych dochodzą przepisy ustawy o prawach konsumenta.

## ⭐ Zasada KTZR — doręczenia z rygorem skuteczności

Klauzula, której **nie wolno pominąć w żadnej umowie**. Bez niej strona, która zmieniła adres i nie poinformowała o tym, może skutecznie twierdzić, że nie otrzymała wypowiedzenia, wezwania do zapłaty czy oświadczenia o odstąpieniu — a ciężar wykazania doręczenia spada na nadawcę.

Konstrukcja ma **trzy człony**, wszystkie konieczne:

1. **adresy wskazane w umowie** jako adresy do doręczeń,
2. **obowiązek** poinformowania o zmianie (z formą i terminem),
3. **rygor**: brak zawiadomienia → przesyłka wysłana na ostatni znany adres uważana za **skutecznie doręczoną**.

> **Klauzula wzorcowa — doręczenia (generyczna)**
>
> 1. Jako adresy właściwe do doręczeń Strony podają: [Strona A] — [•]; [Strona B] — [•].
> 2. Strona, której adres do doręczeń uległ zmianie, zawiadomi o tym drugą Stronę bezzwłocznie, najpóźniej w ciągu [7] dni, z zachowaniem formy [pisemnej / dokumentowej]. Zmiana adresu nie jest traktowana jako zmiana Umowy.
> 3. **Jeżeli Strona nie dopełni obowiązku wskazanego w ust. 2, pismo skierowane na ostatnio podany przez nią adres traktuje się jako doręczone skutecznie** po upływie [14] dni liczonych od daty nadania, ze skutkami, jakie przewidują Umowa oraz przepisy prawa.

Wariant dla komunikacji elektronicznej (umowy IT, ramowe, SaaS):

> Jako adresy poczty elektronicznej właściwe do doręczeń Strony podają: [•]. Oświadczenie lub zawiadomienie wysłane pod taki adres uznaje się za doręczone z chwilą, w której zostało wprowadzone do środka komunikacji elektronicznej w sposób umożliwiający odbiorcy zapoznanie się z jego treścią. O zmianie adresu e-mail należy zawiadomić drugą Stronę; **dopóki zawiadomienie nie nastąpi, doręczenia pod adres dotychczasowy zachowują skuteczność**. Zastrzeżenia tego nie stosuje się do oświadczeń, dla których Umowa albo przepisy prawa zastrzegają formę pisemną.

### ⚠️ Red flags doręczeń

Adresy tylko w komparycji, bez wskazania ich jako adresów **do doręczeń**. Obowiązek zawiadomienia o zmianie **bez rygoru** („Strony poinformują się o zmianie adresu") — deklaracja bez sankcji nie rozwiązuje problemu dowodowego. Rygor bez terminu (od kiedy uważa się za doręczone). Klauzula elektroniczna **bez wyłączenia** oświadczeń wymagających formy pisemnej (wypowiedzenie, odstąpienie, przeniesienie praw autorskich — art. 53 PrAut) — rodzi spór o skuteczność. Brak zastrzeżenia, że zmiana adresu nie jest zmianą umowy (inaczej każda przeprowadzka wymaga aneksu).

### Granice skuteczności

Fikcja doręczenia działa **między stronami** — nie zmienia wymogów doręczeń w postępowaniu sądowym ani terminów procesowych. Przy konsumencie i przedsiębiorcy-osobie fizycznej niezawodowym (art. 385⁵ KC) klauzula nadmiernie surowa (np. doręczenie z chwilą wysłania, bez żadnego okresu) może być oceniana jako niedozwolona — zob. `references/normy-bezwzglednie.md`.


---

<!-- Źródło: 18-zwrot-materialow.md -->

---
type: Klauzula
title: Zwrot materiałów i dokumentacji
tags: [zwrot-dokumentów, usunięcie-danych, NDA, dokumentacja, prawo-zatrzymania, potwierdzenie-pisemne]
contract_types: [NDA, body-leasing, usługi-księgowe]
risk_level: średni
mandatory_for: [NDA]
requires: [09-poufnosc.md, 12-wypowiedzenie-exit.md]
timestamp: 2026-06-27
---

# Zwrot materiałów i dokumentacji

## Klauzule z umów KTZR

### NDA IT (KTZR)

> Niezwłocznie (nie później niż w ciągu 7 dni roboczych) po zakończeniu Projektu — Strona Otrzymująca zobowiązana jest do zwrotu wszystkich nośników, dokumentów i materiałów zawierających Informacje Poufne lub trwałego, nieodwracalnego usunięcia Informacji Poufnych z wszelkich systemów informatycznych — z zastosowaniem metod uniemożliwiających ich odtworzenie.

> Strona Otrzymująca zobowiązana jest do pisemnego potwierdzenia wykonania obowiązków zwrotu lub zniszczenia. Na żądanie Strony Ujawniającej, Strona Otrzymująca przedłoży oświadczenie osoby upoważnionej potwierdzające trwałe usunięcie danych.

### Umowa o usługi księgowe

> Zleceniobiorcy nie przysługuje prawo zatrzymania dokumentacji Zleceniodawcy z jakiegokolwiek tytułu, w tym w szczególności z tytułu ewentualnych zaległości w płatności wynagrodzenia.

### Udostępnienie lokalu

> Najpóźniej w terminie [___] dni od rozwiązania lub wygaśnięcia Umowy głównej [Korzystający] zabierze z lokalu wniesione rzeczy i wyda lokal [Udostępniającemu] w stanie niepogorszonym, z uwzględnieniem zużycia wynikającego z prawidłowego używania. Wydanie lokalu Strony potwierdzą protokołem zdawczo-odbiorczym.

> Jeżeli po wydaniu lokalu pozostaną w nim rzeczy [Korzystającego], [Udostępniający] wezwie go do ich odbioru w terminie [___] dni, wskazując miejsce i godziny odbioru. Do czasu odbioru [Udostępniający] przechowuje rzeczy na koszt [Korzystającego].

⚠️ Umowa nie daje prawa do samodzielnego usunięcia korzystającego z lokalu ani do rozporządzenia jego rzeczami. Nie wolno samowolnie naruszać posiadania (art. 342 KC), a naruszenie rodzi roszczenie o przywrócenie stanu poprzedniego (art. 344 KC). Rzecz nieodebrana w terminie nie staje się przez to porzucona, bo porzucenie wymaga zamiaru wyzbycia się własności (art. 180 KC). Gdy korzystający nie wydaje lokalu, drogą jest powództwo o wydanie i egzekucja (art. 1046 KPC). Przy lokalu mieszkalnym dochodzi ochrona z ustawy o ochronie praw lokatorów, zob. komentarz w [04-przedmiot-umowy.md](04-przedmiot-umowy.md#udostępnienie-lokalu--charakter-prawny-użyczenie-nie-najem).


---

<!-- Źródło: 19-cesja-wierzytelnosci.md -->

---
type: Klauzula
title: Cesja wierzytelności
tags: [cesja, przelew-wierzytelności, art-509-KC, art-516-KC, dłużnik, zawiadomienie, zakaz-potrąceń]
contract_types: [cesja]
risk_level: wysoki
mandatory_for: [cesja]
requires: [03-definicje.md, 17-postanowienia-koncowe.md]
timestamp: 2026-06-27
---

# Cesja wierzytelności

## Klauzule z umów KTZR

### Cesja

> Cedent oświadcza, że roszczenie jest: (a) wymagalne; (b) wolne od praw osób trzecich; (c) nie zostały dotąd przeniesione na rzecz osób trzecich; (d) nie są obciążone zastawem.

> Cesjonariusz wstępuje w ogół praw przysługujących Cedentowi w stosunku do Roszczeń, w tym w szczególności prawo do dochodzenia ich na drodze sądowej i egzekucyjnej.

> Cedent zobowiązuje się do pisemnego powiadomienia Dłużnika o dokonaniu niniejszej cesji w terminie [___] dni od jej zawarcia, ze wskazaniem Cesjonariusza jako nowego wierzyciela.

⚠️ Uzupełnij o: art. 509 § 2 KC (cesja przenosi wierzytelność wraz ze wszystkimi związanymi prawami, w tym zaległymi odsetkami) i art. 516 KC (zbywca odpowiada za istnienie wierzytelności, nie za wypłacalność dłużnika — rozszerzenie odpowiedzialności zbywcy wymaga wyraźnego zastrzeżenia). Rozważ klauzulę zakazującą Dłużnikowi potrąceń po zawiadomieniu o cesji.


---

<!-- Źródło: 20-regulamin-usdde-aup.md -->

---
type: Klauzula
title: Regulamin usług elektronicznych / AUP
tags: [regulamin, u.ś.u.d.e., AUP, hosting, SaaS, DSA, AI-Act, domeny, notice-action, konsument, ODR]
contract_types: [SaaS, hosting, platforma, regulamin]
risk_level: wysoki
mandatory_for: [SaaS, hosting, platforma]
requires: [03-definicje.md, 11-odpowiedzialnosc.md, 14-rodo.md]
timestamp: 2026-06-27
---

# Regulamin usług elektronicznych / AUP (hosting, serwery, domeny, AI)

## Kiedy stosować i na co uważać

Regulamin usług świadczonych drogą elektroniczną — hosting, VPS, serwery dedykowane, rejestracja i utrzymanie domen, SaaS, moduły AI. Obowiązkowy na podstawie art. 8 u.ś.u.d.e. Pełni podwójną funkcję: wzorca umowy (art. 384 k.c.) i wykonania obowiązku ustawowego. Postanowień nieudostępnionych klientowi przed zawarciem umowy nie można na niego powoływać.

### ⚠️ Red flags

Brak dostępnego publicznie regulaminu (obowiązek ustawowy). Regulamin bez procedury notice & action (wymóg DSA). Zakaz treści bezprawnych bez żadnego katalogu. Brak uzasadnienia decyzji o blokadzie treści (wymóg DSA art. 17). Wyłączenie odpowiedzialności za wady produktu bez wyłączenia winy umyślnej — nieskuteczne wobec konsumentów. Brak trybu zmiany regulaminu z prawem wypowiedzenia. Klauzula „usługodawca może wedle uznania" bez wskazania przesłanek. Ściana tekstu bez struktury — naruszenie standardu przejrzystości DSA.

### Klauzula wzorcowa — zakaz treści bezprawnych (generyczny)

> Usługobiorca jest zobowiązany do korzystania z usług zgodnie z obowiązującymi przepisami prawa, postanowieniami niniejszego Regulaminu oraz dobrymi obyczajami. Zakazane jest w szczególności: (a) przechowywanie lub transmisja treści naruszających prawa autorskie lub prawa pokrewne; (b) przechowywanie lub transmisja treści naruszających dobra osobiste osób trzecich; (c) rozsyłanie niezamówionej korespondencji elektronicznej (spam); (d) przeprowadzanie lub inicjowanie ataków na systemy informatyczne (DDoS, skanowanie portów, brute-force); (e) rozpowszechnianie złośliwego oprogramowania; (f) przechowywanie treści o charakterze karnoprawnym, w tym pornografii dziecięcej i treści nawołujących do nienawiści. W przypadku usług opartych na systemach AI: zakaz obejmuje wprowadzanie do systemu AI danych o charakterze bezprawnym oraz wykorzystywanie wyników systemu AI do generowania lub dystrybucji treści objętych powyższymi zakazami.

### Klauzula wzorcowa — wyłączenie odpowiedzialności hostingu (generyczny)

> Usługodawca nie ponosi odpowiedzialności za treści przechowywane przez usługobiorców na infrastrukturze usługodawcy, pod warunkiem że usługodawca nie posiada wiedzy o bezprawnym charakterze tych treści lub — po uzyskaniu wiarygodnej wiadomości o ich bezprawności — niezwłocznie uniemożliwi dostęp do tych treści. Usługodawca nie jest zobowiązany do ogólnego nadzoru nad przechowywanymi danymi ani do ich aktywnego poszukiwania. Usługodawca jest uprawniony do dobrowolnego monitorowania treści i podejmowania dobrowolnych czynności sprawdzających, przy zachowaniu wyłączenia odpowiedzialności, o którym mowa w zdaniu pierwszym.

## Klauzule KTZR — regulaminy usług IT

### Definicje — System AI i Usługi AI

⚠️ Definicja poniżej pochodzi z konkretnej umowy i ma charakter własny (nie odwołuje się do AI Act). Przy nowych umowach preferuj definicję z art. 3 pkt 1 AI Act — patrz sekcja „Definicja Systemu AI — odesłanie do AI Act" poniżej.

> „System AI" — funkcjonalność systemu teleinformatycznego Usługodawcy oparta na modelu obliczeniowym zdolnym do przetwarzania danych wejściowych i generowania wyników, w szczególności treści, klasyfikacji, prognoz lub rekomendacji, udostępniana Usługobiorcom w ramach Usług.

> „Usługi AI" — usługi świadczone drogą elektroniczną polegające na udostępnianiu Usługobiorcom Systemu AI lub wyników jego działania za pośrednictwem systemu teleinformatycznego Usługodawcy.

> „AUP" (Acceptable Use Policy / Zasady dopuszczalnego korzystania) — zasady prawidłowego korzystania z Usług, stanowiące integralną część niniejszego Regulaminu.

> „SLA" (Service Level Agreement) — deklarowany poziom świadczenia Usług w zakresie dostępności, czasów reakcji na zgłoszenia i parametrów technicznych, określony w § [___].

### Zawarcie umowy i moment związania regulaminem

> Umowa o świadczenie Usług zostaje zawarta z chwilą rejestracji Konta przez Usługobiorcę i akceptacji niniejszego Regulaminu, co jest równoznaczne z zapoznaniem się z jego treścią i wyrażeniem zgody na jego postanowienia. Usługodawca potwierdza zawarcie umowy wiadomością e-mail na adres wskazany przez Usługobiorcę przy rejestracji.

> Regulamin jest udostępniony nieodpłatnie pod adresem [___] w wersji umożliwiającej jego pobranie, odtworzenie i utrwalenie. Usługobiorca niebędący konsumentem potwierdza fakt zapoznania się z Regulaminem przez złożenie oświadczenia przy rejestracji lub złożeniu zamówienia.

### Parametry SLA dla usług hostingowych

> Usługodawca gwarantuje dostępność infrastruktury hostingowej (Uptime) na poziomie nie niższym niż [___]% w skali miesiąca kalendarzowego, mierzoną przez zewnętrzny system monitorujący. Do czasu niedostępności nie wlicza się: (a) zaplanowanych okien serwisowych uzgodnionych z co najmniej 48-godzinnym wyprzedzeniem, łącznie nie więcej niż [___] godziny miesięcznie, planowanych poza godzinami szczytu; (b) niedostępności wynikającej z działania siły wyższej; (c) przerw spowodowanych działaniami Usługobiorcy lub osób, za które ponosi on odpowiedzialność.

### Parametry SLA dla usług AI

> Usługodawca deklaruje dostępność Systemu AI na poziomie określonym w Cenniku dla danego planu usług. Parametry techniczne (dostępność interfejsu, czas odpowiedzi, limity zapytań miesięcznych) mają charakter wiążący w zakresie wynikającym z SLA. Usługodawca nie gwarantuje osiągnięcia określonego poziomu merytorycznej poprawności lub trafności wyników generowanych przez System AI — wyniki mają charakter pomocniczy i wymagają weryfikacji przez Usługobiorcę.

### Zasady korzystania z systemów AI — AUP (blok szczegółowy)

> Usługobiorca korzystający z Usług AI zobowiązuje się do:
> 1. nieprzekazywania do Systemu AI danych lub treści o charakterze bezprawnym;
> 2. niekorzystania z Systemu AI w celu generowania lub dystrybucji spamu, phishingu, złośliwego oprogramowania ani treści bezprawnych;
> 3. niestosowania Systemu AI do masowego generowania treści wprowadzających w błąd co do tożsamości autora lub podszywania się pod osoby lub podmioty trzecie;
> 4. weryfikowania wyników Systemu AI przed ich zastosowaniem w procesach decyzyjnych mających istotne skutki prawne, finansowe lub medyczne;
> 5. niepodejmowania prób obejścia technicznych zabezpieczeń Systemu AI.

> Usługobiorca ponosi wyłączną odpowiedzialność za treści przekazywane do Systemu AI jako dane wejściowe oraz za sposób i skutki zastosowania wyników Systemu AI wobec osób trzecich.

### Procedura notice & action — zgłaszanie treści nielegalnych

> Każda osoba, której prawa zostały naruszone przez treści przechowywane przez Usługobiorców w ramach Usług, może zgłosić ten fakt Usługodawcy na adres: [___] lub przez formularz dostępny pod adresem [___]. Zgłoszenie powinno zawierać: (a) dane umożliwiające identyfikację zgłaszającego; (b) wskazanie treści objętej zgłoszeniem; (c) wskazanie przepisu prawa lub prawa, które zostało naruszone; (d) oświadczenie zgłaszającego o działaniu w dobrej wierze.

> Usługodawca rozpatruje zgłoszenie bez zbędnej zwłoki. W przypadku podjęcia decyzji o ograniczeniu dostępu do treści, Usługodawca informuje Usługobiorcę, którego treści dotyczą zgłoszenie, o powodach decyzji, jej zakresie i trybie odwoławczym — chyba że poinformowanie groziłoby ujawnieniem informacji objętych tajemnicą służbową lub zagroziłoby czynnościom organów ścigania.

### Zawieszenie i rozwiązanie umowy ze skutkiem natychmiastowym

> Usługodawca jest uprawniony do zawieszenia świadczenia Usług ze skutkiem natychmiastowym, bez konieczności uprzedniego wezwania, w przypadku: (a) rażącego lub powtarzającego się naruszenia AUP; (b) zaległości w opłacie wymagalnej przez więcej niż [___] dni; (c) prowadzenia przez Usługobiorcę działalności zagrażającej bezpieczeństwu systemów Usługodawcy lub systemów osób trzecich; (d) urzędowego nakazu lub zabezpieczenia sądowego zobowiązującego do usunięcia lub zablokowania dostępu do treści.

> Usługodawca informuje Usługobiorcę o zawieszeniu Usług i jego przyczynie wiadomością e-mail na adres wskazany przy rejestracji lub komunikatem w Panelu klienta, z jednoczesnym podaniem terminu, w którym Usługobiorca może usunąć naruszenie. Bezskuteczny upływ terminu uprawnia Usługodawcę do rozwiązania umowy.

### Zasady świadczenia usług domenowych — rola pośrednika

> Usługodawca rejestruje i utrzymuje domeny jako akredytowany rejestrator lub partner rejestratora uprawnionego przez właściwy rejestr. W zakresie rejestracji i utrzymania domen zastosowanie mają regulaminy właściwych rejestrów (wskazane w Cenniku lub Panelu klienta), które mają pierwszeństwo przed postanowieniami niniejszego Regulaminu w zakresie warunków rejestracji i utrzymania nazwy domeny.

> W przypadku braku opłaty za przedłużenie domeny w terminie wskazanym w Cenniku, Usługodawca podejmuje próbę powiadomienia Usługobiorcy na co najmniej [___] dni przed datą wygaśnięcia. Po wygaśnięciu domeny jej odzyskanie może być niemożliwe lub wiązać się z dodatkowymi kosztami, za co Usługodawca nie ponosi odpowiedzialności.

### Zmiana Regulaminu

> Usługodawca jest uprawniony do zmiany Regulaminu w przypadku: (a) zmian obowiązujących przepisów prawa; (b) zmian w ofercie usług lub infrastrukturze technicznej; (c) modyfikacji lub aktualizacji Systemów AI; (d) zmian w regulaminach rejestrów domenowych; (e) decyzji organów regulacyjnych.

> O każdej zmianie Regulaminu Usługodawca informuje Usługobiorców nie później niż [___] dni przed datą wejścia zmiany w życie — wiadomością e-mail na adres wskazany przy rejestracji lub komunikatem w Panelu klienta. Usługobiorca, który nie akceptuje zmian, ma prawo wypowiedzieć umowę ze skutkiem na dzień wejścia zmian w życie.

### Uprawnienia konsumenta — prawo odstąpienia

> Usługobiorca będący konsumentem ma prawo odstąpić od umowy zawartej na odległość w terminie 14 dni od jej zawarcia, bez podawania przyczyny, składając jednoznaczne oświadczenie na adres e-mail [___]. Prawo odstąpienia nie przysługuje, w przypadku gdy Usługodawca — za wyraźną uprzednią zgodą konsumenta, z jednoczesnym poinformowaniem o utracie prawa odstąpienia — wykonał usługę w pełni przed upływem terminu do odstąpienia.

### Postanowienia końcowe

> Regulamin podlega prawu polskiemu. Wszelkie spory wynikające z niniejszego Regulaminu rozstrzygane są przez sąd właściwy dla siedziby Usługodawcy, z uwzględnieniem przepisów ochronnych dla konsumentów w zakresie właściwości miejscowej sądu. Konsument może skorzystać z pozasądowych metod rozwiązywania sporów (ODR: https://commission.europa.eu/consumers/odr).

> W przypadku gdy którekolwiek z postanowień Regulaminu zostanie uznane za nieważne lub bezskuteczne, pozostałe postanowienia zachowują moc (klauzula salwatoryjna). W sprawach nieuregulowanych zastosowanie mają przepisy Kodeksu cywilnego i ustawy o świadczeniu usług drogą elektroniczną.

---

## Zasady redakcji regulaminów — wnioski z praktyki KTZR

### Struktura umowna w serwisach z rejestracją i planami (SaaS)

W serwisach oferujących rejestrację Konta i Plany Abonamentowe stosuj dwupoziomową strukturę umowną — zdefiniowaną w § Definicje i opisaną hierarchicznie w § Zawarcie umowy:

**§ Definicje:**
> „Umowa ramowa" — umowa o świadczenie Usług zawarta z chwilą rejestracji Konta i akceptacji Regulaminu; określa ogólne warunki korzystania z Platformy i stanowi podstawę dla Umów Planowych.

> „Umowa Planowa" — umowa szczegółowa zawierana w ramach Umowy ramowej z chwilą aktywacji wybranego Planu Abonamentowego; określa zakres Usług i wynagrodzenie odpowiadające danemu Planowi.

**§ Zawarcie umowy:**
> 1. Umowa ramowa zostaje zawarta z chwilą rejestracji Konta i akceptacji Regulaminu. Usługodawca potwierdza zawarcie wiadomością e-mail na adres wskazany przy rejestracji w terminie nie dłuższym niż [___] dzień roboczy.
> 2. Zakres Usług w każdym okresie rozliczeniowym określa Umowa Planowa, zawierana z chwilą aktywacji wybranego Planu przez Usługodawcę. W przypadku zmiany Planu nowa Umowa Planowa zastępuje poprzednią ze skutkiem od początku kolejnego okresu rozliczeniowego.

❌ Anti-pattern: jedno zdanie scalające rejestrację i wybór Planu w jedną "chwilę zawarcia umowy" — miesza dwie odrębne czynności prawne.

### Definicja Systemu AI — odesłanie do AI Act (Rozp. 2024/1689)

Nie definiuj Systemu AI własną definicją ogólną — użyj definicji z art. 3 pkt 1 AI Act i wskaż role stron:

> „System AI" — system sztucznej inteligencji w rozumieniu art. 3 pkt 1 Rozporządzenia Parlamentu Europejskiego i Rady (UE) 2024/1689 z dnia 13 czerwca 2024 r. w sprawie sztucznej inteligencji (AI Act), zintegrowany z Platformą, służący do [opis funkcjonalności]; dostępny wyłącznie w [Planach X].
> Usługodawca pełni rolę dostawcy w rozumieniu art. 3 pkt 3 AI Act; Usługobiorca korzystający z Systemu AI pełni rolę podmiotu wdrażającego w rozumieniu art. 3 pkt 4 AI Act.

⚠️ Klasyfikację ryzyka (niskie / wysokie) weryfikuj każdorazowo pod kątem Załącznika III AI Act dla konkretnego przypadku użycia — nie stosuj domyślnie "niskie ryzyko". Wysokie ryzyko (np. zastosowanie w procesach kadrowych, kredytowych, sądowych) uruchamia obowiązki z art. 9–16 AI Act po stronie dostawcy.

### AUP dla Systemu AI — klauzula obowiązków podmiotu wdrażającego

> Usługobiorca jako podmiot wdrażający System AI w rozumieniu art. 3 pkt 4 AI Act zobowiązuje się do:
> 1) niestosowania Systemu AI do celów zabronionych na podstawie art. 5 AI Act — w szczególności do manipulacji behawioralnej, biometrycznej kategoryzacji osób ani systemów oceny społecznej;
> 2) nieprzekazywania do Systemu AI danych szczególnych kategorii w rozumieniu art. 9 RODO, chyba że dokumentacja techniczna Platformy wyraźnie to dopuszcza;
> 3) weryfikacji wyników Systemu AI przed ich zastosowaniem w procesach wywołujących skutki prawne, finansowe lub organizacyjne wobec osób fizycznych — wymóg nadzoru ludzkiego (human oversight); uwaga: art. 26 ust. 1 lit. d AI Act dotyczy wyłącznie systemów wysokiego ryzyka (Załącznik III AI Act) — dla systemów niskiego ryzyka nadzór ludzki jest dobrą praktyką, nie obowiązkiem ustawowym;
> 4) niepodejmowania prób inżynierii odwrotnej ani obchodzenia technicznych zabezpieczeń Systemu AI;
> 5) niezwłocznego powiadomienia Usługodawcy [kanał + termin] o każdym działaniu Systemu AI niezgodnym z jego deklarowanym przeznaczeniem lub mogącym stanowić poważny incydent w rozumieniu art. 3 pkt 49 AI Act.

### Treści wprowadzane do platformy — oświadczenie o uprawnieniach (nie licencja)

❌ Anti-pattern — "licencja na przetwarzanie danych": miesza dwa różne reżimy prawne:
- dane osobowe → podstawa przetwarzania wynika z DPA (art. 28 RODO) — nie potrzeba licencji
- treści chronione prawem autorskim → tu jest podstawa dla odrębnej klauzuli, ale nie "licencja na przetwarzanie"

✅ Prawidłowa konstrukcja — oświadczenie o uprawnieniach do treści:
> Usługobiorca oświadcza, że dysponuje prawami lub uprawnieniami do treści wprowadzanych do Platformy w zakresie umożliwiającym ich przetwarzanie przez Usługodawcę — w tym utrwalanie, zwielokrotnianie i analizę przez System AI — wyłącznie w celu świadczenia Usług. Usługodawca nie nabywa żadnych praw do tych treści ponad zakres niezbędny do świadczenia Usług.

Zamiana z licencji (przyznanie praw) na gwarancję (zapewnienie, że Usługobiorca sam ma uprawnienia) — poprawna konstrukcja, bo to Usługobiorca odpowiada za legalność wprowadzanych treści.


---

<!-- Źródło: 21-polityka-ai.md -->

---
type: Klauzula
title: Polityka korzystania ze sztucznej inteligencji (wzór KTZR)
tags: [AI Act, polityka AI, art. 4 AI Act, art. 50 AI Act, art. 5 AI Act, RODO, dane chronione, incydent, compliance, deployer]
contract_types: [polityka wewnętrzna, AI compliance, regulamin wewnętrzny]
risk_level: wysoki
mandatory_for: [podmiot stosujący AI, deployer AI Act]
requires: [14-rodo.md, 11-odpowiedzialnosc.md, 20-regulamin-usdde-aup.md]
timestamp: 2026-07-17
---

# Polityka korzystania ze sztucznej inteligencji (wzór KTZR)

## Kiedy stosować i na co uważać

Wzór wewnętrznej polityki AI dla podmiotu stosującego (deployera) narzędzia AI — kancelaria prawna, firma IT, MŚP z pracownikami używającymi ChatGPT/Copilot/Gemini i podobnych. Od 2 lutego 2025 r. obowiązuje art. 4 AI Act (obowiązek zapewnienia kompetencji w zakresie AI). Art. 50 AI Act (oznaczanie treści, chatboty, deepfake) obowiązuje od 2 sierpnia 2026 r.

Polityka dotyczy wyłącznie roli **podmiotu stosującego (deployera)** — jeśli firma tworzy lub komercjalizuje własny system AI (rola dostawcy), stosują się odrębne, znacznie cięższe wymagania.

### ⚠️ Red flags

Brak imiennie wskazanego Opiekuna Polityki (martwy dokument bez właściciela). Polityka bez realnego Rejestru narzędzi AI — każde użycie ChatGPT poza kontrolą. Zakaz wrzucania danych osobowych bez umowy powierzenia (art. 28 RODO) — kliknięcie „akceptuję regulamin" SaaS tego nie zastępuje. Definicja „Celów służbowych" zbyt wąska — luka „prywatny laptop, prywatne konto" pozwala omijać zakazy. Brak konkretnego terminu zgłoszenia incydentu (samo „niezwłocznie" bez liczby dni jest źródłem sporów). Zastosowania HR (rekrutacja, ocena pracowników) włączone bez odrębnych procedur — to systemy wysokiego ryzyka (zał. III AI Act; obowiązki stosowane od 2 grudnia 2027 r. po Digital Omnibus). Polityka bez daty przeglądu i trybu aktualizacji po zmianie przepisów.

### Pole do uzupełnienia przed wdrożeniem

Przed przyjęciem polityki koniecznie uzupełnij:
- `[nazwa i forma prawna przedsiębiorcy]`, `[miejscowość, adres]`
- `[data]` i `[organ / osoba przyjmująca]`
- `[……………….]` — imię i nazwisko/stanowisko Opiekuna Polityki
- `[……]` — termin zgłoszenia incydentu (np. 24 godziny lub 2 dni robocze)
- `[………………….] miesięcy` — częstotliwość przeglądu Polityki (zalecane: 6–12)
- `[…..]` — data wejścia w życie
- Rejestr narzędzi AI (Zał. 1) — wypełniony listą faktycznie używanych narzędzi

---

## Wzór KTZR — pełna treść

---

**POLITYKA KORZYSTANIA ZE SZTUCZNEJ INTELIGENCJI**  
w [nazwa i forma prawna przedsiębiorcy] z siedzibą w [miejscowość, adres]  
przyjęta w dniu [data] przez [organ / osobę przyjmującą, np. zarząd]

---

### §1. Cel i zakres

1. Polityka określa zasady korzystania z Narzędzi AI przez osoby wykonujące pracę lub świadczące usługi na rzecz Firmy, niezależnie od podstawy prawnej współpracy.

2. Celem Polityki jest bezpieczne i zgodne z prawem wykorzystanie Narzędzi AI w działalności Firmy, w tym realizacja obowiązków wynikających z AI Act, w szczególności w zakresie kompetencji w obszarze AI (art. 4) oraz przejrzystości (art. 50).

3. Polityka obejmuje każde Narzędzie AI używane do Celów służbowych — także narzędzia bezpłatne, przeglądarkowe oraz funkcje AI wbudowane w inne oprogramowanie.

4. Polityka dotyczy korzystania z Narzędzi AI w roli podmiotu stosującego w rozumieniu AI Act. W przypadku gdy Firma tworzy własne systemy AI lub wprowadza je do obrotu (rola dostawcy), stosuje się odrębne procedury.

5. Objęcie danego rozwiązania Polityką nie przesądza o jego kwalifikacji jako systemu AI w rozumieniu AI Act; kwalifikacji na potrzeby AI Act dokonuje się odrębnie, z uwzględnieniem definicji ustawowej i konkretnego sposobu zastosowania.

---

### §2. Definicje

- **Polityka** — niniejsza polityka korzystania ze sztucznej inteligencji.
- **Firma** — podmiot wskazany na wstępie Polityki.
- **System AI** — system sztucznej inteligencji w rozumieniu art. 3 pkt 1 AI Act, tj. system maszynowy, „który został zaprojektowany do działania z różnym poziomem autonomii po jego wdrożeniu oraz który może wykazywać zdolność adaptacji po jego wdrożeniu, a także który na potrzeby wyraźnych lub dorozumianych celów wnioskuje, jak generować na podstawie otrzymanych danych wejściowych wyniki, takie jak predykcje, treści, zalecenia lub decyzje, które mogą wpływać na środowisko fizyczne lub wirtualne".
- **Narzędzie AI** — System AI, a także każda inna aplikacja, funkcja lub usługa, która jest oparta na sztucznej inteligencji albo która wykorzystuje bezpośrednio lub pośrednio System AI, jego elementy lub inne komponenty oparte na sztucznej inteligencji, wykorzystywana w Firmie, w szczególności generująca tekst, obraz, dźwięk, wideo lub kod albo wspierająca analizę danych i podejmowanie decyzji — niezależnie od tego, czy samo stanowi System AI w rozumieniu AI Act.
- **Dane chronione** — dane osobowe, informacje objęte tajemnicą przedsiębiorstwa Firmy lub jej kontrahentów, informacje objęte obowiązkiem zachowania poufności (w tym na podstawie umów NDA), a także inne informacje oznaczone jako poufne. W przypadku wątpliwości dane uznaje się za Dane chronione.
- **Rejestr narzędzi AI** — wykaz Narzędzi AI dopuszczonych do użytku służbowego, stanowiący Załącznik nr 1.
- **Opiekun Polityki** — osoba wskazana w §8 ust. 1.
- **Cele służbowe** — wykorzystanie Narzędzia AI w związku z wykonywaniem pracy lub świadczeniem usług na rzecz Firmy, w szczególności do wytwarzania, przetwarzania lub przekazywania treści, kodu, danych lub dokumentów związanych z działalnością Firmy albo jej klientów, jak również do wspierania analizy lub podejmowania decyzji w tej działalności — niezależnie od wykorzystywanego urządzenia, miejsca i pory korzystania oraz od tego, czy korzystanie jest odpłatne. Za korzystanie do Celów służbowych uważa się w każdym przypadku takie, w którym do Narzędzia AI wprowadza się informacje dotyczące Firmy, jej pracowników, współpracowników lub klientów.
- **AI Act** — rozporządzenie Parlamentu Europejskiego i Rady (UE) 2024/1689 z dnia 13 czerwca 2024 r. w sprawie ustanowienia zharmonizowanych przepisów dotyczących sztucznej inteligencji (Dz. Urz. UE L z 12.7.2024).
- **RODO** — rozporządzenie Parlamentu Europejskiego i Rady (UE) 2016/679 z dnia 27 kwietnia 2016 r. (ogólne rozporządzenie o ochronie danych).

---

### §3. Narzędzia dopuszczone i zakazane

1. Do Celów służbowych wolno korzystać wyłącznie z Narzędzi AI ujętych w Rejestrze narzędzi AI.

2. Wniosek o dopisanie nowego narzędzia do Rejestru składa się do Opiekuna Polityki; do czasu dopisania korzystanie z narzędzia do Celów służbowych jest niedozwolone.

3. Zakazane jest korzystanie z Narzędzi AI:
   a) w sposób naruszający prawo, w tym praktyki zakazane w rozumieniu art. 5 AI Act (m.in. manipulacja technikami podprogowymi, wykorzystywanie słabości osób, scoring społeczny, rozpoznawanie emocji w miejscu pracy);
   b) do podejmowania albo istotnego wspierania decyzji dotyczących osób, w szczególności w rekrutacji i ocenie pracowników (systemy wysokiego ryzyka w rozumieniu załącznika III AI Act), chyba że Firma wprowadzi odrębne zasady spełniające wymogi AI Act dla takiego zastosowania;
   c) za pośrednictwem prywatnych kont użytkowników — korzystanie jest dopuszczalne wyłącznie z kont i konfiguracji zatwierdzonych przez Firmę, chyba że Opiekun Polityki udzieli uprzedniej, udokumentowanej zgody na inne rozwiązanie.

4. Przed dopisaniem Narzędzia AI do Rejestru Opiekun Polityki ocenia kategorię ryzyka według AI Act (niedopuszczalne / wysokie / ograniczone / minimalne) — odrębnie dla każdego zatwierdzanego zastosowania narzędzia — i odnotowuje ją w Rejestrze wraz z zatwierdzonym celem użycia. Narzędzia lub zastosowania kwalifikowane jako systemy wysokiego ryzyka wymagają odrębnych procedur i nie mogą być dopuszczone wyłącznie na podstawie Polityki.

5. Wyliczenia zastosowań zakazanych w ust. 3 mają charakter przykładowy. Brak danego zastosowania na liście nie oznacza jego dopuszczalności; w przypadku wątpliwości wymagana jest uprzednia konsultacja z Opiekunem Polityki.

---

### §4. Zasady bezpieczeństwa danych

1. Do Narzędzi AI nie wolno wprowadzać Danych chronionych, w szczególności: danych osobowych klientów i pracowników, treści umów i dokumentów objętych poufnością, kodu źródłowego objętego zobowiązaniami wobec kontrahentów, danych finansowych nieujawnionych publicznie.

2. Wyjątek od ust. 1 wymaga łącznie:
   a) narzędzia ujętego w Rejestrze z adnotacją o dopuszczeniu danej kategorii danych,
   b) podstawy prawnej przetwarzania,
   c) zgody Opiekuna Polityki,
   d) w przypadku danych osobowych — zawarcia z dostawcą Narzędzia AI umowy powierzenia przetwarzania danych osobowych, w przypadku gdy jest ona wymagana (art. 28 RODO).

3. Dane przed wprowadzeniem do Narzędzia AI należy w pierwszej kolejności zanonimizować. W przypadku gdy pełna anonimizacja nie jest możliwa, dane należy zminimalizować, a gdy jest to adekwatne — spseudonimizować; danych spseudonimizowanych nie traktuje się jako anonimowych.

4. Przed dopuszczeniem Narzędzia AI do przetwarzania danych osobowych Opiekun Polityki ocenia, czy wymagane jest przeprowadzenie oceny skutków dla ochrony danych (DPIA, art. 35 RODO).

5. Obowiązki wynikające z odrębnych umów o zachowaniu poufności (NDA) pozostają nienaruszone.

---

### §5. Weryfikacja wyników przez człowieka

1. Wynik pracy Narzędzia AI podlega weryfikacji przez osobę korzystającą z narzędzia przed jego wykorzystaniem w zakresie: prawdziwości, aktualności, praw osób trzecich oraz zgodności z instrukcjami Firmy.

2. Osoba wykorzystująca wynik Narzędzia AI przeprowadza kontrolę przewidzianą Polityką przed przekazaniem treści dalej (klientowi, kontrahentowi, publicznie) i odpowiada za naruszenie tego obowiązku na zasadach wynikających z właściwych przepisów prawa, umowy oraz regulacji wewnętrznych; powołanie się na błąd Narzędzia AI nie zwalnia z obowiązku kontroli. Polityka nie rozszerza odpowiedzialności ponad granice wynikające z bezwzględnie obowiązujących przepisów.

3. Osoba tworząca z udziałem Narzędzia AI utwory przeznaczone do dalszego wykorzystania (w szczególności kod, teksty, grafiki) dokumentuje własny twórczy wkład w ich powstanie (np. historię zmian, decyzje projektowe) oraz oznacza fragmenty wygenerowane przez Narzędzie AI w sposób przyjęty w Firmie. Wytwór wygenerowany w całości przez Narzędzie AI, bez twórczego wkładu człowieka, może nie podlegać ochronie prawnoautorskiej.

4. Zakazane jest wprowadzanie do Narzędzi AI cudzych utworów bez podstawy prawnej oraz generowanie treści naśladujących twórczość konkretnych osób w sposób mogący naruszać ich prawa. Nie przyjmuje się, że wynik Narzędzia AI jest wolny od praw osób trzecich — przed wykorzystaniem wyniku weryfikuje się ryzyko naruszenia tych praw (przy kodzie: w tym licencji open source).

---

### §6. Oznaczanie treści tworzonych z AI

1. Treści wygenerowane lub istotnie zmienione przez Narzędzia AI, przeznaczone do udostępnienia poza Firmę, oznacza się w sposób widoczny dla odbiorcy, w przypadku gdy:
   a) obowiązek oznaczenia wynika z prawa (w tym z art. 50 AI Act),
   b) charakter treści może wprowadzać odbiorcę w błąd co do jej pochodzenia lub autentyczności, albo
   c) obowiązek oznaczenia dla danego zastosowania określił Opiekun Polityki.
   Czysto pomocnicze użycie Narzędzia AI (np. korekta językowa) nie wymaga oznaczenia.

2. W przypadku gdy Firma udostępnia System AI przeznaczony do bezpośredniej interakcji z osobami fizycznymi (np. chatbota), zapewnia — odpowiednio do swojej roli — informację, że osoba prowadzi interakcję z Systemem AI. Informację przekazuje się w sposób jasny i widoczny, najpóźniej w chwili pierwszej interakcji, chyba że fakt prowadzenia interakcji z Systemem AI jest oczywisty dla dostatecznie poinformowanej, uważnej i ostrożnej osoby fizycznej.

3. W przypadku generowania lub modyfikowania przy pomocy Narzędzia AI obrazów, nagrań audio lub wideo przedstawiających istniejące osoby, miejsca lub zdarzenia w sposób mogący wprowadzać w błąd (deepfake) ujawnia się, że treść została sztucznie wygenerowana lub zmanipulowana.

---

### §7. Incydenty

1. Incydent (w szczególności: wprowadzenie Danych chronionych do Narzędzia AI, wykorzystanie niezweryfikowanej treści, nieprawidłowe działanie narzędzia mogące naruszać prawa osób) zgłasza się w ciągu [……..] dni Opiekunowi Polityki.

2. Zgłoszenie incydentu w dobrej wierze nie stanowi samodzielnej podstawy odpowiedzialności zgłaszającego.

3. W przypadku gdy incydent dotyczy systemu wysokiego ryzyka lub może stanowić poważny incydent w rozumieniu AI Act, Opiekun Polityki ocenia obowiązki zgłoszeniowe Firmy wobec dostawcy systemu oraz właściwych organów nadzoru; w przypadku incydentu dotyczącego danych osobowych informuje inspektora ochrony danych, o ile został wyznaczony.

4. Do czasu decyzji Opiekuna Polityki wstrzymuje się korzystanie z Narzędzia AI w zakresie objętym incydentem; zabezpiecza się historię komunikacji z narzędziem i inne dowody oraz nie usuwa się śladów incydentu.

---

### §8. Opiekun Polityki

1. Opiekunem Polityki jest [………………………………………………].

2. Opiekun: prowadzi Rejestr narzędzi AI, przyjmuje zgłoszenia, organizuje szkolenia, dokonuje przeglądu Polityki co najmniej raz na [………………….] miesięcy oraz po istotnych zmianach prawa.

---

### §9. Szkolenia

1. Firma zapewnia osobom objętym Polityką instruktaż — przed rozpoczęciem korzystania z Narzędzi AI oraz okresowo — odpowiedni do ich roli, wiedzy technicznej, doświadczenia i kontekstu użycia (art. 4 AI Act).

2. Instruktaż obejmuje co najmniej: zasady Polityki, ograniczenia i typowe błędy Narzędzi AI (w tym tzw. halucynacje), zasady ochrony Danych chronionych oraz praktyki zakazane (art. 5 AI Act).

3. Odbycie instruktażu potwierdza się oświadczeniem według Załącznika nr 2.

---

### §10. Postanowienia końcowe

1. Naruszenie Polityki może stanowić naruszenie obowiązków pracowniczych lub kontraktowych.

2. Zmiany Polityki wprowadza się w trybie właściwym dla jej przyjęcia; o zmianie Firma informuje osoby objęte Polityką ze wskazaniem daty, od której zmiana obowiązuje.

3. Polityka wchodzi w życie z dniem […..].

---

**Załącznik nr 1 — Rejestr narzędzi AI**

| Narzędzie AI | Kategoria ryzyka (AI Act) | Zatwierdzone zastosowania | Dopuszczalne kategorie danych | Data dopuszczenia | Uwagi |
|---|---|---|---|---|---|
| | | | | | |

**Załącznik nr 2 — Oświadczenie o zapoznaniu się z Polityką**

Oświadczam, że zapoznałem/zapoznałam się z Polityką korzystania ze sztucznej inteligencji w [nazwa firmy] z dnia [data], odbyłem/odbyłam instruktaż i zobowiązuję się do jej stosowania.

[data, imię i nazwisko, podpis]

---

*Wzór KTZR — stan prawny: sierpień 2026 (po rozporządzeniu 2026/1744 — Digital Omnibus). Terminy stosowania AI Act mogą podlegać dalszym zmianom — przed wdrożeniem zweryfikuj aktualny stan przepisów. Wzór wymaga dostosowania do konkretnej organizacji. Materiał nie stanowi porady prawnej. © Kancelaria Radców Prawnych Żurawska Piotrowski i Wspólnicy (KTZR), Gdańsk — ktzr.pl.*


---

<!-- Źródło: 22-monitoring-pracownikow.md -->

---
type: Klauzula
title: Monitoring pracowników — rozmowy, AI, regulamin pracy
tags: [monitoring, art. 22(3) k.p., regulamin pracy, nagrywanie rozmów, AI Act, zał. III pkt 4, RODO, ocena pracownika, transkrypcja]
contract_types: [regulamin pracy, polityka wewnętrzna, umowa o pracę, body-leasing, obsługa telefoniczna]
risk_level: wysoki
mandatory_for: [monitoring rozmów, analiza AI pracy pracowników]
requires: [14-rodo.md, 21-polityka-ai.md, 09-poufnosc.md]
timestamp: 2026-09-20
---

# Monitoring pracowników — rozmowy, AI, regulamin pracy

## Kiedy stosować i na co uważać

Pracodawca chce nagrywać rozmowy służbowe (telefon, spotkania zdalne), transkrybować je i **analizować systemem AI** — ocena jakości obsługi, metryki rozmów, rekomendacje szkoleniowe. Typowe wszędzie tam, gdzie kontakt z klientem odbywa się telefonicznie.

To styk **trzech reżimów naraz**: prawo pracy (art. 22³ k.p. — monitoring inny niż wizyjny), RODO (podstawa, obowiązek informacyjny, retencja) i AI Act (zakazy z art. 5, potencjalnie system wysokiego ryzyka z zał. III pkt 4 lit. b — zarządzanie pracownikami). Pominięcie któregokolwiek wywraca konstrukcję.

Kluczowa granica: monitoring musi mieścić się w **celach ustawowych** z art. 22³ § 1 k.p. — zapewnienie organizacji pracy umożliwiającej pełne wykorzystanie czasu pracy oraz właściwe użytkowanie narzędzi pracy. Cele „rozwojowe" i „jakościowe" trzeba **podpiąć pod te przesłanki**, nie obok nich.

### ⚠️ Red flags

Monitoring wprowadzony bez zapisu w regulaminie pracy / układzie zbiorowym / obwieszczeniu (art. 22³ § 3–4 k.p.). Brak poinformowania pracowników **2 tygodnie przed** uruchomieniem. Brak informacji dla nowego pracownika przed dopuszczeniem do pracy. **Rozpoznawanie emocji** pracownika lub rozmówcy z głosu/prozodii — praktyka zakazana w kontekście zatrudnienia (art. 5 AI Act). Biometryczna identyfikacja lub kategoryzacja mówiących. Wynik AI jako **wyłączna lub automatycznie rozstrzygająca** podstawa decyzji kadrowej. Brak realnej możliwości odrzucenia wyniku przez przełożonego (nadzór pozorny). Brak procedury zakwestionowania wyniku przez pracownika. Monitoring obejmujący rozmowy prywatne. Brak rozdzielenia retencji nagrań i wyników analiz. Brak informowania rozmówcy (drugiej strony rozmowy) o nagrywaniu i analizie AI.

### Klauzula wzorcowa — zapis do regulaminu pracy (generyczna)

> **§ [X]. Monitoring rozmów służbowych**
>
> 1. Pracodawca, działając na podstawie art. 22³ § 4 Kodeksu pracy, wprowadza monitoring rozmów służbowych pracowników zajmujących stanowiska [wskazać stanowiska] — w zakresie, w jakim jest to niezbędne dla zapewnienia właściwego użytkowania narzędzi pracy oraz takiej organizacji pracy, która umożliwia pełne wykorzystanie czasu pracy. W granicach tak wyznaczonych celów monitoring służy ocenie jakości pracy, kontroli standardów obsługi, sprawdzeniu, czy ustalenia z klientami są prawidłowo dokumentowane, oraz rozpoznaniu potrzeb szkoleniowych.
> 2. Monitoringiem objęte są [wszystkie / wybrane według kryteriów określonych w procedurze] rozmowy, które pracownik prowadzi w związku z wykonywaniem obowiązków przy użyciu służbowych numerów, urządzeń oraz systemów komunikacji.
> 3. Na monitoring składa się nagrywanie rozmów, sporządzanie ich automatycznej transkrypcji oraz analiza językowa dokonywana przy użyciu systemu sztucznej inteligencji w rozumieniu AI Act, a także generowanie metryk, ocen i rekomendacji co do sposobu prowadzenia rozmów.
> 4. Monitoring **nie obejmuje** biometrycznej identyfikacji ani biometrycznej kategoryzacji pracowników i rozmówców, jak również rozpoznawania ich emocji. Wykorzystywanie systemu AI w sposób naruszający zakazy określone w art. 5 AI Act jest niedopuszczalne.
> 5. Wyniki analizy mogą zostać uwzględnione jako **jeden z elementów** oceny pracy, a także decyzji o szkoleniach, przydziale zadań, premii, awansie, odpowiedzialności pracownika albo dalszym zatrudnieniu. **Nie mogą być wyłączną ani automatycznie rozstrzygającą podstawą** takiej decyzji.
> 6. Zanim wynik analizy zostanie wykorzystany, przełożony sprawdza go na podstawie Nagrania lub Transkrypcji, biorąc pod uwagę całość kontekstu rozmowy oraz wyjaśnienia złożone przez pracownika. Pracownikowi przysługuje prawo zakwestionowania — w trybie określonym w [wskazać procedurę] — prawidłowości Transkrypcji, samego wyniku analizy albo sposobu jego wykorzystania.
> 7. Osoby weryfikujące wyniki muszą legitymować się stosownym upoważnieniem i przeszkoleniem, a także znajomością możliwości oraz ograniczeń systemu AI. Powinny przy tym dysponować **rzeczywistą możliwością odrzucenia lub skorygowania** wyniku systemu.
> 8. Prowadząc monitoring, Pracodawca respektuje tajemnicę komunikowania się, godność oraz pozostałe dobra osobiste. Rozmowy prywatne pozostają poza zakresem monitoringu; jeżeli taka rozmowa zostanie nagrana przypadkowo, zapisu nie poddaje się analizie i usuwa się go niezwłocznie. Rozmówcom przekazuje się informację o nagrywaniu i analizie rozmowy, zanim rozpocznie się jej merytoryczna część.
> 9. Do Nagrań, Transkrypcji oraz wyników analiz dostęp uzyskują wyłącznie: a) przełożeni, którzy odpowiadają za ocenę pracy danego pracownika; b) osoby upoważnione imiennie, do których zadań należą oceny pracownicze, sprawy kadrowe lub szkolenia; c) administratorzy systemu — w granicach niezbędnych do jego obsługi i zabezpieczenia; d) dostawcy usług, którzy przetwarzają dane na zlecenie Pracodawcy — w zakresie określonym zawartymi umowami. Każda z osób uzyskujących dostęp obowiązana jest zachować poufność.
> 10. Okres przechowywania Nagrań wynosi [okres], a Transkrypcji oraz wyników analiz — [okres]. Po jego upływie dane podlegają usunięciu, chyba że pozostają niezbędne do ustalenia, dochodzenia lub obrony roszczeń, prowadzenia postępowania albo wyjaśnienia określonego zdarzenia.
> 11. O wprowadzeniu monitoringu Pracodawca zawiadamia pracowników **nie później niż na dwa tygodnie przed** jego uruchomieniem. Pracownikowi nowo zatrudnionemu doręcza natomiast — jeszcze przed dopuszczeniem go do pracy — pisemną informację o celach, zakresie oraz sposobie prowadzenia monitoringu.

### Klauzula wzorcowa — tryb systemu wysokiego ryzyka (warunkowa)

Gdy system zostanie zakwalifikowany jako system AI wysokiego ryzyka (zał. III pkt 4 lit. b AI Act — zarządzanie pracownikami), dopisz:

> Zakwalifikowanie systemu do kategorii systemów AI wysokiego ryzyka wskazanej w załączniku III pkt 4 lit. b AI Act rodzi po stronie Pracodawcy obowiązek zapewnienia w szczególności: a) używania systemu w sposób zgodny z instrukcją jego dostawcy; b) rzeczywistego i kompetentnego nadzoru sprawowanego przez człowieka; c) bieżącej obserwacji działania systemu oraz zgłaszania stwierdzonych nieprawidłowości; d) prowadzenia wymaganych rejestrów działania systemu; e) przekazania informacji przedstawicielom pracowników oraz pracownikom objętym systemem, zanim rozpocznie się jego stosowanie, zgodnie z art. 26 ust. 7 AI Act.

### Krótka informacja dla pracownika (wzór — do podpisu)

> Niniejszym informuję, że począwszy od dnia [data] Pracodawca prowadzi monitoring rozmów służbowych według zasad, które określa § [X] Regulaminu pracy. Polega on na nagrywaniu rozmów, sporządzaniu ich automatycznej transkrypcji oraz analizowaniu ich przy użyciu systemu AI.
>
> Z głosu, intonacji, prozodii, tempa mowy ani z jakichkolwiek innych danych biometrycznych pracownika system AI **nie rozpoznaje jego emocji ani intencji i nie wyprowadza o nich wniosków**. Analiza obejmuje jedynie [np. zgodność z procedurami i standardami obsługi, poprawność merytoryczną, przekazanie wymaganych informacji].
>
> Wyniki tych analiz pełnią rolę pomocniczą i mogą być jednym z materiałów branych pod uwagę przy ocenie pracy, a także przy decyzjach o szkoleniach, przydziale zadań, premii, awansie, odpowiedzialności lub dalszym zatrudnieniu. Zanim wynik zostanie wykorzystany, osoba upoważniona sprawdza jego prawidłowość na podstawie nagrania, transkrypcji i kontekstu rozmowy, po czym może go skorygować albo odrzucić. **Wyniki analiz nie są wyłączną podstawą takich decyzji.**
>
> Pracownikowi przysługuje prawo zakwestionowania wyniku w trybie przewidzianym w [procedura]. Nagrania są przechowywane przez [okres], natomiast transkrypcje oraz wyniki analiz — przez [okres].
>
> Otrzymanie powyższej informacji o monitoringu potwierdzam: [data i podpis].

## Checklista wdrożeniowa

| # | Element | Podstawa |
|---|---|---|
| 1 | Zapis w regulaminie pracy / układzie / obwieszczeniu | art. 22³ § 3–4 k.p. |
| 2 | Cele mieszczące się w przesłankach ustawowych (organizacja pracy, wykorzystanie czasu, narzędzia) | art. 22³ § 1 w zw. z § 4 k.p. |
| 3 | Poinformowanie pracowników 2 tygodnie przed uruchomieniem | art. 22³ § 3 w zw. z art. 22² § 7 k.p. |
| 4 | Informacja dla nowego pracownika przed dopuszczeniem do pracy | jw. |
| 5 | Wyłączenie rozpoznawania emocji i biometrii | art. 5 AI Act |
| 6 | Zakaz wyłącznej/automatycznej podstawy decyzji + realny nadzór człowieka | art. 22 RODO, art. 14 AI Act |
| 7 | Procedura zakwestionowania wyniku przez pracownika | rozliczalność, art. 5 ust. 2 RODO |
| 8 | Podstawa przetwarzania **odrębnie** dla pracownika i dla rozmówcy | art. 6 RODO — zob. `baza-wiedzy/16-podstawy-przetwarzania.md` |
| 9 | Obowiązek informacyjny wobec rozmówcy (komunikat przed rozmową) | art. 13 RODO |
| 10 | Retencja rozdzielona: nagrania vs transkrypcje/analizy | art. 5 ust. 1 lit. e RODO |
| 11 | Umowa powierzenia z dostawcą systemu AI | art. 28 RODO — zob. `references/checklist-dpa-art28.md` |
| 12 | Ocena, czy wymagana DPIA | art. 35 RODO |
| 13 | Obowiązki deployera przy systemie wysokiego ryzyka | art. 26 AI Act, zał. III pkt 4 lit. b |

## Powiązania

- Podstawa przetwarzania i zgoda w stosunku pracy → `baza-wiedzy/16-podstawy-przetwarzania.md`
- Umowa powierzenia z dostawcą AI → `references/checklist-dpa-art28.md`
- Polityka AI w firmie (rola deployera) → `baza-klauzul/21-polityka-ai.md`
- Klasyfikacja high-risk i obowiązki deployera → `baza-wiedzy/14-polityka-ai-wdrozenie.md`


---

<!-- Źródło: 23-umowa-ramowa-zlecenia.md -->

---
type: Klauzula
title: Umowa ramowa zlecenia — model propozycja–przyjęcie
tags: [umowa ramowa, zlecenie, przekwalifikowanie, art. 22 § 1 k.p., gig, dostępność, zastępstwo, ewidencja, minimalna stawka godzinowa, student]
contract_types: [umowa ramowa, zlecenie, B2B, współpraca projektowa, body-leasing]
risk_level: wysoki
mandatory_for: [umowa ramowa zlecenia, współpraca na wezwanie]
requires: [04-przedmiot-umowy.md, 06-wynagrodzenie.md, 12-wypowiedzenie-exit.md]
timestamp: 2026-09-20
---

# Umowa ramowa zlecenia — model propozycja–przyjęcie

## Kiedy stosować i na co uważać

Współpraca, w której zleceniodawca **nie gwarantuje** liczby zleceń, a zleceniobiorca **nie gwarantuje** dostępności — usługi wykonywane doraźnie, rozliczane od faktycznie zrealizowanego zlecenia. Konstrukcja: **umowa ramowa** ustala zasady, a każde **jednostkowe zlecenie** powstaje dopiero przez propozycję i jej przyjęcie.

Główne ryzyko to **przekwalifikowanie na stosunek pracy** (art. 22 § 1 k.p.) — a przy umowie ramowej dochodzi drugie: uznanie, że ramówka sama w sobie tworzy zobowiązanie do pozostawania w gotowości (co upodabnia ją do zatrudnienia). Cała konstrukcja poniżej służy temu, żeby **brak zlecenia był stanem normalnym**, a nie naruszeniem.

Odróżnij od body leasingu: tam wykonawca jest oddelegowany na stałe do klienta; tu każde zlecenie jest odrębnym, dobrowolnym aktem.

### ⚠️ Red flags

Ramówka zobowiązująca do **pozostawania w gotowości** albo do wskazania minimalnej dostępności. Odmowa propozycji jako podstawa rozwiązania umowy lub kary. Grafik układany jednostronnie przez zleceniodawcę **bez etapu przyjęcia**. Ewidencja nazwana „listą obecności" albo potwierdzająca gotowość zamiast faktycznego wykonania. Osoba kontaktowa opisana jako „przełożony" / „kierownik zmiany". Zakaz zastępstwa przy jednoczesnym wymogu osobistego świadczenia w stałych godzinach. **Automatyczne przeniesienie praw autorskich** do wszystkiego, co powstanie „przy okazji". Stawka niższa niż minimalna stawka godzinowa. Brak informacji o statusie studenta przy rozliczeniach ZUS.

### Klauzula wzorcowa — charakter umowy (rdzeń konstrukcji)

> **§ 1. Charakter i przedmiot umowy**
>
> 1. Przedmiotem niniejszej umowy jest ustalenie **ramowych zasad**, według których Zleceniodawcy przysługuje uprawnienie do występowania wobec Zleceniobiorcy z propozycjami wykonania pojedynczych usług, Zleceniobiorcy zaś — uprawnienie do ich przyjęcia bądź do odmowy.
> 2. Z samego podpisania niniejszej umowy **nie wynika obowiązek**: a) kierowania przez Zleceniodawcę propozycji w jakiejkolwiek oznaczonej liczbie; b) deklarowania przez Zleceniobiorcę dostępności w jakimkolwiek oznaczonym zakresie; c) akceptowania przez Zleceniobiorcę jakiejkolwiek oznaczonej liczby propozycji; d) zagwarantowania przez którąkolwiek ze Stron minimalnego wymiaru godzinowego usług, czy to w skali miesiąca, czy innego przedziału czasu.
> 3. Rodzaje usług wylicza [załącznik z katalogiem usług]. Wyliczenie to **nie wyznacza trwałego zakresu obowiązków** Zleceniobiorcy i nie rodzi po jego stronie powinności oczekiwania w gotowości do świadczenia którejkolwiek z ujętych tam usług.

### Klauzula wzorcowa — dostępność i powstanie zlecenia

> **§ 2. Informacja o możliwej dostępności**
>
> 1. Zleceniobiorcy **wolno** poinformować o przedziałach czasowych, w których dopuszcza przyjęcie propozycji. Tak przekazaną informację można **w dowolnym momencie zmodyfikować albo cofnąć**. Zleceniodawca nie wprowadza ograniczeń w edytowaniu raz złożonej deklaracji dostępności.
> 2. Powstrzymanie się przez Zleceniobiorcę **od zadeklarowania jakiejkolwiek dostępności** w danym okresie jest dopuszczalne i naruszenia umowy nie stanowi.
> 3. Strony nie wprowadzają dolnej ani górnej granicy zadeklarowanego wymiaru dostępności ani liczby świadczonych usług.
>
> **§ 3. Proponowanie i przyjmowanie zleceń**
>
> 1. Każdą propozycję kieruje się **do oznaczonej osoby**; propozycja taka wskazuje rodzaj usługi, datę oraz przedział czasowy, wysokość stawki, a także termin, w jakim należy odpowiedzieć. Samo umieszczenie pozycji na liście propozycji **zleceniem jeszcze nie jest**.
> 2. Moc wiążącą pojedyncze zlecenie uzyskuje **dopiero wówczas, gdy Zleceniobiorca jednoznacznie przyjmie** propozycję. **Milczenie do upływu wyznaczonego terminu traktuje się jako nieprzyjęcie.**
> 3. Odmowa przyjęcia dotyczyć może każdej propozycji i **nie wymaga uzasadnienia**. Ani odmowa, ani milczenie, ani uprzednie niezadeklarowanie dostępności: a) nie są naruszeniem umowy; b) nie rodzą kary ani obowiązku naprawienia szkody; c) nie mogą samodzielnie uzasadniać zakończenia współpracy; d) nie pozbawiają samodzielnie Zleceniobiorcy możliwości otrzymywania dalszych propozycji.
> 4. Jeżeli zapytanie ma charakter ogólny i zostało rozesłane do większej liczby osób („kto byłby zainteresowany"), udzielona odpowiedź stanowi **wyłącznie wyraz zainteresowania**; do powstania zlecenia konieczne są propozycja indywidualna oraz jej przyjęcie.

Ustęp 3 lit. a–d to **najważniejsze zdanie całej umowy** przy sporze o przekwalifikowanie.

### Klauzula wzorcowa — brak kierownictwa

> 1. Usługi, które Zleceniobiorca przyjął, świadczy on **we własnym zakresie, z zachowaniem należytej staranności, nie podlegając kierownictwu ani nadzorowi** Zleceniodawcy.
> 2. O sposobie wykonania decyduje sam Zleceniobiorca, a granice tej swobody wyznaczają: rodzaj usługi wraz z uzgodnionym jej zakresem, uzgodnione dla wykonania ramy czasowe, obowiązujące przepisy, procedury bezpieczeństwa oraz procedury techniczne, a nadto standardy świadczenia usług, bez których prawidłowe wykonanie nie byłoby możliwe.
> 3. **Bieżącym kierowaniem** sposobem wykonywania usług **nie są: udzielenie informacji organizacyjnej, sygnalizowanie nieprawidłowości, ustalenie zakresu pojedynczej usługi, sprawdzenie prawidłowości jej wykonania ani wydanie koniecznego polecenia wobec wystąpienia zagrożenia.**
> 4. Osobie, którą Zleceniodawca wyznaczył do kontaktów organizacyjnych albo awaryjnych, **nie przysługuje wobec Zleceniobiorcy status przełożonego**. Do jej zadań należy udzielanie informacji koniecznych do wykonania danego zlecenia, a także odbieranie zgłoszeń odnoszących się do bezpieczeństwa i przebiegu usługi.

Ustęp 3 jest kluczowy: bez niego każdy kontakt operacyjny da się przedstawić jako kierownictwo.

### Klauzula wzorcowa — zastępstwo

> 1. Zlecenie, które zostało przyjęte, Zleceniobiorca realizuje własną osobą **albo organizuje zastępstwo**.
> 2. W roli zastępcy wystąpić może ten, kto: legitymuje się wymaganymi kwalifikacjami oraz uprawnieniami, zna procedury przewidziane dla danej usługi, dysponuje wymaganymi upoważnieniami do systemów i do danych, a nadto potwierdzi przyjęcie danego zlecenia.
> 3. Ze skutecznym przejęciem zlecenia wiąże się to, że **wynagrodzenie należy się zastępcy**; godzin tych nie ujmuje w swojej ewidencji ten, kto zlecenie przyjął pierwotnie.

Dopuszczalność zastępstwa to mocny argument przeciw osobistemu świadczeniu pracy — ale musi być **realna**, nie pozorna.

### Klauzula wzorcowa — ewidencja (nie lista obecności)

> 1. Ewidencję **usług rzeczywiście zrealizowanych** Zleceniobiorca prowadzi w postaci elektronicznej, a jej celem jest ustalenie wysokości należnego mu wynagrodzenia.
> 2. Przedmiotem ewidencji jest czas, w którym przyjęte usługi były rzeczywiście świadczone. **Nie stanowi ona narzędzia potwierdzania codziennej obecności, stanu gotowości ani pozostawania do dyspozycji.**
> 3. Zleceniodawcy wolno podnieść uzasadnione zastrzeżenia, o ile ewidencja pozostaje w oczywistej sprzeczności ze zleceniem albo z zapisami systemowymi. Wyjaśnienie rozbieżności następuje przed nadejściem terminu płatności, przy czym **niesporną część wynagrodzenia wypłaca się w terminie**.

Ustęp 2 to zdanie, które ratuje konstrukcję — ewidencja wyglądająca jak lista obecności jest dowodem przeciwko.

### Klauzula wzorcowa — prawa autorskie

Pełny wzorzec (8 ustępów, wyczerpujący katalog pól eksploatacji, klauzula nowych pól, prawa zależne, prawa osobiste) znajduje się w **`08-prawa-autorskie-ip.md` → „Pełna klauzula IP z pełnym katalogiem pól"**. Tu tylko elementy specyficzne dla umowy ramowej:

> 1. Gdy realizacja danego zlecenia zmierza do powstania utworu, **w propozycji należy wskazać**: a) rodzaj materiału, który jest zamawiany; b) sposób, w jaki Zleceniodawca będzie z niego korzystał; c) zasady nabycia praw **odbiegające** od domyślnych, o ile Strony takie uzgodnią.
> 2. Przekazanie przez Zleceniobiorcę materiału **wykraczającego poza zamówienie** skutkuje nabyciem przez Zleceniodawcę licencji **niewyłącznej**, pozbawionej ograniczeń terytorialnych, obejmującej korzystanie z takiego materiału w granicach niezbędnych do osiągnięcia celu, któremu materiał ten miał służyć. Należność Zleceniobiorcy z tytułu udzielenia licencji mieści się w wynagrodzeniu wynikającym z [załącznika cenowego].
> 3. Do rozpowszechniania **wizerunku albo głosu** Zleceniobiorcy w materiałach promocyjnych konieczna jest osobna, dobrowolnie udzielona zgoda, w której oznaczono sposób oraz zakres wykorzystania.
> 4. Wobec każdego materiału powstałego ubocznie, przy sposobności świadczenia usług, **automatycznego przeniesienia praw nie stosuje się**.

Rdzeń konstrukcji przy ramówce: **rozdzielenie materiału zamówionego od przekazanego przy okazji**. Materiał zamówiony → przeniesienie praw z pełnym katalogiem pól (zasada 1 i 2 z `08`). Materiał poboczny → licencja niewyłączna. Bez tego rozdziału albo zleceniodawca nie ma nic do materiałów pobocznych, albo klauzula obejmuje wszystko i staje się nadmierna — a przy zleceniobiorcy-osobie fizycznej może być oceniana jako niedozwolona.

Przy ocenie, czy materiał w ogóle jest utworem → `baza-wiedzy/15-ochrona-utworu-test.md`. Forma pisemna pod rygorem nieważności dla przeniesienia praw (art. 53 PrAut) — propozycja i przyjęcie w formie dokumentowej **nie wystarczą** do przeniesienia; wymaga odrębnego dokumentu albo zapisu w samej ramówce podpisanej pisemnie.

### Klauzula wzorcowa — wynagrodzenie i stawka minimalna

> 1. Wynagrodzenie ustala się jako **stawkę** z [załącznika cenowego] **pomnożoną przez rzeczywistą liczbę godzin**.
> 2. Stawka wskazana w propozycji nie schodzi poniżej stawki wynikającej z [załącznika cenowego], jak również poniżej **minimalnej stawki godzinowej** właściwej dla danego rodzaju umowy, o ile przepisy nakazują jej stosowanie.
> 3. Gdy jedno zlecenie obejmuje usługi należące do różnych kategorii: czas wykazuje się osobno dla każdej z nich, o ile rozdzielenie jest możliwe; w braku takiej możliwości stawkę oznacza się **w propozycji, zanim dojdzie do przyjęcia**; czynności o charakterze pomocniczym odrębnej usługi nie stanowią, chyba że z propozycji wynika co innego.
> 4. Modyfikacja stawek dochodzi do skutku wyłącznie przez uzgodnienie zachowane w formie dokumentowej. **Zmiana wartości w systemie rozliczeniowym sama przez się nie zmienia umowy.**

### Klauzula wzorcowa — komunikacja i dowodowość

> Po stronie Zleceniodawcy leży stworzenie warunków do odtworzenia: kto oraz kiedy zadeklarował dostępność · w jakim momencie wysłano propozycję · przez kogo i kiedy została ona przyjęta · czy nastąpiło zastępstwo · jaki czas świadczenia wykazano. Niedziałanie kanału elektronicznego nie odbiera skuteczności wiadomości wysłanej innym kanałem, na który Strony się umówiły. Okres przechowywania zapisów wynosi [okres], licząc od wymagalności wynagrodzenia; przez cały ten czas Zleceniobiorcy przysługuje wgląd w zapisy, które go dotyczą.

To warstwa **dowodowa** — w sporze o przekwalifikowanie wygrywa ten, kto pokaże, że zlecenia powstawały przez przyjęcie, a odmowy nie rodziły konsekwencji.

### Status studenta (rozliczenia ZUS)

> Zleceniobiorca składa oświadczenie co do tego, czy przysługuje mu status studenta oraz czy ukończył 26 lat; dokument potwierdzający okazuje w chwili zawarcia umowy, a nadto na uzasadnione wezwanie (z początkiem semestru albo roku akademickiego). Przyjmuje na siebie obowiązek zawiadomienia w ciągu [3 dni roboczych] o utracie takiego statusu, jego zawieszeniu bądź ustaniu, jak również o pozostałych okolicznościach rzutujących na obowiązki publicznoprawne. **Zmiana statusu sama przez się nie skutkuje ani automatycznym rozwiązaniem umowy, ani modyfikacją stawki brutto**, wywołać może natomiast konieczność dokonania wymaganych zgłoszeń, potrąceń i rozliczeń.

## Test odporności na przekwalifikowanie

| # | Pytanie | Odpowiedź bezpieczna |
|---|---|---|
| 1 | Czy ramówka zobowiązuje do gotowości? | nie — dostępność dobrowolna i odwoływalna |
| 2 | Czy odmowa rodzi konsekwencje? | nie — wprost wymienione 4 skutki negatywne |
| 3 | Czy zlecenie powstaje bez akceptacji? | nie — wymagane jednoznaczne przyjęcie |
| 4 | Czy jest osobisty nadzór i kierownictwo? | nie — katalog czynności *niebędących* kierownictwem |
| 5 | Czy wymagane jest świadczenie osobiste? | nie — dopuszczalne realne zastępstwo |
| 6 | Czy ewidencja przypomina listę obecności? | nie — wprost wyłączone |
| 7 | Czy osoba kontaktowa to przełożony? | nie — wprost wyłączone |
| 8 | Czy miejsce i czas są narzucone? | granice wynikają z rodzaju usługi, nie z polecenia |

Im więcej odpowiedzi „bezpiecznych" **potwierdzonych praktyką** (nie tylko zapisem), tym mocniejsza pozycja. Sąd bada stan faktyczny, nie nazwę umowy.

## Powiązania

- Przekwalifikowanie i art. 22 § 1 k.p. w body leasingu → `baza-wiedzy/01-maintenance-art750-kc.md`, `baza-klauzul/04-przedmiot-umowy.md`
- Czy materiał jest utworem → `baza-wiedzy/15-ochrona-utworu-test.md`
- Pola eksploatacji → `baza-klauzul/08-prawa-autorskie-ip.md`
- Wypowiedzenie i ważne przyczyny → `baza-klauzul/12-wypowiedzenie-exit.md`


---

<!-- Źródło: 24-kod-z-ai.md -->

---
type: Klauzula
title: Kod tworzony z użyciem AI — wkład twórczy, prawa, roszczenia osób trzecich, dane
tags: [AI, vibecoding, kod, prawa-autorskie, wkład-twórczy, zapewnienie, roszczenia-osób-trzecich, dokumentowanie-wkładu, open-source, narzędzia-AI, AI-Act]
contract_types: [umowa-wdrożeniowa, umowa-o-dzieło-IT, umowa-ramowa-IT, zlecenie-IT, body-leasing]
risk_level: wysoki
mandatory_for: [umowy o wytworzenie oprogramowania z użyciem narzędzi AI — rozpoznanie ryzyk]
requires: [03-definicje.md, 08-prawa-autorskie-ip.md, 09-poufnosc.md, 11-odpowiedzialnosc.md, 21-polityka-ai.md]
timestamp: 2026-11-28
---

# Kod tworzony z użyciem AI — wkład twórczy, prawa, roszczenia osób trzecich, dane

## Kiedy stosować i na co uważać

Gdy oprogramowanie, dokumentacja lub inne rezultaty powstają z użyciem narzędzi AI, w tym w modelu określanym jako vibecoding, a umowa przenosi „autorskie prawa majątkowe do Rezultatu”. Przeniesienie jest skuteczne tylko w zakresie praw istniejących, przysługujących wykonawcy i objętych umową. Zgodnie z dominującym stanowiskiem wynik wygenerowany przez AI bez twórczego wkładu człowieka nie tworzy nowej ochrony prawnoautorskiej — prawa, które nie powstały, nie przejdą na zamawiającego. Nie wyklucza to występowania w wyniku elementów chronionych prawami osób trzecich.

Obowiązkowe jest rozpoznanie tych ryzyk. Dobór klauzul zależy od zakresu świadczenia, kontroli wykonawcy nad sposobem jego wykonania i znaczenia ochrony prawnoautorskiej dla zamawiającego. Przy udostępnianiu personelu (body leasing) zapewnienia odnoś do wskazanych rezultatów, za które wykonawca odpowiada, a nie automatycznie do całego systemu.

Moduł uzupełnia `08-prawa-autorskie-ip.md` (pola eksploatacji, forma przeniesienia, komponenty open source) — nie zastępuje go. Omówienie testu wkładu twórczego: artykuł KTZR [Prawa autorskie do kodu AI (vibecoding)](https://www.ktzr.pl/prawa-autorskie-do-kodu-ai-vibecoding/) i `references/baza-wiedzy/15-ochrona-utworu-test.md`. Definicje pojęć: `references/slownik-pojec.md`.

## Test: czy wkład człowieka wystarcza do uznania rezultatu za utwór

Przeprowadź przed oceną albo redakcją klauzuli IP — dla rezultatu jako całości i dla jego istotnych części. Zakres twórczego wkładu człowieka i zakres ochrony wymagają oceny konkretnego rezultatu; ochrona całości nie oznacza ochrony każdego fragmentu. Nie istnieje próg procentowy ręcznej edycji przesądzający o ochronie.

### Krok 1 — model pracy z AI (wstępne rozpoznanie)

| Model | Jak wygląda praca | Wstępny wniosek |
|---|---|---|
| **1. Wysoki wkład** | człowiek podejmuje konkretne, swobodne wybory dotyczące końcowego sposobu wyrażenia: projektuje architekturę i struktury, istotnie przerabia i łączy fragmenty z AI | możliwa ochrona elementów odzwierciedlających te wybory — wymaga analizy rezultatu |
| **2. Wkład mieszany** | ogólne polecenia, niewielkie zmiany, ale dobór i układ fragmentów | możliwa ochrona twórczego doboru i układu; nie obejmuje automatycznie wszystkich składników |
| **3. Wkład minimalny** | ogólne polecenie i przyjęcie wyniku bez twórczych decyzji | co do zasady brak podstaw do przypisania człowiekowi autorstwa wyniku; nadal zbadaj prawa osób trzecich |

Model nie zastępuje oceny konkretnego rezultatu. O ochronie decyduje całokształt okoliczności; pojedynczy element procesu jej nie przesądza. Człowiek, który nie napisał żadnej linii kodu, może mieć twórczy wkład przez decyzje architektoniczne, jeżeli przesądziły one o strukturze i organizacji kodu. Sama koncepcja architektury, funkcje i wymagania nie podlegają ochronie; odrębnie oceń sposób ich opisania oraz to, czy decyzje człowieka ukształtowały chroniony sposób wyrażenia programu, czy jedynie jego idee, zasady działania lub rozwiązania techniczne. Odrębnie ocenia się kod pisany przez człowieka i jedynie sprawdzany przez AI oraz sytuacje mieszane, np. wcześniejszy kod pisany ręcznie, włączony do kodu generowanego przez AI (`references/baza-wiedzy/15-ochrona-utworu-test.md`, sekcja „Ocena wkładu człowieka przy udziale AI”).

### Krok 2 — cztery pytania do konkretnego fragmentu

1. Czy sposób zapisu był zdeterminowany funkcją, standardem lub składnią? Fragment narzucony technicznie nie jest twórczy — także gdy napisał go człowiek.
2. Czy inny kompetentny programista, z tym samym zadaniem, napisałby to tak samo? To wskazówka pomocnicza, a nie samodzielne kryterium odmowy ochrony.
3. Czy wynik AI został realnie przekształcony (architektura, struktura, brzmienie)? Istotna przeróbka jest dowodem wkładu, ale nie jest warunkiem koniecznym ani wystarczającym — refaktoryzacja bywa mechaniczna.
4. Czy jest ślad ludzkich wyborów (dobór, układ, przekształcenie), które mogły wypaść inaczej i które widać w ocenianym rezultacie?

O ochronie nie przesądzają: samo użycie polecenia (promptu), samo wygenerowanie wyniku, liczba iteracji, czas pracy ani rozmiar zmian. Ogólny prompt opisujący cel lub funkcję zwykle nie wykazuje autorstwa wyniku; szczegółowe materiały wejściowe (np. własny kod w poleceniu) wymagają odrębnej oceny. Nawet jedno polecenie może prowadzić do utworu, jeżeli jego twórcza treść przesądziła o kształcie wyniku. Pytanie pomocnicze: czy model bez tego konkretnego wkładu człowieka doszedłby do wyniku o tych samych twórczych cechach? Odpowiedź jest tylko wskazówką; rozstrzyga ustalenie, które cechy sposobu wyrażenia wynikają z udokumentowanych twórczych wyborów człowieka (zob. `references/baza-wiedzy/15-ochrona-utworu-test.md`).

### Krok 3 — dowody wkładu

Strona wywodząca skutki z ochrony prawnoautorskiej powinna mieć dowody istnienia chronionego sposobu wyrażenia i swojego uprawnienia. Brak dokumentacji może być naruszeniem umowy, ale sam nie przesądza o braku ochrony. Dokumentuj przede wszystkim związek między decyzją człowieka a końcowym kształtem kodu:

- historię zmian w repozytorium, wersje kodu i opisy powodów zmian (sam autor commitu nie dowodzi, kto twórczo ukształtował kod);
- istotne fragmenty sesji z narzędziami AI — co zaproponowało AI, co człowiek zmienił, odrzucił, połączył;
- specyfikacje i zapisy decyzji architektonicznych (ADR) powiązane z konkretną implementacją;
- prompty i materiały wejściowe istotne dla sposobu wyrażenia;
- rzetelne oznaczenia autorstwa i zakresu użycia AI w plikach i dokumentacji, np. „Wersję początkową przygotowano z użyciem [narzędzie]. [Osoba] opracowała [konkretne elementy lub zmiany]”. Oznaczenie wskazujące osobę jako twórcę może uruchomić domniemanie z art. 8 ust. 2 PrAut; nie przypisuj autorstwa osobie, która jedynie zatwierdziła wynik.

W sporze ekspertyza techniczna pomaga ustalić proces powstania kodu; o kwalifikacji prawnej rozstrzyga sąd.

### Wynik testu → klauzule

- **Zidentyfikowano twórczy wkład człowieka** — można zaproponować zapewnienie twórczego charakteru oznaczonych Jednostek Rezultatu (§ C–D), po ustaleniu praw do nich i zasad odpowiedzialności.
- **Ocena niepewna** — przedstaw niepewność, zakres możliwej ochrony i wariant przejęcia tego ryzyka przez wykonawcę; sam wykaz wyłączeń nie rozstrzyga kwalifikacji.
- **Nie zidentyfikowano wkładu** — nie przedstawiaj przeniesienia praw jako zapewniającego wyłączność. Jeżeli ochrona jest wymaganiem zamawiającego, zmień sposób wykonania lub zakres świadczenia; w pozostałych przypadkach oprzyj się na § F (elementy niechronione) i § G (roszczenia osób trzecich). Po stronie wykonawcy użyj wariantu bez zapewnienia twórczego charakteru (po § D).

## ⚠️ Red flags

- **(zamawiający)** Umowa zakłada nabycie ochrony istotnej gospodarczo, ale nie określa chronionych elementów, zasad dokumentowania ani odpowiedzialności za brak tej ochrony.
- **(zamawiający)** Brak zasad ujawniania komponentów osób trzecich, przestrzegania ich licencji i obsługi roszczeń. Copyleft wymaga oceny zgodności z planowanym wykorzystaniem; nie oznacza automatycznie naruszenia.
- **(wykonawca)** Zapewnienie twórczego charakteru obejmuje nieoznaczony zakres rezultatu, a wykonawca nie ma dowodów ani kontroli nad sposobem jego powstania.
- **(wykonawca)** Nieograniczone pokrywanie roszczeń i kosztów bez określonego zakresu, zasad obrony i zawierania ugód.
- **(obie strony)** Zakaz albo dopuszczenie AI bez określenia narzędzi, sposobu użycia i procedury zmian.
- **(obie strony)** Brak zasad ochrony informacji, danych osobowych i danych dostępowych, także przy automatycznym przekazywaniu kontekstu do narzędzia.

## Klauzule wzorcowe

Oznaczenia § A–H są robocze — przy wklejaniu do umowy zastąp je numeracją umowy i uzupełnij odesłania. Definicje z części „Definicje” umieść w słowniczku umowy.

### Definicje

> 1. **Rezultat** — wszelkie wyniki prac Wykonawcy wytworzone na podstawie Umowy, w szczególności kod źródłowy i wynikowy, dokumentacja, testy i konfiguracja, w każdej wersji przekazanej Zamawiającemu.
> 2. **Jednostka Rezultatu** — wyodrębniona część Rezultatu, w szczególności moduł, komponent, biblioteka, interfejs lub dokument, wskazana w Załączniku nr [_] przez nazwę, zakres funkcjonalny i miejsce przechowywania, w szczególności lokalizację w repozytorium kodu, wraz z przypisaną jej częścią wynagrodzenia. Jeżeli Załącznik nie wskazuje Jednostek Rezultatu, odrębną Jednostkę Rezultatu stanowi część Rezultatu odpowiadająca każdej pozycji harmonogramu podlegającej odrębnemu odbiorowi. Przypisaną jej część wynagrodzenia określa harmonogram, a jeżeli jej nie określono — Strony uzgadniają ją w formie dokumentowej przed rozpoczęciem prac nad tą częścią.
> 3. **Narzędzia AI** — wykorzystywane przy wykonywaniu Umowy: a) systemy AI w rozumieniu art. 3 pkt 1 rozporządzenia Parlamentu Europejskiego i Rady (UE) 2024/1689 z dnia 13 czerwca 2024 r. (akt w sprawie sztucznej inteligencji), w tym systemy AI ogólnego przeznaczenia w rozumieniu art. 3 pkt 66 tego rozporządzenia, oraz b) modele AI ogólnego przeznaczenia w rozumieniu art. 3 pkt 63 tego rozporządzenia wykorzystywane bezpośrednio, w tym lokalnie lub za pośrednictwem interfejsu programistycznego (API) — w szczególności asystenci programistyczni zintegrowani z edytorem, agenci programistyczni i czaty AI. Narzędziami AI nie są systemy oparte na zasadach określonych wyłącznie przez osoby fizyczne w celu automatycznego wykonywania operacji; wyłączenie obejmuje również kompilatory, lintery i formatery kodu, o ile spełniają ten warunek. Z zastrzeżeniem zdania poprzedniego, w razie uzasadnionych wątpliwości, których nie usuwa dostępna dokumentacja techniczna, oprogramowanie lub usługę uważa się na potrzeby Umowy za Narzędzie AI. Kwalifikacja przyjęta na potrzeby Umowy nie zmienia kwalifikacji wynikającej z przepisów prawa ani obowiązków nałożonych przez te przepisy.
> 4. **Informacje Poufne** — informacje objęte obowiązkiem poufności na podstawie § [_] Umowy.

**Wariant wykonawcy pkt 3** (zamiast zdania o uzasadnionych wątpliwościach):

> Oprogramowanie i usługi wymienione w Załączniku nr [_] jako niebędące Narzędziami AI nie są Narzędziami AI na potrzeby Umowy.

⚠️ Wyłączenie systemów opartych na regułach przejmuje kryterium z motywu 12 AI Act. Modele AI ogólnego przeznaczenia są wymienione osobno, bo AI Act odróżnia model od systemu — bez tego bezpośrednie wywołanie modelu mogłoby wypaść poza definicję. Domniemanie rozszerza zakres obowiązków umownych (§ A, § H); nie wiąże organów nadzoru. Definicja Informacji Poufnych odsyła do klauzuli poufności Umowy — jeżeli Umowa jej nie zawiera, dodaj ją (zob. `09-poufnosc.md`) albo opisz w § H chronione informacje przez ich cechy (np. informacje przekazane przez Zamawiającego lub go dotyczące, które nie są publicznie dostępne).

### § A. Narzędzia AI

> 1. Wykonawca może korzystać przy wykonywaniu Umowy wyłącznie z Narzędzi AI wskazanych w Załączniku nr [_], który dla każdego narzędzia określa sposób wdrożenia (usługa zewnętrzna albo instalacja w infrastrukturze Strony), dostawcę, a jeżeli występują — usługę i plan, dopuszczone zastosowania oraz kategorie przekazywanych informacji.
> 2. Dodanie Narzędzia AI albo planowana przez Wykonawcę istotna zmiana warunków przetwarzania informacji przez Narzędzie AI wymaga uprzedniej akceptacji Zamawiającego w formie dokumentowej. Pozostałe zmiany planowane przez Wykonawcę zgłasza on z wyprzedzeniem [_] dni. O zmianach wprowadzonych przez dostawcę Narzędzia AI Wykonawca zawiadamia Zamawiającego niezwłocznie, nie później niż w terminie [_] dni od uzyskania o nich informacji; jeżeli zmiana dotyczy istotnych warunków przetwarzania informacji, do czasu akceptacji Zamawiającego Wykonawca nie przekazuje temu narzędziu informacji, o których mowa w § H ust. 1. W takim przypadku Wykonawca ocenia także wpływ zmiany na informacje przekazane temu narzędziu wcześniej, w szczególności przechowywany kontekst, indeksy repozytoriów, pliki i historię sesji, informuje Zamawiającego o wyniku tej oceny i podejmuje dostępne działania ograniczające ryzyko, w szczególności wyłącza integrację, ogranicza dostęp, zachowuje dotychczasowe warunki usługi albo żąda usunięcia tych informacji. Wynik oceny Wykonawca przedstawia niezwłocznie, nie później niż w terminie [_] dni od uzyskania informacji o zmianie, a działania konieczne do ograniczenia rozpoznanego ryzyka podejmuje niezwłocznie, bez oczekiwania na zakończenie oceny. Jeżeli usunięcie jest niemożliwe albo koliduje z obowiązkiem przechowywania wynikającym z przepisów prawa, Strony uzgadniają dalsze postępowanie.
> 3. Aktualizacja wykazu Narzędzi AI, dopuszczonych zastosowań i kategorii informacji następuje w formie dokumentowej; do tej aktualizacji nie stosuje się wymogu surowszej formy przewidzianego dla innych zmian Umowy.

**Opcjonalnie — Narzędzia AI udostępniane przez Zamawiającego** (body leasing, praca w środowisku Zamawiającego):

> 4. Jeżeli Narzędzie AI udostępnia Zamawiający, w szczególności w ramach własnej licencji lub środowiska, Zamawiający odpowiada w stosunkach między Stronami za wybór usługi i planu oraz za konfigurację pozostającą pod jego kontrolą, w tym za zapewnienie w tym zakresie spełnienia warunku z § H ust. 1 lit. b. Wykonawca korzysta z narzędzia zgodnie z Umową i instrukcjami Zamawiającego. Udostępnienie narzędzia stanowi akceptację w rozumieniu § H ust. 1 lit. a pod warunkiem ujęcia go w Załączniku nr [_] lub jego aktualizacji zgodnie z ust. 1–3, wyłącznie w zakresie wskazanych tam zastosowań i kategorii informacji. Postanowienie nie uchyla warunków dopuszczalności przekazywania informacji określonych w § H ani obowiązków każdej ze Stron wynikających z RODO. Wykonawca uprzedza Zamawiającego o ryzykach, które rozpoznał lub powinien był rozpoznać przy zachowaniu zawodowej staranności.

**Wariant wykonawcy ust. 2:**

> Wykonawca zgłasza planowaną zmianę z wyprzedzeniem [_] dni; Zamawiający może w tym terminie zgłosić uzasadniony sprzeciw. Brak sprzeciwu w tym terminie oznacza akceptację zgłoszonej zmiany. W razie sprzeciwu Wykonawca nie wdraża zmiany do czasu uzgodnienia jej z Zamawiającym. Brak sprzeciwu nie zastępuje akceptacji wymaganej przez § H ust. 1 lit. a. O zmianach wprowadzonych przez dostawcę Narzędzia AI Wykonawca zawiadamia Zamawiającego w terminie [_] dni od uzyskania o nich informacji. Jeżeli taka zmiana dotyczy istotnych warunków przetwarzania informacji, Wykonawca w tym samym terminie przedstawia Zamawiającemu ocenę jej wpływu na informacje przekazane temu narzędziu wcześniej, a na żądanie Zamawiającego wyłącza integrację albo żąda od dostawcy usunięcia tych informacji, w zakresie, w jakim jest to możliwe.

⚠️ Sama lista nazw narzędzi nie wystarcza — liczy się dostawca, plan usługi i warunki przetwarzania. Nie wymagaj raportu z każdego polecenia: taki obowiązek jest nieproporcjonalny i w praktyce martwy. W body leasingu i przy pracy w środowisku Zamawiającego rozważ ust. 4; podział obowiązków dostosuj do rzeczywistej kontroli nad wyborem usługi, planem, konfiguracją i sposobem użycia. Samo udostępnienie konta nie zastępuje określenia dopuszczonych zastosowań i kategorii informacji ani spełnienia warunków z § H.

### § B. Dokumentowanie wkładu człowieka

> 1. Wykonawca dokumentuje na bieżąco wkład człowieka w Jednostki Rezultatu objęte zapewnieniem z § C, prowadząc: a) historię zmian w repozytorium kodu z opisami zmian; b) zapisy istotnych decyzji dotyczących architektury i sposobu implementacji; c) ewidencję wykorzystania Narzędzi AI, wskazującą Jednostkę Rezultatu, zakres użycia Narzędzi AI i osoby, które opracowały wynik.
> 2. Przy odbiorze Wykonawca przekazuje repozytorium z historią zmian, zapisy decyzji i ewidencję. Na uzasadnione żądanie Zamawiającego Wykonawca udostępnia w terminie [_] dni istotne zapisy sesji z Narzędziami AI albo równoważne materiały, które przechowuje przez [_] od odbioru; dostawca Narzędzia AI nie może być jedynym miejscem ich przechowywania.
> 3. Zakres dokumentowania ogranicza się do informacji potrzebnych do wykazania wkładu człowieka. Zasady dostępu, zabezpieczenia i usuwania tych materiałów określa Załącznik nr [_].

⚠️ Zapisy sesji i repozytorium mogą zawierać informacje poufne obu stron, sekrety i dane osobowe — ustal role, dostęp i okresy przechowywania (zob. `09-poufnosc.md`). Okresu przechowywania nie ustalaj jedną liczbą lat dla wszystkich materiałów.

### § C. Zapewnienie twórczego charakteru

> 1. Wykonawca zapewnia, że każda Jednostka Rezultatu objęta zapewnieniem, w wersji przekazanej do odbioru, stanowi utwór w rozumieniu art. 1 ust. 1 ustawy o prawie autorskim i prawach pokrewnych, a w przypadku programu komputerowego podlega ochronie zgodnie z art. 74 tej ustawy, dzięki twórczemu wkładowi człowieka odzwierciedlonemu w jej sposobie wyrażenia — także jeżeli przy jej tworzeniu korzystano z Narzędzi AI.
> 2. Zapewnieniem objęte są Jednostki Rezultatu wskazane w Załączniku nr [_]. Jeżeli Załącznik nie określa zakresu Jednostek Rezultatu objętych zapewnieniem, zapewnienie obejmuje wszystkie Jednostki Rezultatu, z uwzględnieniem wyłączeń z ust. 3.
> 3. Zapewnienie nie obejmuje elementów wskazanych w Załączniku nr [_] przy zawarciu Umowy albo w zmianie zaakceptowanej przez obie Strony przed włączeniem elementu do Rezultatu. Wykonawca nie może jednostronnie rozszerzyć wyłączeń przy odbiorze. Wyłączenie z zapewnienia nie wyłącza obowiązków dotyczących praw do Rezultatu, praw osób trzecich ani przekazania Rezultatu.
> 4. Wykonawca odpowiada za niezgodność z zapewnieniem z ust. 1 niezależnie od winy, także jeżeli dochował należytej staranności.

⚠️ To umowne przejęcie przez wykonawcę ryzyka kwalifikacji prawnej rezultatu (art. 353¹, art. 473 § 1 KC) — nie tworzy praw autorskich, które nie powstały, i nie wiąże osób trzecich. O charakterze zobowiązania decyduje jego treść (art. 65 KC), a nie nazwa. Po stronie wykonawcy przyjmuj je tylko wtedy, gdy sam dokumentuje wkład (§ B) i może z góry uzgodnić wyłączenia (ust. 3) — np. kod zdeterminowany funkcją, który nie jest utworem nawet przy pisaniu ręcznie.

### § D. Skutki niezgodności z zapewnieniem

> 1. Jeżeli Jednostka Rezultatu objęta zapewnieniem nie ma cechy określonej w § C ust. 1, Zamawiający może:
>    a) żądać jej zastąpienia albo zmiany na koszt Wykonawcy, w terminie [_] dni, w sposób usuwający niezgodność z zapewnieniem, bez pogorszenia uzgodnionej funkcjonalności, bezpieczeństwa i współdziałania z pozostałymi elementami Rezultatu, wraz z dokumentacją wkładu zgodnie z § B i przeniesieniem praw zgodnie z Umową; albo
>    b) zamiast żądać zastąpienia albo zmiany, obniżyć wynagrodzenie przez oświadczenie złożone Wykonawcy w formie dokumentowej o pełną kwotę przypisaną tej Jednostce Rezultatu zgodnie z [Definicje pkt 2]. Wykonawca zwróci wynikającą z obniżenia nadpłatę w terminie [_] dni od otrzymania oświadczenia.
> 2. Jeżeli zastąpienie albo zmiana są niemożliwe albo nie nastąpią w terminie, Zamawiający może obniżyć wynagrodzenie zgodnie z ust. 1 lit. b. Obniżenie nie ogranicza prawa Zamawiającego do dalszego korzystania z przekazanego Rezultatu.
> 3. Zgłaszając żądanie albo składając oświadczenie o obniżeniu wynagrodzenia, Zamawiający wskazuje Jednostkę Rezultatu i przyczyny zakwestionowania cechy określonej w § C ust. 1; Wykonawca w terminie [_] dni przedstawia stanowisko i posiadane dowody. Prawomocne orzeczenie nie jest warunkiem zgłoszenia żądania ani złożenia oświadczenia.
> 4. Niezależnie od uprawnień z ust. 1 Wykonawca naprawi szkodę wynikającą z niezgodności z zapewnieniem. Przy ustalaniu odszkodowania uwzględnia się świadczenia otrzymane na podstawie ust. 1 i innych postanowień Umowy w zakresie, w jakim pokrywają ten sam uszczerbek.
> 5. Łączna odpowiedzialność odszkodowawcza Wykonawcy na podstawie ust. 4 jest ograniczona do [_]. Limit ten zastępuje ogólny limit odpowiedzialności z § [_] Umowy i nie dotyczy szkody wyrządzonej umyślnie. Koszty wykonania obowiązków z ust. 1 lit. a oraz zwrot wynagrodzenia na podstawie ust. 1 lit. b nie podlegają temu limitowi ani go nie pomniejszają. Do świadczeń z § G stosuje się wyłącznie zasady ograniczenia odpowiedzialności określone w § G.

⚠️ Odpowiedzialność niezależna od winy nie zwalnia zamawiającego z wykazania szkody i związku przyczynowego (art. 361, 471 KC). Szkodą mogą być np. koszty zastąpienia elementu albo wykazane utracone korzyści — nie wystarczy hipotetyczna niższa wycena spółki. Obniżenie wynagrodzenia o pełną kwotę Jednostki to świadoma decyzja ekonomiczna — rezultat może mimo braku ochrony zachować wartość użytkową. Ograniczenia odpowiedzialności za szkodę wyrządzoną umyślnie nie da się zastrzec (art. 473 § 2 KC). Uprawnienia z § D nie wyłączają rękojmi za wady — jeżeli mają działać obok niej albo zamiast niej, zapisz to wprost, żeby uniknąć sporu o zbieg uprawnień.

### Wariant wykonawcy — bez zapewnienia twórczego charakteru

Zastępuje § C–D. Przy tym wariancie usuń § F ust. 4 i sprawdź, czy Specyfikacja ani ogólna klauzula IP nie ustanawiają równoległego zapewnienia.

> 1. Wykonawca informuje, że przy wykonywaniu Umowy korzysta z Narzędzi AI na zasadach określonych w § A. Przeniesienie autorskich praw majątkowych następuje na zasadach określonych w Umowie i obejmuje istniejące prawa do tych elementów Rezultatu, które stanowią utwory i zgodnie z Umową są objęte przeniesieniem.
> 2. Wykonawca nie zapewnia, że Rezultat lub jego poszczególne elementy stanowią utwór. Postanowienie to nie uchyla obowiązków ani odpowiedzialności Wykonawcy wynikających z pozostałych postanowień Umowy, w szczególności § E, § F i § G.

Zamiast § B — **Dokumentowanie zmian i użycia AI:**

> 1. Wykonawca prowadzi historię zmian Rezultatu w repozytorium kodu, z opisami zmian. Wraz z przekazaniem Rezultatu albo jego części do odbioru udostępnia Zamawiającemu odpowiadającą im historię zmian oraz informację o zakresie użycia Narzędzi AI przy poszczególnych częściach Rezultatu.
> 2. Zasady dostępu, zabezpieczenia i okresy przechowywania tych materiałów określa Załącznik nr [_].

⚠️ Brak zapewnienia twórczego charakteru nie uchyla obowiązku przekazania Rezultatu. § F reguluje przekazanie elementów niechronionych i zobowiązania Wykonawcy dotyczące korzystania z nich w zakresie uzgodnionym w Umowie; nie tworzy praw wyłącznych ani nie wiąże osób trzecich. § G reguluje skutki roszczeń osób trzecich zgodnie z wybranym wariantem odpowiedzialności. Jeżeli Zamawiający wymaga zapewnienia twórczego charakteru, po ocenie wkładu człowieka zaproponuj je dla oznaczonych Jednostek Rezultatu (§ C–D), z uzgodnionymi wyłączeniami i odrębnym limitem odpowiedzialności odszkodowawczej zgodnie z § D ust. 5.

### § E. Prawa do Rezultatu

> 1. Wykonawca zapewnia, że najpóźniej w chwili przeniesienia praw przewidzianego Umową będą mu przysługiwać autorskie prawa majątkowe objęte przeniesieniem, wolne od kolidujących z nim rozporządzeń i obciążeń, także do wkładów pracowników i podwykonawców Wykonawcy. Na uzasadnione żądanie Zamawiającego Wykonawca przedstawi dokumenty potwierdzające nabycie tych praw, z możliwością zasłonięcia informacji nieistotnych.
> 2. Komponenty, do których Wykonawca udziela licencji zamiast przeniesienia praw, oraz komponenty osób trzecich wraz z ich licencjami wskazuje Załącznik nr [_].
> 3. Wykonawca zapewni, w zakresie prawnie dopuszczalnym, że twórcy nie będą wykonywać autorskich praw osobistych w sposób utrudniający korzystanie z Rezultatu zgodnie z Umową.

⚠️ Postanowienie nie zastępuje klauzuli przenoszącej prawa: pola eksploatacji (art. 41 ust. 2 PrAut) i forma pisemna pod rygorem nieważności (art. 53 PrAut) — zob. `08-prawa-autorskie-ip.md`. Autorskie prawa majątkowe do programu stworzonego przez pracownika w wyniku wykonywania obowiązków ze stosunku pracy przysługują pracodawcy, o ile umowa nie stanowi inaczej (art. 74 ust. 3 PrAut) — sprawdź zakres obowiązków i postanowienia umowne. Reguła nie obejmuje współpracowników B2B ani podwykonawców; tu potrzebny jest łańcuch umów.

### § F. Elementy niechronione

> 1. Brak ochrony prawnoautorskiej elementu Rezultatu nie uchyla obowiązku przekazania go Zamawiającemu w uzgodnionych postaciach, w tym kodu źródłowego i dokumentacji.
> 2. Wykonawca przez [_] od odbioru nie będzie wykorzystywać na rzecz osób trzecich ani udostępniać elementów niechronionych opracowanych wyłącznie dla Zamawiającego i wskazanych w Załączniku nr [_]. Zobowiązanie nie obejmuje ogólnej wiedzy i umiejętności zawodowych ani komponentów przeznaczonych do wielokrotnego wykorzystania, wskazanych w Załączniku nr [_].
> 3. Wykonawca nie będzie dochodzić wobec Zamawiającego ani osób korzystających za jego zgodą roszczeń związanych z korzystaniem z elementów niechronionych w zakresie uzgodnionym w Umowie. Postanowienie nie ogranicza roszczeń o zapłatę wynagrodzenia ani roszczeń wynikających z naruszenia obowiązków określonych w Umowie.
> 4. Postanowienia ust. 1–3 nie zwalniają Wykonawcy z odpowiedzialności przewidzianej w § C i § D.

⚠️ Te zobowiązania wiążą tylko strony i nie tworzą prawa wyłącznego wobec osób trzecich. Ochrona tajemnicy przedsiębiorstwa może działać niezależnie od prawa autorskiego, jeżeli spełnione są przesłanki art. 11 ust. 2 u.z.n.k. (m.in. wartość gospodarcza i działania służące zachowaniu poufności); nie daje monopolu na rozwiązania opracowane przez innych zgodnie z prawem. Do elementu, który nie jest utworem, nie udziela się licencji prawnoautorskiej.

### § G. Roszczenia osób trzecich

> 1. Wykonawca, niezależnie od winy, ponosi wobec Zamawiającego skutki roszczeń osób trzecich opartych na zarzucie, że Rezultat albo korzystanie z niego zgodnie z Umową narusza prawa własności intelektualnej, tajemnicę przedsiębiorstwa albo warunki licencji komponentów, w tym w związku ze sposobem korzystania z Narzędzi AI przez Wykonawcę.
> 2. Wykonawca pokrywa w całości:
>    a) uzasadnione koszty obrony, w tym wynagrodzenie pełnomocników i ekspertów oraz opłaty sądowe — także jeżeli roszczenie okaże się bezzasadne;
>    b) kwoty podlegające zapłacie przez Zamawiającego na podstawie wykonalnego orzeczenia, także nieprawomocnego, albo ugody zawartej zgodnie z ust. 5;
>    c) uzasadnione koszty zaprzestania naruszeń i zastąpienia spornej części Rezultatu.
> 3. Koszty nie są ograniczone do kwot zasądzonych tytułem zwrotu kosztów procesu. Wykonawca zwraca udokumentowane wydatki w terminie [_] dni od wezwania, a na żądanie Zamawiającego wpłaca zaliczkę na uzasadnione koszty obrony. Zaliczkę zalicza się na koszty, o których mowa w ust. 2 lit. a; na żądanie Wykonawcy Zamawiający przedstawia zestawienie kosztów pokrytych z zaliczki. Niewykorzystaną część zaliczki Zamawiający zwraca w terminie [_] dni od zakończenia obrony albo ustania potrzeby jej finansowania. Jeżeli podstawa zapłaty następnie odpadnie, Zamawiający podejmie uzasadnione działania w celu odzyskania zapłaconych kwot i zwróci Wykonawcy kwoty odzyskane w części przez niego sfinansowanej.
> 4. Zamawiający zawiadamia Wykonawcę o roszczeniu bez zbędnej zwłoki i udostępnia informacje potrzebne do obrony. Opóźnienie zawiadomienia ogranicza obowiązki Wykonawcy tylko o wykazany wzrost kosztów spowodowany opóźnieniem. Zamawiający zachowuje kontrolę nad swoim stanowiskiem procesowym; Wykonawca może uczestniczyć w przygotowaniu obrony i, jeżeli jest to dopuszczalne, przystąpić do postępowania.
> 5. Ugoda finansowana przez Wykonawcę wymaga jego zgody, której nie może on bezzasadnie odmówić ani opóźniać. Jeżeli Wykonawca nie odpowie w terminie [_] dni od otrzymania projektu ugody wraz z informacjami potrzebnymi do oceny jej warunków, Zamawiający może zawrzeć ugodę na obiektywnie uzasadnionych warunkach. Każda Strona może bez zgody drugiej Strony podejmować we własnym imieniu pilne czynności niezbędne do zachowania terminów, zabezpieczenia dowodów lub zapobieżenia zwiększeniu szkody; wyjątek ten nie obejmuje zawarcia ugody, uznania roszczenia ani zrzeczenia się prawa i nie upoważnia do działania w imieniu drugiej Strony.
> 6. Do świadczeń z niniejszego paragrafu nie stosuje się limitów kwotowych ani wyłączeń kategorii szkód przewidzianych w § [_].

**Wariant wykonawcy:** zastąpić ust. 6 poniższym brzmieniem i dodać ust. 7; opcjonalnie zastąpić także ust. 1 brzmieniem opartym na zasadzie winy. W wariancie podstawowym ust. 7 nie występuje.

> 1. *(opcjonalnie, zamiast ust. 1)* Wykonawca ponosi wobec Zamawiającego skutki roszczeń osób trzecich opartych na zarzucie, że Rezultat albo korzystanie z niego zgodnie z Umową narusza prawa własności intelektualnej, tajemnicę przedsiębiorstwa albo warunki licencji komponentów, chyba że naruszenie jest następstwem okoliczności, za które Wykonawca nie ponosi odpowiedzialności.
>
> 6. Łączna odpowiedzialność Wykonawcy z niniejszego paragrafu, obejmująca również koszty obrony, jest ograniczona do większej z następujących kwot: a) [_]% wynagrodzenia netto określonego w Umowie [przy umowie ramowej: za wszystkie Zamówienia, których dotyczą roszczenia objęte niniejszym paragrafem; każde Zamówienie uwzględnia się jeden raz, także jeżeli dotyczy go kilka roszczeń]; b) [_] zł. Limit jest wspólny dla wszystkich roszczeń objętych niniejszym paragrafem. Na wykorzystanie limitu zalicza się wyłącznie świadczenia objęte tym limitem, pomniejszone o zwrócone Wykonawcy kwoty tych świadczeń, w tym niewykorzystaną część zaliczki; zaliczkę i koszty pokryte z niej uwzględnia się jeden raz. Świadczenia dotyczące szkody wyrządzonej umyślnie nie podlegają limitowi ani nie pomniejszają kwoty dostępnej w jego ramach. Limit ten zastępuje ogólny limit odpowiedzialności z § [_] Umowy. Do świadczeń z niniejszego paragrafu nie stosuje się wyłączeń kategorii szkód przewidzianych w § [_].
> 7. Obowiązki Wykonawcy wynikające z niniejszego paragrafu nie obejmują skutków wynikających wyłącznie z materiałów dostarczonych przez Zamawiającego, wyboru usługi lub planu Narzędzia AI dokonanego przez Zamawiającego albo konfiguracji tego narzędzia pozostającej pod kontrolą Zamawiającego, zmian dokonanych bez udziału Wykonawcy albo korzystania z Rezultatu poza zakresem Umowy, chyba że Wykonawca przy zachowaniu zawodowej staranności powinien był rozpoznać ryzyko i nie uprzedził o nim Zamawiającego.

**Opcjonalnie (zamawiający) — ubezpieczenie:**

> [_]. Wykonawca zobowiązuje się posiadać, z zachowaniem ciągłości ochrony, przez cały okres wykonywania Umowy oraz przez [_] od późniejszego z następujących zdarzeń: ostatniego Odbioru albo zakończenia wykonywania Umowy (także wskutek jej rozwiązania, wygaśnięcia lub odstąpienia od niej bez dokonania Odbioru), ubezpieczenie odpowiedzialności cywilnej obejmujące odpowiedzialność za naruszenie praw własności intelektualnej osób trzecich, w tym odpowiedzialność przyjętą w Umowie, na sumę gwarancyjną nie niższą niż [_] zł, oraz na żądanie Zamawiającego przedstawić dokument potwierdzający.

⚠️ Roszczenia osób trzecich wynikają zwykle nie z tego, że kod nie jest utworem, ale z naruszenia — wynik AI może odtwarzać fragmenty cudzego kodu albo kodu na licencji copyleft. Postanowienie reguluje rozliczenia między stronami; nie pozbawia osoby trzeciej roszczeń wobec zamawiającego. Punktem odniesienia jest przyrzeczenie zwolnienia z długu (art. 392 KC), ale samo ono nie reguluje finansowania obrony ani ugód — stąd ust. 2–5. Ochrona bez limitu jest warta tyle, ile wypłacalność wykonawcy — przy jednoosobowej działalności rozważ wymóg polisy OC (ustęp opcjonalny). Wykonawca: sprawdź, czy polisa obejmuje naruszenia IP i odpowiedzialność przyjętą umownie; „suma gwarancyjna” to termin ubezpieczeniowy, nie gwarancja wykonawcy. Sprawdź też zakres czasowy polisy: jeżeli ochrona zależy od zgłoszenia roszczenia w okresie ubezpieczenia, ustal datę retroaktywną i okres na zgłaszanie roszczeń po wygaśnięciu umowy ubezpieczenia. W umowie ramowej limit z wariantu wykonawcy (ust. 6) może wzrastać wraz z łączną wartością Zamówień objętych roszczeniami, gdy część procentowa przekroczy kwotę stałą; jeżeli strony wolą limit odrębny dla każdego Zamówienia, zapisz także, jak rozliczyć roszczenie dotyczące kilku Zamówień.

### § H. Dane w Narzędziach AI

> 1. Wykonawca nie przekazuje Narzędziom AI Informacji Poufnych ani danych osobowych przetwarzanych w związku z wykonywaniem Umowy — także przez automatyczne pobieranie kontekstu, indeksowanie repozytoriów lub telemetrię — chyba że spełnione są łącznie następujące warunki:
>    a) Zamawiający uprzednio zaakceptował dane Narzędzie AI, zastosowanie i kategorie informacji w Załączniku nr [_] lub w jego aktualizacji dokonanej zgodnie z § A;
>    b) warunki usługi i jej konfiguracja, a przy narzędziu zainstalowanym w infrastrukturze Strony — konfiguracja, kontrola dostępu, telemetria i retencja, zapewniają poufność, bezpieczeństwo, uzgodnioną retencję oraz niewykorzystywanie informacji do trenowania ani dostrajania modeli;
>    c) w przypadku danych osobowych spełniono wymagania RODO, w tym dotyczące dalszego powierzenia przetwarzania (art. 28 ust. 2 i 4) i przekazywania danych do państw trzecich.
> 2. Wykonawca nie umieszcza haseł, kluczy API, tokenów ani innych danych dostępowych w materiałach udostępnianych Narzędziom AI, w szczególności w poleceniach, plikach, dziennikach zdarzeń ani automatycznie pobieranym kontekście, i stosuje zabezpieczenia ograniczające ich automatyczne przekazanie. Zakaz nie dotyczy użycia poświadczenia przez zatwierdzony mechanizm uwierzytelnienia, jeżeli nie jest ono ujawniane modelowi.

⚠️ Weryfikuj konkretną usługę, plan i konfigurację: trenowanie, retencję, dostęp personelu dostawcy, dalszych procesorów, lokalizację przetwarzania i usuwanie danych. Deklaracja „bez trenowania” nie oznacza braku przechowywania ani pełnej zgodności z RODO. Wewnętrzne zasady korzystania z AI: `21-polityka-ai.md`.

## Dwie perspektywy — punkt wyjścia do negocjacji

| Temat | Interes zamawiającego | Interes wykonawcy | Możliwe uzgodnienie |
|---|---|---|---|
| Wkład twórczy | ochrona gospodarczo istotnych elementów | oznaczony zakres przejętego ryzyka | zapewnienie dla określonych Jednostek, uprzednio uzgodnione wyłączenia, dokumentowanie |
| Brak ochrony | usunięcie niezgodności i pokrycie szkody | przewidywalne środki i ekspozycja finansowa | zastąpienie albo zmiana, obniżka według załącznika, odszkodowanie bez podwójnej kompensaty, odrębny limit |
| Roszczenia osób trzecich | pełne finansowanie obrony i następstw | określony zakres, udział w obronie, limit | brak limitu albo osobny limit, procedura obrony, ugód i usuwania naruszeń |
| Dokumentowanie | materiał wystarczający do dochodzenia praw | proporcjonalny nakład i ochrona informacji | repozytorium, zapisy decyzji, ewidencja AI, istotne zapisy sesji z uzgodnioną retencją |
| Użycie AI | kontrola ryzyk narzędzi | sprawna realizacja projektu | lista dopuszczonych narzędzi i zastosowań, procedura istotnych zmian |
| Dane | zgodne z prawem, bezpieczne przetwarzanie | jasne zasady dopuszczalnego użycia | minimalizacja danych, akceptacja usług, wymagania poufności i RODO |

## Jak używać

1. **Audyt** (`workflows/audyt-ryzyk.md`, `workflows/triage-szybki.md`): ustal rezultat, wymagany zakres ochrony, sposób użycia AI, źródła komponentów i łańcuch nabycia praw. Przeprowadź test dla istotnych Jednostek. Odrębnie oceń ryzyko braku ochrony i ryzyko naruszenia cudzych praw. Wskaż, której strony dotyczy każde ryzyko — reprezentowana strona wpływa na priorytet rekomendacji, nie na istnienie ryzyka.
2. **Generowanie** (`workflows/generator-umow.md`): dobierz wariant do uzgodnionego podziału ryzyka. Przed przedstawieniem tekstu jako gotowego ustal Jednostki objęte zapewnieniem, wyłączenia, kwoty przypisane Jednostkom, terminy, limity, procedurę obrony, narzędzia i zasady przetwarzania danych. Jeżeli brakuje informacji, oznacz decyzję do uzgodnienia. **Nie wymyślaj list komponentów, twórców, narzędzi ani wyników kontroli.**
3. **Kontrola spójności**: sprawdź zgodność z postanowieniami o przeniesieniu praw, licencjach, odbiorze, wadach, rozwiązaniu umowy, odpowiedzialności, poufności i danych oraz zadbaj o jednolite definicje (zob. `references/slownik-pojec.md`). Nie przedstawiaj wyniku skanera podobieństwa ani analizy licencji jako dowodu „pełnej czystości prawnej” kodu.


---

<!-- Źródło: INDEX.md -->

---
type: Index
title: Baza klauzul KTZR
description: Katalog 24 kategorii klauzul z umów kancelarii KTZR — IT, NDA, body-leasing, SaaS, ugody, polityka AI, monitoring pracowników, umowa ramowa.
tags: [baza-klauzul, KTZR, IT, NDA, body-leasing, SaaS, ugody, AI Act, polityka AI, monitoring, umowa ramowa]
timestamp: 2026-09-20
---

# Baza klauzul KTZR — INDEX

Zbiór klauzul z umów kancelarii KTZR.pl, uporządkowany po kategoriach. Otwieraj konkretny plik dopiero gdy potrzebujesz klauzul z danej kategorii — nie ładuj wszystkich na raz.

## Struktura każdego pliku kategorii

1. **Kiedy stosować i na co uważać** — krótki kontekst do kiedy ta kategoria jest potrzebna
2. **⚠️ Red flags** — czego szukać w analizie i czego unikać w generowaniu
3. **Klauzula wzorcowa (generyczna IT)** — punkt startowy do dopasowania
4. **Klauzule z umów KTZR** — klauzule z praktyki kancelarii, uogólnione do publikacji, pogrupowane według typu umowy (np. "Body Leasing IT", "NDA IT", "Umowa licencyjno-doradcza")

## Mapa kategorii — main baza

| # | Plik | Kategoria | Kiedy używać |
|---|---|---|---|
| 01 | `01-oznaczenie-stron.md` | Oznaczenie stron i reprezentacja | KAŻDA umowa — komparycja |
| 02 | `02-preambuly.md` | Preambuły i oświadczenia stron | Gdy potrzebna preambuła "zważywszy że…" lub oświadczenie o charakterze umowy |
| 03 | `03-definicje.md` | Definicje | KAŻDA umowa z terminami pisanymi wielką literą |
| 04 | `04-przedmiot-umowy.md` | Przedmiot umowy | KAŻDA umowa — § Przedmiot |
| 05 | `05-obowiazki-stron.md` | Obowiązki stron | KAŻDA umowa — § Obowiązki |
| 06 | `06-wynagrodzenie.md` | Wynagrodzenie i rozliczenia | Umowy odpłatne |
| 07 | `07-terminy-kamienie-milowe.md` | Terminy i kamienie milowe | Wdrożenia, projekty z etapami |
| 08 | `08-prawa-autorskie-ip.md` | Prawa autorskie / IP | Umowy z twórczością (IT, design, content) |
| 09 | `09-poufnosc.md` | Poufność | Umowy z wymianą informacji wrażliwych, NDA |
| 10 | `10-kary-umowne.md` | Kary umowne | Umowy z sankcjami za naruszenia |
| 11 | `11-odpowiedzialnosc.md` | Odpowiedzialność i limity | KAŻDA umowa B2B |
| 12 | `12-wypowiedzenie-exit.md` | Wypowiedzenie i exit plan | Umowy ciągłe / okresowe |
| 13 | `13-non-solicitation.md` | Non-solicitation / zakaz konkurencji | Umowy z dostępem do klientów/pracowników |
| 14 | `14-rodo.md` | Dane osobowe / RODO | Umowy z przetwarzaniem danych osobowych |
| 15 | `15-sila-wyzsza.md` | Siła wyższa | Umowy ciągłe / długoterminowe |
| 16 | `16-ugody.md` | Ugody i porozumienia | Rozwiązywanie sporów, kompromisy |
| 17 | `17-postanowienia-koncowe.md` | Postanowienia końcowe | KAŻDA umowa — § końcowy |
| 18 | `18-zwrot-materialow.md` | Zwrot materiałów i dokumentacji | Umowy z dostarczaniem materiałów / poufne |
| 19 | `19-cesja-wierzytelnosci.md` | Cesja wierzytelności | Specyficzne dla cesji |
| 20 | `20-regulamin-usdde-aup.md` | Regulamin usług elektronicznych / AUP (hosting, serwery, domeny, AI) | Regulamin u.ś.u.d.e., SaaS, hosting, domeny, moduły AI — zakaz treści bezprawnych, notice & action, SLA, prawo konsumenta |
| 21 | `21-polityka-ai.md` | Polityka korzystania ze sztucznej inteligencji (wzór KTZR) | Firma wdraża AI i potrzebuje polityki dla deployera — art. 4 AI Act (kompetencje), art. 5 (zakazy), art. 50 (oznaczanie). Obejmuje Rejestr narzędzi, Dane chronione, RODO, incydenty. |
| 22 | `22-monitoring-pracownikow.md` | Monitoring pracowników — rozmowy, AI, regulamin pracy | Nagrywanie i analiza AI rozmów pracowników: art. 22³ § 4 k.p., zakaz rozpoznawania emocji (art. 5 AI Act), zakaz wyłącznej podstawy decyzji, zał. III pkt 4 lit. b, retencja, informacja 2 tygodnie przed |
| 23 | `23-umowa-ramowa-zlecenia.md` | Umowa ramowa zlecenia — model propozycja–przyjęcie | Współpraca bez gwarancji zleceń i dostępności: konstrukcja anty-przekwalifikowaniowa (art. 22 § 1 k.p.), zastępstwo, ewidencja ≠ lista obecności, brak automatycznego przeniesienia praw, status studenta |
| 24 | `24-kod-z-ai.md` | Kod tworzony z użyciem AI — wkład twórczy, prawa, roszczenia osób trzecich, dane | Umowy o wytworzenie oprogramowania z użyciem AI, w tym w modelu określanym jako vibecoding: test wkładu twórczego, Narzędzia AI (definicja umowna oparta na pojęciach AI Act), dokumentowanie wkładu, zapewnienie twórczego charakteru, elementy niechronione, roszczenia osób trzecich, dane w narzędziach AI |

## Zasady wyboru klauzul

1. **Zacznij od klauzuli z umowy KTZR** najbliższej typowi obecnie analizowanej umowy. Jeśli analizujesz body leasing — bierz klauzule oznaczone "Body Leasing IT (KTZR)".
2. Jeśli nie ma dopasowania — użyj klauzuli wzorcowej IT z sekcji "Klauzula wzorcowa".
3. **Nigdy nie wymyślaj klauzul od zera** poza bazą. Jeśli baza nie ma odpowiedniej klauzuli, powiedz to wprost użytkownikowi i poproś o decyzję.
4. **Zawsze dopasowuj** — nazwy stron, kwoty, terminy, odesłania do innych paragrafów tej konkretnej umowy. Nie kopiuj 1:1.
