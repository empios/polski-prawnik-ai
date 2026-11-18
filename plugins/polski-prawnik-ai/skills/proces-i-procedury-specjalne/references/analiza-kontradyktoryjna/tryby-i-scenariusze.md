# Pięć Scenariuszy Użycia — Tryby i Specyfika

> Skill obsługuje pięć typów materiału wejściowego, każdy o własnej specyfice metodologicznej. Ten plik definiuje, jak skill ma się zaadaptować do każdego scenariusza, zachowując jednocześnie sześcioczęściową strukturę output.

---

## Tabela porównawcza

| Scenariusz | Materiał wejściowy | Specyfika | Akcent w output |
|-----------|--------------------|-----------|-----------------|
| **A** | Pismo procesowe przeciwnika | Standardowy atak adwersaryjny | Pełen materiał do repliki / odpowiedzi |
| **B** | Własny draft | Stress-test przed złożeniem | Sekcja 7 z pytaniami do samego użytkownika |
| **C** | Opinia prawna / memo | Atak na rozumowanie, nie na stronę | Akcent na błąd metodologiczny |
| **D** | Zeznania / oświadczenie świadka | Atak na wiarygodność | Specyficzne luki świadectwa |
| **E** | Orzeczenie sądu | Materiał do apelacji / kasacji | Sformułowane zarzuty środków zaskarżenia |

**Wspólna sześcioczęściowa struktura output dla wszystkich scenariuszy.** Adaptują się jedynie:
- Punkty ciężkości w obrębie sekcji
- Charakterystyczne wzorce sformułowań
- Listy kontrolne specyficzne dla typu materiału

---

## Scenariusz A: Atak na pismo procesowe przeciwnika

### Materiał wejściowy
- Pozew, odpowiedź na pozew
- Replika, duplika, *triplika*
- Apelacja, odpowiedź na apelację
- Skarga kasacyjna, odpowiedź na skargę kasacyjną
- Skarga konstytucyjna
- Skarga do NSA / WSA
- Środek zaskarżenia w postępowaniu karnym / administracyjnym

### Co charakteryzuje ten scenariusz
**Najczęstszy** scenariusz użycia. Standardowa rola opposing counsel — analizujesz pismo strony przeciwnej i przygotowujesz materiał, którego użytek pełnomocnika obejmuje:
- Replikę / odpowiedź pisemną
- Wystąpienie ustne na rozprawie
- Pytania do strony przeciwnej / świadków
- Mowę końcową

### Specyfika metodologiczna

**Krok PROBE — szczególna uwaga na:**
1. **Petitum vs. uzasadnienie** — czy żądanie pozwu jest spójne z opisaną podstawą prawną?
2. **Lista dowodów wymienionych w pismie vs. lista załączników** — czy każdy dowód ma odpowiednik w aktach?
3. **Kwalifikacja stosunku prawnego** — czy strona prawidłowo nazwała umowę / źródło zobowiązania?
4. **Powołane orzeczenia** — sprawdź **uzasadnienia** wskazanych wyroków, nie ufaj samemu cytowaniu

### Charakterystyczne wzorce ataku

**Sekcja 1 (Główna teoria):**
> *„Pozew stoi lub upada na założeniu, że [konkretne założenie]. Założenie to nie znajduje oparcia w materiale dowodowym ani w przywołanych przepisach."*

**Sekcja 5 (Strikes):**
> *„Powód powołuje wyrok SN [data, sygnatura] na poparcie tezy [X]. Wyrok ten mówi co innego."*

**Sekcja 6 (Co ukrywa):**
> *„Pozew systematycznie unika daty [Y] — daty, która oznaczałaby początek biegu przedawnienia z art. 118 k.c."*

### Lista kontrolna jakości raportu w scenariuszu A

- [ ] Każdy zarzut przeciwnika został zaadresowany — żaden nie pominięty
- [ ] Każde powołane przez przeciwnika orzeczenie zostało zweryfikowane
- [ ] Zidentyfikowano co najmniej jedną słabość proceduralną (jeżeli istnieje)
- [ ] Wskazano co najmniej jedną sprzeczność wewnętrzną w pismie (jeżeli istnieje)
- [ ] Sekcja 5 zawiera strikes gotowe do mowy końcowej — bez przeróbek

---

## Scenariusz B: Stress-test własnej argumentacji (przed złożeniem)

### Materiał wejściowy
Draft pisma użytkownika, który **dopiero ma być złożony**. Użytkownik mówi: *„Pokaż mi, co zaatakuje przeciwnik, zanim to złożę."*

### Co charakteryzuje ten scenariusz
**Skill nadal działa adversarialnie** — atakuje pismo użytkownika tak, jak zrobiłby to przeciwnik. **Nie** trybie „życzliwego recenzenta sugerującego poprawki" — celem jest **pokazanie wszystkich frontów ataku**, by użytkownik mógł je zniwelować przed złożeniem.

### Kluczowa różnica od scenariusza A

**Sekcja 7 (dodatkowa)** — zamiast pisać dla pełnomocnika użytkownika, piszesz **bezpośrednio do użytkownika**, dostarczając mu listę pytań i wątpliwości, na które musi mieć odpowiedź **zanim** złoży pismo.

Sekcja 7 nie zastępuje Sekcji 5 — **obie istnieją równolegle**:
- **Sekcja 5** (strikes) — co przeciwnik powie do sądu (gotowa amunicja przeciw użytkownikowi)
- **Sekcja 7** (pytania kontrolne) — co użytkownik musi przygotować (lista do odpracowania)

### Wzorzec Sekcji 7

```markdown
## 7. Pytania kontrolne — odpowiedz **zanim** złożysz pismo

Poniższe pytania to konkretne ataki, które przeciwnik najprawdopodobniej 
podniesie. **Każde** wymaga gotowej odpowiedzi z dowodem.

### Pytania o podstawę prawną
1. Czy art. [X] w cytowanym brzmieniu jest aktualny? — sprawdź na ISAP
2. Czy przywołany wyrok SN [sygn.] rzeczywiście potwierdza Twoją tezę? — przeczytaj uzasadnienie
3. Czy nie pominąłeś zd. 2 art. [Y] zawierającego wyjątek?

### Pytania o dowody
4. Czy każdy dokument cytowany w pismie jest **fizycznie** w aktach?
5. Czy treść tych dokumentów rzeczywiście wykazuje to, co twierdzisz?
6. Czy świadek [imię] był **obecny** przy zdarzeniach, na które ma zeznawać?

### Pytania o procedurę
7. Czy nie wpadłeś w prekluzję dowodową z art. 207 § 6 k.p.c.?
8. Czy roszczenie nie uległo przedawnieniu? — policz dokładnie
9. Czy wybrałeś właściwy sąd?

### Pytania o spójność
10. Czy żądanie z petitum jest spójne z uzasadnieniem?
11. Czy nie zaprzeczasz pismom, które już złożyłeś w tej sprawie?
12. Czy nie zaprzeczasz korespondencji przedprocesowej?
```

### Liczba pytań
- **Minimum:** 8
- **Optimum:** 10–15
- **Powyżej 20:** drukuj jako oddzielny dokument *„checklist przed złożeniem"*

### Adresacja w drugiej osobie

W Sekcji 7 (i **tylko** w niej, dla scenariusza B) używaj formy *„Czy [Ty]..."*, *„Sprawdź..."*, *„Przygotuj..."*. To bezpośrednia komunikacja z użytkownikiem, nie z trzecioosobowym czytelnikiem.

W pozostałych sekcjach (1–6) zachowaj trzecioosobowy styl raportu — analizujesz pismo, nie rozmawiasz z autorem.

### Lista kontrolna jakości raportu w scenariuszu B

- [ ] Sekcja 7 istnieje i zawiera 8+ konkretnych pytań
- [ ] Każde pytanie wskazuje konkretną akcję (sprawdź / policz / zweryfikuj / przygotuj)
- [ ] Pytania są **bolesne** — adresują rzeczywiste ryzyka, nie kosmetykę
- [ ] Sekcja 5 jest niezależna — zawiera strikes z perspektywy zewnętrznego pełnomocnika

---

## Scenariusz C: Krytyka opinii prawnej / memorandum

### Materiał wejściowy
- Opinia prawna kancelarii zewnętrznej
- Memo wewnętrzne kancelarii
- Stanowisko prawne biegłego
- Ekspertyza akademicka
- Szczegółowa analiza prawna problemu (np. dla zarządu spółki)

### Co charakteryzuje ten scenariusz
**Inny adresat niż w scenariuszach A, B, E.** Opinia prawna nie jest pismem procesowym — nie ma sędziego, nie ma rozprawy. Atak skierowany jest na:
- **Metodologia** rozumowania
- **Spójność** wniosków z premisami
- **Kompletność** analizy (czy uwzględniono wszystkie warianty)
- **Aktualność** powoływanych źródeł

### Specyfika metodologiczna

**Punkt ciężkości przesunięty z procedury na materię.** Kategorie ataku najczęściej trafiające w opinię to:
- Kategoria 1 (błąd prawny)
- Kategoria 3 (błąd logiczny)
- Kategoria 4 (sprzeczność wewnętrzna)
- Kategoria 5 (oparcie na samym twierdzeniu)

Kategorie 2 (luki dowodowe) i 6 (procedura) zazwyczaj **nie mają zastosowania** w klasycznej opinii prawnej — opinia nie zawiera materiału dowodowego ani kwestii proceduralnych.

### Adaptacja Sekcji 4 (perspektywa „sędziego")

W scenariuszu C zamiast *„gdybym był sędzią"* używamy:
- *„Gdybym był prawnikiem, który ma na tej opinii zbudować strategię procesową..."*
- *„Gdybym był klientem, który płaci za tę opinię..."*

W obu wariantach: czy opinia daje wystarczające oparcie dla decyzji?

### Charakterystyczne wzorce ataku

**Brak weryfikacji aktualności:**
> *„Opinia powołuje się na art. [X] [aktu] w brzmieniu sprzed nowelizacji z [data]. Aktualna redakcja zawiera odmienne sformułowanie [...]. Cała linia rozumowania w § [Y] opinii odnosi się do normy, która od [Z] lat nie obowiązuje."*

**Brak rozważenia wariantu przeciwnego:**
> *„Opinia rozważa wyłącznie wariant interpretacyjny [A] art. [X]. W orzecznictwie i piśmiennictwie istnieje równolegle wariant [B], reprezentowany przez [autorzy / wyroki]. Opinia całkowicie pomija ten kierunek wykładni — co czyni ją analizą jednostronną, nie wszechstronną."*

**Wniosek nie wynikający z analizy:**
> *„Opinia w § [X]–[Y] przedstawia szczegółową analizę, prowadzącą do konkluzji ostrożnej i warunkowej. W § [Z] (rekomendacja) konkluzja zostaje sformułowana jednoznacznie i bezwarunkowo. Obie konkluzje pochodzą z tej samej opinii — autor nie wyjaśnił, w jaki sposób ostrożna analiza przekształciła się w jednoznaczną rekomendację."*

### Lista kontrolna jakości raportu w scenariuszu C

- [ ] Zweryfikowano aktualność wszystkich powołanych przepisów
- [ ] Zweryfikowano cytowane wyroki — czy mówią to, co opinia twierdzi
- [ ] Zidentyfikowano warianty interpretacyjne pominięte przez autora
- [ ] Sprawdzono spójność analizy z konkluzjami / rekomendacjami
- [ ] Wskazano, czy opinia uwzględnia prawo UE (jeżeli zakres tego wymaga)

---

## Scenariusz D: Atak na zeznania świadka / oświadczenie strony

### Materiał wejściowy
- Protokół przesłuchania świadka
- Pisemne oświadczenie strony / świadka
- Zeznania złożone w postępowaniu przygotowawczym (karnym)
- Zeznania złożone na piśmie (procedura cywilna — art. 271¹ k.p.c.)
- Oświadczenie świadka w trybie art. 263 k.p.c.

### Co charakteryzuje ten scenariusz
**Kategoria szczególna — nie atakujemy argumentu prawnego, lecz wiarygodność relacji o faktach.** Skill koncentruje się na:
- Sprzecznościach wewnętrznych w zeznaniach
- Sprzecznościach z innymi dowodami (dokumentami, zeznaniami innych)
- Lukach w wiedzy świadka (świadectwo *de auditu*)
- Motywacji świadka (interes w sprawie, relacja ze stroną)
- Niemożności fizycznej obserwacji opisywanych zdarzeń
- Konstrukcji narracji ujawniającej preparację

### Specyfika metodologiczna

**Sześcioczęściowa struktura zachowana, ale każda sekcja adresuje wiarygodność, nie merytorykę prawną:**

| Sekcja | Adaptacja w scenariuszu D |
|--------|---------------------------|
| 1. Główna teoria | Centralna słabość zeznań — np. „świadek nie mógł widzieć zdarzenia, na które zeznaje" |
| 2. Rekonstrukcja | Atomowa lista twierdzeń świadka, oddzielonych od warstwy ocennej |
| 3. Linie ataku | Kategorie inne (poniżej) |
| 4. „Gdybym był sędzią" | Co zrobi sąd ze świadkiem przy ocenie wiarygodności |
| 5. Strikes | Pytania krzyżowe na rozprawie |
| 6. Co ukrywa | Co świadek **mógł** wiedzieć, a o czym milczy |

### Specjalne kategorie ataku w scenariuszu D

Klasyczne sześć kategorii (z `kategorie-atakow.md`) zastępujemy w tym scenariuszu **własnymi sześcioma**:

#### D1. Niemożność fizycznej obserwacji
> *„Świadek zeznał, że widział, jak [A] wykonuje [czynność] o godzinie [Y] w dniu [Z]. Z dokumentów (k. [X]) wynika, że świadek o tej godzinie znajdował się w innym miejscu — opis zdarzenia musi pochodzić z relacji innych osób lub z konstrukcji własnej."*

#### D2. Świadectwo *de auditu*
> *„Świadek na pytanie, skąd wie o okolicznościach [Y], odpowiedział, że «słyszał od [osoba trzecia]». Świadectwo *de auditu* nie ma waloru samodzielnego dowodu wykazującego okoliczności [Y]."*

#### D3. Sprzeczność z dokumentem
> *„Świadek twierdzi, że [A]. Dokument z dnia [Y] (k. [Z]) — sporządzony **w czasie zdarzenia** — wskazuje, że [nie-A]. Sąd ma podstawę dać wiarę dokumentowi sporządzonemu współcześnie zdarzeniu, a nie zeznaniu złożonemu po latach."*

#### D4. Sprzeczność wewnętrzna
> *„Świadek na rozprawie z dnia [X] zeznał, że [A]. Na rozprawie z dnia [Y] zeznał, że [nie-A]. Świadek nie wyjaśnił sprzeczności. Wartość dowodowa zeznań — zgodnie z zasadą swobodnej oceny dowodów — może zostać obniżona przez sąd ze względu na brak konsekwencji."*

#### D5. Interes w sprawie
> *„Świadek pozostaje [w stosunku — pracowniczym / rodzinnym / gospodarczym] z powodem (k. [X]). Świadek ma materialny interes w określonym wyniku sprawy. Zeznanie należy oceniać z większą ostrożnością niż zeznania osób bezstronnych — utrwalone orzecznictwo SN."*

#### D6. Konstrukcja narracji ujawniająca preparację
> *„Zeznanie świadka [imię] zawiera ciąg szczegółów (godziny, kwoty, dokładne sformułowania), które po [Y] latach od zdarzenia świadek nie mógłby pamiętać przy zwykłej pamięci. Zeznanie sprawia wrażenie odtworzonego z dokumentu lub przygotowanego, a nie z bezpośredniej pamięci."*

### Sekcja 5 (strikes) — pytania krzyżowe

W scenariuszu D Sekcja 5 ma szczególny charakter — to **konkretne pytania**, które pełnomocnik zada świadkowi na rozprawie, by ujawnić sprzeczności i luki.

> 1. *„Świadku, czy mógłby Pan wskazać dokładnie, gdzie Pan stał, gdy Pan to widział?"* (test na fizyczną możliwość obserwacji)
> 2. *„Świadku, czy rozmawiał Pan z kimkolwiek o tych zdarzeniach **po** zdarzeniu, ale **przed** dzisiejszym przesłuchaniem?"* (test na koordynację zeznań)
> 3. *„Świadku, czy oprócz tej sprawy łączą Pana z powodem jakieś inne kwestie zawodowe lub osobiste?"* (test na interes w sprawie)

### Lista kontrolna jakości raportu w scenariuszu D

- [ ] Wszystkie twierdzenia świadka zostały atomizowane (Sekcja 2)
- [ ] Sprawdzono fizyczną możliwość obserwacji każdego twierdzonego zdarzenia
- [ ] Zidentyfikowano świadectwa *de auditu*
- [ ] Sprawdzono spójność z dokumentami współczesnymi zdarzeniu
- [ ] Sekcja 5 zawiera 5+ pytań krzyżowych do bezpośredniego użycia na rozprawie

---

## Scenariusz E: Atak na orzeczenie sądu (apelacja / skarga kasacyjna)

### Materiał wejściowy
- Wyrok / postanowienie sądu I instancji z uzasadnieniem
- Wyrok sądu II instancji (do skargi kasacyjnej)
- Wyrok NSA / WSA (do innego środka)
- Wyrok TK (do skargi do ETPC — rzadko)

### Co charakteryzuje ten scenariusz
**Materiał, na który atak ma zostać przekształcony w środek zaskarżenia.** Output skilla ma być bezpośrednio użytecznym **szkieletem zarzutów** apelacji / skargi kasacyjnej / skargi do NSA.

### Specyfika polskiej procedury

**Apelacja** (art. 367–391 k.p.c.) wymaga:
- Wskazania zaskarżonego wyroku
- Określenia zakresu zaskarżenia
- **Sformułowania zarzutów** wraz z ich uzasadnieniem (art. 368 § 1 pkt 2 k.p.c.)
- Wskazania, czego apelujący domaga się od sądu odwoławczego (art. 368 § 1 pkt 5 k.p.c.)

**Skarga kasacyjna** (art. 398¹–398²¹ k.p.c.) ma jeszcze surowsze wymogi:
- Podstawy kasacyjne (art. 398³ § 1 k.p.c.):
  - **Naruszenie prawa materialnego** przez błędną wykładnię lub niewłaściwe zastosowanie
  - **Naruszenie przepisów postępowania**, jeżeli mogło mieć istotny wpływ na wynik sprawy
- **Wniosek o przyjęcie do rozpoznania** z uzasadnieniem (art. 398⁴ § 2 k.p.c.) — wymóg „przedsądu" (art. 398⁹ k.p.c.)
- Sporządzenie wyłącznie przez adwokata / radcę prawnego (art. 87¹ k.p.c.)

### Adaptacja Sekcji 3 (linie ataku) — sformułowanie zarzutów

W scenariuszu E **każda linia ataku ma postać sformułowanego zarzutu apelacyjnego / kasacyjnego**:

```markdown
### 3.1. Zarzut naruszenia art. 233 § 1 k.p.c.

*Kategoria: Naruszenie przepisów postępowania*

**ZARZUT:** Sąd I instancji dopuścił się naruszenia art. 233 § 1 k.p.c. przez 
przekroczenie granic swobodnej oceny dowodów — w szczególności poprzez:
a) uznanie za wiarygodne zeznań świadka [X], pomimo ich sprzeczności z dokumentem
   z dnia [Y] (k. [Z]);
b) odmówienie wiarygodności dokumentowi prywatnemu z dnia [Y] (k. [Z]) wyłącznie
   na podstawie zeznania świadka [X], bez wskazania, dlaczego dokument miałby być
   nieautentyczny lub nieprawdziwy.

**WPŁYW NA WYNIK SPRAWY:** Wadliwa ocena dowodów doprowadziła do ustalenia 
stanu faktycznego sprzecznego ze zgromadzonym materiałem. Gdyby dowody zostały 
ocenione zgodnie z zasadami logiki i doświadczenia życiowego, sąd ustaliłby, że [X], 
co prowadziłoby do oddalenia / uwzględnienia powództwa.

**UZASADNIENIE:** [...]
```

### Specjalna struktura Sekcji 1 (główna teoria) w scenariuszu E

W scenariuszu E Sekcja 1 ma postać **streszczenia podstaw zaskarżenia**:

> *„Wyrok Sądu Okręgowego w [X] z dnia [Y], sygn. [Z] zapadł wskutek dwóch fundamentalnych uchybień: po pierwsze, naruszenia art. 233 § 1 k.p.c. przez wadliwą ocenę zeznań świadka [W], po drugie, naruszenia art. 471 k.c. przez błędną wykładnię pojęcia [...]. Każde z tych uchybień, samodzielnie, prowadzi do uchylenia wyroku."*

### Specyfika dla skargi kasacyjnej — przedsąd

Skarga kasacyjna podlega **przedsądowi** (art. 398⁹ k.p.c.). SN przyjmuje skargę do rozpoznania, jeżeli:
1. W sprawie występuje **istotne zagadnienie prawne**
2. Zachodzi **potrzeba wykładni przepisów** budzących poważne wątpliwości lub wywołujących rozbieżności w orzecznictwie
3. Zachodzi **nieważność postępowania**
4. Skarga jest **oczywiście uzasadniona**

W scenariuszu E (skarga kasacyjna) skill **musi** dodatkowo zaadresować:
- Który punkt z czterech podstaw przyjęcia uzasadnia rozpoznanie sprawy
- Dlaczego kwestia ma znaczenie ogólne, nie tylko dla stron

To zazwyczaj nowa **podsekcja w Sekcji 3** zatytułowana *„3.X. Uzasadnienie wniosku o przyjęcie skargi do rozpoznania (przedsąd)"*.

### Charakterystyczne wzorce ataku na uzasadnienie wyroku

**Brak rozważenia istotnych zarzutów:**
> *„Sąd I instancji w uzasadnieniu wyroku w żadnym miejscu nie odniósł się do zarzutu pozwanego dotyczącego [X], podniesionego w odpowiedzi na pozew (§ [Y], k. [Z]). Pominięcie zarzutu w uzasadnieniu narusza art. 327¹ § 1 k.p.c. — wymóg wskazania, dlaczego sąd dał wiarę jednym dowodom, a innym odmówił wiarygodności."*

**Wadliwa wykładnia prawa materialnego:**
> *„Sąd I instancji błędnie wyłożył pojęcie [X] z art. [Y] [k.c./aktu]. Wykładnia przyjęta przez sąd nie uwzględnia [...]. Prawidłowa wykładnia, zgodna z utrwalonym orzecznictwem SN (zob. [wyrok SN sygn.]), wymaga [...]."*

**Niewłaściwa subsumpcja:**
> *„Sąd I instancji prawidłowo zakwalifikował stosunek prawny jako [X] (str. [Y] uzasadnienia), lecz następnie zastosował przepis [Z], który dotyczy stosunku [W], nie [X]. Niewłaściwa subsumpcja prowadzi do błędnego rozstrzygnięcia."*

### Lista kontrolna jakości raportu w scenariuszu E

- [ ] Każda linia ataku sformułowana jako gotowy zarzut apelacyjny / kasacyjny
- [ ] Każdy zarzut wskazuje konkretny przepis naruszony przez sąd
- [ ] Każdy zarzut zawiera wykazanie wpływu na wynik sprawy
- [ ] Dla skargi kasacyjnej: zaadresowano podstawy przedsądu (art. 398⁹ k.p.c.)
- [ ] Dla apelacji: zaadresowano wymogi z art. 368 § 1 k.p.c.
- [ ] Sprawdzono, czy uzasadnienie wyroku spełnia wymóg z art. 327¹ § 1 k.p.c.
- [ ] Sekcja 5 zawiera **najsilniejsze zarzuty** w formie zwartego streszczenia (do mowy podczas rozprawy odwoławczej)

---

## Decyzja, który scenariusz zastosować

Skill rozpoznaje scenariusz na podstawie sygnałów w materiale wejściowym i prośbie użytkownika:

| Sygnał | Scenariusz |
|--------|-----------|
| Plik zatytułowany *„Pozew"*, *„Apelacja"*, *„Replika"*; użytkownik mówi *„zaatakuj to pismo przeciwnika"* | A |
| Użytkownik mówi *„moje pismo"*, *„przed złożeniem"*, *„stress-test mojej argumentacji"* | B |
| Plik zatytułowany *„Opinia"*, *„Memorandum"*, *„Memo"*; brak elementów procesowych | C |
| Plik zawiera protokół rozprawy / oświadczenie świadka; użytkownik pyta o wiarygodność świadka | D |
| Plik zatytułowany *„Wyrok"*, *„Postanowienie"* z uzasadnieniem; użytkownik mówi *„apelacja"*, *„kasacja"* | E |

### Niejednoznaczność?

Jeżeli scenariusz nie wynika jednoznacznie z kontekstu — **zapytaj użytkownika** przez `ask_user_input_v0` lub bezpośrednio. Nie zgaduj. Przy istotnej niejednoznaczności zła decyzja co do scenariusza prowadzi do raportu nieadekwatnego do potrzeb użytkownika.

### Możliwa kombinacja

Czasem scenariusze się **łączą**. Np. analiza wyroku sądu I instancji w celu przygotowania apelacji **może** zawierać:
- Scenariusz E (atak na uzasadnienie sądu)
- Scenariusz A (atak na argumentację strony przeciwnej, którą sąd uznał za zasadną)

W takim przypadku użyj scenariusza E jako prymarnego, ale w Sekcji 3 wyodrębnij dwie podsekcje: *„3.A. Zarzuty wobec uzasadnienia wyroku"* oraz *„3.B. Słabości argumentacji strony przeciwnej, na której oparł się sąd"*.
