# Instalacja skilla /analiza-rozumowania v3.0

Ten dokument zawiera przepis na instalację zależności wymaganych przez skill. Instalacja jest świadomie zaprojektowana tak, aby minimalna ścieżka działała natychmiast bez żadnych zewnętrznych modeli, a ścieżka z pełnymi backendami (HerBERT + spaCy) była opcjonalna.

## Zależności obowiązkowe

Skill wymaga zawsze dwóch pakietów Pythona: NumPy i SciPy.

```bash
pip install --break-system-packages -q numpy scipy
```

Dla generatora raportu DOCX potrzebna jest biblioteka Node.js `docx`:

```bash
npm install -g docx
```

Po tych dwóch komendach **minimalna ścieżka skilla** działa w pełni z zerową dodatkową konfiguracją:
- embeddingi przez deterministyczny char-n-gram MD5 (64-wymiarowe),
- lematyzacja przez naive_stemmer (czysto Python+regex, 146 polskich sufiksów, 108 wyjątków).

## Zależności opcjonalne — HerBERT dla jakości embeddingów

Jeśli chcesz użyć HerBERT jako backend embeddingów (zalecane dla jakości analizy na realnych tekstach prawnych), zainstaluj dodatkowo transformers i torch.

```bash
pip install --break-system-packages -q torch transformers
```

Przy pierwszym uruchomieniu skilla model HerBERT (`allegro/herbert-base-cased`, ~450 MB) zostanie pobrany z HuggingFace i zcache'owany lokalnie.

## Zależności opcjonalne — spaCy dla lematyzacji (NOWOŚĆ v3.0)

Jeśli chcesz zastąpić naive_stemmer prawdziwą lematyzacją lingwistyczną, zainstaluj spaCy wraz z polskim modelem `pl_core_news_sm` (~50 MB).

```bash
pip install --break-system-packages -q spacy
python3 -m spacy download pl_core_news_sm
```

**Dlaczego pl_core_news_sm a nie pl_core_news_lg?** Model `sm` (50 MB) zawiera lematyzator, tagger POS i NER. Większe modele (`md` = 250 MB, `lg` = 500 MB) dokładają głównie word embeddings, których skill NIE potrzebuje, bo embeddingi robi HerBERT w osobnym pipeline'ie. Jakość lematyzacji jest identyczna.

**Wpływ na determinizm:** zmiana backendu lematyzatora (spacy ↔ naive_stemmer) zmienia `algorithm_fingerprint`. To jest POPRAWNE — logicznie algorytm klasyfikacji jest inny. Jeden użytkownik z konsekwentną konfiguracją zawsze dostaje ten sam fingerprint.

## Weryfikacja instalacji

Sprawdź, że wszystkie moduły skilla przechodzą self-testy:

```bash
cd /mnt/skills/user/analiza-rozumowania/lib

python3 hash_utils.py
python3 embed_text.py
python3 segment_text.py
python3 lemmatize_text.py      # NOWE v3.0 — sprawdza dostępność spaCy
python3 classify_segment.py    # v3.0 — sprawdza sliding window + force_override
```

Każdy test powinien zakończyć się komunikatem `SELF-TEST ZAKOŃCZONY POMYŚLNIE`.

## Walidacja leksykonu (NOWE w v3.0)

Leksykon ma wbudowany harness walidacyjny — 209 test fixtures (179 pozytywnych + 30 negatywnych) wbudowanych bezpośrednio w plik `leksykon.json`. Możesz je uruchomić po każdej modyfikacji leksykonu:

```bash
python3 /mnt/skills/user/analiza-rozumowania/lib/classify_segment.py validate
```

Oczekiwany wynik w świeżej instalacji:
```
Testy ogółem: 209 (179 pos + 30 neg)
Niepowodzenia: 0 (0 false neg + 0 false pos)
Pokrycie: 100.00%
```

## Szybki test end-to-end

```bash
python3 /mnt/skills/user/analiza-rozumowania/lib/run_pipeline.py \
  --text "Jeżeli X, to Y. Przepis szczególny ma pierwszeństwo przed regulacją ogólną. Wniosek należy złożyć w terminie 14 dni." \
  --output /tmp/test_result.json \
  --pretty

node /mnt/skills/user/analiza-rozumowania/lib/generate_report.js \
  /tmp/test_result.json \
  /tmp/test_raport.docx
```

Pierwsze polecenie powinno wyprodukować JSON z czterema poziomami hashów (input, algorithm, output, per-segment) oraz polami `lemmatizer_backend` i `lemmatizer_id` w sekcji meta. Drugie polecenie powinno wyprodukować DOCX z sekcją „Interpretacja wartości F³ w kontekście kategorii (v3.0)" dla segmentu z kategorią COLLIS.

## Weryfikacja determinizmu

Aby potwierdzić, że skill jest deterministyczny:

```bash
TEXT="Jeżeli X, to Y. Przepis szczególny ma pierwszeństwo."

python3 /mnt/skills/user/analiza-rozumowania/lib/run_pipeline.py \
  --text "$TEXT" --output /tmp/r1.json

python3 /mnt/skills/user/analiza-rozumowania/lib/run_pipeline.py \
  --text "$TEXT" --output /tmp/r2.json

H1=$(python3 -c "import json; print(json.load(open('/tmp/r1.json'))['meta']['output_hash'])")
H2=$(python3 -c "import json; print(json.load(open('/tmp/r2.json'))['meta']['output_hash'])")

[ "$H1" = "$H2" ] && echo "Determinizm potwierdzony: $H1" || echo "NIEZGODNOŚĆ!"
```

Wynik powinien być `Determinizm potwierdzony: <64-znakowy hash>`.
