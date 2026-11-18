# Sześć scenariuszy ryzyka w analizie FTO

W każdej analizie FTO ryzyko trzeba kategoryzować, bo różne kategorie wymagają różnych baz, różnej składni wyszukiwania i różnych argumentów obronnych. Poniższy katalog sześciu scenariuszy (A–F) jest empiryczny — pokrywa zdecydowaną większość przypadków FTO w przemyśle.

Dla każdego scenariusza podano: czym jest, jak go zidentyfikować, jak zweryfikować w bazach, jakie są typowe argumenty obronne i jak ocenić ryzyko.

---

## Scenariusz A — Patent na geometrię / kształt / strukturę

### Czym jest

Patent obejmuje konkretny kształt, geometrię, układ przestrzenny lub wymiarowanie elementu mechanicznego. Może to być patent na całość, na podzespół albo na konkretne rozwiązanie strukturalne.

### Jak go zidentyfikować w bazach

W claimach pojawiają się sformułowania typu:
- "wherein the angle between A and B is between X and Y degrees"
- "characterized in that the ratio of the diameter to the height is..."
- "wherein the cross-section is substantially..."
- (DE) "wobei das Verhältnis zwischen ... beträgt"

Klasy IPC/CPC: typowo `F16*`, `B23*`, `B62D*` (mechanika) lub `B29C*` (formowanie tworzyw).

### Jak zweryfikować w claim mappingu

Sprawdzić, czy wszystkie wymiary i proporcje w claim mieszczą się w specyfikacji twojego produktu. Każdy parametr poza zakresem = brak naruszenia (zgodnie z all-elements rule, jeden brakujący element wystarczy).

### Typowe argumenty obronne

1. **Norma techniczna jako prior art** — jeśli kształt jest opisany normą starszą niż patent (DIN, ISO, EN, SAE), patent prawdopodobnie nie powinien był być przyznany. To argument do unieważnienia, nie do FTO bezpośrednio, ale silnie zmniejsza realne ryzyko egzekucji.
2. **Dowody wcześniejszego użycia** — katalogi producenckie sprzed daty zgłoszenia patentu, instrukcje obsługi, materiały targowe.
3. **Inny zakres parametryczny** — produkt mieści się poza zakresem wymiarów claimu.

### Ocena ryzyka

- **Niskie** — jeśli kształt jest znormalizowany (DIN/ISO) lub bardzo prosty (płaski pierścień, prosta śruba)
- **Umiarkowane** — jeśli kształt jest specyficzny, ale produkt różni się parametrycznie od claimu
- **Wysokie** — jeśli kształt jest unikalny, claim węższy, i produkt go realizuje punkt po punkcie

---

## Scenariusz B — Patent na materiał lub kompozycję

### Czym jest

Patent obejmuje określony materiał, skład chemiczny, stop, mieszankę lub formulację. Wymienia konkretny zakres procentowy składników lub konkretną fazę krystaliczną.

### Jak go zidentyfikować w bazach

Claimy mają formę:
- "Composition comprising X% of A, Y% of B, ..."
- "Alloy consisting essentially of Cu (75–80%), Sn (15–18%), ..."
- "Polymer characterized by ..."

Klasy CPC: `C07*`, `C08*`, `C09*`, `C22C*` (stopy), `C04B*` (ceramika), `B22F*` (proszki).

### Jak zweryfikować

1. Pobierz specyfikację materiałową twojego produktu od dostawcy (kartę katalogową, certyfikat materiałowy)
2. Sprawdź skład procentowy każdego składnika
3. Porównaj z zakresem w claim — jeśli choć jeden składnik poza zakresem, brak naruszenia

### Typowe argumenty obronne

1. **Materiały generyczne w domenie publicznej** — czysta miedź, stal C45, aluminium 6061 itd. są w domenie publicznej i opisane normami od dekad
2. **Norma materiałowa** — np. DIN EN 1654 dla miedzi w komponentach, ASTM B16 dla mosiądzu
3. **Procent poza zakresem** — różnica np. 1% w składnik krytyczny może wyłączyć z claim

### Ocena ryzyka

- **Niskie** — materiał generyczny w domenie publicznej (czysta miedź, standardowa stal)
- **Umiarkowane** — stop modyfikowany, ale o znanych proporcjach
- **Wysokie** — specyficzny stop high-tech, niedawno opracowany, opisany właśnie tym patentem

---

## Scenariusz C — Patent na powłokę lub obróbkę powierzchni

To **najczęstsza realna strefa ryzyka** w FTO dla komponentów aftermarketowych, bo:
- Główne marki OEM często patentują "ulepszenia" w postaci specjalnej powłoki
- Powłoka jest cechą ZEWNĘTRZNĄ produktu — łatwa do zidentyfikowania w sporze sądowym
- Powłoki mają realny wpływ na funkcjonalność (smarowność, korozja, demontaż)

### Czym jest

Patent obejmuje określoną powłokę (warstwę PTFE, fosforanowanie, anodowanie, powłokę DLC), obróbkę cieplną (hartowanie, odpuszczanie z konkretnymi parametrami), powłokę galwaniczną (cynkowanie, niklowanie), lub inną modyfikację powierzchni.

### Jak go zidentyfikować w bazach

Claimy:
- "coated with a layer of PTFE having thickness between X and Y μm"
- "wherein the surface is treated with a phosphate coating"
- "having a hardened surface layer of at least N HV depth"
- (DE) "mit einer Beschichtung aus ..."

Klasy CPC: `B05D*` (procesy powlekania), `C09D*` (kompozycje powłokowe), `C23C*` (powłoki metalowe), `C25D*` (galwanizacja), `C21D*` (obróbka cieplna).

### Jak zweryfikować

1. Czy twój produkt ma JAKĄKOLWIEK powłokę poza naturalną oksydacją?
2. Jeśli tak — jaką, jak grubą, jaki proces nakładania?
3. Jeśli specyfikacja powłoki pokrywa się z claim — strefa wysokiego ryzyka.

### Typowe argumenty obronne

1. **Brak powłoki** — najlepsza obrona to "nasz produkt jest gołą miedzią/stalą bez modyfikacji powierzchni"
2. **Inna technologia powlekania** — patent może chronić konkretny proces nakładania; jeśli twoja powłoka jest nakładana inną metodą i ma inne parametry, można argumentować różnicę
3. **Wygaśnięcie patentu** — wiele patentów na podstawowe powłoki (Zn, Cd, P) wygasło dawno; sprawdź daty
4. **Powłoka funkcjonalnie równoważna, ale chemicznie inna** — np. zamiast PTFE użyć innego polimeru o podobnej smarowności

### Ocena ryzyka

- **Niskie** — brak powłoki lub standardowa powłoka (oksydacja, prosty Zn)
- **Umiarkowane** — powłoka funkcjonalna, ale szeroko stosowana w branży
- **Wysokie** — powłoka high-tech (DLC, nano-coating, dual-layer composite)

**Praktyczna wskazówka dla aftermarketu:** jeśli rozważasz wprowadzenie "ulepszonej" wersji elementu OEM (np. uszczelki Cu z powłoką ułatwiającą demontaż), TO JEST DOKŁADNIE TA STREFA, w której musisz przeprowadzić pogłębioną FTO przed produkcją.

---

## Scenariusz D — Patent na proces produkcji

### Czym jest

Patent chroni metodę wytwarzania produktu, a nie sam produkt. Typowe formy: konkretne parametry procesu (temperatura, ciśnienie, czas), kolejność operacji, narzędzia, oprzyrządowanie.

### Jak go zidentyfikować w bazach

Tytuły zwykle zaczynają się od:
- "Method of producing ..."
- "Process for manufacturing ..."
- "Verfahren zur Herstellung von ..."
- "Method for forming ..."

Claimy zaczynają się od czasowników: "comprising the steps of", "the method comprising", "a process for".

Klasy CPC: `B21*`, `B22*`, `B23*` (procesy mechaniczne), `C21D*`, `C23C*` (obróbka cieplna i powierzchniowa), `B29C*` (formowanie tworzyw).

### Jak zweryfikować

1. Jak twój produkt jest faktycznie wytwarzany u dostawcy?
2. Jakie parametry procesu (temperatura, czas, kolejność)?
3. Czy proces dostawcy pokrywa się z procesem w claim?

### Typowe argumenty obronne

1. **Inny proces produkcji** — patent procesowy chroni METODĘ, nie produkt. Identyczny produkt wytworzony inną metodą NIE narusza patentu procesowego.
2. **Brak praktyki w UE** — jeśli proces jest opatentowany tylko w jednej jurysdykcji, produkcja w innym kraju + import gotowego produktu może być bezpieczna (ale uwaga: USA mają "process patent infringement by importation" — 35 USC §271(g))
3. **Trudność dowodowa** — patent procesowy jest najtrudniejszy do egzekucji, bo wymaga udowodnienia, że twój dostawca faktycznie używa tej metody (a nie po prostu wytwarza identyczny produkt)

### Ocena ryzyka

- **Niskie** — patent procesowy z odmiennymi parametrami niż twój dostawca, bądź patent na proces obowiązujący w jurysdykcji innej niż miejsce produkcji
- **Umiarkowane** — patent procesowy w jurysdykcji produkcji, ale możliwa modyfikacja procesu
- **Wysokie** — kompletny patent procesowy plus importacja gotowego produktu z patentowanego procesu w jurysdykcji egzekucji

---

## Scenariusz E — Wzór przemysłowy lub wzór użytkowy

### Czym jest

To są dwa OSOBNE prawa wyłączne, często mylone:

- **Wzór przemysłowy (industrial design, EU: registered Community design)** — chroni wygląd zewnętrzny produktu, jego cechy estetyczne, charakterystyczne linie, kolory, kształty. Czas ochrony: do 25 lat (5 + 4 × 5). Egzekwowany przez EUIPO i krajowe urzędy.
- **Wzór użytkowy (utility model, DE: Gebrauchsmuster, PL: wzór użytkowy)** — chroni techniczne rozwiązanie, ale o niższym progu inwencyjnym niż patent. Czas: do 10 lat. Tylko w niektórych krajach (DE, PL, JP, KR — TAK; UK, USA — NIE).

### Jak je zidentyfikować

**Wzór przemysłowy:**
- EUIPO DesignView: https://www.tmdn.org/tmdsview-web/
- DPMA Designs Register: https://register.dpma.de/DPMAregister/gsm/recherche
- UPRP wzory: https://ewyszukiwarka.pue.uprp.gov.pl

**Wzór użytkowy:**
- DPMA DEPATISnet z filtrem `Country = DE` AND `kind code = U1/U2` (Gebrauchsmuster)
- UPRP, kategoria "wzory użytkowe"
- WIPO PATENTSCOPE — ograniczona dostępność

### Jak zweryfikować

Dla wzorów przemysłowych: czy produkt jest WIDZIALNIE podobny do zarejestrowanego wzoru z perspektywy "informed user". Test: czy informowany użytkownik mógłby pomylić te produkty.

Dla wzorów użytkowych: tak samo jak patenty — claim mapping.

### Typowe argumenty obronne

**Wzór przemysłowy:**
1. Brak unikalnych cech estetycznych — produkt funkcjonalny prosty (płaski pierścień, śruba) ma znikomy zakres ochrony designem
2. Cechy podyktowane wyłącznie funkcją — art. 8(1) CDR; cechy wyłącznie funkcjonalne nie podlegają ochronie wzorniczej
3. Wcześniejsze ujawnienia ("prior art" w sensie designu) — katalogi, zdjęcia produktów sprzed daty zgłoszenia

**Wzór użytkowy:**
1. Te same co dla patentu — claim mapping, prior art, brak inwencyjności

### Ocena ryzyka

- **Niskie** — dla prostych komponentów funkcjonalnych ryzyko wzorem przemysłowym jest znikome
- **Umiarkowane** — produkty z charakterystycznym wyglądem (np. obudowy, kapsle, opakowania)
- **Wysokie** — produkty konsumenckie, gdzie design jest kluczowym elementem konkurencyjnym (elektronika użytkowa, AGD, akcesoria)

---

## Scenariusz F — Znak towarowy

### Czym jest

Znak towarowy chroni oznaczenie (nazwę, logo, slogan, kolor, kształt opakowania), pod którym produkt jest oferowany. NIE chroni samego produktu, tylko jego oznaczenie.

### Specyfika znaku towarowego w FTO aftermarketu

To jest scenariusz, na który TRZEBA zwrócić uwagę w sprzedaży aftermarketu, ponieważ:
1. Nie można używać logo OEM (BMW, VW, Mercedes) na produkcie zamiennika
2. Nie można pisać "Original BMW Quality", "Genuine VW Part" itp.
3. **MOŻNA** używać numerów OEM jako **cross-reference** w katalogu — orzecznictwo TSUE wielokrotnie potwierdziło, że jest to zgodne z prawem, jeśli komunikuje wyłącznie zastosowanie, nie pochodzenie. Sprawy referencyjne: C-228/03 Gillette, C-100/02 Gerolsteiner Brunnen.

### Jak go zidentyfikować

- EUIPO TMview: https://www.tmdn.org/tmview/
- UPRP znaki towarowe: https://ewyszukiwarka.pue.uprp.gov.pl
- WIPO Global Brand Database: https://www3.wipo.int/branddb/en/

### Typowe argumenty obronne (w kontekście aftermarketu)

1. **Użycie funkcyjne, nie znakowe** — komunikuje zastosowanie ("pasuje do BMW E46"), nie pochodzenie ("oryginalna część BMW")
2. **Wyczerpanie prawa** — po wprowadzeniu produktu OEM do obrotu w UE, znak towarowy "wyczerpuje się" w stosunku do tego konkretnego egzemplarza (art. 15 UMR / art. 23 rozporządzenia 2017/1001)
3. **Konieczność informacyjna** — odbiorca musi wiedzieć, do jakiego modelu pasuje zamiennik

### Co WOLNO i czego NIE WOLNO w aftermarketcie

| Można | Nie można |
|-------|-----------|
| "Zamiennik do BMW E46 / E90" | "Oryginalna część BMW" |
| "Numer OEM: 11 13 7 546 275" | Używać logo BMW |
| "Wyprodukowane przez [Twoja Firma]" | "Made in Bavaria" jeśli nie pochodzi z Bawarii |
| Tabela cross-reference w katalogu | Sugerować, że produkt pochodzi od OEM |

### Ocena ryzyka

- **Niskie** — przy poprawnej komunikacji (numery OEM jako cross-reference, własna marka zamiennika, klarowna informacja o producencie)
- **Wysokie** — przy używaniu logo OEM, sloganów typu "Original Quality", lub mylącym opakowaniu

---

## Macierz ryzyka — synteza

Końcowa ocena FTO konsoliduje wyniki ze wszystkich sześciu scenariuszy w macierzy:

| Scenariusz | Ryzyko | Główne ustalenia | Działania mitigacyjne |
|------------|--------|------------------|----------------------|
| A — Geometria / kształt | [N/U/W] | ... | ... |
| B — Materiał / kompozycja | [N/U/W] | ... | ... |
| C — Powłoka / obróbka pow. | [N/U/W] | ... | ... |
| D — Proces produkcji | [N/U/W] | ... | ... |
| E — Wzór przemysłowy/użytkowy | [N/U/W] | ... | ... |
| F — Znak towarowy | [N/U/W] | ... | ... |
| **Ryzyko ogólne IP** | [N/U/W] | ... | ... |
| **Ryzyko pozapatentowe** (odpowiedzialność, normy, regulatoryjne) | [N/U/W] | ... | ... |

Skala: **N** = Niskie, **U** = Umiarkowane, **W** = Wysokie.

**Zasada agregacji:** Ryzyko ogólne IP nie jest średnią — to MAKSIMUM z A–F. Wystarczy jeden scenariusz "Wysoki", żeby ogólne IP było "Wysokie". To dlatego FTO zawsze trzeba robić wieloosiowo, a nie skupiać się na jednej kategorii.
