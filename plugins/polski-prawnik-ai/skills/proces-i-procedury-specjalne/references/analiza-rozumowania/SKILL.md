---
name: analiza-rozumowania
description: "Skill v3.0 do analizy struktury logicznej i argumentacyjnej polskich tekstów prawnych. Identyfikuje typy wnioskowań (implikacja, implikacja obalalna, sylogizm, analogia, a fortiori, a contrario, dyrektywa instrumentalna, obowiązek/uprawnienie/zakaz deontyczny, definicja legalna, presumpcja, logika temporalna, reguły kolizyjne lex specialis, epistemika dowodowa, klauzule ocenne). Używa silnika GTMØ (Φ⁹ = F³ × K⁶) do deterministycznego pomiaru D, S, E oraz K⁶ na realnych embeddingach. Lematyzator dual-backend (spacy + naive_stemmer fallback) dla robust matching. Wszystkie wyniki są opatrzone SHA-256 fingerprintem. Triggeruje się na komendy /analiza-rozumowania lub frazy: 'przeanalizuj rozumowanie', 'sprawdź argumentację', 'zbadaj strukturę logiczną', 'zidentyfikuj typ wnioskowania', 'czy to jest analogia', 'wnioskowanie prawnicze'. NIE triggeruje się na analizę merytoryczną treści umów (użyj /analiza-umow), porównanie dokumentów (użyj /porownanie-tresci), ani na szukanie orzeczeń (użyj /szukaj-orzeczen)."
---

# Skill: /analiza-rozumowania (v3.0)

## 1. Cel i zakres

Skill wykonuje kompleksową analizę struktury argumentacyjnej polskich tekstów prawnych. Dla każdego segmentu (zdania, punktu, paragrafu) rozpoznaje typ operacji logicznej lub prawniczej, mierzy jej „zdrowie" w przestrzeni fazowej GTMØ i flaguje potencjalne luki argumentacyjne.

Skill w wersji **3.0** rozpoznaje 26 kategorii wnioskowań prawniczych:

- **Rachunek zdań (KRZ):** implikacja materialna (→), implikacja obalalna (→ᵈ), koniunkcja (∧), alternatywa nierozłączna (∨) i rozłączna (⊻), negacja logiczna (¬), równoważność (↔).
- **Sylogistyka (SYL):** zdania kategoryczne — ogólne twierdzące (∀), ogólne przeczące (∀¬), szczegółowe twierdzące (∃), szczegółowe przeczące (∃¬).
- **Wnioskowania prawnicze (PRA):** argumentum a simile (≈), a maiori ad minus (≫), a minori ad maius (≪), a contrario (¬≈), dyrektywa instrumentalna (⊢).
- **Logika deontyczna (NORM):** obowiązek (O), uprawnienie-permisja (P), zakaz-prohibicja (F).
- **Struktury normatywne:** definicja legalna stipulatywna (≔), presumpcja prawna (δ).
- **NOWE w v3.0 — Logika specjalistyczna:** logika temporalna (T), reguły kolizyjne lex specialis/posterior (⚔), epistemika dowodowa (E_d), klauzule ocenne norm otwartych (⟨α⟩).
- **Implikatury konwersacyjne (IMPL_CONV):** segmenty bez sygnałów leksykonowych, potencjalnie niosące treść nie wprost.

## 2. Kiedy używać tego skilla

Używaj skilla, gdy użytkownik:

1. Zawiera w wiadomości komendę `/analiza-rozumowania` z tekstem lub plikiem do analizy.
2. Prosi o analizę struktury argumentacyjnej, identyfikację typu wnioskowania, rozbiór logiczny lub sprawdzenie poprawności rozumowania w tekście prawnym.
3. Używa fraz: „przeanalizuj rozumowanie", „sprawdź argumentację", „zbadaj strukturę logiczną", „zidentyfikuj typ wnioskowania", „czy to jest analogia?", „wnioskowanie prawnicze".
4. Wrzuca fragment orzeczenia sądowego, uzasadnienie wyroku, tekst ustawy lub komentarz prawniczy i pyta o jego strukturę logiczną.

## 3. Kiedy NIE używać tego skilla

Jeśli użytkownik chce analizę merytoryczną treści umów (ryzyka, klauzule, kompletność), użyj zamiast tego `/analiza-umow`. Jeśli chodzi o porównanie dwóch lub więcej dokumentów pod kątem podobieństw i różnic, użyj `/porownanie-tresci`. Jeśli zadaniem jest wyszukiwanie orzeczeń sądowych, użyj `/szukaj-orzeczen`. Jeśli użytkownik pyta o ogólną poprawę stylistyczną czy gramatyczną tekstu, użyj `/popraw-tresc`.

## 4. Architektura pipeline'u v3.0

Skill jest zbudowany jako pipeline składający się z ośmiu kolejnych etapów, a każdy etap jest realizowany przez osobny moduł Pythona lub Node.js wywoływany bezpośrednio z powłoki Bash. Przy każdym uruchomieniu skilla wykonujesz realne obliczenia na realnych embeddingach — nie ma ścieżek omijających ani syntetycznych danych.

Pipeline wygląda tak: tekst wejściowy trafia najpierw do kanonicznej normalizacji, potem zostaje rozbity na segmenty argumentacyjne. Dla każdego segmentu wyliczane są realne embeddingi tokenów — HerBERT warstwa 6 (768-wymiarowe) jeśli dostępne, w przeciwnym wypadku deterministyczne char-n-gram MD5. Następnie obliczana jest pełna przestrzeń fazowa Φ⁹ = F³ × K⁶ zgodnie ze specyfikacją GTMØ v10.0. Adaptacyjne progi bramki wyznaczane są z rozkładu F³, bramka kategoryzuje każdy segment jako PASS, NIEROZSTRZYGALNY, ENTYM_SUSPECTED lub IMPL_SUSPECTED. Klasyfikator leksykonowy v3.0 (signal-first z sliding-window matching i force_override) przypisuje kategorię wnioskowania oraz gate_explanation. Na koniec każdy segment oraz całe wyjście jest opatrzone SHA-256 fingerprintem, a generator DOCX produkuje raport.

**Nowości w v3.0:**
- **Lematyzator dual-backend** (`lemmatize_text.py`) — spaCy + `pl_core_news_sm` jako preferowany backend (50MB model), `naive_stemmer` (zero zależności, deterministyczny) jako fallback.
- **Nowy schemat sygnałów** — `anchors` + `token_distance` zastępują zachłanne regexy `[^.!?]{1,300}`. Sygnał trafia, gdy wszystkie kotwice pojawiają się w oknie N tokenów. Eliminuje fałszywe alarmy w długich zdaniach wielokrotnie złożonych.
- **force_override** — sygnały oznaczone tą flagą (np. DEF_LEGAL) wygrywają niezależnie od wag głosowania. Eliminuje konflikty priorytetu.
- **gate_hints** — klasyfikator przekazuje do bramki informacje „expect_low_S" (COLLIS) lub „expect_high_E" (AXIO_GEN), wzbogacając interpretację wartości F³ bez modyfikowania samej decyzji bramki.
- **Cztery nowe kategorie** — TEMPORAL (logika temporalna), COLLIS (reguły kolizyjne), EPIS (epistemika dowodowa), AXIO_GEN (klauzule ocenne). Każda z 3-5 sygnałami.
- **Lexicon validation harness** — `python3 classify_segment.py validate` przechodzi przez 209 test fixtures (179 pozytywnych + 30 negatywnych), potwierdza 100% pokrycia.

## 5. Wywołanie skilla — krok po kroku

Gdy użytkownik uruchomi ten skill, wykonaj poniższą sekwencję. Ścieżka bazowa to `/mnt/skills/user/analiza-rozumowania/lib`.

### Krok 5.1 — Pobranie tekstu do analizy

Jeśli użytkownik wkleił tekst, zapisz go do pliku `/tmp/analiza_input.txt`. Jeśli przesłał plik (.txt/.docx/.pdf), wyodrębnij jego treść tekstową odpowiednim narzędziem i zapisz do tego samego pliku.

### Krok 5.2 — Uruchomienie pipeline'u Python

```bash
python3 /mnt/skills/user/analiza-rozumowania/lib/run_pipeline.py \
  --file /tmp/analiza_input.txt \
  --output /tmp/analiza_result.json \
  --force-backend char_ngram \
  --pretty
```

**KRYTYCZNE — flaga `--force-backend char_ngram` jest obowiązkowa.** Bez niej pipeline auto-wykrywa backend przez żądanie sieciowe do HuggingFace przy każdym uruchomieniu. Jeśli dostępność sieci jest niestabilna, backend może się przełączyć między `char_ngram_md5` a `herbert_layer6`, co powoduje zupełnie różne embeddingi, inne D/S/E i inną klasyfikację. Wymuszenie `char_ngram` gwarantuje deterministyczność niezależnie od środowiska sieciowego.

Środowiska i zalecane flagi:
- **Claude.ai** (bash_tool): zawsze `--force-backend char_ngram`
- **Claude Code z dostępem do HuggingFace**: możliwe `--force-backend herbert` — ale TYLKO jeśli model jest lokalnie zcache'owany i środowisko jest stabilne; zmiana środowiska (np. rebuild Docker) zrywa deterministyczność między sesjami
- **Testowanie porównawcze**: przekaż tę samą flagę w obydwu uruchomieniach

Opcjonalnie dodaj `--domain civil|criminal|administrative|constitutional`, jeśli użytkownik podał domenę prawną. Dodaj `--verbose`, żeby zobaczyć postęp.

### Krok 5.3 — Generowanie raportu DOCX

```bash
node /mnt/skills/user/analiza-rozumowania/lib/generate_report.js \
  /tmp/analiza_result.json \
  /mnt/user-data/outputs/analiza_rozumowania_raport.docx
```

### Krok 5.4 — Prezentacja wyniku użytkownikowi

Użyj narzędzia `present_files` ze ścieżką `/mnt/user-data/outputs/analiza_rozumowania_raport.docx`, a następnie podsumuj kluczowe wyniki: liczbę segmentów, rozkład typów wnioskowań, najważniejsze luki argumentacyjne, backend lematyzatora (`lemmatizer_backend` w meta), oraz potwierdź wszystkie trzy hashe SHA-256.

## 6. Gwarancje deterministyczności — kluczowe dla audytu

Ten skill produkuje bit-identyczne wyniki dla tego samego tekstu wejściowego przy każdym uruchomieniu, **pod warunkiem zachowania poniższych niezmienników**. Cztery poziomy hashów SHA-256 pozwalają to zweryfikować.

**Niezmienniki deterministyczności:**
1. Ta sama wersja kodu (SKILL.md, wszystkie skrypty lib/)
2. Te same stałe GTMØ (WEIERSTRASS_*, JULIA_C_PARAMS, progi bramki)
3. Ten sam backend embeddingów (`--force-backend char_ngram` lub `--force-backend herbert`) — wymuszony flagą, nie auto-wykrywany
4. W przypadku `herbert_layer6`: ta sama wersja PyTorch, ta sama wersja modelu HerBERT, ten sam typ urządzenia (CPU vs GPU)

**Input hash** to SHA-256 kanonicznie znormalizowanego tekstu (CRLF/CR → LF, strip). Ten sam tekst napisany na różnych systemach daje ten sam input hash.

**Algorithm fingerprint** to SHA-256 słownika stałych GTMØ wraz z wersją pipeline'u ORAZ metadanymi lematyzatora (`lemmatizer_fingerprint`). Zmiana dowolnej stałej, wersji klasyfikatora, lub backendu lematyzatora natychmiast zmienia fingerprint. **UWAGA v3.0:** zmiana backendu lematyzatora (spacy ↔ naive_stemmer) zmienia algorithm_fingerprint — bo logicznie algorytm klasyfikacji jest inny. Dwa uruchomienia na tym samym systemie z tym samym zestawem zależności dają ten sam fingerprint.

**Output hash** to SHA-256 wyniku analitycznego — pól wpływających na klasyfikację, z wyłączeniem:
- pól hashowych samych w sobie (input_hash, algorithm_fingerprint, output_hash, segment_hash)
- pól niedeterministycznych środowiskowo: timestamp_utc, elapsed_sec, environment
- **lemmatizer_backend i lemmatizer_id** — lematyzator v3.0 jest zarejestrowany w architecture i algorithm_fingerprint, ale nie jest jeszcze podpięty do klasyfikatora; wliczanie go do output_hash tworzyłoby fałszywe alarmy "nieterminizmu" przy zmianie dostępności spaCy; wróci do output_hash gdy v3.1 podepnie lemmatizer do klasyfikacji

Zgodność output_hash między uruchomieniami to dowód pełnej powtarzalności **wyników klasyfikacji** — D/S/E, gate, reasoning_type, signals.

**Per-segment hashes** — każdy segment ma własny SHA-256, który pozwala zweryfikować integralność pojedynczych wyników bez konieczności ponownego uruchamiania całego pipeline'u.

## 7. Interpretacja wyników GTMØ — klucz do czytania raportu

W raporcie DOCX każdy segment dostaje pełny wektor Φ⁹ = F³ × K⁶. Oto jak rozumieć te wartości.

**D (Determinacja)** mierzy kohezję klastra embeddingów — jak blisko siebie leżą wektory tokenów w przestrzeni 768-wymiarowej. Wysokie D (powyżej 0.7) oznacza semantycznie jednorodny segment. Niskie D (poniżej 0.5) wskazuje na heterogeniczność.

**S (Stabilność)** mierzy stabilność średniego wektora segmentu. Niskie S uruchamia flagę ENTYM_SUSPECTED — segment może zawierać ukrytą przesłankę. **NOWE w v3.0:** jeśli klasyfikator rozpozna kategorię COLLIS (reguła kolizyjna), dostarcza gate_hint `expect_low_S=True` — niska S jest SPODZIEWANĄ właściwością kategorii, nie anomalią. Raport pokaże to explicite.

**E (Entropia)** mierzy rozrzucenie embeddingów. Wysokie E uruchamia flagę IMPL_SUSPECTED. **NOWE w v3.0:** dla kategorii AXIO_GEN (klauzule ocenne) klasyfikator dostarcza `expect_high_E=True` — rozmyta semantyka jest właściwością kategorii, nie implikaturą.

**K⁶ (kąty Julii)** to sześć kątów formalnych opisujących kierunek ucieczki punktów z zbioru Julii. Kąty θ są polarne (0 do π), φ są azymutalne (0 do 2π). K⁶ nie wpływa bezpośrednio na klasyfikację (bramka operuje tylko na F³), ale niesie informację o „orientacji dynamicznej" segmentu.

## 8. Przykładowe komendy do testu

Krótki tekst z implikacją, analogią i a contrario:

```bash
python3 /mnt/skills/user/analiza-rozumowania/lib/run_pipeline.py \
  --text "Jeżeli osoba fizyczna zawiera umowę sprzedaży nieruchomości, to umowa musi być zawarta w formie aktu notarialnego. Reguły stosuje się odpowiednio do umowy zamiany. Wyłącznie w przypadku zachowania formy umowa jest ważna." \
  --output /tmp/test.json \
  --force-backend char_ngram
```

Test wykorzystujący nowe kategorie v3.0:

```bash
python3 /mnt/skills/user/analiza-rozumowania/lib/run_pipeline.py \
  --text "Przepis szczególny ma pierwszeństwo przed regulacją ogólną. Postanowienie sprzeczne z zasadami współżycia społecznego jest nieważne. Wniosek należy złożyć w terminie 14 dni. Z akt sprawy wynika, że termin został zachowany." \
  --output /tmp/test_v3.json --pretty \
  --force-backend char_ngram
```

Walidacja leksykonu na testach fixture:

```bash
python3 /mnt/skills/user/analiza-rozumowania/lib/classify_segment.py validate \
  /mnt/skills/user/analiza-rozumowania/lib/leksykon.json
```

## 9. Ograniczenia i znane wyzwania

Pierwsze ograniczenie dotyczy małych dokumentów. Progi adaptacyjne wyznaczane są z rozkładu D, S, E, a przy mniej niż 6 segmentach percentyle 10/15/85 są statystycznie niestabilne. Safety floors (ABS_D_MIN=0.40, ABS_S_MIN=0.30) łagodzą ten problem, ale nie eliminują go całkowicie.

Drugie ograniczenie dotyczy rekonstrukcji struktury przesłanka → wniosek. Skill używa prostych wzorców regex do ekstrakcji poprzednika i następnika implikacji. Wszystkie rekonstrukcje są w raporcie oznaczone jako [REKONSTRUKCJA] i wymagają weryfikacji przez eksperta.

Trzecie ograniczenie — bez modelu spaCy (fallback do naive_stemmer) lematyzacja jest mniej precyzyjna. Naive stemmer jest stemmerem, nie lematyzatorem — zdejmuje końcówki mechanicznie, co czasem popełnia błędy (np. „stosować" → „stos" zbiega się z rdzeniem od „stos papierów"). Dla matchingu wzorców jest to akceptowalne, ale dla jakości rekomenduję zainstalowanie spaCy.

Czwarte ograniczenie — `token_distance` operuje na tokenach whitespace-split. Wielowyrazowe wyrażenia semantycznie jednolite (np. „sąd najwyższy") zajmują 2 tokeny, co może wpływać na wyniki. Rozwiązanie w planach v3.1.

## 10. Pliki skilla

W katalogu `/mnt/skills/user/analiza-rozumowania` znajdują się:

- `SKILL.md` — ten plik, instrukcje dla Claude'a.
- `INSTALL.md` — instrukcje instalacji zależności (NOWE: spaCy opcjonalnie).
- `lib/gtmo_pure_dse.py` — kanoniczna implementacja GTMØ Φ⁹ w wersji v10.0 (NIETKNIĘTA).
- `lib/hash_utils.py` — narzędzia SHA-256 dla deterministyczności (NIETKNIĘTE).
- `lib/embed_text.py` — realne embeddingi (HerBERT lub char-n-gram MD5) (NIETKNIĘTE).
- `lib/segment_text.py` — segmenter polskiego tekstu prawnego (NIETKNIĘTE).
- `lib/lemmatize_text.py` — **NOWE v3.0** — lematyzator dual-backend (spacy + naive_stemmer).
- `lib/leksykon.json` — leksykon **v3.0**: 109 sygnałów w 26 kategoriach, 209 test fixtures.
- `lib/classify_segment.py` — klasyfikator **v3.0** z sliding-window, force_override, gate_hints.
- `lib/run_pipeline.py` — orkiestrator **v11.0** (pipeline) / GTMØ v10.0 (rdzeń).
- `lib/generate_report.js` — generator raportu DOCX z sekcją gate_explanation (NOWE v3.0).

Każdy plik Pythona ma własny `if __name__ == "__main__":` self-test oraz (dla `classify_segment.py`) dodatkowy tryb `validate` przeprowadzający 209 testów na leksykonie.
