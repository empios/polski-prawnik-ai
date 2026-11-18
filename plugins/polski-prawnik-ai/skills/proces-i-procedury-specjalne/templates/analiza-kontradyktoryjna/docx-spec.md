# Specyfikacja Stylu DOCX

> Wytyczne dla generatora `scripts/generuj_raport_docx.js`. Definiuje czcionki, kolory, tabele, marginesy, paginację. Zgodne ze standardem wizualnym całego ekosystemu skilli (Aptos / `#1F4E79` / `#EAF2FA`).

---

## 1. Format strony

| Parametr | Wartość | Uwagi |
|----------|---------|-------|
| Format | A4 | Standard europejski |
| Szerokość | 11906 DXA | (≈ 21 cm) |
| Wysokość | 16838 DXA | (≈ 29,7 cm) |
| Margines górny | 1440 DXA | (≈ 2,5 cm) |
| Margines dolny | 1440 DXA | |
| Margines lewy | 1440 DXA | |
| Margines prawy | 1440 DXA | |
| Margines nagłówka | 720 DXA | (≈ 1,25 cm) |
| Margines stopki | 720 DXA | |

```javascript
// docx-js v9 konfiguracja strony
import { Document, Paragraph, PageSize, PageOrientation } from "docx";

const pageConfig = {
    page: {
        size: {
            width: 11906,
            height: 16838,
            orientation: PageOrientation.PORTRAIT,
        },
        margin: {
            top: 1440,
            right: 1440,
            bottom: 1440,
            left: 1440,
            header: 720,
            footer: 720,
        },
    },
};
```

---

## 2. Czcionki

### Czcionka podstawowa: **Aptos**
Czcionka systemowa Microsoft, dostępna w nowoczesnych pakietach Office. Spójna z wizualnym standardem ekosystemu.

### Hierarchia rozmiarów

| Element | Rozmiar | Atrybuty |
|---------|---------|----------|
| Tytuł raportu (H0) | 18pt | bold, kolor `#1F4E79`, wycentrowany |
| Nagłówek sekcji (H1, np. "1. Główna teoria ataku") | 14pt | bold, kolor `#1F4E79` |
| Nagłówek podsekcji (H2, np. "3.1.") | 12pt | bold, kolor `#1F4E79` |
| Etykiety strukturalne (WADA:, ZNACZENIE:) | 11pt | bold |
| Tekst podstawowy | 11pt | regular |
| Stopka i nagłówek strony | 9pt | regular |
| Tabele — nagłówki kolumn | 11pt | bold, biały tekst, tło `#1F4E79` |
| Tabele — komórki | 10pt | regular |

```javascript
// Przykład konfiguracji nagłówka sekcji
new Paragraph({
    children: [
        new TextRun({
            text: "1. Główna teoria ataku",
            bold: true,
            size: 28,        // 14pt = 28 half-points
            color: "1F4E79",
            font: "Aptos",
        }),
    ],
    spacing: { before: 240, after: 120 },
})
```

**Uwaga:** w docx-js rozmiar w `TextRun.size` jest w **half-points** — wartość 28 = 14pt. Wartość 22 = 11pt.

---

## 3. Paleta kolorów

| Kolor | Hex | Użycie |
|-------|-----|--------|
| Granat główny | `#1F4E79` | Nagłówki, tytuły, tła komórek tabel — nagłówki |
| Niebieski jasny (alternatywny wiersz) | `#EAF2FA` | Tła parzystych wierszy tabel |
| Biały | `#FFFFFF` | Tła nieparzystych wierszy tabel, tekst na granatowym tle |
| Szary tekstu pomocniczego | `#595959` | Stopka, metadane |
| Czerwony ostrzegawczy | `#C00000` | Pozycje WYSOKIEGO ryzyka (rzadko — tylko gdy uzasadnione) |
| Czarny tekstu | `#000000` | Tekst podstawowy |

**Reguła:** nie wprowadzaj innych kolorów. Trzymanie się tej palety zapewnia spójność wizualną z innymi raportami ekosystemu.

---

## 4. Nagłówek strony (header)

Każda strona — z wyjątkiem strony tytułowej — zawiera nagłówek:

```
DOKUMENT POUFNY — PRACA ROBOCZA PEŁNOMOCNIKA           [Tytuł raportu skrócony]
```

Wyrównanie:
- Lewa część: `DOKUMENT POUFNY — PRACA ROBOCZA PEŁNOMOCNIKA`
- Prawa część: skrócony tytuł raportu (np. *„Opposing Counsel Review — sprawa [sygnatura]"*)

Wszystkie teksty w nagłówku: 9pt, kolor `#595959`, **regular**.

```javascript
// docx-js v9 — header
import { Header, Paragraph, TextRun, AlignmentType, TabStopType, TabStopPosition } from "docx";

const header = new Header({
    children: [
        new Paragraph({
            tabStops: [
                { type: TabStopType.RIGHT, position: TabStopPosition.MAX },
            ],
            children: [
                new TextRun({
                    text: "DOKUMENT POUFNY — PRACA ROBOCZA PEŁNOMOCNIKA",
                    size: 18,
                    color: "595959",
                    font: "Aptos",
                }),
                new TextRun({ text: "\t", size: 18 }),
                new TextRun({
                    text: "Opposing Counsel Review",
                    size: 18,
                    color: "595959",
                    font: "Aptos",
                }),
            ],
        }),
    ],
});
```

---

## 5. Stopka strony (footer)

Stopka zawiera numerację stron:

```
                                Strona X z Y
```

Wyrównanie wycentrowane. Czcionka: Aptos, 9pt, kolor `#595959`.

**KRYTYCZNE:** w `docx-js` v9 numeracja stron używa **PageNumber.CURRENT** jako enum (nie konstruktor):

```javascript
// docx-js v9 — footer z numeracją stron
import { Footer, Paragraph, TextRun, PageNumber, AlignmentType } from "docx";

const footer = new Footer({
    children: [
        new Paragraph({
            alignment: AlignmentType.CENTER,
            children: [
                new TextRun({
                    text: "Strona ",
                    size: 18,
                    color: "595959",
                    font: "Aptos",
                }),
                new TextRun({
                    children: [PageNumber.CURRENT],     // ENUM, nie konstruktor!
                    size: 18,
                    color: "595959",
                    font: "Aptos",
                }),
                new TextRun({
                    text: " z ",
                    size: 18,
                    color: "595959",
                    font: "Aptos",
                }),
                new TextRun({
                    children: [PageNumber.TOTAL_PAGES],
                    size: 18,
                    color: "595959",
                    font: "Aptos",
                }),
            ],
        }),
    ],
});
```

---

## 6. Strona tytułowa

Strona tytułowa raportu zawiera:

```
                            [duża pionowa przestrzeń]


                                  RAPORT

                          OPPOSING COUNSEL REVIEW

                              ANALIZA KONTRADYKTORYJNA


                            [pionowa przestrzeń]


                Materiał wejściowy:    [tytuł / opis pisma]
                Sygnatura sprawy:      [sygnatura, jeżeli dotyczy]
                Scenariusz:            [A / B / C / D / E]
                Data analizy:          [DD miesiąca YYYY r.]


                            [pionowa przestrzeń]


                    DOKUMENT POUFNY — PRACA ROBOCZA PEŁNOMOCNIKA
```

Strona tytułowa **nie ma** nagłówka strony (header) ani numeru strony.

---

## 7. Sekcje i podział strony

| Sekcja raportu | Stronicowanie |
|----------------|---------------|
| Strona tytułowa | Osobna strona |
| Sekcja 0 (jeżeli istnieje) | Może być na tej samej stronie co Sekcja 1 |
| Sekcja 1 — Główna teoria | Nowa strona — `pageBreakBefore: true` |
| Sekcja 2 — Rekonstrukcja | Kontynuacja, pod warunkiem że mieści się; w przeciwnym razie nowa strona |
| Sekcja 3 — Linie ataku | Kontynuacja |
| Sekcja 4 — Gdybym był sędzią | Kontynuacja |
| Sekcja 5 — Strikes | Kontynuacja |
| Sekcja 6 — Co ukrywa | Kontynuacja |
| Sekcja 7 (tylko scenariusz B) | Nowa strona |
| Sekcja Źródła | Nowa strona — `pageBreakBefore: true` |
| Stopka — zastrzeżenie | Bezpośrednio po sekcji Źródła |

---

## 8. Tabele — konwencje

### Tabela porównawcza / strukturalna (np. lista linii ataku, źródeł)

```
+------------------+------------------+------------------+
| Kolumna 1 (BIAŁY |  Kolumna 2       |  Kolumna 3       |
| TEKST NA GRANAT)|  (BIAŁY TEKST)   |  (BIAŁY TEKST)   |
+------------------+------------------+------------------+
| Wiersz 1 (białe) | komórka          | komórka          |
+------------------+------------------+------------------+
| Wiersz 2 (#EAF2FA)| komórka         | komórka          |
+------------------+------------------+------------------+
| Wiersz 3 (białe) | komórka          | komórka          |
+------------------+------------------+------------------+
```

### Konfiguracja w docx-js

```javascript
import { Table, TableRow, TableCell, ShadingType, WidthType, BorderStyle } from "docx";

// KRYTYCZNE: ShadingType.CLEAR (nie SOLID)
// KRYTYCZNE: WidthType.DXA (nie PERCENTAGE)

const headerShading = {
    type: ShadingType.CLEAR,    // CLEAR, nie SOLID
    color: "auto",
    fill: "1F4E79",
};

const evenRowShading = {
    type: ShadingType.CLEAR,
    color: "auto",
    fill: "EAF2FA",
};

const oddRowShading = {
    type: ShadingType.CLEAR,
    color: "auto",
    fill: "FFFFFF",
};

const cellBorders = {
    top:    { style: BorderStyle.SINGLE, size: 4, color: "1F4E79" },
    bottom: { style: BorderStyle.SINGLE, size: 4, color: "1F4E79" },
    left:   { style: BorderStyle.SINGLE, size: 4, color: "1F4E79" },
    right:  { style: BorderStyle.SINGLE, size: 4, color: "1F4E79" },
};

// Szerokości w DXA (nie procentach)
const columnWidths = [3000, 4000, 2906];  // sumują się do szerokości obszaru roboczego
```

### Reguły szerokości
- Wszystkie szerokości wyrażone w **DXA**, nie w procentach
- Szerokość obszaru roboczego: `11906 - 1440 - 1440 = 9026 DXA`
- Suma szerokości kolumn ≤ 9026 DXA

---

## 9. Listy numerowane i punktowane

### Listy numerowane (np. Sekcja 5 — Strikes)

```
1.  [Strike 1 — krótkie zdanie pointe]

2.  [Strike 2]

3.  [Strike 3]
```

W docx-js:

```javascript
new Paragraph({
    text: "[Strike 1]",
    numbering: {
        reference: "strikes-numbering",
        level: 0,
    },
    spacing: { before: 120, after: 120 },
});
```

### Listy w obrębie Sekcji 6 — bez numeracji, ale z pogrubionymi etykietami

```
**(1) [Etykieta]:** [opis luki]

**(2) [Etykieta]:** [opis luki]
```

---

## 10. Cytowania inline w DOCX

W DOCX cytowania inline realizowane są jako **hiperlinki**:

```javascript
import { Hyperlink, ExternalHyperlink, TextRun } from "docx";

new Paragraph({
    children: [
        new TextRun({ text: "Zgodnie z " }),
        new ExternalHyperlink({
            link: "https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093",
            children: [
                new TextRun({
                    text: "art. 471 k.c.",
                    style: "Hyperlink",
                    color: "0563C1",
                    underline: { type: "single" },
                }),
            ],
        }),
        new TextRun({ text: " odpowiedzialność kontraktowa..." }),
    ],
});
```

**Kolor hiperlinków:** `#0563C1` (standardowy niebieski Microsoft) z podkreśleniem.

---

## 11. Polskie cudzysłowy — KRYTYCZNE

W polskiej tradycji typograficznej obowiązują cudzysłowy `„` (otwierający, dolny) i `”` (zamykający, górny).

**docx-js wymaga zapisu Unicode:**

```javascript
// ❌ ŹLE: "tekst" — angielskie cudzysłowy proste
// ❌ ŹLE: "tekst" — angielskie cudzysłowy podwójne typograficzne
// ✅ DOBRZE:
const tekst = "\u201Etekst w cudzysłowie\u201D";
```

| Znak | Unicode | Zastosowanie |
|------|---------|--------------|
| `„` (otwierający) | `\u201E` | Przed cytatem |
| `”` (zamykający) | `\u201D` | Po cytacie |
| `‚` (otwierający pojedynczy) | `\u201A` | Cytat w cytacie — otwierający |
| `'` (zamykający pojedynczy) | `\u2019` | Cytat w cytacie — zamykający |
| `–` (półpauza) | `\u2013` | Zakresy (np. *„art. 471–474"*) |
| `—` (myślnik) | `\u2014` | Wtrącenia |

**Obowiązkowa funkcja konwertująca** w skrypcie generującym DOCX:

```javascript
function poprawCudzyslowy(tekst) {
    // Zamiana prostych "..." na polskie „..."
    let wynik = tekst;
    let otwarte = false;
    wynik = wynik.replace(/"/g, () => {
        otwarte = !otwarte;
        return otwarte ? "\u201E" : "\u201D";
    });
    return wynik;
}
```

---

## 12. Brak `\n` w tekstach komórek

`docx-js` **nie obsługuje** znaków `\n` bezpośrednio w `TextRun.text`. Aby uzyskać akapit w obrębie komórki tabeli, użyj **wielu Paragraph** w ramach jednej `TableCell`:

```javascript
new TableCell({
    children: [
        new Paragraph({ children: [new TextRun({ text: "Pierwszy akapit" })] }),
        new Paragraph({ children: [new TextRun({ text: "Drugi akapit" })] }),
    ],
});
```

**Nie:** `new TextRun({ text: "Pierwszy akapit\nDrugi akapit" })` — `\n` zostanie zignorowany.

---

## 13. Wyróżnienia w tekście

| Element | Realizacja |
|---------|-----------|
| **Pogrubienie** | `bold: true` w `TextRun` |
| *Kursywa* | `italics: true` w `TextRun` |
| Tekst kolorowy | `color: "1F4E79"` (bez `#`) |
| Hiperlink | `ExternalHyperlink` (patrz § 10) |
| Łacińskie zwroty | Kursywa: `italics: true` |
| Cytaty z pism | Kursywa: `italics: true` |

---

## 14. Spacing — odstępy

| Element | Spacing before (DXA) | Spacing after (DXA) |
|---------|---------------------|---------------------|
| Tytuł | 0 | 480 |
| Nagłówek sekcji (H1) | 480 | 240 |
| Nagłówek podsekcji (H2) | 360 | 120 |
| Etykieta strukturalna (WADA:) | 240 | 60 |
| Tekst akapitu | 0 | 120 |
| Element listy | 60 | 60 |

```javascript
new Paragraph({
    children: [...],
    spacing: { before: 240, after: 120 },
});
```

---

## 15. Walidacja DOCX po generacji

Po wygenerowaniu pliku DOCX, **zwaliduj** poprawność strukturalną:

```bash
python3 /mnt/skills/public/docx/scripts/office/validate.py /mnt/user-data/outputs/raport.docx
```

Skrypt sprawdzi:
- Poprawność XML wewnątrz `.docx` (zip)
- Brak nieprawidłowych referencji
- Spójność relacji
- Możliwość otwarcia w Word / LibreOffice

Jeżeli walidacja zgłosi błędy — **nie dostarczaj pliku użytkownikowi**, popraw skrypt generujący.

---

## 16. Podsumowanie krytycznych reguł docx-js v9

Powtarzam, dla pewności:

1. **`PageNumber.CURRENT`** to **enum**, nie konstruktor → `children: [PageNumber.CURRENT]`
2. **`ShadingType.CLEAR`** dla cieniowań — **nie** `SOLID`
3. **`WidthType.DXA`** dla szerokości tabeli i kolumn — **nie** `PERCENTAGE`
4. **Polskie cudzysłowy** przez Unicode `\u201E` / `\u201D` — **nie** proste `"`
5. **Brak `\n`** w `TextRun.text` — używaj wielu `Paragraph`
6. **Rozmiar w `TextRun.size`** w **half-points** (28 = 14pt)
7. **Kolor bez `#`** — `color: "1F4E79"`
8. **`ExternalHyperlink`** dla linków zewnętrznych — z podkreśleniem ręcznie ustawionym

Te zasady wynikają z wcześniejszych prac nad ekosystemem skilli — są autoryzowane i działają.
