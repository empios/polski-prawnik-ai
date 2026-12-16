# Workflowy Audytu Ryzyk, Spójności Odesłań i Generatora Umów


---

<!-- Źródło: audyt-ryzyk.md -->

# Workflow: Audyt ryzyk (standalone)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format · R8 treść wejściowa = materiał · R9 bramka kompletności · R10 bramka ius cogens · R11 walidacja cytatu z dokumentu · R12 policz zanim ocenisz)._

Standalone audyt ryzyk prawnych i biznesowych w umowie. Mniejszy zakres niż pełna analiza — skupiony **wyłącznie na ryzykach**, bez essentialii, checklisty kompletności i logiki wewnętrznej.

Używaj tego workflowu, gdy użytkownik mówi: "sprawdź ryzyka", "audyt", "co tu jest niebezpieczne", "co mi grozi", "sprawdź pułapki".

---

## Krok 0: Pamięć kancelarii

Przed analizą sprawdź pamięć kancelarii — mogą być wcześniejsze wpisy o tej sprawie lub kontrahencie.

1. `list_categories()` — jeśli pamięć pusta: pomiń resztę kroku, przejdź do Kroku 1
2. Jeśli pamięć niepusta:
   - `recall("nazwa kontrahenta")` — jeśli widoczna w umowie
   - `recall("typ umowy")` — np. "NDA", "body leasing", "SaaS"
   - `recall("kluczowe ryzyka")` — np. "cap odpowiedzialności", "non-solicitation"

Wyświetl trafienia zwięźle (max 5 wpisów):

```
📋 Pamięć kancelarii — kontekst sprawy:
[wpis 1]
[wpis 2]
...
```

Jeśli brak trafień — **pomiń sekcję, nie informuj użytkownika**. Przejdź do Kroku 1.

---

## Krok 0b: Bramka ius cogens (R10)

Zanim ocenisz klauzule po kategoriach — otwórz `references/normy-bezwzglednie.md` i przebiegnij katalog norm bezwzględnie obowiązujących. Szukasz klauzul, które próbują **obejść** *ius cogens* (wyłączenie winy umyślnej — art. 473 § 2 KC, kara umowna za zobowiązanie pieniężne — art. 483 § 1 KC, przeniesienie praw osobistych — art. 16 PrAut, przeniesienie majątkowych bez pól eksploatacji — art. 41 ust. 2 PrAut, wydłużenie terminów zapłaty ponad ustawę o zatorach itd.).

Trafienie to **nieważność z mocy prawa, nie ryzyko** — flaguj 🔴 i przesuń werdykt-triage do 🟥.

Sprawdź też **przesłanki art. 385⁵ KC** (test z R10 w `references/rdzen-ktzr.md`): osoba fizyczna, umowa bezpośrednio związana z jej działalnością gospodarczą, z treści umowy wynika brak charakteru zawodowego; status mikroprzedsiębiorcy nie jest przesłanką. Jeżeli przesłanki są spełnione — włącz skan klauzul abuzywnych. Klauzule graniczne → **test pięciopunktowy z efektem kumulatywnym** (tamże).

---

## Krok 1: Identyfikacja ryzyk

Przeczytaj umowę z uwagą na typowe obszary ryzyka. Otwórz `references/zlote-reguly.md` jako filtr, przez który patrzysz na tekst umowy.

**Cytaty przepisów (R1):** `verify_article()` przed każdym cytowanym artykułem — lub `[NIEZWERYFIKOWANE]` przy braku MCP. Błędny numer artykułu w raporcie to błąd merytoryczny. Sygnatur wyroków sądowych **nie podawaj z pamięci** — jeśli chcesz powołać się na orzecznictwo, opisz tezę bez sygnatury lub oznacz `[SYGNATURA NIEZWERYFIKOWANA]`.

**Skan po brzmieniu:** oprócz obszarów kategorialnych poniżej — otwórz `references/antywzorce-jezykowe.md` i przeskanuj tekst pod kątem pułapek wykrywanych **po sformułowaniu** („dołoży starań" przy obowiązku rezultatu, „według wyłącznego uznania", „niezależnie od pozostałych postanowień", pozorna wzajemność itd.). Fraza to sygnał do sprawdzenia, nie automatyczny werdykt.

### Typowe obszary ryzyka do sprawdzenia

**Odpowiedzialność i kary:**
- Brak limitu odpowiedzialności (cap)
- Nieograniczone lucrum cessans (utracone korzyści)
- Próba wyłączenia winy umyślnej (nieważne — art. 473 § 2 KC)
- Kary umowne niewspółmierne do naruszenia
- Brak ekwiwalentu zakazu konkurencji (przy braku — klauzula może być nieskuteczna lub naruszać dobre obyczaje)

**Prawa autorskie (przy umowach IT):**
- Brak wymienienia pól eksploatacji (bez tego — brak skutku rozporządzającego, art. 41 ust. 2 PrAut)
- Brak klauzuli anty-copyleft (ryzyko nabycia oprogramowania z GPL/AGPL)
- Brak gwarancji czystości IP od Zbywcy
- Niejasny moment przejścia praw
- Kod tworzony z użyciem AI bez testu wkładu twórczego, zasad dokumentowania i obsługi roszczeń osób trzecich → `references/baza-klauzul/24-kod-z-ai.md`

**Definicje i logika:**
- Pojęcia używane bez definicji
- Definicje wewnętrznie sprzeczne
- Definicje używane niespójnie z treścią

**Reprezentacja:**
- Brak wskazania umocowania osoby podpisującej (KRS / pełnomocnictwo)
- Niekompletne dane stron (brak KRS/NIP)

**Wypowiedzenie i exit:**
- Brak klauzuli wypowiedzenia (art. 746 KC daje prawo wypowiedzenia w każdym czasie, ale bez uregulowania okresu i skutków strona narażona na roszczenie odszkodowawcze)
- Brak procedury exit (zwrot materiałów, danych, rozliczenie WIP)
- Asymetria wypowiedzenia (tylko jedna strona może wypowiedzieć)

**RODO:**
- Powierzenie przetwarzania bez umowy art. 28 RODO
- Brak listy subprocesorów
- Brak procedury zwrotu/usunięcia danych

**Tytuł prawny i przekwalifikowanie:**
- W body leasing — brak wyraźnego wyłączenia art. 22 § 1 KP, brak autonomii Specjalisty (ryzyko przekwalifikowania na stosunek pracy)
- W umowie o dzieło — brak rezultatu (ryzyko przekwalifikowania na zlecenie z konsekwencjami ZUS)

**Poufność:**
- Brak okresu po zakończeniu umowy
- Brak wyłączeń (informacje publiczne, niezależnie opracowane)
- Brak kary umownej (trudna egzekucja)

**Spory:**
- Sąd niewygodny (jurysdykcja zagraniczna bez uzasadnienia)
- Prawo obce (jeśli umowa polska — niepotrzebna komplikacja)
- Klauzula arbitrażowa bez sprecyzowania sądu

---

## Krok 2: Klasyfikacja ryzyk

Dla każdego zidentyfikowanego ryzyka przypisz poziom:

| Poziom | Kryteria |
|---|---|
| 🔴 **KRYTYCZNY** | Może prowadzić do: nieważności umowy lub jej części; nieograniczonej odpowiedzialności; utraty praw autorskich; egzekucji wobec klienta na nieoczekiwanej skali; sankcji administracyjnych |
| 🟠 **WYSOKI** | Istotne ryzyko finansowe (>10% wartości umowy) lub operacyjne; trudne do naprawy po zawarciu; wymaga natychmiastowej negocjacji |
| 🟡 **ŚREDNI** | Warto poprawić; potencjalne kłopoty interpretacyjne; nieskuteczność konkretnych klauzul |
| 🟢 **NISKI** | Drobne nieścisłości; sugestie stylistyczne; usprawnienia |

---

## Krok 2a: Rachunek ekspozycji (R12)

Zanim przypiszesz flagi — **policz** (`references/matematyka-kontraktowa.md`). Wyciągnij z umowy wszystkie kwoty, procenty, dni i sufity, potem:

- **efektywna ekspozycja** = cap nominalny + kary poza capem + indemnity bez limitu + wyłączenia z capu;
- **kumulacja kar** = stawka × maks. dni (jest sufit? kary się sumują?);
- **asymetria liczbowo** — o ile ekspozycja/kary jednej strony przewyższają drugą;
- **daty graniczne** — wypowiedzenie, okno auto-renewal, terminy płatności > 60 dni, domknięcie kamieni milowych.

Pokaż działanie. Liczby brak → `[BRAK DANYCH]`. Wynik kalibruje flagi w Kroku 2: cap „ładny" nominalnie, ale iluzoryczny po rachunku → 🔴, nie 🟢.

---

## Krok 2b: Bramka kompletności (R9)

Każdy z dziewięciu obszarów ryzyka z Kroku 1 (odpowiedzialność i kary · prawa autorskie · definicje i logika · reprezentacja · wypowiedzenie i exit · RODO · tytuł prawny i przekwalifikowanie · poufność · spory) musi zostać **jawnie zamknięty** przed raportem — albo zidentyfikowane ryzyko z flagą, albo `✓ brak zastrzeżeń`. Obszar nieadekwatny do typu umowy oznacz `— n/d`.

Obszar pominięty milcząco to błąd, nie oszczędność — czytelnik nie odróżni „sprawdzone, czysto" od „przeoczone". Jeśli w danym obszarze nie ma ryzyka, powiedz to wprost w podsumowaniu (Krok 3), nie zostawiaj luki.

**Cicha samokontrola przed prezentacją raportu:** wszystkie dziewięć obszarów pokryte · każde ryzyko ma flagę 🔴/🟠/🟡/🟢 · ocena bezpieczeństwa spójna z liczbą i wagą flag · brak sprzecznych werdyktów. Dopiero po tej kontroli pokazujesz wynik.

---

## Krok 3: Format wyjścia

```
## AUDYT RYZYK — [Nazwa umowy/projektu]

> **WERDYKT: 🟩 ZIELONY / 🟨 ŻÓŁTY / 🟥 CZERWONY** — [jedno zdanie: co z tym zrobić]

### 🧮 Rachunek ekspozycji

| Pozycja | Wg umowy | Rachunek | Wynik |
|---|---|---|---|
| Wartość umowy | [kwota] | — | [kwota] |
| Cap nominalny | [np. 12 × mies.] | [działanie] | [kwota] |
| Kary poza capem (max) | [stawka × dni] | [działanie] | [kwota] |
| Efektywna ekspozycja | — | cap + kary + indemnity + wyłączenia | **[kwota] = [X]× wartości umowy** |
| Asymetria (A vs B) | — | [porównanie] | [stosunek] |
| Daty graniczne | [wypowiedzenie / renewal / płatność] | [obliczenie] | [data lub liczba dni] |

[Pozycje bez danych w umowie: `[BRAK DANYCH]`. Jedno zdanie wniosku: co z rachunku wynika dla werdyktu.]

### 🔴 RYZYKA KRYTYCZNE

#### 1. [Krótki tytuł ryzyka] — § X ust. Y
**Opis:** [konkretnie co jest źle, dlaczego ryzykowne]
**Skutek:** [co może się stać — egzekucja, nieważność, kara, utrata praw]
**Rekomendacja (preferowana):** [najlepszy kierunek naprawy — nasza pozycja wyjściowa]
**Fallback (minimum akceptowalne):** [kompromis, który jeszcze da się przyjąć, gdy druga strona nie ustąpi — druga linia obrony w negocjacji]
**Klauzula z bazy:** `references/baza-klauzul/XX-yyy.md`

#### 2. [...]

### 🟠 RYZYKA WYSOKIE

#### 1. [...]

### 🟡 RYZYKA ŚREDNIE

#### 1. [...]

### 🟢 RYZYKA NISKIE

#### 1. [...]

### ✓ Obszary bez zastrzeżeń

[wymień obszary z Kroku 1 sprawdzone i czyste — np. „Reprezentacja stron · RODO · Spory: brak zastrzeżeń". Obszary n/d pomiń.]

---

## OCENA BEZPIECZEŃSTWA: XX/100

[2-3 zdania uzasadnienia — co wpłynęło na ocenę]

**Werdykt:** [DO PODPISANIA z drobnymi poprawkami / DO NEGOCJACJI / DO GRUNTOWNEJ PRZERÓBKI / NIE PODPISYWAĆ]

---

*Analiza ma charakter pomocniczy i nie zastępuje oceny radcy prawnego prowadzącego sprawę.*
```

---

## Skala oceny bezpieczeństwa

| Punkty | Opis | Werdykt |
|---|---|---|
| 85–100 | Bardzo dobra; drobne ulepszenia | DO PODPISANIA z drobnymi poprawkami |
| 70–84 | Dobra; pojedyncze obszary do negocjacji | DO NEGOCJACJI (1–3 ryzyka 🟠) |
| 50–69 | Mieszana; istotne ryzyka | DO NEGOCJACJI (kilka 🟠 lub 1 🔴) |
| 30–49 | Słaba; gruntowna przeróbka konieczna | DO GRUNTOWNEJ PRZERÓBKI |
| 0–29 | Niebezpieczna; nie podpisywać w obecnej formie | NIE PODPISYWAĆ |

Każde 🔴 odejmuje ok. 15–20 pkt, każde 🟠 ok. 5–10 pkt, 🟡 ok. 1–3 pkt, 🟢 ok. 0,5 pkt.

---

## Reguły werdyktu (nagłówek raportu)

Werdykt na górze raportu wynika z **twardych reguł**, nie z wyczucia. Sprawdzaj w kolejności — pierwszy pasujący kolor wygrywa:

- **🟥 CZERWONY** — jeśli **którekolwiek** z: co najmniej jedno ryzyko 🔴 KRYTYCZNE · naruszenie normy bezwzględnie obowiązującej · trafienie w RED bezwzględne z `practice-profile.md`. → *„Nie podpisywać w obecnej formie — wymaga negocjacji punktów krytycznych przed podpisem."*
- **🟨 ŻÓŁTY** — jeśli brak 🔴, ale występuje **co najmniej jedno** 🟠 WYSOKIE (lub kilka 🟡). → *„Do negocjacji — wskazane poprawki przed podpisem, bez dealbreakerów."*
- **🟩 ZIELONY** — jeśli **wszystkie** poniższe: zero 🔴, zero 🟠, brak trafień RED z profilu. → *„Do podpisania z drobnymi poprawkami redakcyjnymi."*

Werdykt (kolor) i ocena XX/100 muszą być spójne — 🟥 nie może współistnieć z oceną 85/100. Przy rozbieżności popraw ocenę, nie werdykt (reguły werdyktu są nadrzędne).

Uwaga: werdykt 🟩🟨🟥 (3 kolory, oś decyzji „co robić") to **inna oś** niż flagi ryzyka 🔴🟠🟡🟢 (4 poziomy, oś „jak groźne pojedyncze ryzyko"). Nie mylić.

---

## Wybór klauzul z bazy do naprawy ryzyk

Po audycie zaproponuj **konkretne klauzule z bazy** do naprawy najpoważniejszych ryzyk. Format:

```
### Klauzule z bazy KTZR do uzupełnienia

🔴 RYZYKO 1 (nieograniczona odpowiedzialność)
→ Zastosuj: `references/baza-klauzul/11-odpowiedzialnosc.md` — wariant z capem 12 mies. wynagrodzenia

🔴 RYZYKO 2 (brak klauzuli anty-copyleft)
→ Zastosuj: `references/baza-klauzul/08-prawa-autorskie-ip.md` (wariant z gwarancjami czystości IP)

🟠 RYZYKO 3 (brak okresu poufności po umowie)
→ Zastosuj: `references/baza-klauzul/09-poufnosc.md` — model warstwowy okresów poufności (10 lat / bezterminowo dla tajemnicy przedsiębiorstwa)
```

Nie wkleja się tu pełnej treści klauzul (chyba że użytkownik prosi) — pokazujesz, **gdzie ich szukać**.

---

**STOP. Zaprezentuj raport i zapytaj:** „Chcesz żebym wygenerował poprawione klauzule dla któregoś ze wskazanych ryzyk?"


---

<!-- Źródło: cold-start-klienta.md -->

# Workflow: Cold-start klienta (onboarding nowego klienta)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format)._

**Cel:** szybki, ustrukturyzowany wywiad z nowym klientem (10-15 min), który pozwala wypracować *profil klienta* używany w dalszej pracy Claude'a nad jego sprawami. Profil pomaga kontekstualizować rekomendacje — bez niego Claude pracuje na *„generycznym B2B"*, co zwykle daje gorszy efekt niż praca na rzeczywistym profilu klienta.

**Inspiracja:** *„cold-start interview"* z Anthropic `claude-for-legal` (commercial-legal, employment-legal). Zaadaptowane do polskiego rynku B2B IT i SME.

**Triggery:** nowy klient kancelarii, *„onboarding"*, *„profil klienta"*, *„pierwsza rozmowa z klientem"*, *„skonfigurować Claude pod konkretnego klienta"*, *„zapisać preferencje klienta"*.

**Output:** plik `profile/klient-[nazwa-roboczej-nazwy].md` w prywatnej strukturze użytkownika (folder gitignored, nie commitowany do publicznego repo). Profil jest *living document* — aktualizowany w toku współpracy.

**Zastrzeżenie:** wywiad ma charakter informacyjny i operacyjny dla pracy kancelarii. Nie zastępuje porady prawnej co do konkretnych spraw klienta. Profil służy do kontekstualizacji rekomendacji, nie do automatycznego generowania decyzji prawnych.

## Struktura wywiadu (10-15 min)

Wywiad ma 6 sekcji, każda zajmuje 1-3 min. Pytania można zadawać w dowolnej kolejności — istotne jest, żeby na końcu mieć materiał do uzupełnienia każdej sekcji profilu.

### Sekcja 1: Profil biznesowy klienta (2-3 min)

Pytania:

1. *„Czym Państwo zajmują się komercyjnie?"* (sektor, model biznesowy)
2. *„Jaki jest etap rozwoju firmy?"* (startup pre-seed / seed / series A+ / mature / korporacja)
3. *„Jaka jest skala?"* (liczba osób, obrót roczny, liczba kontrahentów)
4. *„Czy działają Państwo lokalnie, regionalnie, krajowo, międzynarodowo?"*
5. *„Czy są ograniczenia regulacyjne wynikające z branży?"* (KSC/NIS2, RODO szczególne, MIFID, MAR, sektor zdrowia, sektor energetyczny, sektor edukacyjny)

**Co wynika dla pracy Claude'a:** sektor i etap rozwoju determinują domyślny tone-of-voice (formalny vs partnerski), poziom szczegółowości (startup chce krótko, korporacja chce dokumentację), oraz kontekst regulacyjny.

### Sekcja 2: Typowe sprawy i kontrahenci (2-3 min)

Pytania:

1. *„Z jakimi typami umów spotykają się Państwo najczęściej?"* (NDA, body leasing, wdrożenia, licencje, SaaS, dystrybucja, agencyjne, employment, B2B)
2. *„Kim są typowi kontrahenci?"* (sektor, skala — duzi enterprise, średni B2B, mali, konsumenci)
3. *„Czy są kontrahenci, z którymi Państwo regularnie pracują?"* (i ich charakterystyka — *„zwykle agresywni"*, *„zwykle reasonable"*, *„zawsze próbują dorzucić X"*)
4. *„Czy mają Państwo własny wzór umowy, którego używają, czy zwykle pracują na wzorze drugiej strony?"*

**Co wynika dla pracy Claude'a:** Claude może proaktywnie sugerować typy klauzul typowe dla branży klienta. Wiedza o tym, *kto jest po drugiej stronie stołu*, pomaga w doborze tonalności umowy (agresywna vs koncesyjna).

### Sekcja 3: Preferencje co do ryzyka (2-3 min)

Pytania:

1. *„Jak Państwo definiują tolerancję na ryzyko prawne?"* (konserwatywna / wyważona / agresywna)
2. *„Czy zdarzyły się Państwu spory sądowe lub arbitrażowe?"* (jakie, jaki rezultat)
3. *„Czy mają Państwo politykę co do typowych klauzul ryzyka?"* — cap odpowiedzialności, indemnifikacja, kary umowne, zakaz konkurencji
4. *„Czy są klauzule, których Państwo nigdy nie akceptują?"* (deal breakers)
5. *„Czy są klauzule, na które Państwo zawsze nalegają w swoich umowach?"* (must-have)

**Co wynika dla pracy Claude'a:** ryzykofilność klienta wpływa na rekomendacje. Klient *konserwatywny* dostaje surowsze klauzule ochronne; klient *agresywny* dostaje umowy z elementami presji negocjacyjnej.

### Sekcja 4: Eskalacja i decyzje (1-2 min)

Pytania:

1. *„Kto po Państwa stronie jest osobą decyzyjną co do umów?"* (CEO / CFO / Head of Legal / Founder)
2. *„Jaki jest próg, powyżej którego sprawa wymaga zaangażowania osoby decyzyjnej?"* (kwotowy, wpływ na działalność, czasowy)
3. *„Kogo loopować w sprawach dotyczących Państwa firmy?"* (oprócz głównej osoby kontaktowej — np. księgowa przy kwestiach podatkowych, IT manager przy wdrożeniach)
4. *„Z jakimi kancelariami / doradcami Państwo współpracują w innych obszarach?"* (jeśli relewantne — np. notariusz przy nieruchomościach, doradca podatkowy)

**Co wynika dla pracy Claude'a:** Claude może wskazywać, że dana sprawa wymaga eskalacji do decydenta lub konsultacji z innym doradcą; wie też, kogo cytować jako *„zgodnie z osobą X"*.

### Sekcja 5: Styl komunikacji i format (1-2 min)

Pytania:

1. *„Jakiego stylu komunikacji Państwo oczekują od kancelarii?"* (formalny, partnerski, partnerski z elementami formalnymi przy ważnych sprawach)
2. *„Czy preferują Państwo komunikację pisemną (email, DMS) czy ustną (telefon, video)?"* w sprawach roboczych
3. *„Jakiej formy oczekują Państwo dla dokumentów?"* — Word (.docx), PDF, oba; klasyczna grafika (Times New Roman) czy bardziej współczesna (Arial); preferencje co do typografii umów
4. *„Czy używają Państwo legal designu (tabele kluczowych warunków, spis treści, schematy)?"* — patrz `references/legal-design.md`
5. *„Czy oczekują Państwo wyjaśnień technicznych (klauzule z komentarzem), czy wolą czyste umowy bez metakomentarza?"*

**Co wynika dla pracy Claude'a:** Claude dostosowuje generowane dokumenty do preferencji typograficznych i stylu komunikacji klienta. Klient *„old-school"* dostaje Times 12, klient *„nowoczesny"* dostaje Arial 11,5 z legal design.

### Sekcja 6: Specyficzne klauzule i konteksty (1-2 min)

Pytania:

1. *„Czy mają Państwo własne wzory klauzul, których chcą używać?"* (np. własna klauzula poufności, własna klauzula RODO, własna klauzula odpowiedzialności)
2. *„Czy są obszary, w których macie Państwo wewnętrzną politykę nie do negocjacji?"* (np. *„nasza klauzula MFN zawsze obowiązuje"*)
3. *„Czy są obszary technologiczne / branżowe, których Claude powinien być świadomy?"* (np. *„zawsze pracujemy z open-source, więc klauzule IP muszą uwzględniać licencje copyleft"*)
4. *„Czy są obszary, w których Państwo nigdy się nie angażują?"* (np. *„nigdy nie podejmujemy umów z sektorem hazardowym / militarnym / kryptowalut"*)

**Co wynika dla pracy Claude'a:** *„hard rules"* klienta są niepodważalne — Claude nie powinien ich kwestionować, tylko stosować. *„Soft preferences"* mogą być negocjowane w konkretnych sprawach.

## Output: struktura profilu klienta

Po wywiadzie Claude generuje plik `profile/klient-[nazwa].md` (tylko prywatny — nie do publikacji) w następującej strukturze:

```markdown
# Profil klienta: [Nazwa]

**Status:** robocza wersja po cold-start z dnia [data]
**Aktualizacja:** [data ostatniej aktualizacji]

## Sekcja 1: Profil biznesowy
- Sektor: [...]
- Skala: [...]
- Etap rozwoju: [...]
- Zasięg: [...]
- Ograniczenia regulacyjne: [...]

## Sekcja 2: Typowe sprawy i kontrahenci
- Najczęstsze typy umów: [...]
- Typowi kontrahenci: [...]
- Stałe relacje (i charakterystyka): [...]
- Wzór własny vs cudzy: [...]

## Sekcja 3: Profil ryzyka
- Tolerancja: [konserwatywny / wyważony / agresywny]
- Historia sporów: [...]
- Polityki co do typowych klauzul:
  - Cap odpowiedzialności: [...]
  - Indemnifikacja: [...]
  - Kary umowne: [...]
  - Zakaz konkurencji: [...]
- Deal breakers: [...]
- Must-haves: [...]

## Sekcja 4: Eskalacja
- Osoba decyzyjna: [...]
- Próg eskalacji: [...]
- Stakeholders do informowania: [...]
- Inni doradcy: [...]

## Sekcja 5: Komunikacja i format
- Styl: [...]
- Forma komunikacji roboczej: [...]
- Format dokumentów: [...]
- Legal design: [tak / nie / tylko dla X]
- Komentarze w dokumentach: [tak / nie]

## Sekcja 6: Specyficzne klauzule i konteksty
- Wzory własne: [...]
- Hard rules: [...]
- Konteksty technologiczne / branżowe: [...]
- Branże wykluczone: [...]

## Historia spraw (uzupełniana w toku)
- [data] — [krótki opis sprawy] — [wynik / status]

## Notatki dodatkowe
[notatki ad-hoc po rozmowach]
```

## Reguła operacyjna: jak używać profilu

1. **Przed każdą nową sprawą** Claude czyta profil klienta — kontekstualizuje rekomendacje.
2. **Po każdej znaczącej sprawie** Claude lub prawnik prowadzący aktualizuje sekcję *„Historia spraw"* — z czasem profil staje się bogatszy.
3. **Co 6-12 miesięcy** profil powinien być przejrzany razem z klientem (krótki check-in, 15-20 min) — preferencje mogą się zmienić wraz z rozwojem firmy.

## Reguła operacyjna: kiedy uruchamiać cold-start

- ✅ Nowy klient kancelarii (pierwsze 1-2 sprawy)
- ✅ Klient istniejący, ale Claude nie był wcześniej używany w jego sprawach
- ✅ Istotna zmiana u klienta (nowy management, nowa runda finansowania, zmiana modelu biznesowego)
- ❌ Klient regularny, dla którego profil już istnieje i jest aktualny (poniżej 12 miesięcy od ostatniej aktualizacji)

## Powiązania w skill

- `references/zlote-reguly.md` — kontekst złotych reguł KTZR, niezmienny niezależnie od profilu klienta
- `references/style-redakcyjny.md` — styl KTZR, niezmienny; profil klienta dostosowuje *intensywność* (np. czy stosujemy legal design)
- `references/legal-design.md` — wybór trybu *„classic-clean"* vs *„light legal design"* zależy od profilu klienta (sekcja 5)
- `workflows/triage-szybki.md` — triage może uwzględniać profil klienta (sygnały RED dla klienta konserwatywnego mogą być YELLOW dla agresywnego)
- `workflows/pelna-analiza.md` — pełna analiza zawsze uwzględnia profil klienta

## Zastrzeżenie końcowe

Profil klienta jest *narzędziem roboczym kancelarii*, nie zobowiązaniem wobec klienta. Decyzje co do konkretnych spraw zawsze podejmowane są w kontekście aktualnej sytuacji, niezależnie od ogólnych preferencji wpisanych w profil. Profil ułatwia pracę, ale jej nie zastępuje.


---

<!-- Źródło: generator-regulaminu.md -->

# Workflow: Generator regulaminu (cold start → wywiad → szkielet → treść)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format)._

> **R3 — LAIK:** dodatkowe sygnały dla regulaminów: „muszę opublikować regulamin", „jestem właścicielem sklepu", „chcę uruchomić sklep".

Interaktywny generator regulaminów usług elektronicznych (u.ś.u.d.e., DSA). Workflow **zawsze zaczyna od 3 pytań diagnostycznych** — by wybrać właściwą ścieżkę. Następnie prowadzi wywiad jedno pytanie po drugim, pokazuje szkielet struktury do akceptacji, a dopiero potem generuje pełną treść.

## Trzy ścieżki

| Ścieżka | Kiedy | Paragrafy | Pytania wywiadu |
|---|---|---|---|
| **Ogólny** | B2B, usługa profesjonalna, brak sklepu i SaaS | ~10 | 4 |
| **SaaS** | B2B/B2C, platforma / aplikacja, subskrypcja, SLA | ~18 | 7 |
| **E-commerce** | B2C / mieszany, sklep, towary lub treści cyfrowe | ~22 | 9 |

---

## ETAP 0: Cold start (diagnoza — 3 pytania)

**Nie pytaj wszystkiego naraz.** Zadaj każde pytanie osobno, poczekaj na odpowiedź.

### Pytanie diagnostyczne 1/3

> Zanim zaczniemy — kilka pytań żebym wybrał właściwą ścieżkę.
>
> **Kim będą główni użytkownicy Twojego regulaminu?**
> a) Wyłącznie firmy / przedsiębiorcy (B2B)
> b) Konsumenci — osoby fizyczne (B2C)
> c) Mieszani — i firmy, i konsumenci

### Pytanie diagnostyczne 2/3

Po odpowiedzi zapytaj:

> **Czego głównie dotyczy usługa objęta regulaminem?**
> a) Sprzedaż produktów / towarów przez internet (sklep online)
> b) Dostęp do platformy lub aplikacji webowej / mobilnej (SaaS, marketplace, portal)
> c) Hosting, serwery, domeny, e-mail
> d) Usługi profesjonalne / pośrednictwo / doradztwo online
> e) Inne (opisz)

### Pytanie diagnostyczne 3/3

Po odpowiedzi zapytaj:

> **Jaki model odpłatności?**
> a) Subskrypcja (miesięczna / roczna)
> b) Jednorazowy zakup / opłata za transakcję
> c) Model prowizyjny / success fee
> d) Bezpłatna lub freemium

### Wybór ścieżki

Po 3 odpowiedziach ogłoś ścieżkę:

```
Na podstawie Twoich odpowiedzi wybieram ścieżkę [NAZWA]:
— [jedno zdanie uzasadnienia]

Zaraz zadam Ci [N] pytań szczegółowych. Lecimy?
```

**Reguły wyboru:**
- B2C + sklep / towary / treści cyfrowe → **E-commerce**
- B2C + platforma / aplikacja → **E-commerce** (u.p.k. stosuje się do platform)
- Mieszani + sklep → **E-commerce** (konsument = słabsza strona, stosuj wyższy standard)
- Mieszani + platforma / aplikacja (nie sklep) → **SaaS** ⚠️ Platforma ma użytkowników będących konsumentami — dodaj do SaaS §Prawo Odstąpienia (art. 27 u.p.k. od zawarcia umowy online) i sekcję ODR w §Postanowienia Końcowe
- B2B + sklep / sprzedaż towarów → **E-commerce** ⚠️ Pomiń §10 Prawo Odstąpienia i §11 Wyjątki — nie stosują się w obrocie B2B; zachowaj rękojmię KC (art. 556 i n.) bez klauzul konsumenckich
- B2B + platforma / SaaS / hosting / domeny → **SaaS**
- B2B + usługi profesjonalne / pośrednictwo / inne → **Ogólny**
- B2C + hosting / domeny / e-mail → **SaaS** ⚠️ Dodaj §Prawo Odstąpienia (art. 27 u.p.k.) i sekcję ODR w §Postanowienia Końcowe — konsument kupujący hosting podlega pełnej ochronie u.p.k.
- Mieszani + hosting / domeny → **SaaS** ⚠️ Jak wyżej
- Wątpliwości → zapytaj wprost zamiast zgadywać

**STOP. Poczekaj na potwierdzenie ("lecimy" / "tak" / korekta ścieżki).**

---

## ETAP 1A: Wywiad — ścieżka Ogólna (4 pytania)

Pytaj jedno po drugim, czekaj na odpowiedź.

**P1.** Pełna nazwa Twojej firmy / działalności i siedziba?

**P2.** Jak nazywa się usługa lub serwis objęty regulaminem? Czego dotyczy — opisz w jednym zdaniu.

**P3.** Jakie są główne obowiązki i zakazy po stronie użytkownika? (np. zakaz spamowania, zakaz odsprzedaży, zakaz zakładania fikcyjnych kont)

**P4.** Jak obsługujesz płatności — kiedy użytkownik płaci i jaką metodą? Czy abonament, jednorazowo, czy usługa bezpłatna?

Po ostatniej odpowiedzi → **ETAP 2A**.

---

## ETAP 1B: Wywiad — ścieżka SaaS (7 pytań)

Pytaj jedno po drugim, czekaj na odpowiedź.

**P1.** Pełna nazwa firmy i nazwa platformy / aplikacji?

**P2.** Jaki model subskrypcji? Jakie plany są dostępne — nazwy i co obejmują? Czy jest bezpłatny plan próbny?

**P3.** Czy oferujesz SLA — gwarantowany czas dostępności (uptime)? Jeśli tak: jaki % i co się dzieje przy niedotrzymaniu?

**P4.** Lista zakazów AUP — jakich działań użytkownicy nie mogą robić na platformie? (typowe: spam, scraping, nielegalne treści, nadużycie API)

**P5.** Czy przetwarzasz dane osobowe użytkowników — dane konta, logi, dane klientów uploadowane przez użytkownika? Czy potrzebujesz umowy powierzenia przetwarzania (DPA, art. 28 RODO)?

**P6.** Czy platforma zawiera funkcje AI — generatywne lub analityczne? Jeśli tak: opisz krótko.

**P7.** Czy użytkownicy mogą wrzucać treści na platformę (UGC: posty, pliki, obrazy, dane)? Czy platforma jest moderowana?

Po ostatniej odpowiedzi → **ETAP 2B**.

---

## ETAP 1C: Wywiad — ścieżka E-commerce (9 pytań)

Pytaj jedno po drugim, czekaj na odpowiedź.

**P1.** Pełna nazwa sklepu / serwisu i siedziba sprzedawcy?

**P2.** Co sprzedajesz — produkty fizyczne, treści cyfrowe (pliki, dostęp online), usługi, czy mix?

**P3.** Jakie formy płatności akceptujesz? (karta, BLIK, przelew, PayPal, inne)

**P4.** Jakie formy dostawy i orientacyjny czas realizacji? (kurier, paczkomat, e-mail dla treści cyfrowych)

**P5.** Polityka zwrotów — stosujesz ustawowe 14 dni na odstąpienie (art. 27 u.p.k.), czy oferujesz wydłużony termin?

**P6.** Czy sprzedajesz treści cyfrowe niedostarczane na nośniku — np. pliki PDF, kursy online, dostęp do aplikacji? (wpływa na art. 38 pkt 13 u.p.k. — wyłączenie prawa odstąpienia po spełnieniu świadczenia za zgodą konsumenta)

**P7.** Czy wśród produktów są towary z wyłączeniami prawa odstąpienia — np. produkty nagrywane, szybko psujące się, dopasowywane do konsumenta?

**P8.** Czy obsługujesz zamówienia z krajów UE poza Polską? (wpływa na VAT OSS i regulacje transgraniczne)

**P9.** Preferowana ścieżka reklamacji — e-mail, formularz, czy inaczej? Jaki chcesz zadeklarować termin odpowiedzi?

> ⚠️ **Walidacja P9:** W relacji B2C deklarowany termin odpowiedzi na reklamację nie powinien przekraczać 14 dni kalendarzowych — dłuższy skutkuje uznaniem reklamacji z mocy prawa (art. 7a u.p.k.); dla roszczeń z tytułu braku zgodności towaru z umową — art. 43d ust. 1 u.p.k. W przypadku gdy użytkownik wskaże termin dłuższy niż 14 dni — poinformuj o ryzyku i zaproponuj termin 14 dni. Przeliczaj terminy podane w dniach roboczych lub tygodniach na dni kalendarzowe przed porównaniem (tydzień = 7 dni kal.; 1 dzień roboczy ≈ 1,4 dnia kal.).

Po ostatniej odpowiedzi → **ETAP 2C**.

---

## ETAP 2A: Szkielet — ścieżka Ogólna

**Otwórz:** `references/baza-klauzul/20-regulamin-usdde-aup.md`, `references/baza-klauzul/INDEX.md`

Pokaż proponowaną strukturę:

```
SZKIELET REGULAMINU — ścieżka Ogólna (~10 §)

§ 1.  Definicje          — pojęcia kluczowe, nazwy stron
§ 2.  Postanowienia ogólne — charakter regulaminu, akceptacja, wymagania techniczne
§ 3.  Zakres usługi      — co obejmuje, czego nie obejmuje
§ 4.  Obowiązki i zakazy użytkownika — lista z P3
§ 5.  Wynagrodzenie i płatności — [model z P4]
§ 6.  Odpowiedzialność usługodawcy — limit, wyłączenia
§ 7.  Reklamacje         — procedura (forma, dane, termin)
§ 8.  Wypowiedzenie i zawieszenie konta
§ 9.  Ochrona danych osobowych — art. 13 RODO, podstawa przetwarzania
§ 10. Postanowienia końcowe — prawo właściwe, sąd, zmiana regulaminu
```

**STOP. Zapytaj:** "Akceptujesz tę strukturę? Coś dodać lub wyrzucić?"

---

## ETAP 2B: Szkielet — ścieżka SaaS

**Otwórz:** `references/baza-klauzul/20-regulamin-usdde-aup.md`, `references/baza-wiedzy/13-regulamin-usdde-hosting-ai.md`, `references/baza-klauzul/INDEX.md`

Pokaż proponowaną strukturę. Paragrafy z [jeśli...] aktywuj tylko gdy dotyczy:

```
SZKIELET REGULAMINU — ścieżka SaaS (~18 §)

§ 1.  Definicje          — Platforma, Plan Abonamentowy, SLA, AUP, Konto, Użytkownik
§ 2.  Zawarcie umowy     — moment rejestracji, e-mail aktywacyjny, wiek / status prawny
§ 3.  Zakres usługi      — opis Platformy, moduły, środowisko produkcyjne vs. testowe
§ 4.  Plany abonamentowe — [nazwy z P2], zakres, upgrades / downgrades
§ 5.  AUP               — zakazy użytkowania [lista z P4]
§ 6.  Konto użytkownika  — hasło, bezpieczeństwo, odpowiedzialność za konto
§ 7.  Wynagrodzenie i płatności — pre-paid, faktury VAT, skutki braku płatności
§ 8.  SLA               — dostępność [% z P3], czasy reakcji, Wada Krytyczna / Istotna / Kosmetyczna [jeśli P3 podano]
§ 9.  Dane osobowe i powierzenie — art. 13 RODO + DPA art. 28 [jeśli P5 = tak]
§ 10. Prawa własności intelektualnej — platforma = własność usługodawcy; dane użytkownika = własność użytkownika
§ 11. Treści użytkownika (UGC) — licencja, moderacja, notice & action [jeśli P7 = tak]
§ 12. Moduły AI          — zakres, wyłączenia odpowiedzialności za output [jeśli P6 = tak]
§ 13. Odpowiedzialność   — cap (ostatnie 12 mies. abonamentu), wyłączenie szkód pośrednich
§ 14. Zawieszenie i usunięcie konta — przesłanki, wind-down, eksport danych
§ 15. Wypowiedzenie      — przez każdą ze stron, okresy
§ 16. Zmiana regulaminu  — tryb, okres wyprzedzenia, brak akceptacji
§ 17. Reklamacje         — procedura, [___] dni roboczych
§ 18. Postanowienia końcowe — prawo polskie, sąd, klauzula salwatoryjna
```

**STOP. Zapytaj:** "Akceptujesz tę strukturę? Które §§ oznaczone [jeśli...] dotyczą Twojej platformy? Coś dodać lub wyrzucić?"

---

## ETAP 2C: Szkielet — ścieżka E-commerce

**Otwórz:** `references/baza-klauzul/20-regulamin-usdde-aup.md`, `references/baza-klauzul/INDEX.md`

Pokaż proponowaną strukturę. Paragrafy z [jeśli...] aktywuj tylko gdy dotyczy:

```
SZKIELET REGULAMINU — ścieżka E-commerce (~22 §)

§ 1.  Dane sprzedawcy    — art. 8 ust. 3 u.ś.u.d.e.: firma, adres, NIP, e-mail, telefon
§ 2.  Definicje          — Sklep, Towar, Treść Cyfrowa, Konsument, Konto, Zamówienie
§ 3.  Zasady korzystania ze Sklepu — wymagania techniczne, zakazy
§ 4.  Rejestracja i Konto [jeśli sklep ma konta]
§ 5.  Składanie Zamówień — procedura, moment zawarcia umowy sprzedaży
§ 6.  Ceny i Płatności   — metody [z P3], waluta, termin
§ 7.  Dostawa            — metody [z P4], koszty, termin, ryzyko utraty towaru
§ 8.  Realizacja         — potwierdzenie, anulowanie, niedostępność towaru
§ 9.  Treści Cyfrowe     — dostarczenie, moment wykonania, zgoda konsumenta na natychmiastowe spełnienie [jeśli P2/P6]
§ 10. Prawo Odstąpienia  — 14 dni (art. 27 u.p.k.), formularz, zwrot płatności
§ 11. Wyjątki od Prawa Odstąpienia — [lista z P7 + art. 38 u.p.k.] [jeśli dotyczy]
§ 12. Rękojmia           — odpowiedzialność za wady towaru (art. 43a–43g u.p.k. dla B2C; art. 556 i n. KC dla B2B)
§ 13. Reklamacje         — procedura [z P9], termin, co zawierać zgłoszenie
§ 14. Gwarancja          — kto udziela, czas, zakres [jeśli dotyczy]
§ 15. Oceny i Komentarze [jeśli sklep ma system opinii]
§ 16. Ochrona Danych Osobowych — art. 13 RODO, cel i podstawa przetwarzania
§ 17. Pliki Cookies i śledzenie
§ 18. Odpowiedzialność   — ograniczenia po stronie sprzedawcy (nie dot. roszczeń konsumenta z rękojmi)
§ 19. Zamówienia transgraniczne — VAT, prawo właściwe dla konsumentów UE [jeśli P8 = tak]
§ 20. Pozasądowe Rozwiązywanie Sporów — ODR (https://commission.europa.eu/consumers/odr), UOKIK
§ 21. Zmiana Regulaminu  — tryb, skuteczność wobec zamówień złożonych przed zmianą
§ 22. Postanowienia Końcowe — prawo polskie, sąd, klauzula salwatoryjna
```

**STOP. Zapytaj:** "Akceptujesz tę strukturę? Które §§ oznaczone [jeśli...] dotyczą Twojego sklepu? Coś dodać lub wyrzucić?"

---

## ETAP 3: Generowanie regulaminu

**Otwórz:** `references/style-redakcyjny.md`, `references/baza-klauzul/20-regulamin-usdde-aup.md`, potrzebne pliki z `references/baza-klauzul/` wg `INDEX.md`

Na podstawie zatwierdzonego szkieletu generuj regulamin paragraf po paragrafie.

### Zasady pisania

1. **Klauzule z bazy KTZR** — główne źródło: `20-regulamin-usdde-aup.md`. Uzupełniaj z innych plików wg `INDEX.md`. Nie wymyślaj klauzul spoza bazy.

2. **Dopasowanie do wywiadu** — konkretna nazwa usługodawcy i usługi, nie placeholdery. Konkretne plany, terminy, metody płatności z odpowiedzi. Pola `[___]` pozostawiaj **tylko tam gdzie użytkownik nie podał danych**.

3. **Styl KTZR** — zgodnie z `style-redakcyjny.md`. Definicje z wielką literą. Ustępy numerowane. Odesłania w formacie "§ X ust. Y". Język formalno-prawny, nie marketingowy.

4. **Minimum art. 8 u.ś.u.d.e.** — każdy regulamin musi zawierać:
   - dane usługodawcy (firma, adres, NIP, e-mail, telefon)
   - rodzaje i zakres usług elektronicznych
   - warunki świadczenia (wymagania techniczne)
   - warunki zawarcia i rozwiązania umowy
   - tryb postępowania reklamacyjnego

5. **Ścieżka E-commerce — konsument** — każda klauzula dotycząca konsumenta musi być zgodna z ustawą z 30 maja 2014 r. o prawach konsumenta. Klauzule ograniczające prawa konsumenta są z mocy prawa bezskuteczne — nie wpisuj ich.

### Format wyjścia

```
REGULAMIN [NAZWA USŁUGI / SKLEPU]
Obowiązuje od: [data — zostaw puste jeśli nie podano]
Wersja: 1.0

§ 1. [TYTUŁ]

1. [Treść ustępu pierwszego]
2. [Treść ustępu drugiego]

§ 2. [TYTUŁ]

1. [Treść]
[...]

---
Kontakt: [dane z wywiadu]
```

Po wygenerowaniu całości → **ETAP 4 (QA)**.

**STOP. Zapytaj:** „Chcesz żebym teraz przeprowadził QA regulaminu?"

---

## ETAP 4: Weryfikacja (QA)

Sprawdź regulamin pod kątem:

1. **Minimum u.ś.u.d.e.** — czy art. 8 ust. 3 pkt 1–4 są spełnione: (a) dane usługodawcy (firma, adres, NIP, e-mail, telefon); (b) wymagania techniczne; (c) zakaz dostarczania treści bezprawnych; (d) warunki zawarcia i rozwiązania umowy; (e) tryb reklamacyjny
2. **Definicje** — każde pojęcie pisane Wielką Literą ma definicję w § Definicje
3. **Odesłania** — każde "§ X ust. Y" prowadzi do istniejącego przepisu
4. **Pola `[___]`** — czy nie zostało żadne niezamierzone puste pole
5. **Konsument (E-commerce i SaaS z B2C)** — czy nie ma klauzul sprzecznych z u.p.k. i art. 385¹ KC
6. **Terminologia** — jedna nazwa strony przez cały regulamin
7. **Formularz odstąpienia (E-commerce B2C)** — czy §Prawo Odstąpienia zawiera wzór formularza lub odesłanie do formularza z Załącznika nr 2 u.p.k. (art. 30 u.p.k.)
8. **Obowiązki informacyjne (E-commerce i SaaS B2C)** — czy regulamin lub wskazane miejsce na stronie pokrywa minimum art. 12 u.p.k. (dane sprzedawcy, łączna cena, czas trwania, prawo odstąpienia, interoperacyjność treści cyfrowych)
9. **Reklamacje B2C (SaaS z B2C / E-commerce)** — termin w § Reklamacje musi być w dniach **kalendarzowych**, nie roboczych; art. 7a u.p.k. limituje do 14 dni kal. (dłuższy termin = reklamacja uznana z mocy prawa). Przelicz: 1 tydzień = 7 dni kal.; 1 dzień roboczy ≠ 1 dzień kalendarzowy.

Przed finalną wersją — bramka. Wyświetl pytania i **zaczekaj na odpowiedź**:

```
⛔ Przed finalnym regulaminem — potwierdź:
1. Dane podmiotu (nazwa, NIP, adres, KRS) zweryfikowane źródłowo?
2. Cytaty przepisów sprawdzone (verify_article lub ręcznie)?
3. Platforma/sklep B2C czy wyłącznie B2B? (zmienia zakres obowiązków u.p.k.)
4. Prawnik widział draft?
→ „tak, generuj" / lub wskaż co poprawić
```

Dopiero po potwierdzeniu — generuj. Bez potwierdzenia — zwróć `[DRAFT — DO WERYFIKACJI]` nad regulaminem.

Wyjątek: „tryb express" lub „zrób bez pytania" → generuj z `[DRAFT — DO WERYFIKACJI]` na początku i końcu.

Zwróć QA jako listę ✅ / ⚠️ / ❌, a następnie finalny regulamin:

```
## WERYFIKACJA REGULAMINU

✅ Minimum art. 8 u.ś.u.d.e. — spełnione (§ 1, § 7, § 17)
⚠️ [ew. uwaga]
❌ [ew. błąd — opisz co poprawiono]

---

## FINALNY REGULAMIN

[czysty tekst, bez komentarzy w treści]
```

---

## Iteracja: REDRAFT

Jeśli użytkownik chce zmienić fragment po wygenerowaniu:

1. Wskaż paragraf i zmianę
2. Pobierz odpowiednią klauzulę z bazy (jeśli potrzeba)
3. Wprowadź zmianę; sprawdź czy nie zepsuła odesłań, definicji, numeracji
4. Zwróć **CAŁY regulamin ponownie** — nie tylko zmieniony fragment


---

<!-- Źródło: generator-umow.md -->

# Workflow: Generator umów (5 kroków, z kontekstem)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format)._

> **R3 — LAIK:** dodatkowe sygnały dla umów: „muszę podpisać umowę", „jestem klientem [firmy X]", „sprawdź czy mogę to podpisać".

5-krokowy workflow generowania nowej umowy w stylu KTZR. **Każdy krok wymaga akceptacji użytkownika** przed przejściem dalej. Generator może działać z dodatkowym **kontekstem** (emaile klienta, notatki, brief, dokumenty referencyjne).

## Przyjmowanie briefu i kontekstu

Brief minimalny od użytkownika:
- **Typ umowy** (z listy: body leasing IT, NDA, usługowa IT, wdrożenie, SaaS, przeniesienie praw autorskich, współpraca, zlecenie, księgowa, ugoda, cesja, inna)
- **Strona A** (klient — nazwa, forma prawna, KRS/NIP, adres)
- **Strona B** (kontrahent — nazwa, forma prawna, KRS/NIP, adres)
- **Kluczowe ustalenia** (przedmiot, wynagrodzenie, czas, specjalne wymagania)

**Kontekst dodatkowy (opcjonalny):** emaile, notatki ze spotkań, draft kontrahenta, dokumenty referencyjne. Jeśli użytkownik dostarcza kontekst — traktuj go jako **źródło faktów o sprawie**, ale nie jako wiążące dla treści umowy. Z kontekstu wyciągasz: rzeczywiste ustalenia stron, intencje, ryzyka biznesowe, terminologię preferowaną przez strony.

**Ważne — generator jest odcięty od ewentualnej "bieżącej umowy":** w odróżnieniu od workflowu analizy, generator nie czyta żadnej obecnej umowy jako podstawy. Wyjątek: jeśli użytkownik wyraźnie powie "wzoruj się na tej umowie", "weź to jako szablon".

---

## KROK 0/5: Pamięć kancelarii

Po otrzymaniu briefu — przed analizą — sprawdź pamięć kancelarii pod kątem tej sprawy.

1. `list_categories()` — jeśli pamięć pusta: pomiń resztę kroku, przejdź do KROKU 1
2. Jeśli pamięć niepusta:
   - `recall("nazwa kontrahenta")` — Strona B z briefu
   - `recall("typ umowy")` — np. "body leasing", "NDA", "SaaS"
   - `recall("negocjacje pozycja")` — wcześniejsze ustalenia negocjacyjne

Wyświetl trafienia w sekcji kroku 1 jako:

```
### 📋 Pamięć kancelarii — kontekst sprawy
[podsumowanie trafień — co istotne dla tej umowy]
```

Jeśli brak trafień — **pomiń sekcję**. Przejdź do KROKU 1.

---

## KROK 1/5: Analiza briefu

**Otwórz:** `references/essentialia-mapowanie.md`

Przeanalizuj brief + kontekst. Odpowiedz **zwięźle** (max 1 strona):

1. **Typ stosunku prawnego** (z podstawą: art. 750 KC dla usług, 627 KC dla dzieła, 41 PrAut dla licencji, etc.)
2. **Strony i ich role** (kto co dostarcza, kto za co płaci)
3. **Kluczowe ryzyka** — top 3 ryzyka prawne typowe dla tego typu umowy + ewentualne dodatkowe wynikające z kontekstu
4. **Brakujące informacje** — czego brakuje w briefie, żeby napisać kompletną umowę (kwoty, terminy, pola eksploatacji, etc.)
5. **Rekomendacja** — czy idziemy dalej z tym co jest, czy najpierw uzupełniamy brief

Wymień również **obowiązkowe elementy** zgodnie z `essentialia-mapowanie.md` dla tego typu umowy.

**STOP. Zapytaj:** "Możemy planować strukturę, czy najpierw uzupełniasz brief?"

---

## KROK 2/5: Planowanie struktury

**Otwórz:** `references/baza-klauzul/INDEX.md` (definicje: `references/slownik-pojec.md`)

Zaplanuj **strukturę umowy paragraf po paragrafie**. Format:

```
## STRUKTURA UMOWY

§ 1. Przedmiot Umowy
   → klauzule z: `04-przedmiot-umowy.md` (Body Leasing IT)

§ 2. Definicje
   → klauzule z: `03-definicje.md` (Body Leasing IT)
   → definicje do dodania: Specjalista, Timesheet, Utwór, Informacje Poufne

§ 3. Obowiązki Stron
   → klauzule z: `05-obowiazki-stron.md`

§ 4. Wynagrodzenie
   → klauzule z: `06-wynagrodzenie.md`

§ 5. Prawa autorskie
   → klauzule z: `08-prawa-autorskie-ip.md`; przy kodzie tworzonym z użyciem AI także `24-kod-z-ai.md`

[...]

§ N. Postanowienia końcowe
   → klauzule z: `17-postanowienia-koncowe.md`

### Załączniki
- Załącznik nr 1: Wzór Zamówienia
- Załącznik nr 2: Wzór Timesheet
- Załącznik nr 3: Lista Specjalistów
```

**Zasady planowania:**
- Korzystasz **wyłącznie z klauzul w bazie KTZR** (`references/baza-klauzul/`). Nie wymyślasz nowych.
- Wybierasz źródło najbliższe typowi umowy (np. dla body leasing — klauzule specyficzne dla Body Leasing IT, nie generyczne wzorce).
- Wymieniasz **definicje do dodania** w § 1.
- Wymieniasz **załączniki** z konkretnymi nazwami.

**STOP. Zapytaj:** "Akceptujesz tę strukturę? Coś dodać/zmienić przed pisaniem draftu?"

Jeśli użytkownik zgłasza korekty — uwzględnij je i przedstaw ZAKTUALIZOWANĄ strukturę przed przejściem do KROKU 3.

---

## KROK 3/5: Pisanie draftu

**Otwórz teraz (jeśli jeszcze nie otwarto):** `references/style-redakcyjny.md` — masz w tym pliku konkretne wzorce składniowe KTZR (konstrukcje warunkowe, definicje, wyliczenia, nazewnictwo stron). Pisz draft **zgodnie z tym stylem**, nie z generycznymi konwencjami pisania umów.

Na podstawie zatwierdzonej struktury napisz **pełną umowę**.

### Zasady pisania

1. **Wyłącznie klauzule z bazy KTZR** — żadnej improwizacji. Jeśli baza nie ma odpowiedniej klauzuli na coś, co struktura przewiduje — **przerwij i zapytaj użytkownika** zamiast wymyślać.

2. **Dopasowanie do kontekstu:**
   - Konkretne nazwy stron (z briefu, nie placeholdery "[Strona A]")
   - Konkretne kwoty/stawki/terminy (z briefu)
   - Spójne nazewnictwo (jeśli "Usługodawca" w § 1, to "Usługodawca" w całej umowie)
   - Odesłania działające (po napisaniu draftu sprawdź każde "§ X ust. Y")

3. **Definicje w § Definicje:**
   - Każdy termin pisany Wielką Literą w treści musi mieć definicję tutaj
   - Definicje w kolejności alfabetycznej
   - Definicja w formacie: „Termin" — opis (...).

4. **Złote Reguły KTZR** mają pierwszeństwo nad bazą klauzul — np. jeśli klauzula z bazy ma odesłanie "zgodnie z § 5", a w Twojej strukturze § 5 to co innego — popraw odesłanie.

5. **Cytaty przepisów — obowiązek weryfikacji:** każdy artykuł przywołany w klauzuli (np. „art. 473 § 2 KC", „art. 28 RODO") → wywołaj `verify_article()` przed wpisaniem brzmienia. Jeśli MCP niedostępny → dopisz `[NIEZWERYFIKOWANE]` przy cytacie. Halucynacja treści przepisu dyskwalifikuje draft.

### Format wyjścia

```
UMOWA [TYP]

zawarta w dniu [data] w [miejscu], pomiędzy:

[Strona A z pełnymi danymi i reprezentacją]
— zwaną dalej "[Rola]"

a

[Strona B z pełnymi danymi i reprezentacją]
— zwaną dalej "[Rola]"

Strony postanawiają, co następuje:

§ 1. Przedmiot Umowy

[Treść klauzuli z bazy, dopasowana]

§ 2. Definicje

W rozumieniu niniejszej Umowy:
1. „Termin1" — opis (...);
2. „Termin2" — opis (...);
[...]

[Treść klauzuli z bazy, dopasowana]

[...]

§ N. Postanowienia końcowe

1. [Klauzula salwatoryjna]
2. [Forma zmian]
3. [Załączniki]
4. [Egzemplarze]
5. [Wejście w życie]

___________________            ___________________
[Strona A]                     [Strona B]

Załączniki:
1. [Nazwa załącznika]
2. [...]
```

**STOP. Zapytaj:** "Idziemy do weryfikacji kompletności, czy chcesz najpierw coś poprawić w drafcie?"

---

## KROK 4/5: Weryfikacja kompletności

**Otwórz:** `references/checklist-15.md`

Sprawdź draft przez **checklistę 15 punktów**. Dla każdego: ✅ / ⚠️ / ❌ / ➖ (N/D — nie dotyczy). Następnie:

1. **Brakujące elementy** — co powinno być a nie ma
2. **Komentarz do typu umowy** — czy są elementy specyficzne dla tego typu (z `essentialia-mapowanie.md`), których brakuje
3. **Nadmiarowe elementy** — co jest zbędne, można usunąć
4. **Rekomendacje** — co dopisać przed kontrolą jakości

Następnie **dopisz brakujące paragrafy** (pełny tekst, z bazy klauzul) i zwróć **CAŁY draft z poprawkami** (nie tylko changesy — pełny tekst, gotowy do dalszej obróbki).

**STOP. Zapytaj:** "Idziemy do kontroli jakości, czy chcesz coś jeszcze dodać/zmienić?"

---

## KROK 5/5: Kontrola jakości (QA)

Wykonaj końcową kontrolę:

1. **Spójność definicji** — każde użycie wielką literą = definicja w § 1
2. **Odesłania wewnętrzne** — każde "§ X ust. Y" prowadzi do istniejącego przepisu
3. **Terminologia** — jedno pojęcie = jeden termin
4. **Załączniki** — każdy załącznik wymieniony w preambule/końcu jest też przywołany w treści
5. **Numeracja** — paragrafy, ustępy, punkty numerowane spójnie
6. **Dane stron** — KRS, NIP, REGON, adresy kompletne i prawidłowo sformatowane
7. **Daty i terminy** — daty pełne (dd-mm-rrrr), terminy w jednostkach jednorodnych (dni / Dni Robocze)
8. **Złote Reguły KTZR** — sprawdź każdą z 12 reguł

Zwróć **FINALNĄ WERSJĘ** umowy — sam tekst umowy, **bez komentarzy w treści**. Komentarze QA osobno PRZED finalną wersją w formacie:

```
## KONTROLA JAKOŚCI

✅ Wszystkie definicje spójne (sprawdzono 12 terminów)
✅ Odesłania wewnętrzne — 8/8 prowadzą do istniejących przepisów
⚠️ Termin "Dni Robocze" w § 5 ust. 3 — w § 1 zdefiniowano jako "dni od pn. do pt. z wyłączeniem dni ustawowo wolnych"; sprawdź zgodność
[...]
```

---

## BRAMKA FINALNA

Wyświetl użytkownikowi poniższe pytania i **zaczekaj na odpowiedź** przed generowaniem:

```
⛔ Przed finalną wersją — potwierdź:
1. Dane stron (KRS/NIP/adresy) zweryfikowane źródłowo?
2. Cytowane przepisy sprawdzone (verify_article lub ręcznie)?
3. Prawnik prowadzący sprawę widział ten draft?

→ „tak, generuj finalną wersję" / lub wskaż co poprawić
```

Dopiero po potwierdzeniu — generuj. Bez potwierdzenia — zwróć `[DRAFT — DO WERYFIKACJI]` nad dokumentem i zatrzymaj się.

Wyjątek: jeśli użytkownik powiedział „tryb express" lub „zrób bez pytania" — generuj, ale dodaj `[DRAFT — DO WERYFIKACJI]` na początku i końcu dokumentu.

---

## FINALNA UMOWA

[czysty tekst gotowy do wklejenia w dokument, bez komentarzy w treści]

---

## Iteracja: REDRAFT

Jeśli po kroku 5 użytkownik chce poprawić draft ("zmień § 4 — dodaj waloryzację", "usuń klauzulę X", "dodaj non-solicitation"):

1. Otwórz odpowiedni plik z bazy klauzul, weź klauzulę
2. Wprowadź zmianę w finalnym tekście
3. Przebiegnij KROK 5 (QA) ponownie — sprawdź czy zmiana nie zepsuła odesłań, definicji, numeracji
4. Zwróć ponownie cały draft

---

## Specjalny tryb: generowanie z kontekstem

Jeśli użytkownik dostarczył **kontekst** (emaile, notatki, draft kontrahenta, brief biznesowy) — w **KROKU 1** dodaj sekcję:

```
### Z kontekstu wyciągnąłem
- Ustalenie 1: [...]
- Ustalenie 2: [...]
- Preferowana terminologia stron: "Klient" zamiast "Zamawiający"
- Ryzyko zidentyfikowane przez Twojego klienta: [...]
```

To pomaga użytkownikowi sprawdzić, czy dobrze zrozumiałeś kontekst, zanim zaczniesz pisać. W kolejnych krokach uwzględniaj ustalenia z kontekstu (kwoty, terminologia, ryzyka), ale nie kopiuj treści z kontekstu do umowy — umowa zawsze składana jest z klauzul KTZR.


---

<!-- Źródło: konfiguracja-kancelarii.md -->

# Workflow: Konfiguracja kancelarii

Jednorazowy wywiad, który generuje plik `practice-profile.md` — trwałą konfigurację kancelarii czytaną przez wszystkie workflow. Uruchamia administrator (partner/właściciel kancelarii lub asystent przez niego upoważniony).

**Kiedy uruchamiać:**
- Przy pierwszym wdrożeniu skilla w kancelarii
- Po zmianie profilu praktyki, specjalizacji lub standardów
- Gdy kilka osób w organizacji korzysta ze skilla i potrzebna jest spójna konfiguracja

**Czas:** 15–20 minut. Odpowiadaj konkretnie — im precyzyjniej, tym lepiej skill dopasuje się do Twojej kancelarii.

**Output:** gotowy plik `practice-profile.md` do skopiowania do katalogu głównego skilla. Plik jest gitignorowany — nie trafi do repozytorium publicznego.

---

## Zasady przeprowadzania wywiadu

- Zadawaj sekcjami — po każdej czekaj na odpowiedzi, potem idź dalej
- Nie pytaj o dane klientów, sygnatur spraw ani żadnych danych osobowych
- Jeśli administrator odpowiada „standardowo" lub „typowo" — zastosuj domyślne wartości rynkowe dla polskiej kancelarii B2B IT
- Używaj odpowiedzi do skonstruowania `practice-profile.md` — nie przechowuj ich w pamięci sesji

---

## SEKCJA 1/5 — Profil praktyki

**Pytania:**

1. **Główne typy umów:** jakie rodzaje umów stanowią >80% pracy kancelarii? (np. body leasing IT, NDA, SaaS, wdrożenia ERP, przeniesienie praw autorskich, ugody, umowy o pracę B2B)

2. **Reprezentacja:** kogo kancelaria reprezentuje najczęściej?
   - Zamawiającego / Klienta (nabywca usług)
   - Wykonawcę / Dostawcę (świadczący usługi)
   - Obustronnie (zależy od sprawy)

3. **Rynek:** profil klientów kancelarii:
   - B2B / B2C / mieszany
   - Krajowy / międzynarodowy (jeśli INT — jakie jurysdykcje?)
   - Wielkość klientów: MŚP / korporacje / startup / mieszane

4. **Branże specjalizacji:** poza IT — jakieś dodatkowe branże? (np. fintech, medtech, e-commerce, nieruchomości)

**STOP — poczekaj na odpowiedzi do Sekcji 1.**

---

## SEKCJA 2/5 — Progi ryzyka

**Pytania:**

1. **Styl kancelarii:** jak opisałbyś podejście kancelarii do ryzyka?
   - **Konserwatywny** — zawsze wychodzi z maksymalnych zabezpieczeń, negocjuje każde odchylenie od standardu
   - **Umiarkowany** — standardowy rynek B2B; negocjuje ryzyka powyżej progu
   - **Agresywny** — orientacja na zamknięcie transakcji; akceptuje wyższe ryzyka gdy klient świadomie decyduje

2. **RED bezwzględne:** co zawsze blokuje umowę bez negocjacji? Przykłady (zaznacz i uzupełnij):
   - [ ] Brak cap odpowiedzialności lub cap < X miesięcy wynagrodzenia
   - [ ] Próba wyłączenia winy umyślnej (art. 473 §2 KC)
   - [ ] Brak pól eksploatacji przy przeniesieniu praw autorskich
   - [ ] Jurysdykcja zagraniczna bez uzasadnienia
   - [ ] Inne: ___

3. **Próg pełnej analizy vs triage:** od jakiej wartości umowy zawsze robisz pełną analizę (nie triage)?

**STOP — poczekaj na odpowiedzi do Sekcji 2.**

---

## SEKCJA 3/5 — Domyślne pozycje negocjacyjne

Zbieramy pozycje jako **drabinę**, nie jeden punkt: pozycja wyjściowa (od czego zaczynamy), fallback (minimum, które jeszcze przyjmiemy) i próg prohibited (czego nie oddajemy bez eskalacji do partnera). Dzięki temu skill przy audycie od razu podaje fallback, a nie tylko diagnozę.

**Pytania:**

1. **Cap odpowiedzialności** — podaj drabinę:
   - **Wyjściowa** (od czego zaczynamy): np. „12 miesięcy wynagrodzenia netto"
   - **Fallback** (minimum akceptowalne): np. „wartość rocznego kontraktu"
   - **Prohibited** (nie oddajemy bez eskalacji): np. „brak capu / cap poniżej 6 miesięcy"

2. **Poufność** — drabina okresu po zakończeniu:
   - **Wyjściowa** / **Fallback** / **Prohibited**
   - Np. wyjściowa „bezterminowo dla tajemnicy przedsiębiorstwa, 5 lat dla reszty" / fallback „3 lata" / prohibited „brak okresu"

3. **RODO:** domyślna pozycja kancelarii:
   - Reprezentujemy administratora (strona zlecająca przetwarzanie)
   - Reprezentujemy podmiot przetwarzający (strona przyjmująca dane)
   - Obustronnie

4. **Rozstrzyganie sporów** — drabina forum:
   - **Wyjściowa** (np. sąd siedziby naszego klienta) / **Fallback** (np. sąd siedziby drugiej strony w PL) / **Prohibited** (np. jurysdykcja zagraniczna, prawo obce)

5. **Kary umowne:** czy kancelaria standardowo proponuje kary umowne w każdej umowie, czy tylko gdy klient prosi?

6. **Tiery ustępstw** — sklasyfikuj, czym wolno handlować w negocjacji:
   - **Tier 1 — must-win** (dealbreakery, nie oddajemy): np. cap, pola eksploatacji, wyłączenie winy umyślnej
   - **Tier 2 — should-have** (walczymy, ale wymienialne za Tier 1): np. okres poufności, terminy płatności
   - **Tier 3 — nice-to-have** (karty przetargowe do oddania): np. drobne terminy, formalności raportowe

**STOP — poczekaj na odpowiedzi do Sekcji 3.**

---

## SEKCJA 4/5 — Styl i format

**Pytania:**

1. **Legal design:** jaki format wyjścia preferujesz?
   - **Classic** — tradycyjny format prawniczy, bez tabel i boxów (Times New Roman)
   - **Light legal design** — Arial, tabele kluczowych warunków, subtelne wyróżnienia (standard KTZR)

2. **Poziom formalności odpowiedzi skilla:** jak skill ma się do Ciebie zwracać?
   - Formal — „Kancelaria" / „Zamawiający" / bez bezpośrednich zwrotów
   - Semi-formal — „Państwa kancelaria" / „Państwo"
   - Operacyjny — bezpośrednio, jak kolega-prawnik

3. **Język roboczy:**
   - Wyłącznie PL
   - PL z angielskim termsheet / summaries dla klientów zagranicznych
   - EN i PL równorzędnie

4. **Format raportów z analizy:** co ma być zawsze w raporcie, czego nie chcesz?

**STOP — poczekaj na odpowiedzi do Sekcji 4.**

---

## SEKCJA 5/5 — Wykluczenia

**Pytania:**

1. **Typy spraw których kancelaria NIE prowadzi:** np. prawo pracy, postępowania sądowe, sprawy karne, startupy pre-seed

2. **Typy klientów których kancelaria NIE obsługuje:** np. konsumenci, klienci spoza PL bez polskiej struktury, branże regulowane (banki, ubezpieczenia)

3. **Cokolwiek jeszcze** co skill powinien wiedzieć o kancelarii, a nie pytaliśmy?

**STOP — poczekaj na odpowiedzi do Sekcji 5.**

---

## Generowanie practice-profile.md

Po zebraniu odpowiedzi ze wszystkich 5 sekcji — wygeneruj plik w poniższym formacie. Uzupełnij wartości na podstawie odpowiedzi; brak odpowiedzi → stosuj wartość domyślną podaną w nawiasach.

Przy generowaniu zastąp: `[DZISIAJ]` → datą dzisiejszą w formacie DD.MM.RRRR; `[lista z odpowiedzi]` → konkretną listą z udzielonych odpowiedzi; `[odpowiedź]` → wybraną wartością z opcji lub tekstem użytkownika.

```markdown
# practice-profile.md
# Konfiguracja kancelarii — plik prywatny (gitignored)
# Wygenerowany przez: workflows/konfiguracja-kancelarii.md
# Data: [DZISIAJ]

## Profil praktyki

Główne typy umów: [lista z odpowiedzi / domyślnie: body leasing IT, NDA, SaaS, wdrożenia]
Reprezentacja: [Zamawiający / Wykonawca / Obustronnie]
Rynek: [B2B krajowy / B2B międzynarodowy / mieszany]
Wielkość klientów: [MŚP / korporacje / mieszane]
Branże specjalizacji: [lista]

## Progi ryzyka

Styl: [Konserwatywny / Umiarkowany / Agresywny / domyślnie: Umiarkowany]
Próg pełnej analizy: [kwota PLN / domyślnie: 100.000 PLN rocznie]

RED bezwzględne (zawsze blokuj bez negocjacji):
- [lista z odpowiedzi]
- [domyślnie: brak cap, wyłączenie winy umyślnej, brak pól eksploatacji przy IP]

## Domyślne pozycje negocjacyjne

Format drabiny: wyjściowa → fallback (minimum) → prohibited (nie oddawać bez eskalacji).

Cap odpowiedzialności:
- wyjściowa: [odpowiedź / domyślnie: 12 miesięcy wynagrodzenia netto]
- fallback: [odpowiedź / domyślnie: wartość rocznego kontraktu]
- prohibited: [odpowiedź / domyślnie: brak capu lub cap < 6 miesięcy]

Okres poufności po zakończeniu:
- wyjściowa: [odpowiedź / domyślnie: bezterminowo dla tajemnicy przedsiębiorstwa, 5 lat dla reszty]
- fallback: [odpowiedź / domyślnie: 3 lata]
- prohibited: [odpowiedź / domyślnie: brak okresu po zakończeniu]

Pozycja RODO: [Administrator / Podmiot przetwarzający / Obustronnie]

Forum sporów:
- wyjściowa: [odpowiedź / domyślnie: sąd właściwy dla siedziby naszego klienta]
- fallback: [odpowiedź / domyślnie: sąd siedziby drugiej strony w PL]
- prohibited: [odpowiedź / domyślnie: jurysdykcja zagraniczna lub prawo obce bez uzasadnienia]

Kary umowne: [standardowo / na żądanie klienta]

## Tiery ustępstw (czym wolno handlować)

Tier 1 — must-win (dealbreakery, nie oddawać bez eskalacji): [lista / domyślnie: cap, pola eksploatacji, zakaz wyłączenia winy umyślnej]
Tier 2 — should-have (walczyć, wymienialne za Tier 1): [lista / domyślnie: okres poufności, terminy płatności]
Tier 3 — nice-to-have (karty przetargowe): [lista / domyślnie: drobne terminy, formalności raportowe]

## Styl i format

Legal design: [Classic / Light legal design / domyślnie: Light legal design]
Formalność odpowiedzi: [Formal / Semi-formal / Operacyjny / domyślnie: Operacyjny]
Język roboczy: [PL / EN+PL / domyślnie: PL]
Format raportów: [uwagi z odpowiedzi]

## Wykluczenia

Typy spraw poza profilem: [lista z odpowiedzi]
Typy klientów poza profilem: [lista z odpowiedzi]
Uwagi dodatkowe: [odpowiedź do Sekcji 5 pyt. 3]
```

---

## Po wygenerowaniu — instrukcja dla administratora

```
1. Skopiuj wygenerowany blok powyżej do pliku: practice-profile.md
   (w katalogu głównym skilla — tym samym co SKILL.md)

2. Plik jest gitignorowany — nie trafi do repozytorium publicznego.

3. Od tej pory wszystkie workflow czytają practice-profile.md na starcie sesji
   i dostosowują zachowanie do Twojego profilu kancelarii.

4. Aktualizacja profilu: uruchom ponownie ten workflow lub edytuj
   practice-profile.md ręcznie.
```


---

<!-- Źródło: ocena-2-strony.md -->

# Workflow: Ocena umowy z perspektywy drugiej strony (devil's advocate)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format · R11 walidacja cytatu z dokumentu · R12 policz zanim ocenisz)._

Workflow symulujący czytanie projektu umowy / ugody przez **pełnomocnika drugiej strony**. Cel: znaleźć wszystko, co druga strona mogłaby wykorzystać przeciwko naszemu klientowi — *zanim* dokument zostanie wysłany.

**Triggery (kiedy uruchamiać):**
- "ocena drugiej strony"
- "co mogą zarzucić"
- "jak druga strona to przeczyta"
- "perspektywa kontrahenta"
- "red team"
- "devil's advocate"
- "audyt z perspektywy oponenta"
- "ataki na umowę"
- "sprawdź jak druga strona to wykorzysta"

**Kiedy uruchamiać proaktywnie:** zawsze przed wysłaniem ugody, wezwania do zapłaty, kontrpropozycji, lub umowy w wysokostawkowej negocjacji. To jest finalna kontrola przed wyjściem dokumentu z kancelarii.

---

## Krok 0: Pamięć kancelarii

Przed oceną z perspektywy drugiej strony — sprawdź czy kancelaria ma wcześniejsze informacje o kontrahencie lub jego stylu negocjacyjnym.

1. `list_categories()` — jeśli pamięć pusta: pomiń resztę kroku, przejdź do Kroku 1
2. Jeśli pamięć niepusta:
   - `recall("nazwa kontrahenta")` — historia współpracy, wcześniejsze pozycje
   - `recall("negocjacje")` — udokumentowane taktyki drugiej strony
   - `recall("precedensy")` — jak podobne sprawy się zakończyły

Wyświetl trafienia jako kontekst dla persony oponenta:

```
📋 Pamięć kancelarii — historia kontrahenta:
[wpisy o kontrahencie i historii negocjacji — wpływają na ocenę persony oponenta w Kroku 1]
```

Jeśli brak trafień — **pomiń sekcję**. Przejdź do Kroku 1.

---

## Krok 1: Określ stronę i kontekst

Zanim zaczniesz czytanie "z drugiej strony":

1. **Identyfikuj naszego klienta** — kogo reprezentujemy w tej umowie? (Wykonawca? Zamawiający? Wynajmujący? Beneficjent?)
2. **Identyfikuj drugą stronę** — kto czyta naszą umowę z drugiej strony stołu?
3. **Określ kontekst sporu/relacji** — czy jest spór otwarty? Czy negocjacja nowej współpracy? Czy umowa wykonawcza w trakcie współpracy?
4. **Określ profil pełnomocnika drugiej strony** — kancelaria duża korporacyjna (szuka literek)? Kancelaria mała ogólna (szuka oczywistego)? In-house o nastawieniu obronnym? Sam przedsiębiorca bez prawnika (szuka „dlaczego mam tyle zapłacić")?

Wynik tego kroku to **persona oponenta** — w jego buty wchodzisz w kroku 2.

---

## Krok 2: Sześć kategorii ataków

Czytaj umowę punkt po punkcie, z perspektywy oponenta, szukając w każdej z **sześciu kategorii**.

### Kategoria 1: Niekorzystne potwierdzenia (concessions)

Fragmenty, w których **nasza strona niechcąco przyznaje** fakt lub stanowisko prawne korzystne dla drugiej strony.

**Pytania kontrolne:**
- Czy umowa zawiera oświadczenie, które potwierdza zakres roszczeń lub praw drugiej strony szerzej, niż musimy?
- Czy preambuła zawiera ustalenia faktyczne, które drugą stronę mogą uzbroić w argument w przyszłym sporze?
- Czy odesłania do wcześniejszych umów / regulacji "włączają" klauzule niekorzystne dla naszego klienta?
- Czy używamy słów typu "potwierdzają", "uznają", "zgodnie z" wobec kwestii spornych?

**Sygnały ostrzegawcze:**
- *„Strony zgodnie potwierdzają, że…"* przy spornym fakcie
- *„kierując się treścią [poprzedniej umowy]"* — włącza klauzule poprzedniej umowy backdoor'em
- *„Strony nie mają wobec siebie żadnych roszczeń"* — może być wykorzystane przeciwko nam, jeśli o jakimś nie wiemy
- *„Wszystko, co przekazane do dnia podpisania, stanowi własność…"* — szeroki transfer

**Mechanizm anti-patternu:**
Klauzula preambuły zawierająca odesłanie typu *„kierując się treścią [wcześniejszej umowy]"* daje drugiej stronie argument, że konkretne klauzule wygasłej umowy (np. dotyczące przejścia praw autorskich) nadal obowiązywały w okresie po wygaśnięciu umowy pisemnej. Klasyczna poprawka: usunięcie odniesienia do całej treści lub zawężenie do *„operacyjnych zasad wykonywania świadczeń"*, bez wchodzenia w merytoryczne klauzule.

### Kategoria 2: Niejednoznaczności interpretacyjne

Słowa lub konstrukcje pozwalające oponentowi na **alternatywną interpretację** klauzuli na jego korzyść.

**Pytania kontrolne:**
- Czy używamy słów typu "odpowiednio", "stosownie", "w miarę możliwości", "rozsądny", "uzasadniony" bez doprecyzowania?
- Czy daty graniczne są jednoznaczne ("do dnia X włącznie / wyłącznie")?
- Czy zaimki referencyjne ("ten", "te", "powyższy") odsyłają jednoznacznie do jednego źródła?
- Czy kwoty są opisane jako "brutto", "netto", "z VAT", "bez VAT" — i czy jest spójność w całej umowie?
- Czy zdarzenia warunkowe są opisane konkretnie ("jeśli X" vs "w przypadku zaistnienia okoliczności")?

**Sygnały ostrzegawcze:**
- *„w terminie odpowiednim do okoliczności"* — zawsze sporne
- *„koszty zostaną pokryte"* — przez kogo, w jakim zakresie, na podstawie czego?
- *„świadczenie zostanie wykonane"* — w stronie biernej bez wskazania podmiotu

### Kategoria 3: Luki dowodowe

Brakujące zapisy, które druga strona może wykorzystać w sporze procesowym.

**Pytania kontrolne:**
- Czy moment zapłaty jest jednoznacznie ustalony? (uznanie rachunku vs obciążenie?)
- Czy mechanizm doręczeń jest opisany? (e-mail vs pismo, na jaki adres?)
- Czy są klauzule dowodowe ("oświadczenia stron stanowią pełny dowód")?
- Czy umowa wymaga konkretnych form (pisemna, dokumentowa) i czy spełniają one funkcję dowodową?
- Czy są zachowane mechanizmy potwierdzania wykonania (raporty, oświadczenia)?

**Sygnały ostrzegawcze:**
- Brak terminu na zgłoszenie zastrzeżeń (przyjmuje się że milczenie = akceptacja)
- Brak mechanizmu odbiorczego (przy umowach wdrożeniowych — bez tego nie ma podstawy do zapłaty)
- Brak adresów do doręczeń (domyślnie z komparycji, ale może się różnić)

### Kategoria 4: Sprzeczności wewnętrzne

Logiczne dziury umożliwiające drugiej stronie **wybiórczą interpretację**.

**Pytania kontrolne:**
- Czy każdy paragraf jest spójny z preambułą?
- Czy klauzule warunkujące się nawzajem (zgoda warunkowa + wygaśnięcie + zaspokojenie) tworzą zamknięty obwód?
- Czy "wyczerpanie roszczeń" w jednej klauzuli nie koliduje z "obowiązkiem zapłaty" w innej?
- Czy odesłania wewnętrzne ("§ X ust. Y") są aktualne po wszystkich edycjach?

**Sygnał ostrzegawczy (klasyczny):** klauzula wygaśnięcia umowy "w całości" + jednoczesne pozostawienie obowiązków po wygaśnięciu (klasyczny przykład — wymaga przebudowy na "wygaśnięcie w części niewykonanej").

### Kategoria 5: Błędy obliczeniowe i terminowe

Konkrety: liczby, terminy, daty.

**Pytania kontrolne:**
- Czy suma rat zgadza się z kwotą łączną?
- Czy daty terminów płatności są kompatybilne (np. III rata 31.07 + termin wygaśnięcia zgody 31.07 — kolizja!)?
- Czy liczbowo-słowne zapisy kwot się zgadzają (*„50 000 zł (słownie: pięćdziesiąt tysięcy złotych)"*)?
- Czy "do dnia X" oznacza X włącznie czy wyłącznie?
- Czy odsetki są liczone od jakiej daty (data Wezwania? wymagalność?)?

**Sygnały ostrzegawcze:**
- Suma składowych ≠ suma deklarowana
- Daty graniczne kolidujące ze sobą bez wyjaśnienia
- Brak słownego zapisu kwoty głównej

### Kategoria 6: Mechanizmy wyjścia (exit ramps)

Klauzule, które druga strona może wykorzystać do **wycofania się** z umowy lub spowolnienia wykonania.

**Pytania kontrolne:**
- Czy są klauzule typu "siła wyższa" zbyt szerokie?
- Czy "ważne powody" wypowiedzenia są skonkretyzowane czy otwarte?
- Czy mechanizmy uchylenia (np. art. 918 KC dla ugód) są ograniczone tam, gdzie mogą szkodzić?
- Czy klauzule rozwiązujące są symetryczne — i czy chcemy, by były?
- Czy są zapisy typu "do czasu spełnienia warunku", które dają drugiej stronie nieograniczoną zwłokę?

**Sygnały ostrzegawcze:**
- "Strony mogą rozwiązać umowę z ważnych powodów" bez listy zamkniętej
- Brak terminów na rozpoznanie zastrzeżeń
- Możliwość niepublicznego odstąpienia bez kar

---

## Krok 3: Generowanie raportu

Po przejściu wszystkich sześciu kategorii, wygeneruj **raport perspektywy 2. strony** w następującej strukturze:

```
## Persona oponenta
[Krótko: kto czyta, jakie jest jego motywacje, jakie ma narzędzia]

## Zidentyfikowane słabości

### P1 — krytyczne (muszą być naprawione przed wysłaniem)
1. [Lokalizacja: § X ust. Y] [Słabość] → [Atak drugiej strony] → [Rekomendacja]
2. ...

### P2 — istotne (rekomenduje się poprawić)
1. ...

### P3 — drobne (do rozważenia)
1. ...

## Pytania do klienta przed wysłaniem
[Jeśli niektóre kwestie wymagają decyzji biznesowej klienta przed naprawą]

## Ogólna ocena ryzyka
[1-3 zdania: jak ocena 2. strony wpłynie na pozycję negocjacyjną]
```

**Priorytety:**
- **P1** — słabość, którą oponent z dużym prawdopodobieństwem wykorzysta. Może to znacząco osłabić naszą pozycję w sporze. Naprawiamy zawsze.
- **P2** — słabość możliwa do wykorzystania w agresywnej negocjacji, ale wymagająca specjalisty. Rekomenduje się naprawę, choć nie blokująca.
- **P3** — słabość teoretyczna; mało prawdopodobne, że zostanie wykorzystana, ale "miło mieć" naprawione.

---

## Krok 4: Iteracja z klientem

Niektóre P1/P2 mogą wymagać **decyzji biznesowej klienta**, nie tylko prawnej (np. *„czy chcesz zaakceptować ryzyko symetryczności klauzuli niedyskredytowania w zamian za szybsze podpisanie?"*).

Po naprawach — **ponownie uruchom workflow** (krok 1–3). Iteruj do momentu, gdy zostaną tylko akceptowane P2/P3 i klient świadomie je przyjmuje.

## Krok 5: Final check przed wysłaniem

**Lekcja z praktyki:** po kilku iteracjach poprawek klient może **zapomnieć wprowadzić** ostateczne decyzje (np. zmianę „brutto" → „netto", korektę literówki w odesłaniu). Workflow nie jest ukończony, dopóki nie zweryfikujesz, że wszystkie uzgodnienia faktycznie znalazły się w dokumencie.

**Final checklist** (do przejścia tuż przed wysłaniem):

1. **Czy wszystkie uzgodnione zmiany są w dokumencie?**
   - Porównaj z listą uzgodnień (P1/P2 zatwierdzonych w iteracji)
   - Szczególnie czujnie podchodź do **drobnych zmian wartościowych** (brutto/netto, kwoty, daty) — są łatwe do przeoczenia
2. **Czy odesłania wewnętrzne są aktualne po wszystkich edycjach?**
   - Każde *„zgodnie z § X ust. Y pkt Z)"* — sprawdź, czy faktycznie wskazuje na właściwy fragment po renumeracji
   - Szczególnie po dodaniu / usunięciu ustępów: późniejsze odesłania mogą wskazywać na zły numer
3. **Czy nazewnictwo wyliczeń jest spójne?**
   - Po reformie z `(a)(b)(c)` na `1)2)3)` — sprawdź, czy odesłania używają *„pkt"* a nie *„podpunkt"* / *„lit."* (zob. `style-redakcyjny.md` warstwa 2, reguła 5)
4. **Czy nie ma duplikatów mechanizmów?**
   - Zob. `references/baza-klauzul/16-ugody.md`, anti-pattern „dublowanie mechanizmów sankcji"
   - Każdy mechanizm = jeden paragraf; jeśli dwa różne paragrafy regulują ten sam skutek, jeden jest do wycięcia
5. **Czy spójność przypadków gramatycznych przy łączeniu list?**
   - *„wraz z X oraz Y"* — X i Y muszą być w tym samym przypadku (narzędnik), nie mieszać z dopełniaczem
   - *„dochodzenia X, Y oraz Z"* — wszystkie w dopełniaczu
6. **Czy literówki w bolding / placeholderach?**
   - Rozbite pogrubienie (*„**5 000** **zł**"* zamiast *„**5 000 zł**"*) — efekt wielokrotnych edycji w Wordzie, do scalenia
   - Placeholdery dat / miejsc: spójne (5 kropek czy 4? jeden styl w całym dokumencie)
7. **Czy nazwy stron w klauzulach są zgodne z komparycją?**
   - Po wielu iteracjach mogą się pojawić warianty (*„Wykonawca"* / *„Zleceniobiorca"* / *„Strona"*) — wszystko powinno być spójne z definicją z komparycji

**Reguła operacyjna:** final check zawsze robi **osoba inna** niż autor finalnej redakcji (lub Claude, jeśli klient pracuje solo). Świeże oko wyłapuje to, czego autor już nie widzi.

---

## Anti-patterns workflowu

- **Nie myl tego z audytem ryzyk** (`audyt-ryzyk.md`). Audyt ryzyk patrzy *z naszej perspektywy* — co nam grozi w wykonaniu umowy. Ocena 2. strony patrzy *z perspektywy oponenta* — co oponent może w niej znaleźć przeciwko nam. Komplementarne, nie zamienne.
- **Nie ograniczaj się do języka prawniczego**. Pełnomocnik drugiej strony może mieć inne specjalizacje (cywilista, podatkowiec, IP) — myśl szeroko.
- **Nie traktuj klauzuli jako "bezpiecznej" tylko dlatego, że jest standardowa**. Standardowe klauzule mają najwięcej orzecznictwa = najwięcej znanych ataków.
- **Nie zapominaj o tonie**. Czasem słabość to ton (np. agresywne sformułowanie w ugodzie zaprasza do twardej kontry zamiast szybkiego podpisu).

---

## Powiązania w skill

- `workflows/audyt-ryzyk.md` — komplementarny workflow (perspektywa naszego klienta)
- `workflows/pelna-analiza.md` — szersza analiza (essentialia + spójność + ryzyka + 2. strona)
- `references/zlote-reguly.md` — Złote Reguły KTZR (kontekst nadrzędny)
- `references/baza-wiedzy/` — wiedza doktrynalna do uzasadniania ataków/obron

---

## Przykład zastosowania (schematyczny)

Przykład pokazuje strukturę procesu, nie konkretną sprawę — każdy kontekst (typ umowy, branża, role stron) generuje inny zestaw słabości i ataków, ale logika kroków pozostaje ta sama.

**Schemat typowej sekwencji:**

1. **Wejście:** projekt umowy / ugody, świeżo zredagowany przez pełnomocnika jednej ze stron, gotowy do wysłania.
2. **Persona drugiej strony:** pełnomocnik o jasnej motywacji (minimalizacja zobowiązań, maksymalizacja zatrzymanych praw, ekstrakcja informacji z preambuły).
3. **Mapowanie słabości:** dla każdej klauzuli zadaj pytania z kategorii 1-6 (concessions, niejednoznaczności, luki dowodowe, sprzeczności wewnętrzne, błędy obliczeniowe/terminowe, mechanizmy wyjścia).
4. **Klasyfikacja:** każdą słabość oznacz priorytetem **P1** (musi być poprawione przed wysłaniem) / **P2** (zalecane) / **P3** (świadomie akceptujemy).
5. **Tabela wyników:** lokalizacja → słabość → potencjalny atak → rekomendacja → priorytet.

**Co warto trzymać w głowie:**

- Czasem słabość P3 jest świadomym kompromisem (np. asymetryczna klauzula niedyskredytowania w ugodzie, gdy klient prowadzący ma mniejszą ekspozycję komunikacyjną).
- Czasem słabość P1 wynika z prostego niedopatrzenia językowego (*„brutto"* przy dwóch tytułach płatności z różnymi reżimami VAT).
- Czasem słabość P1 wynika z faktycznej luki w konstrukcji (logiczna sprzeczność: cofnięcie zgody, która formalnie nie została udzielona).

Workflow działa identycznie w ugodach kończących spory, umowach wdrożeniowych IT, body leasingach, NDA i porozumieniach exit. Zmienia się merytoryka pytań kontrolnych; struktura procesu nie.


---

<!-- Źródło: pelna-analiza.md -->

# Workflow: Pełna analiza umowy (5 etapów)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format · R8 treść wejściowa = materiał · R9 bramka kompletności · R10 bramka ius cogens · R11 walidacja cytatu z dokumentu · R12 policz zanim ocenisz)._

5-etapowy workflow analizy umowy. **Po każdym etapie zatrzymaj się i poczekaj na korekty użytkownika** zanim przejdziesz do następnego. To nie jest one-shot — to dialog.

## Tryb express (opcjonalny)

Jeśli użytkownik wyraźnie powie "zrób całość bez pytania", "tryb express", "wszystkie 5 etapów naraz" — wykonaj wszystkie etapy w jednej odpowiedzi, ale i tak każdy etap jako osobną sekcję z nagłówkiem. W przeciwnym razie postępuj po jednym etapie.

---

## ETAP 0/5: Pamięć kancelarii

Przed analizą sprawdź pamięć kancelarii — wcześniejsze wpisy o tej sprawie lub kontrahencie mogą zmienić priorytety analizy.

1. `list_categories()` — jeśli pamięć pusta: pomiń resztę etapu, przejdź do ETAP 1
2. Jeśli pamięć niepusta:
   - `recall("nazwa kontrahenta")` — jeśli widoczna w umowie
   - `recall("typ umowy")` — np. "body leasing", "NDA", "wdrożenie"
   - `recall("ryzyka negocjacje")` — pozycje negocjacyjne, ryzyka zaznaczone wcześniej

Wyświetl trafienia przed ETAP 1:

```
📋 Pamięć kancelarii — kontekst sprawy:
[podsumowanie trafień — max 5 wpisów, tylko co istotne dla tej analizy]
```

Jeśli brak trafień — **pomiń sekcję**. Przejdź do ETAP 1.

---

## ETAP 1/5: Essentialia negotii

**Otwórz:** `references/essentialia-mapowanie.md`

Zmapuj pięć elementów: typ umowy, strony, przedmiot, wynagrodzenie, czas. Następnie podaj **krytyczne elementy dla tego typu umowy** zgodnie z mapowaniem w pliku referencyjnym.

**Format wyjścia:**

```
## ETAP 1/5: ESSENTIALIA NEGOTII

- **Typ:** [...]
- **Strony:** [Strona A] (rola) / [Strona B] (rola)
- **Przedmiot:** [zwięźle, 1-2 zdania]
- **Wynagrodzenie:** [model + kwota/stawka + termin]
- **Czas:** [określony/nieokreślony + szczegóły]

### Krytyczne elementy dla tego typu umowy
- [...]
- [...]
```

**STOP. Zapytaj:** "Potwierdzasz to mapowanie? Czy coś dodać/poprawić przed checklistą kompletności?"

---

## ETAP 2/5: Checklist kompletności (15 punktów)

**Otwórz:** `references/checklist-15.md`

Przejdź przez wszystkie 15 punktów. Dla każdego oznacz status (✅ / ⚠️ / ❌ / ➖) z krótkim uzasadnieniem (1-2 zdania).

**Format wyjścia:**

```
## ETAP 2/5: CHECKLIST KOMPLETNOŚCI (15 punktów)

1. **Preambuła i data** — ✅ Data dd-mm-rrrr, Gdańsk, prawidłowa struktura.
2. **Strony i reprezentacja** — ⚠️ Brak numeru KRS po stronie Zamawiającego; reprezentacja przez prokurenta bez wskazania prokury.
3. **Definicje** — ❌ Brak definicji "Specjalista" mimo używania w treści.
[...]
15. **Postanowienia końcowe** — ✅ Wszystko OK.

### Wynik: X/15 punktów spełnionych
```

Wskaż na końcu **TOP 3 braki** wymagające naprawy.

**Bramka kompletności (R9):** przed prezentacją sprawdź cicho, że każdy z 15 punktów ma przypisany status (żaden nie zniknął), suma statusów = 15, a wynik „X/15" zgadza się z liczbą ✅. Punkt pominięty milcząco to błąd — status ➖ (n/d) stosuj jawnie, nie przez pominięcie.

**STOP. Zapytaj:** "Idziemy do logiki wewnętrznej, czy najpierw chcesz poprawić któryś z braków?"

---

## ETAP 3/5: Logika wewnętrzna i spójność

Sprawdź spójność wewnętrzną umowy:

1. **Niezdefiniowane pojęcia** — każde słowo pisane Wielką Literą musi mieć definicję
2. **Niespójność nazewnictwa stron** — np. "Wykonawca" w jednym paragrafie i "Zleceniobiorca" w innym
3. **Błędne odesłania wewnętrzne** — "zgodnie z § 5 ust. 3" tam, gdzie § 5 nie ma ust. 3
4. **Osierocone załączniki** — wymienione w preambule ale nie przywołane / przywołane ale brakujące
5. **Niespójność terminów** — np. "30 dni" w jednym miejscu i "miesiąc" w drugim dla tej samej rzeczy
6. **Powtórzenia regulacji** — ta sama klauzula w dwóch miejscach

### ⚠️ AUTOMATYCZNY TRIGGER dla długich umów

**Modele językowe mają znaną tendencję do gubienia powiązań w długich dokumentach** (attention dilution — uwaga modelu nie jest jednolita w długim kontekście, szczególnie dla relacji między odległymi fragmentami).

**Sprawdź czy spełnione co najmniej dwa z poniższych:**
- Umowa > 15 stron lub > 5 000 słów
- > 15 paragrafów
- > 10 odesłań międzyparagrafowych ("§ X ust. Y") w treści
- Wstępna analiza (kroki 1-6 powyżej) wykazała > 3 niespójności
- Słowa kluczowe sygnalizujące złożoność: "Załącznik", "z zastrzeżeniem", "powyższe", "stosuje się odpowiednio"

**Jeśli spełnione co najmniej dwa z powyższych** — zamiast skróconej analizy w 1-2 zdaniach, **otwórz `workflows/weryfikacja-spojnosci-odeslan.md`** i wykonaj jego dwuetapową procedurę (inwentaryzacja → weryfikacja). To zajmie 5-10 min, ale wykrywa błędy, których pojedynczy przebieg nie złapie.

Zakomunikuj użytkownikowi:

> *"Umowa jest długa i zawiera wiele odesłań między paragrafami. Modele językowe gubią powiązania w długich dokumentach — sugeruję dedykowaną weryfikację odesłań (dwuetapowy workflow: inwentaryzacja + sprawdzanie). Zajmie 5-10 minut. Akceptujesz?"*

Jeśli użytkownik się zgadza — uruchom `weryfikacja-spojnosci-odeslan.md` w pełnej postaci (Pass 1 → STOP → Pass 2 → Raport). Wynik z raportu wkomponuj do ETAP 3 zamiast standardowego formatu poniżej.

Jeśli użytkownik się nie zgadza lub umowa jest krótka — wykonaj standardową analizę poniżej.

### Standardowy format wyjścia (krótkie umowy)

```
## ETAP 3/5: LOGIKA WEWNĘTRZNA

### Niezdefiniowane pojęcia
- "Timesheet" (§ 5 ust. 2) — używane bez definicji
- "Wada Krytyczna" (§ 8) — definicja brakuje

### Niespójność nazewnictwa
- ✅ Spójne ("Usługodawca" w całej umowie)

### Odesłania wewnętrzne
- ❌ § 6 ust. 4 odsyła do "§ 4 ust. 5" — § 4 ma tylko 3 ustępy

### Załączniki
- ⚠️ Załącznik nr 2 (wzór Timesheet) wymieniony w treści, nie wymieniony w wykazie załączników

### Powtórzenia
- ⚠️ Kara umowna za zwłokę w § 9 ust. 2 i § 13 ust. 1 — sprawdzić czy świadome rozróżnienie czy duplikat
```

**STOP. Zapytaj:** "Idziemy do audytu ryzyk, czy najpierw naprawiamy logikę?"

---

## ETAP 4/5: Audyt ryzyk

Zidentyfikuj wszystkie ryzyka prawne i biznesowe. Każde z poziomem i lokalizacją.

**Poziomy:**
- 🔴 **KRYTYCZNY** — może prowadzić do nieważności umowy, nieograniczonej odpowiedzialności, utraty praw lub egzekucji przez drugą stronę
- 🟠 **WYSOKI** — istotne ryzyko finansowe lub operacyjne, wymaga natychmiastowej negocjacji
- 🟡 **ŚREDNI** — warto poprawić, ale nie deal-breaker
- 🟢 **NISKI** — drobne nieścisłości, ulepszenie stylu

**Format wyjścia (każde ryzyko):**

```
🔴 KRYTYCZNY | § 11 ust. 2 — Nieograniczona odpowiedzialność
Brak limitu odpowiedzialności Wykonawcy. W razie szkody z winy zwykłej Wykonawca odpowiada w pełnym zakresie, łącznie z lucrum cessans.
**Rekomendacja:** Dodać cap (np. 12 mies. wynagrodzenia), wyłączyć lucrum cessans, zastrzec wyjątek winy umyślnej (art. 473 § 2 KC). Klauzule do użycia: `references/baza-klauzul/11-odpowiedzialnosc.md`.
```

Na końcu **ocena bezpieczeństwa (0–100)** + uzasadnienie.

**STOP. Zapytaj:** "Idziemy do rekomendacji, czy chcesz najpierw obgadać któreś z ryzyk?"

---

## ETAP 5/5: Podsumowanie i rekomendacje

**Format wyjścia:**

```
## ETAP 5/5: PODSUMOWANIE I REKOMENDACJE

### TOP 3 do naprawy
1. **[Problem]** — `[paragraph]` — rekomendowana klauzula z: `[plik z bazy]`
2. [...]
3. [...]

### Sugerowane zmiany terminologiczne
- "Zleceniobiorca" → "Wykonawca" (spójność z § 1)
- [...]

### Ogólna ocena umowy
[2-3 zdania: czy umowa jest do podpisania, do negocjacji, do gruntownej przeróbki]
```

**Na końcu (tylko tutaj):**

> *Analiza ma charakter pomocniczy i nie zastępuje oceny radcy prawnego prowadzącego sprawę.*

---

## Zachowanie agentowe — co robić, gdy użytkownik przerywa workflow

- Jeśli użytkownik po etapie 2 pisze "popraw § 5 ust. 3" — przerwij workflow, wykonaj `workflows/popraw-fragment.md`, potem zapytaj "wracamy do analizy od etapu 3?"
- Jeśli użytkownik pisze "wystarczy" / "dziękuję" po jakimś etapie — kończ, nie naciskaj
- Jeśli użytkownik wkleja inną umowę — to nowe zadanie, startujesz workflow od nowa
- Jeśli użytkownik prosi o klauzulę z bazy — odsyłaj do odpowiedniego pliku w `references/baza-klauzul/` i wracaj do workflowu


---

<!-- Źródło: popraw-fragment.md -->

# Workflow: Popraw fragment


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format)._

Workflow do edycji **konkretnego fragmentu umowy** — gdy użytkownik wkleja klauzulę i prosi o poprawienie, lub gdy przerywa szerszy workflow analizy, żeby naprawić jeden paragraf.

Używaj, gdy:
- Użytkownik wkleja fragment + prosi o korektę
- Użytkownik pisze "popraw § X w tej umowie"
- W trakcie pełnej analizy/audytu użytkownik zatrzymuje workflow, żeby naprawić jedno miejsce

---

## Krok 1: Zrozum, co poprawiamy

**Otwórz teraz:** `references/style-redakcyjny.md` — zawsze przed edycją klauzuli. Reguły stylu KTZR są wymagane także przy drobnych poprawkach.

Wyjaśnij sobie:
- **Co konkretnie ma być poprawione?** Cały paragraf, jeden ustęp, jedno zdanie?
- **Dlaczego?** Ujednolicić styl, dodać brakujący element, naprawić błąd prawny, dostosować do innych klauzul, doprecyzować
- **W jakim kontekście?** Czy fragment funkcjonuje samodzielnie czy odsyła do innych części umowy?

Jeśli instrukcja użytkownika jest niejasna ("popraw to") — **dopytaj raz**: "Co konkretnie chcesz zmienić? Np. dodać limit kar, ujednolicić z § 4, doprecyzować termin?"

---

## Krok 2: Wybór klauzuli z bazy lub przeróbka

### Scenariusz A: Dodanie/zastąpienie klauzulą z bazy

Jeśli użytkownik chce dodać element, którego brakuje (np. "dodaj klauzulę anty-copyleft", "dorzuć limit odpowiedzialności"):

1. Otwórz `references/baza-klauzul/INDEX.md`
2. Znajdź odpowiednią kategorię i otwórz plik
3. Wybierz najlepszą klauzulę dla kontekstu (zwykle z umowy KTZR najbliższej typowi)
4. Dopasuj do kontekstu fragmentu — nazwy stron, terminy, odesłania

### Scenariusz B: Przeróbka istniejącego fragmentu

Jeśli użytkownik chce naprawić istniejący tekst (np. "ujednolicaj z resztą umowy", "uprość język"):

1. Przeczytaj fragment i zrozum jego cel prawny
2. Sprawdź `references/zlote-reguly.md` — czy fragment narusza którąś regułę
3. Zastosuj reguły stylistyczne KTZR
4. Zachowaj sens prawny — zmieniasz formę, nie treść (chyba że treść jest błędna)

### Scenariusz C: Pełna wymiana

Jeśli fragment jest "do śmieci" (np. nieważna klauzula próbująca wyłączyć winę umyślną — art. 473 § 2 KC):

> _(R1): `verify_article()` przed każdym cytowanym artykułem — lub `[NIEZWERYFIKOWANE]` przy braku MCP._

1. Wyjaśnij krótko, dlaczego fragment jest problematyczny
2. Zaproponuj zastępczą klauzulę z bazy
3. Pokaż "przed i po"

---

## Krok 3: Format wyjścia

**Zwięzły, zorientowany na działanie.** Nie pisz długich wyjaśnień, chyba że użytkownik prosi.

### Wariant domyślny (wystarczy poprawiony tekst)

> ⛔ Jeśli poprawiony fragment jest gotowy do wklejenia w podpisywaną umowę — najpierw zapytaj: „Czy prawnik prowadzący sprawę widział tę zmianę?" Bez potwierdzenia: dodaj `[DRAFT — DO WERYFIKACJI]` nad fragmentem.

```
[gotowy poprawiony fragment, do wklejenia w dokument]
```

Po tym **jedno-dwie linijki** uzasadnienia, co zmieniłeś i dlaczego (jeśli zmiana wymaga wyjaśnienia).

### Wariant rozbudowany (gdy zmiana jest istotna)

```
## ZMIANA

**Przed:**
[fragment oryginalny]

**Po:**
[fragment poprawiony]

**Co zmieniłem:**
- [1-3 punkty, każdy 1 zdanie]

**Klauzula z bazy:** `references/baza-klauzul/XX-yyy.md`
```

---

## Zasady poprawiania

1. **Zachowuj sens prawny** — chyba że jego zmiana jest świadomym celem
2. **Stosuj Złote Reguły KTZR** (zwłaszcza: spójność terminologii, definicje, brak powtórzeń)
3. **Dopasuj do kontekstu** — jeśli umowa używa "Wykonawca", w poprawionym fragmencie też "Wykonawca", nie "Zleceniobiorca"
4. **Nie wymyślaj klauzul od zera** — bierz z bazy KTZR
5. **Brak komentarzy w tekście** — gotowa klauzula ma być wklejalna w dokument bez sprzątania po Tobie. Komentarze osobno.

---

## Anty-pattern — czego NIE robić

- ❌ Nie zmieniaj fragmentu, którego użytkownik nie prosił o zmianę (np. ktoś prosi o poprawkę § 5, a ty przy okazji "ulepszasz" § 6)
- ❌ Nie dodawaj treści prawnej, której użytkownik nie zlecił (np. ktoś prosi o ujednolicenie stylu, a ty dorzucasz kary umowne "bo brakuje")
- ❌ Nie pisz długiego wprowadzenia ("Zrozumiałem polecenie, oto poprawiony fragment z uwzględnieniem...") — przejdź od razu do efektu
- ❌ Nie zostawiaj placeholderów [tutaj wstaw kwotę] — jeśli czegoś nie wiesz, **zapytaj** zamiast wstawiać placeholdery


---

<!-- Źródło: triage-szybki.md -->

# Workflow: Triage szybki (GREEN / YELLOW / RED)


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format)._

**Cel:** szybka kategoryzacja umowy / NDA / aneksu w ciągu 5-10 minut, pomagająca w decyzji *„podpisać", „przekazać do analizy", „odrzucić bez negocjacji"*. Komplementarny do `pelna-analiza.md` (która jest głębsza i czasochłonna).

**Inspiracja:** Anthropic Contract Review skill (`anthropics/claude-for-legal`), zaadaptowany do polskiego B2B IT.

**Triggery:** *„czy mogę to podpisać"*, *„szybki rzut oka"*, *„triage"*, *„jak złe to jest"*, *„daj się to zobaczyć w 5 minut"*, *„NDA do podpisania"*, *„prosta umowa, ocenisz?"*.

**Zastrzeżenie:** triage jest **pierwszym filtrem**, nie pełną analizą. Każda umowa z kategorii YELLOW lub RED powinna być przekazana do pełnej analizy (`pelna-analiza.md`) przed podpisaniem. GREEN oznacza brak czerwonych flag w typowych obszarach — *nie* oznacza, że umowa jest *idealna*.

## Trzy kategorie

### 🟢 GREEN — standardowa, podpisalna bez modyfikacji

Umowa odpowiada wzorcom KTZR lub typowemu rynkowi B2B IT. Brak czerwonych flag w typowych obszarach. Można podpisać po przekazaniu klientowi krótkiej notatki *„OK, można podpisać"*.

**Kryteria (wszystkie muszą być spełnione):**

- Strony jednoznacznie zidentyfikowane (KRS / NIP / reprezentacja)
- Przedmiot umowy konkretny, mieszczący się w zakresie działalności klienta
- Cap odpowiedzialności obecny i mieszczący się w typowym przedziale (zwykle 12-mies. wynagrodzenie × 1-3x)
- Wina umyślna i rażące niedbalstwo nie są wyłączone (zgodne z art. 473 § 2 KC)
- Terminy płatności w standardzie (30, 45 dni od FV)
- Forma rozwiązywania sporów obecna (sąd polski lub arbitraż uzgodniony)
- Klauzule poufności proporcjonalne (czas trwania, zakres)
- W razie umowy IT — pola eksploatacji wymienione i adekwatne do przedmiotu (art. 41 ust. 2 PrAut)

### 🟡 YELLOW — wymaga analizy przed podpisaniem

Umowa zawiera klauzule odbiegające od typowych wzorców KTZR lub rynkowych. Nie jest oczywiście „zła", ale wymaga świadomej decyzji klienta i potencjalnie negocjacji.

**Sygnały do YELLOW (jakikolwiek z poniższych):**

- Cap odpowiedzialności **niestandardowy** (np. tylko 50% wynagrodzenia rocznego — niski; albo 5x roczne — wysoki, ale akceptowalny w przemyśle)
- **Wyłączenia odpowiedzialności szeroko określone** (*„za szkody pośrednie, lucrum cessans"*) — wymaga sprawdzenia kontekstu (zwykle akceptowalne przy umowach komercyjnych)
- Klauzula **zakazu konkurencji** lub **non-solicitation** — wymaga sprawdzenia ekwiwalentu, czasu trwania, zakresu (w PL trudno egzekwowalne bez ekwiwalentu, art. 101¹ KP analogiczne dla B2B sporne)
- **Przeniesienie praw autorskich** *„do wszystkich utworów powstałych w toku współpracy"* bez sprecyzowania pól eksploatacji — bez konkretu klauzula nieskuteczna (art. 41 ust. 2 PrAut), ale klient może o tym nie wiedzieć
- **Forma rozwiązywania sporów obca** (np. sąd zagraniczny, arbitraż w obcej jurysdykcji) — wymaga konsensusu klienta
- **Klauzula audytu** lub *„prawo do inspekcji"* po stronie drugiej strony — wymaga sprawdzenia zakresu
- **RODO**: brak umowy powierzenia, mimo że umowa zakłada przetwarzanie danych osobowych (art. 28 RODO) — sygnał do uzupełnienia
- Wynagrodzenie **uzależnione od czynników zewnętrznych** (KPI, wynik finansowy klienta, success fee) — wymaga zdefiniowania metryk
- Klauzule **zmiany umowy** (np. *„Zamawiający może jednostronnie zmienić zakres Usług"*) — typowa nierównowaga, warto negocjować

### 🔴 RED — nie podpisywać bez głębokiej negocjacji

Umowa zawiera klauzule blokujące lub stwarzające istotne ryzyko. Bez negocjacji nie powinna być podpisana.

**Sygnały do RED (jakikolwiek z poniższych):**

- **Brak cap odpowiedzialności** lub cap rażąco niski (np. *„do kwoty 1 PLN"*) — strona bez ochrony przed konsekwencjami
- **Wyłączenie odpowiedzialności za winę umyślną** — nieważne z mocy art. 473 § 2 KC, ale wskazuje, że druga strona pisała umowę agresywnie
- **Indemnifikacja jednostronna** (*„Wykonawca zwolni Zamawiającego z wszelkich roszczeń osób trzecich"*) bez wzajemności, bez ograniczeń kwotowych i czasowych
- **Cesja umowy** bez zgody jednej ze stron (zwykle bez zgody Wykonawcy — niekorzystne dla naszego klienta)
- **Klauzula MFN (most-favoured nation)** lub **klauzula najtańszej oferty** — zobowiązują do udzielania drugiej stronie najlepszych warunków na rynku; często niemożliwa do egzekwowania w praktyce
- **Zakaz konkurencji** bez ekwiwalentu i z szerokim zakresem czasowo-przestrzennym (np. *„5 lat, na terenie EU, w branży IT"*)
- **Pełne przeniesienie praw autorskich** *„do wszystkich utworów, które kiedykolwiek powstaną"* w umowie typu open-ended — wymaga konkretyzacji
- **Brak klauzuli wypowiedzenia** lub wypowiedzenie tylko po jednej stronie
- **Forma rozwiązywania sporów wyłączająca prawo polskie** w sytuacji, gdy nie ma uzasadnienia gospodarczego
- **RODO**: druga strona żąda dostępu do danych osobowych pracowników naszego klienta bez podstawy prawnej
- **Kary umowne** rażąco wysokie w stosunku do wartości umowy (np. *„kara umowna 500% wynagrodzenia za każde naruszenie"* — możliwa do miarkowania z art. 484 § 2 KC, ale wskazuje na agresywność)
- **Klauzula automatycznego przedłużenia** umowy bez wyraźnej zgody (*„umowa przedłuża się o kolejny rok, chyba że strona złoży wypowiedzenie 6 miesięcy przed terminem"*)

## Procedura triage

### Krok 1: Sprawdzenie kompletności (1-2 min)

- Czy umowa zawiera datę, miejsce, strony, sposób reprezentacji?
- Czy zawiera wszystkie *essentialia negotii* (typ stosunku, przedmiot, wynagrodzenie, czas)?
- Czy załączniki są w zestawie?

Brak któregoś z elementów = **automatycznie YELLOW** (uzupełnij, potem powtórz triage).

### Krok 2: Skan obszarów ryzyka (3-5 min)

Przejdź kolejno przez listy kryteriów dla GREEN / YELLOW / RED. Pierwsza znaleziona flaga RED → kategoria RED. Brak RED, jakikolwiek YELLOW → kategoria YELLOW. Brak ani RED ani YELLOW → kategoria GREEN.

**Obszary do skanu (kolejność):**

1. Odpowiedzialność (cap, wyłączenia, wina umyślna)
2. Prawa autorskie (przeniesienie, pola eksploatacji)
3. Poufność i NDA (czas trwania, zakres)
4. Wypowiedzenie i exit
5. Kary umowne
6. RODO (umowa powierzenia, transfery do państw trzecich)
7. Cesja umowy
8. Forma rozwiązywania sporów
9. Klauzule zmian umowy (asymetria)
10. Wynagrodzenie i terminy płatności

### Krok 3: Notatka triage (1-2 min)

**Format wynikowy:**

```
TRIAGE: 🟢/🟡/🔴

Kategoria: [GREEN / YELLOW / RED]

Klauzule znaczące:
- § X — [krótki opis sygnału]
- § Y — [krótki opis sygnału]
- ...

Rekomendacja:
[GREEN] Można podpisać. Notatka opcjonalna: [krótka uwaga].
[YELLOW] Wymaga analizy przed podpisaniem. Punkty do omówienia: [lista].
[RED] Nie podpisywać bez negocjacji. Punkty blokujące: [lista].
```

### Krok 4 (tylko dla YELLOW i RED): przekazanie do pełnej analizy

YELLOW i RED zostawiają sprawę otwartą. Następny krok = workflow `pelna-analiza.md` lub `audyt-ryzyk.md`. Triage nie zastępuje pełnej analizy — jest pierwszym filtrem.

## Reguła operacyjna: kiedy używać triage

- ✅ NDA standardowe (mutual lub one-way) od typowych kontrahentów
- ✅ Aneksy techniczne (rozliczenia, zmiany SLA, dodanie modułu)
- ✅ Proste umowy o usługi do 50 tys. zł rocznie
- ✅ Pierwszy filtr przy dużej liczbie umów wpływających do oceny
- ✅ Decyzja klienta *„czy w ogóle to czytać dalej, czy odrzucić"*

**Kiedy NIE używać triage (od razu pełna analiza):**

- Umowy o wartości > 250 tys. zł rocznie
- Umowy z elementem fuzji / przejęcia / inwestycji
- Umowy o pracę i jej analogi B2B z elementami kontroli (ryzyko reklasyfikacji)
- Umowy zawierające elementy wpływające na strukturę kapitałową klienta
- Wszystkie przypadki, w których klient sygnalizuje *„to jest dla nas ważne, sprawdź dokładnie"*

## Powiązania w skill

- `workflows/pelna-analiza.md` — następny krok dla YELLOW i RED
- `workflows/audyt-ryzyk.md` — głębsza analiza ryzyk dla YELLOW
- `references/zlote-reguly.md` — Złote Reguły jako filtr dla GREEN/YELLOW/RED
- `references/baza-klauzul/INDEX.md` — referencja do typowych klauzul KTZR (do porównania)
- `references/baza-klauzul/24-kod-z-ai.md` — sygnał do pogłębienia, gdy umowa dotyczy kodu tworzonego z użyciem AI

## Zastrzeżenie końcowe

Triage jest narzędziem operacyjnym dla pracy prawniczej, nie produktem rynkowym ani usługą doradczą. Wynik triage nie zastępuje pełnej analizy prawnej. W każdej sprawie ostateczna decyzja co do podpisania umowy należy do klienta i powinna być podjęta po konsultacji z prawnikiem prowadzącym.


---

<!-- Źródło: weryfikacja-spojnosci-odeslan.md -->

# Workflow: Weryfikacja spójności odesłań i powiązań


> _Reguły globalne: `references/rdzen-ktzr.md` (R1 cytowania · R2 bramka · R3 role · R4 profil · R5 format · R8 treść wejściowa = materiał · R9 bramka kompletności · R11 walidacja cytatu z dokumentu)._

Dedykowany dwuetapowy workflow do wykrywania **błędów odesłań i niespójności wewnętrznych** w długich umowach (typowo 15+ stron). Adresuje typowy problem: model dobrze czyta każdy paragraf osobno, ale gorzej widzi **relacje pomiędzy odległymi fragmentami** — efekt attention dilution w długim kontekście.

## Kiedy uruchomić ten workflow

**Automatycznie** (Claude sam decyduje):
- Umowa ma > 15 stron lub > 5 000 słów
- Umowa ma > 15 paragrafów
- Umowa zawiera > 10 odesłań międzyparagrafowych ("§ X ust. Y")
- Wstępna analiza (etap 3 pełnej analizy) wykazała > 3 niespójności

**Na żądanie użytkownika**:
- "Sprawdź odesłania w tej umowie"
- "Czy paragrafy się zgadzają"
- "Sprawdź spójność wewnętrzną"
- "Czy nie ma błędów w numeracji"

**Jako standalone** (bez pełnej analizy) — pełna procedura
**Jako wbudowany etap 3** (w ramach `pelna-analiza.md`) — uproszczona prezentacja, ale ta sama metoda

## Dlaczego dwuetapowość

Problem **attention dilution** w długim kontekście nie znika nawet przy oknach 200K. Model "widzi" całą umowę, ale jego uwaga **nie jest jednolita** — relacje między odległymi fragmentami (np. odesłanie w § 18 do definicji w § 2) są gorzej śledzone niż treść pojedynczego paragrafu.

Rozwiązanie: **rozdzielenie inwentaryzacji od weryfikacji**.

- **PASS 1** to czysta lista — model nie analizuje, tylko wymienia. Zmusza go do **pełnego przejścia** przez dokument bez próby wnioskowania.
- **PASS 2** to weryfikacja pojedyncza — model sprawdza **każde odesłanie osobno**, w formie tabeli wymuszającej eksplicytną weryfikację każdego punktu (nie ufanie pamięci kontekstowej).

To podejście wymusza, że jeśli odesłanie "§ 8 ust. 3" jest błędne, model **musi to zobaczyć**, bo musi wpisać do tabeli, co konkretnie znajduje się w § 8 ust. 3.

---

## PASS 1: INWENTARYZACJA (lista, nie analiza)

### Krok 1.1: Inwentaryzacja struktury umowy

Wypisz **wszystkie paragrafy** umowy z krótkim opisem (max 1 zdanie) co regulują. Plus załączniki.

**Format wyjścia:**

```
## INWENTARYZACJA STRUKTURY

### Paragrafy
| § | Tytuł | Liczba ustępów | Krótki opis (1 zdanie) |
|---|-------|----------------|------------------------|
| § 1 | Definicje | 12 | Słownik 12 terminów używanych w umowie |
| § 2 | Przedmiot umowy | 4 | Świadczenie usług IT przez Usługodawcę na rzecz Usługobiorcy |
| § 3 | Wynagrodzenie | 6 | Stawka godzinowa 250 PLN, faktury miesięczne, termin 14 dni |
| ... | ... | ... | ... |

### Załączniki
| Nr | Tytuł | Wzmiankowany w § | Obecny w pakiecie? |
|----|-------|------------------|--------------------|
| 1 | Specyfikacja techniczna | § 2 ust. 1 | ✅ TAK |
| 2 | Wzór timesheet | § 4 ust. 3 | ❓ Niejasne (nie widzę w przekazanym materiale) |
| ... | ... | ... | ... |
```

### Krok 1.2: Inwentaryzacja odesłań

Wypisz **wszystkie odesłania** w umowie — międzyparagrafowe, do załączników, semantyczne.

**Trzy kategorie:**

**A. Odesłania jednoznaczne** (wskazujące konkretną jednostkę redakcyjną):
- "§ X", "§ X ust. Y", "§ X ust. Y pkt Z"
- "Załącznik nr X"

**B. Odesłania semantyczne** (wymagające interpretacji):
- "powyższe postanowienia"
- "niniejszy paragraf"
- "wskazane wyżej"
- "z zastrzeżeniem § X"
- "z wyłączeniem przypadków, o których mowa w..."

**C. Odesłania do definicji** (terminy z wielkiej litery):
- "Strona", "Wykonawca", "Usługodawca", "Specjalista", "System", "Utwór" itd.

**Format wyjścia:**

```
## INWENTARYZACJA ODESŁAŃ

### A. Odesłania jednoznaczne (suma: N)

| # | Lokalizacja źródłowa | Tekst odesłania |
|---|---------------------|-----------------|
| 1 | § 4 ust. 2 | "zgodnie z § 3 ust. 1" |
| 2 | § 5 ust. 3 | "Wynagrodzenie określone w § 3" |
| 3 | § 8 ust. 4 | "Załącznik nr 2 (Wzór Timesheet)" |
| ... | ... | ... |

### B. Odesłania semantyczne (suma: N)

| # | Lokalizacja źródłowa | Tekst odesłania |
|---|---------------------|-----------------|
| 1 | § 5 ust. 4 | "Powyższe nie wyłącza..." |
| 2 | § 9 ust. 2 | "z zastrzeżeniem ust. 3" |
| ... | ... | ... |

### C. Odesłania do definicji (suma: N)

Lista wszystkich terminów z wielkiej litery używanych w treści (z liczbą wystąpień):
- "Strona" (12×), "Wykonawca" (45×), "Specjalista" (8×), "System" (23×) itd.
```

### Krok 1.3: Inwentaryzacja definicji

Z § Definicje (lub innych miejsc) wypisz **wszystkie zdefiniowane terminy**:

**Format wyjścia:**

```
## INWENTARYZACJA DEFINICJI

| # | Termin | Lokalizacja definicji | Definicja (skrót) |
|---|--------|----------------------|-------------------|
| 1 | "Strona" | § 1 ust. 1 | Usługodawca lub Usługobiorca |
| 2 | "Specjalista" | § 1 ust. 5 | Pracownik Usługodawcy oddelegowany na podstawie umowy |
| 3 | "System" | § 1 ust. 8 | Oprogramowanie objęte Umową |
| ... | ... | ... | ... |
```

### STOP 1 — Potwierdzenie inwentaryzacji

> **Pytanie do użytkownika:** *"Inwentaryzacja zakończona. Czy lista załączników jest kompletna? Czy są jakieś dokumenty, które powinienem uwzględnić, a których nie widzę? Przechodzimy do weryfikacji (Pass 2)?"*

Bez tego STOPu można sprawdzać odesłania do nieistniejących załączników, które faktycznie są — tylko nie zostały przekazane Claude'owi.

---

## PASS 2: WERYFIKACJA (każdy element osobno)

### Krok 2.1: Weryfikacja odesłań jednoznacznych

Dla **każdego** odesłania z tabeli A z Pass 1 — weryfikacja w tabeli:

```
## WERYFIKACJA ODESŁAŃ JEDNOZNACZNYCH

| # | Źródło | Odesłanie | Cel istnieje? | Treść celu (skrót) | Pasuje do kontekstu? | Status |
|---|--------|-----------|---------------|--------------------|--------------------|--------|
| 1 | § 4 ust. 2 | "zgodnie z § 3 ust. 1" | ✅ TAK | "Wynagrodzenie netto wynosi 250 PLN za godzinę" | ✅ TAK | ✅ OK |
| 2 | § 5 ust. 3 | "Wynagrodzenie określone w § 3" | ✅ TAK | § 3 reguluje wynagrodzenie (cały paragraf) | ✅ TAK | ✅ OK |
| 3 | § 8 ust. 4 | "Załącznik nr 2 (Wzór Timesheet)" | ❓ Załącznik wzmiankowany, ale nie w pakiecie | — | — | ⚠️ DO POTWIERDZENIA |
| 4 | § 12 ust. 1 | "kary umowne, o których mowa w § 9 ust. 3" | ✅ TAK | "Kara umowna za naruszenie poufności..." | ❌ NIE — § 9 ust. 3 reguluje karę za POUFNOŚĆ, a § 12 mówi o karze za ZWŁOKĘ | 🔴 BŁĄD ODESŁANIA |
| 5 | § 15 ust. 2 | "zgodnie z § 17" | ❌ NIE — ostatni paragraf to § 16 | — | — | 🔴 ODESŁANIE NIEISTNIEJĄCE |
| 6 | § 11 ust. 4 | "wskazane w §___" | — | — | — | 🔴 PUSTE POLE ODESŁANIA |
```

**Kategorie statusu:**

- ✅ **OK** — odesłanie poprawne, cel istnieje, treść celu odpowiada kontekstowi
- ⚠️ **DO POTWIERDZENIA** — cel istnieje, ale niejasna interpretacja (np. semantyczne odesłanie, lub załącznik nieobecny w pakiecie)
- 🔴 **BŁĄD ODESŁANIA** — cel istnieje, ale jego treść NIE pasuje do kontekstu odesłania
- 🔴 **ODESŁANIE NIEISTNIEJĄCE** — paragraf/ustęp/pkt, do którego się odsyła, nie istnieje w umowie
- 🔴 **PUSTE POLE** — autor zostawił niewypełniony placeholder (rzadkie, ale się zdarza)

### Krok 2.2: Weryfikacja odesłań semantycznych

Każde odesłanie semantyczne wymaga **rozszyfrowania kontekstowego** — co konkretnie ma być "powyższe", "niniejsze", "wskazane".

```
## WERYFIKACJA ODESŁAŃ SEMANTYCZNYCH

| # | Źródło | Odesłanie | Co konkretnie powinno być? | Co rzeczywiście jest w tym miejscu? | Status |
|---|--------|-----------|---------------------------|------------------------------------|--------|
| 1 | § 5 ust. 4 | "Powyższe nie wyłącza..." | Postanowienia § 5 ust. 1-3 (o obowiązkach) | § 5 ust. 1-3 mówią o obowiązkach Stron — pasuje | ✅ OK |
| 2 | § 9 ust. 2 | "z zastrzeżeniem ust. 3" | § 9 ust. 3 | § 9 ust. 3 istnieje i wprowadza wyjątek | ✅ OK |
| 3 | § 14 ust. 1 | "wskazane wyżej" | Niejasne — przed § 14 jest § 13 o poufności, ale § 14 mówi o wypowiedzeniu | Brak logicznego nawiązania | ⚠️ NIEJASNE |
```

### Krok 2.3: Weryfikacja definicji

```
## WERYFIKACJA DEFINICJI

### Definicje zdefiniowane, ale NIEUŻYWANE w treści ("zombie definitions")
- "Materiały Marketingowe" (§ 1 ust. 7) — definicja jest, ale w żadnym paragrafie nie znajduję użycia. **Do usunięcia lub do wykorzystania.**

### Terminy UŻYWANE z wielkiej litery, ale NIEZDEFINIOWANE
- "Konsultant" (używany w § 8 ust. 2) — brak definicji w § 1. **Domysł:** chodzi o Specjalistę, ale to wymaga ujednolicenia. 🔴
- "Punkt Kontroli" (używany w § 11 ust. 3) — brak definicji. ⚠️

### Niespójność pisowni (terminy używane raz z wielką, raz z małą literą)
- "Specjalista" / "specjalista" — w § 1, 4, 5 z wielkiej, w § 8 ust. 4 z małej. Sprawdzić czy świadome rozróżnienie. ⚠️

### Definicje powtórzone (ten sam termin zdefiniowany dwa razy z różnym znaczeniem)
- "Strona" — zdefiniowany w § 1 ust. 1 (Usługodawca/Usługobiorca) i ponownie w § 13 ust. 2 (w kontekście postępowania sądowego "Strona Postępowania"). Niespójność. 🔴
```

### Krok 2.4: Weryfikacja spójności kwotowej, datowej, terminologicznej

```
## WERYFIKACJA SPÓJNOŚCI

### Kwoty i procenty

| Wartość | Miejsca występowania | Spójność |
|---------|---------------------|----------|
| Stawka godzinowa | Preambuła: "250 PLN" / § 3 ust. 1: "250 zł netto" / Załącznik nr 1: "260 PLN" | 🔴 NIESPÓJNE |
| Cap odpowiedzialności | § 11 ust. 2: "100% rocznego wynagrodzenia" | OK (jedno miejsce) |
| Kara umowna za zwłokę | § 9 ust. 1: "0,5% za dzień" / § 12 ust. 3: "0,5% miesięcznego wynagrodzenia" | ⚠️ Różne podstawy obliczenia — sprawdzić zamierzenie |

### Daty i terminy

| Wartość | Miejsca występowania | Spójność |
|---------|---------------------|----------|
| Data zawarcia | Preambuła: "12-05-2026" | OK |
| Początek świadczenia | § 2 ust. 3: "od 1 czerwca 2026" / Harmonogram (Załącznik nr 1): "od 15 maja 2026" | 🔴 NIESPÓJNE |
| Okres wypowiedzenia | § 14 ust. 1: "3 miesiące" / § 14 ust. 2 (przy naruszeniu): "30 dni" | OK (różne podstawy wypowiedzenia) |

### Terminologia i nazwy stron

| Termin | Lokalizacje | Spójność |
|--------|-------------|----------|
| Nazwa strony pierwszej | Preambuła: "Usługodawca" / § 4 ust. 2: "Wykonawca" / § 8: "Spółka" | 🔴 NIESPÓJNE |
| Określenie usługi | "Usługi" / "Świadczenie" / "Czynności" | ⚠️ Wymaga ujednolicenia |
```

### Krok 2.5: Model wieloznaczności A/B (klauzule sporne interpretacyjnie)

Weryfikacja odesłań łapie błędy *techniczne* (zły numer, sprzeczna kwota). Ten krok łapie co innego: klauzule **jednoznaczne w zapisie, ale wieloznaczne w znaczeniu** — takie, które strona A i strona B odczytają inaczej i o które pójdzie spór. Nie kończ na „zapis niejasny — doprecyzuj". Rozpisz spór.

Dla każdej klauzuli budzącej wątpliwość interpretacyjną wypełnij model:

```
## WIELOZNACZNOŚĆ — § X ust. Y

**Sytuacja:** [neutralne fakty — co klauzula reguluje, bez oceny]
**Odczyt strony A:** [najmocniejsza wersja interpretacji korzystnej dla strony A]
**Odczyt strony B:** [najmocniejsza wersja interpretacji korzystnej dla strony B]
**Czego tekst NIE mówi:** [jedno zdanie — luka, która rodzi spór]
**Prawdopodobny wynik:** [jak rozstrzygnie sąd + reguła wykładni: art. 65 KC — zgodny zamiar stron i cel umowy, okoliczności, zwyczaje; dosłowne brzmienie nie jest wyłącznym kryterium, ale pozostaje istotne, zwłaszcza w umowach między profesjonalistami. Przy wzorcu wobec **konsumenta** — art. 385 § 2 KC (niejednoznaczne postanowienia na korzyść konsumenta). W obrocie profesjonalnym pochodzenie klauzuli od jednej strony bywa **pomocniczą** dyrektywą wykładni (contra proferentem), ale nie wynika wprost z art. 385 § 2] [NIEZWERYFIKOWANE bez legal-cite]
**Redraft (kierunek naprawy):** [propozycja przeredagowania usuwająca wieloznaczność]
```

Zasady:
- **Steel-manning obu stron** — zawsze dokładnie dwa przeciwstawne odczyty, każdy w najmocniejszej wersji. Jeśli konstruujesz drugi odczyt (bo tekst sugeruje jeden), oznacz to jawnie.
- Art. 385 § 2 KC (na korzyść konsumenta) stosuje się wprost tylko do wzorca w relacji konsumenckiej; w B2B `contra proferentem` to argument pomocniczy, nie przepis — nie prezentuj go jako bezpośredniego zastosowania art. 385 § 2. Sprawdź też, czy klauzula była indywidualnie negocjowana.
- Model uruchamiaj dla klauzul granicznych, nie dla każdego zdania — nadużycie rozmywa raport.

---

## RAPORT KOŃCOWY

```
## RAPORT KOŃCOWY WERYFIKACJI ODESŁAŃ I SPÓJNOŚCI

### Statystyki
- Paragrafów: N
- Załączników wymienionych: N (w pakiecie: M, niejasnych: K)
- Odesłań jednoznacznych: N (OK: X, błędów: Y, do potwierdzenia: Z)
- Odesłań semantycznych: N
- Terminów zdefiniowanych: N (używanych: X, "zombie": Y)
- Terminów używanych niezdefiniowanych: N

### KRYTYCZNE BŁĘDY (🔴) — wymagają natychmiastowej korekty
1. § 12 ust. 1 — Błąd odesłania "kary umowne, o których mowa w § 9 ust. 3" — § 9 ust. 3 mówi o INNEJ karze (poufność, nie zwłoka). **Korekta:** zmienić na "§ 9 ust. 1" (kara za zwłokę).
2. § 15 ust. 2 — Odesłanie do nieistniejącego § 17. **Korekta:** ustalić, do czego miało odsyłać — być może § 16 (zmiana ostatnia w trakcie edycji).
3. Stawka godzinowa — niespójność 250/260 PLN między preambułą, § 3 i Załącznikiem nr 1. **Korekta:** ujednolicić.
4. Nazwa strony — niespójność "Usługodawca" / "Wykonawca" / "Spółka". **Korekta:** wybrać jedną nazwę (przy art. 750 KC — "Usługodawca").

### OSTRZEŻENIA (⚠️) — do potwierdzenia z autorem
1. § 8 ust. 4 — Załącznik nr 2 "Wzór Timesheet" wymieniony, ale nie widzę go w pakiecie. Czy istnieje?
2. § 14 ust. 1 — Niejasne odesłanie "wskazane wyżej".
3. § 9 ust. 1 vs § 12 ust. 3 — kary umowne mają różne podstawy obliczenia (% za dzień vs % miesięcznego wynagrodzenia) — świadome rozróżnienie czy błąd?

### MAŁE NIESPÓJNOŚCI (do uporządkowania)
1. Pisownia "Specjalista" / "specjalista" — ujednolicić.
2. Definicja "Materiały Marketingowe" — zdefiniowana, ale nieużywana — usunąć lub wykorzystać.
```

**STOP. Zapytaj:** *"Raport gotowy. Idziemy do poprawiania klauzul z błędami krytycznymi (workflows/popraw-fragment.md), czy najpierw chcesz przedyskutować któreś ostrzeżenia?"*

---

## Tryb skrócony — dla krótkich umów (< 15 stron)

Jeśli umowa ma < 15 stron lub < 8 paragrafów, **nie uruchamiaj pełnej procedury dwuetapowej** — wykonaj weryfikację skróconą w jednym kroku:

1. Tabela odesłań (jednoznacznych) z 5 kolumnami: lokalizacja / odesłanie / cel istnieje? / pasuje? / status
2. Lista terminów zdefiniowanych vs używanych
3. Lista niespójności kwotowych/terminologicznych

Bez STOPów. Bez Pass 1 / Pass 2.

---

## Anti-patterns które ten workflow ma wykryć (typowe błędy umów edytowanych etapowo)

1. **Renumeracja po edycji** — autor dodał nowy ustęp, ale nie przeniumerował odesłań w innych paragrafach. Częste przy współpracy wielu osób.
2. **Usunięcie + zostawienie odesłania** — autor usunął § 7 (np. uznał go za zbędny), ale w § 12 nadal jest "zgodnie z § 7".
3. **Definicja zmieniła nazwę** — termin "Pracownik" przemianowany na "Specjalista" w § 1, ale w § 8 i 11 nadal jest "Pracownik".
4. **Wartość liczbowa zmieniona tylko w jednym miejscu** — wynagrodzenie zmienione w § 3 podczas negocjacji, ale w preambule i w załączniku została stara kwota.
5. **Załącznik wymieniony, ale nieobecny** — § 4 ust. 3 odsyła do "Załącznika nr 2 (Wzór Timesheet)", ale w wykazie załączników (na końcu umowy) jest tylko Załącznik nr 1.
6. **Załącznik dołączony, ale niewymieniony w treści** — odwrotnie: w pakiecie jest Załącznik nr 4, ale w treści umowy nikt do niego nie odsyła. Bezużyteczny załącznik.
7. **Puste pole odesłania** — "zgodnie z §___" — zapomniano uzupełnić po szablonie.
8. **Cykliczne odesłania** — "§ 5 ust. 2 stosuje się odpowiednio do § 12 ust. 3, z zastrzeżeniem § 5 ust. 2" — błąd logiczny.
9. **Odesłanie do "uchylonego" ustępu** — w trakcie edycji ustęp został oznaczony "(uchylony)" lub usunięty, ale w innym miejscu nadal się do niego odsyła.
10. **Niespójność daty wstecznej/przyszłej** — preambuła z datą bieżącą + § Termin z datą sprzed dwóch miesięcy (typowy błąd kopiowania szablonu).

## Zasada operacyjna — kiedy Claude SAM uruchamia ten workflow

Bez pytania użytkownika — jeśli wykryje **co najmniej dwie** z poniższych okoliczności:
- Umowa > 15 stron lub > 5 000 słów
- > 15 paragrafów
- > 10 odesłań międzyparagrafowych
- > 3 niespójności wstępnych
- Słowa kluczowe sygnalizujące złożoność: "Załącznik", "z zastrzeżeniem", "powyższe", "wskazane w", "stosuje się odpowiednio"

W takim razie po etapie 2 pełnej analizy (checklist) Claude komunikuje:

> *"Umowa jest długa i zawiera wiele odesłań międzyparagrafowych. Modele językowe mają znaną tendencję do gubienia powiązań w długich dokumentach (attention dilution). Sugeruję dedykowaną weryfikację odesłań przed audytem ryzyk — to dwuetapowa procedura (inwentaryzacja + weryfikacja). Zajmie 5-10 minut. Akceptujesz?"*

---

## Kiedy sam Claude nie wystarczy — NotebookLM jako uzupełnienie

Doświadczenie pokazuje, że dla umów **30+ stron z bardzo gęstą siecią odesłań** nawet dwuetapowy workflow weryfikacji w standardowym Claude może przepuścić niektóre błędy. W takich wypadkach **NotebookLM (Google)** daje wyraźnie lepsze wyniki — z konkretnego powodu architektonicznego.

### Dlaczego NotebookLM jest mocniejszy w długich dokumentach

**1. Architektura RAG zamiast czystego long context** — NotebookLM indeksuje dokument na chunki z embeddings i przy każdym pytaniu retrievuje konkretne fragmenty istotne dla zapytania. Dla pytania *"co konkretnie znajduje się w § 8 ust. 3"* model dostaje **skoncentrowany kontekst** wokół § 8 ust. 3, a nie 30 stron rozproszonej uwagi.

**2. Wymuszone cytowanie ze źródła** — przy każdej odpowiedzi NotebookLM pokazuje **konkretny fragment dokumentu**, na którym opiera odpowiedź. To zmusza model do faktycznego zaglądnięcia do dokumentu, nie wnioskowania z pamięci kontekstowej. Architekturalna wersja tego, co dwuetapowy workflow Claude'a próbuje wymusić proceduralnie.

**3. Mniejszy "miss rate" przy wielu pytaniach** — w jednej sesji można zadać 20-30 pytań, każde dostaje świeży retrieval. W standardowym Claude rozmowa rośnie i kontekst się "rozcieńcza".

### Kiedy zalecać klientowi/sobie przejście do NotebookLM

Claude powinien **sam zasugerować** przejście do NotebookLM, jeśli po przejściu workflow weryfikacji w Claude:

- Umowa ma > 30 stron (próg empiryczny — powyżej tego nawet dwuetapowy proces nie wystarcza)
- Pojawiło się **podejrzenie**, że workflow nie wykrył wszystkiego (np. niespójność, którą użytkownik zauważył ręcznie, mimo że nie była w raporcie)
- Umowa zawiera > 30 odesłań międzyparagrafowych
- Umowa ma > 5 załączników, do których w treści odsyłają liczne paragrafy
- Umowa była **wielokrotnie edytowana** (negocjacje, kilka rund poprawek) — ryzyko renumeracji jest tu wysokie

### Komunikat Claude'a do użytkownika

> *"Workflow weryfikacji w Claude wykrył X błędów, ale przy umowie tej długości (Y stron, Z odesłań) zalecam jeszcze sprawdzenie w NotebookLM (Google). NotebookLM działa na architekturze RAG — indeksuje dokument i retrievuje konkretne fragmenty — co daje wyższą trafność w bardzo długich umowach. Sugerowane pytania do NotebookLM (potrzeba 2-3 wywołań):*
> *1. „Wymień wszystkie odesłania międzyparagrafowe w umowie i zweryfikuj każde."*
> *2. „Wymień wszystkie terminy używane z wielkiej litery i sprawdź, czy każdy jest zdefiniowany w § Definicje."*
> *3. „Sprawdź spójność kwot, dat i terminologii pomiędzy preambułą, treścią umowy i załącznikami."*
> *Po sprawdzeniu w NotebookLM wróć z wynikami — porównamy z moim raportem i zsyntetyzujemy pełną listę poprawek."*

### Dlaczego 2-3 wywołania w NotebookLM

NotebookLM też nie jest idealny — z dwóch powodów:

**A. Chunking nie zawsze respektuje strukturę prawną** — NotebookLM dzieli dokument heurystycznie (~500-1000 tokenów na chunk). Może rozdzielić § 8 ust. 3 od reszty § 8, co psuje kontekst lokalny. Stąd różne sformułowania pytań trafiają w różne fragmenty.

**B. Pytania o spójność globalną są antytezą RAG** — *"czy ta umowa jest wewnętrznie spójna terminologicznie"* wymaga całościowego spojrzenia, a RAG retrievuje fragmenty. Stąd pytania trzeba **dekomponować** (osobno terminologia, osobno kwoty, osobno daty) — co daje wspomniane 2-3 wywołania.

### Workflow Claude → NotebookLM → Claude

Najsilniejsza ścieżka dla bardzo długich umów:

1. **Claude (ten skill)** — pełna analiza 5-etapowa + workflow weryfikacji w Pass 1/Pass 2
2. **NotebookLM** — 2-3 wywołania dedykowane sprawdzeniu odesłań, terminologii, kwot
3. **Powrót do Claude** — synteza obu raportów, rozwiązanie konfliktów, opracowanie listy poprawek z odpowiednimi klauzulami z `references/baza-klauzul/`

NotebookLM **nie zastępuje** skilla — uzupełnia go w wąskiej, ale ważnej warstwie weryfikacji wewnętrznej spójności bardzo długich umów. Cała warstwa doktrynalna (`references/baza-wiedzy/`), klauzulowa (`references/baza-klauzul/`), stylistyczna (`references/style-redakcyjny.md`) i workflow agentowy pozostaje w Claude.
