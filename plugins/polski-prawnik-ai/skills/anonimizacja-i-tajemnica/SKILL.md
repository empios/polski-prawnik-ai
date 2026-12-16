---
name: anonimizacja-i-tajemnica
description: >-
  Lokalna anonimizacja i odwracalna pseudonimizacja polskich dokumentów prawnych (umów, pism procesowych,
  akt sprawy, protokołów, e-maili) w celu ochrony tajemnicy zawodowej radcy prawnego / adwokata oraz RODO.
  Wykrywa i maskuje PESEL (z kontrolą sumy), NIP, REGON, KRS, IBAN/NRB, Księgi Wieczyste, sygnatury akt
  sądowych i komorniczych, dowody osobiste, telefony, e-maile, adresy oraz polskie imiona i nazwiska
  tokenami [KATEGORIA_N], a po wygenerowaniu odpowiedzi przywraca oryginalne dane lokalnie.
---

# Anonimizacja, Pseudonimizacja Odwracalna i Ochrona Tajemnicy Zawodowej

Praca z modelami AI na aktach klienta wymaga ochrony tajemnicy zawodowej (art. 3 ust. 3 ustawy o radcach prawnych / art. 6 Prawa o adwokaturze) oraz zgodności z RODO. Moduł łączy rozwiązania z projektów **polanon** (MIT — 7 przypadków gramatycznych polskich imion i nazwisk bez modelu ML), **anon-legal-pl** (Apache-2.0), **cenzor** (MIT), **niewidka** (MIT) oraz **prawnik-mcp** (MIT).

---

## 1. Szybka Pseudonimizacja Odwracalna z Odmianą Przez Przypadki (100% Offline)

Skrypt [scripts/anonimizuj_dokument.py](./scripts/anonimizuj_dokument.py) działa całkowicie lokalnie (domyślnie na silniku **`polanon`**, który obsługuje fleksję wszystkich 7 przypadków polskich imion i nazwisk typu `<OSOBA_1:dopełniacz>`, z automatycznym trybem zapasowym stdlib bez zależności) i obsługuje pliki `.txt`, `.md` oraz `.docx`.

### Krok 1: Zanonimizuj dokument przed analizą
```bash
python scripts/anonimizuj_dokument.py anonimizuj \
  --input dokument_klienta.docx \
  --output dokument_zanonimizowany.md \
  --map mapa_podmian.json
```
- **Ważne:** Plik `mapa_podmian.json` przechowuje powiązanie `[OSOBA_1] -> Jan Kowalski`, `[PESEL_1] -> ...` wyłącznie na dysku lokalnym. **NIGDY nie odczytuj pliku `mapa_podmian.json` do kontekstu rozmowy**, jeśli celem jest zachowanie tajemnicy przed modelem chmurowym — pracuj wyłącznie na pliku `dokument_zanonimizowany.md` i używaj tokenów `[OSOBA_1]`, `[PESEL_1]`, `[SPOLKA_1]` w generowanym piśmie.

### Krok 2: Przywróć oryginalne dane w gotowym piśmie (`deanonimizuj`)
Gdy pismo lub umowa z tokenami (`[OSOBA_1]`, `[PESEL_1]`, `[IBAN_1]`) jest gotowa, wywołaj skrypt lokalnie, aby podstawić prawdziwe dane bez wczytywania wyniku z powrotem do czatu:
```bash
python scripts/anonimizuj_dokument.py deanonimizuj \
  --input projekt_pisma_z_tokenami.md \
  --output projekt_pisma_finalny.md \
  --map mapa_podmian.json
```

---

## 2. Wykrywane Kategorie i Walidatory Sum Kontrolnych

Skrypt `anonimizuj_dokument.py` weryfikuje matematyczne sumy kontrolne przed podmianą, unikając fałszywych trafień na datach lub kwotach:
1. **`[PESEL_N]`** — 11 cyfr ze sprawdzeniem sumy wagowej `1-3-7-9-1-3-7-9-1-3`.
2. **`[NIP_N]`** — 10 cyfr (z kreskami lub bez) ze sprawdzeniem sumy wagowej modulo 11.
3. **`[IBAN_N]`** — 26 cyfr polskiego NRB lub kod `PL...` ze sprawdzeniem modulo 97.
4. **`[KW_N]`** — numery Ksiąg Wieczystych w formacie `XXXX/NNNNNNNN/C`.
5. **`[KRS_N]`** — 10-cyfrowe numery KRS.
6. **`[SYGNATURA_N]`** — sygnatury sądowe i komornicze (np. `I C 1234/24`, `II AKa 56/25`, `KM 890/24`).
7. **`[DOWOD_N]`** — serie i numery dowodów osobistych (`AAA 123456`).
8. **`[EMAIL_N]`** i **`[TELEFON_N]`** — adresy poczty elektronicznej i numery telefonów.
9. **`[ADRES_N]`** — ulice, aleje, numery lokali i kody pocztowe.
10. **`[OSOBA_N]`** — polskie imiona i nazwiska rozpoznawane na bazie słownika GUS ([scripts/imiona_gus.txt](./scripts/imiona_gus.txt)).

---

## 3. Zaawansowany Pipeline Presidio + spaCy + OCR (`anonimizuj_presidio.py`)

Dla akt zeskanowanych (PDF bez warstwy tekstowej) oraz głębokiego rozpoznawania kontekstowego NER w języku polskim dostępny jest pełny skrypt z `apiotrowski-afk/anon-legal-pl`:
- Skrypt główny: [scripts/anonimizuj_presidio.py](./scripts/anonimizuj_presidio.py)
- Moduł OCR (Tesseract `pol` + korekcja orientacji OSD): [scripts/ocr.py](./scripts/ocr.py)
- Skaner wycieków PII w repozytorium: [scripts/pii_scan.py](./scripts/pii_scan.py)
