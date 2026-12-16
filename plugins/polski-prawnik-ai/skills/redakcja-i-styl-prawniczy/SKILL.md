---
name: redakcja-i-styl-prawniczy
description: >-
  Redakcja polskich tekstów prawniczych (umów, pism procesowych, opinii prawnych, wezwań, regulaminów)
  oraz usuwanie 30 wzorców stylu AI (humanizer-polish MIT + styl redakcyjny KTZR Apache-2.0).
  Czyści manieryzmy modeli językowych (kontrasty „nie X, lecz Y”, napuszone słowa „kluczowy/istotny”,
  trójki wyliczeniowe, nadmiar myślników, kalki z angielskiego „w oparciu o / adresować”), zachowując
  nienaruszone przepisy prawa, kwoty, daty, modalności („może” vs „jest obowiązany”), negacje i role stron.
---

# Redakcja Prawnicza i Usuwanie Naleciałości Stylu AI

Polskie teksty generowane przez modele językowe zdradzają charakterystyczną manierę: brzmią jak tłumaczenie z angielskiego, nadużywają konstrukcji *„nie X, lecz Y”*, myślników, wyliczeń trójkowych i napuszonych przymiotników (*„kluczowy”*, *„fundamentalny”*). W tekstach prawniczych dochodzi drugie ryzyko: nieostrożne „wygładzenie” zdania może zmienić normę uprawniającą (*„może”*) w zobowiązującą (*„jest obowiązany”*) albo koniunkcję (*„i”*) w alternatywę (*„lub”*).

Moduł łączy:
- **Humanizer PL** (`empios/humanizer-polish`, MIT — deterministyczne metryki + 30 wzorców AI + Sekcja G ochrony tekstu prawnego)
- **Styl Redakcyjny i Antywzorce Językowe KTZR** (`apiotrowski-afk/commercial-legal-pl`, Apache-2.0)

---

## 1. Żelazna Ochrona Treści Prawnej (Sekcja G — Nadrzędna nad Stylistyką!)

Podczas redakcji jakiegokolwiek pisma procesowego, opinii lub umowy **NIE WOLNO** zmienić:
1. **Modalności deontycznej:** *„może”*, *„jest uprawniony”*, *„ma prawo”* $\neq$ *„powinien”*, *„jest obowiązany”*, *„zobowiązuje się”*.
2. **Spójników logicznych:** *„i”* / *„oraz”* (koniunkcja), *„lub”* (alternatywa nierozłączna), *„albo”* (alternatywa rozłączna).
3. **Kwantyfikatorów i zakresów wyliczeń:** *„w szczególności”* (katalog otwarty) vs *„wyłącznie”* (katalog zamknięty).
4. **Ról stron i pojęć zdefiniowanych Wielką Literą:** nie zastępuj zdefiniowanego terminu synonimem (np. jeśli w umowie zdefiniowano *„Specjalistę”*, nie pisz w kolejnym ustępie *„Konsultant”* dla urozmaicenia stylu!).
5. **Liczb, dat, kwot, sygnatur akt i oznaczeń jednostek redakcyjnych przepisów** (`art. 471 KC`, `§ 3 ust. 2 pkt 1`).

---

## 2. Procedura Redakcji ze Skryptami Pomiarowymi (`scripts/`)

1. **Zmierz tekst przed redakcją:**
   Uruchom skrypt [scripts/metryki_pl.py](./scripts/metryki_pl.py) (obsługuje `.txt`, `.md`, `.docx`):
   ```bash
   python scripts/metryki_pl.py sciezka_do_pliku.md
   ```
   Skrypt oblicza zmienność długości zdań i akapitów, zagęszczenie łączników, powtarzalność i wykrywa frazy z listy wzorców AI na 1000 słów.
2. **Przeprowadź redakcję według 30 wzorców i standardu KTZR:**
   - Pełny katalog 30 wzorców AI w polszczyźnie i Sekcji G: [references/wzorce-ai-humanizer-pelny.md](./references/wzorce-ai-humanizer-pelny.md)
   - Reguły redakcyjne umów i pism KTZR (typografia: cudzysłowy `„polskie”`, spójna terminologia, unikanie zbędnej łaciny w klauzulach i nieostrego słowa *„niezwłocznie”* bez górnego limitu dni): [references/style-redakcyjny-ktzr.md](./references/style-redakcyjny-ktzr.md)
   - Antywzorce językowe w umowach: [references/antywzorce-jezykowe-ktzr.md](./references/antywzorce-jezykowe-ktzr.md)
3. **Porównaj wersję przed i po redakcji (kontrola nienaruszalności faktów i liczb):**
   Uruchom skrypt [scripts/porownaj_wersje.py](./scripts/porownaj_wersje.py):
   ```bash
   python scripts/porownaj_wersje.py przed.md po.md
   ```
   Skrypt automatycznie alarmuje, jeśli w trakcie redakcji zniknęła jakakolwiek liczba, data, sygnatura lub oznaczenie artykułu!
4. **Wyeksportuj gotowe pismo lub umowę do kancelaryjnego pliku Word (`.docx`):**
   Uruchom [scripts/eksport_docx.py](./scripts/eksport_docx.py) (format A4, marginesy 2,5 cm, justowanie, granatowe nagłówki `#1F4E79`, tabele i numeracja stron w stopce):
   ```bash
   python scripts/eksport_docx.py --input pismo.md --output pismo.docx --naglowek "PROJEKT — DO WERYFIKACJI"
   ```

---

## 3. Najważniejsze Kalki i Maniery AI do Usunięcia w Polszczyźnie Prawniczej

| Maniera AI / Kalka | Jak pisać po polsku (styl prawniczy) |
|---|---|
| *„w oparciu o art. 471 KC”* | *„na podstawie art. 471 KC”* |
| *„zaadresować ryzyko / problem”* | *„uregulować kwestię”*, *„usunąć ryzyko”*, *„odnieść się do zarzutu”* |
| *„To nie tylko X, ale przede wszystkim Y”* | Podaj wprost twierdzenie bez teatralnego kontrastu |
| *„Warto podkreślić / Należy zauważyć, że...”* | Usuń rozbiegówkę — zacznij zdanie od samego faktu lub normy |
| *„kluczowy”, „fundamentalny”, „niezwykle istotny”* | Wskaż konkretny skutek prawny (np. *„pod rygorem nieważności”*, *„powoduje wygaśnięcie”*) |
| *„w przypadku gdy”* / *„w sytuacji kiedy”* | W umowach KTZR: *„W przypadku...”* (+ rzeczownik); w pismach: *„Jeżeli...”* / *„Gdy...”* |
| *„niezwłocznie”* (bez terminu końcowego) | *„niezwłocznie, nie później jednak niż w terminie X Dni Roboczych”* |
