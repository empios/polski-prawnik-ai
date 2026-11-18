# Klasy IPC/CPC — mapa pod domeny techniczne

Ten plik zawiera mapę najczęściej używanych klas IPC i CPC pod typowe domeny techniczne spotykane w analizach FTO. Klasy są realnymi, zdeterminowanymi kodami z oficjalnych systemów klasyfikacyjnych — sprawdzaj je zawsze w:

- **IPC (International Patent Classification, WIPO):** https://www.wipo.int/classifications/ipc/ipcpub
- **CPC (Cooperative Patent Classification, EPO+USPTO):** https://www.cooperativepatentclassification.org/cpcSchemeAndDefinitions/table
- **Browser CPC w Espacenet:** https://worldwide.espacenet.com/patent/cpc-browser

CPC jest hierarchicznie rozwinięciem IPC — ma więcej szczegółowych poddziałów (ok. 250 tys. klas vs. ~70 tys. w IPC). W Europie i USA preferuj CPC; w Azji i krajach trzecich — IPC.

## Jak czytać kody klas

Przykład: `F16J 15/06`
- `F` — Sekcja (Mechanical Engineering)
- `F16` — Klasa (Engineering Elements)
- `F16J` — Podklasa (Pistons, Cylinders, Sealings)
- `F16J 15` — Grupa (Sealings)
- `F16J 15/06` — Podgrupa (with metallic packing)

Im głębiej w hierarchię, tym węższe wyszukiwanie. Dla FTO zwykle zaczyna się od grupy (4-znakowa), potem zawęża do podgrup.

---

## Sekcja A — Necessities of life

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| A23 | Foods, foodstuffs | Suplementy diety, formulacje spożywcze |
| A61B | Diagnostic / surgical instruments | Wyroby medyczne diagnostyczne |
| A61F | Filters, prostheses, orthopedic | Implanty, protezy |
| A61K | Preparations for medical purposes | Farmaceutyki |
| A61M | Devices for introducing substances | Strzykawki, pompy infuzyjne |
| A61P | Specific therapeutic activity | Aktywności terapeutyczne API |

## Sekcja B — Performing operations; transporting

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| B01D | Separation | Filtracja, oczyszczanie |
| B01J | Chemical/physical processes | Reaktory, katalizatory |
| B21D | Working of sheet metal | Tłoczenie blachy, pierścienie metalowe |
| B22F | Working metallic powders | Metalurgia proszków |
| B23K | Soldering, welding | Spawanie, lutowanie |
| B23P | Metal-working not classified | Mechaniczne wykończenie elementów |
| B25J | Manipulators / robotic | Robotyka przemysłowa |
| B29C | Plastics shaping | Wtryskowniki, formowanie |
| B32B | Layered products | Laminaty, kompozyty warstwowe |
| B60K | Vehicle propulsion arrangements | Układ napędowy pojazdu |
| B60L | Electric propulsion of vehicles | EV — napęd elektryczny |
| B60R | Vehicle fittings | Wyposażenie pojazdu (paski, fotele, lusterka) |
| B60T | Vehicle brake control | Hamulce pojazdu |
| B60W | Conjoint control of vehicle | Sterowanie podsystemami (ADAS, kontrola jazdy) |
| B62D | Motor vehicles | Nadwozia, układy kierownicze |

## Sekcja C — Chemistry; metallurgy

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| C07C–C07K | Organic chemistry | API, monomery, peptydy |
| C08F–C08L | Macromolecular chemistry | Polimery, tworzywa |
| C09D | Coatings | Powłoki, farby |
| C09K | Materials for misc. applications | Płyny przemysłowe, ciecze chłodzące |
| C10M | Lubricants | Oleje smarowe |
| C21B–C21D | Iron metallurgy | Stale, obróbka cieplna |
| C22B | Production / refining of metals | Metalurgia ekstrakcyjna |
| C22C | Alloys | **Stopy** — kluczowe dla części metalowych |
| C25D | Electrolytic / electrophoretic coatings | Galwanizacja, anodowanie |

## Sekcja D — Textiles; paper

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| D03D | Woven fabrics | Tkaniny techniczne |
| D04H | Non-woven fabrics | Włókniny techniczne |
| D21H | Paper-making materials | Papier specjalistyczny |

## Sekcja E — Fixed constructions

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| E04B | General building | Budownictwo ogólne |
| E04F | Finishing work | Wykończeniówka budowlana |
| E05B | Locks | Zamki, mechanizmy ryglujące |
| E21B | Earth drilling | Wiertnictwo |

## Sekcja F — Mechanical engineering; lighting; heating

**To jest "twoja" sekcja jako Fischer Automotive — mechanika.** Najbardziej istotne klasy:

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| F01M | Lubrication of machines and engines | **Spust oleju, miska olejowa, korki spustowe** |
| F01N | Exhaust apparatus | **Układy wydechowe — core business FA1** |
| F01P | Engine cooling | Chłodzenie silnika, wentylatory |
| F02B | Internal combustion piston engines | Silniki spalinowe — ogólne |
| F02D | Controlling combustion engines | ECU, sterowanie silnikiem |
| F02F | Cylinders, pistons, cylinder heads | Cylindry, tłoki, głowice |
| F02M | Fuel feed systems | Wtryskiwacze, układy paliwowe |
| F02P | Ignition | Świece zapłonowe, układy zapłonowe |
| F03G | Spring/weight motors | Sprężynowe mechanizmy napędowe |
| F04B–F04D | Pumps | Pompy (wodne, olejowe, paliwowe) |
| F16B | Bolts, nuts, screws | Łączniki gwintowe |
| F16C | Shafts, bearings | Wały, łożyska |
| F16D | Clutches, brakes | Sprzęgła, hamulce |
| F16F | Springs, shock-absorbers | Sprężyny, amortyzatory |
| F16H | Gearing | Przekładnie |
| F16J | Pistons; cylinders; **SEALINGS** | **Uszczelnienia — F16J 15** |
| F16K | Valves, taps | Zawory |
| F16L | Pipes, joints, supports | **Rury, złącza rurowe, korki — F16L 19** |
| F23R | Combustion chambers | Komory spalania |
| F25B | Refrigeration | Chłodnictwo, klimatyzacja |
| F28F | Heat exchange | Wymienniki ciepła |

### Szczegóły dla F16J (uszczelnienia) — ważne dla automotive aftermarket

- `F16J 15/00` — Sealing — sekcja generyczna
- `F16J 15/02` — Sealings between relatively-stationary surfaces — **uszczelnienia statyczne (gaskets)**
- `F16J 15/06` — Sealings between relatively-stationary surfaces with metallic packing — **metalowe uszczelki (Cu, Al, St)**
- `F16J 15/08` — Sealings between relatively-stationary surfaces with non-metallic packing
- `F16J 15/10` — Sealings between relatively-stationary surfaces with composite packings
- `F16J 15/12` — Cup-shaped sealings

### Szczegóły dla F01M (spust oleju i smarowanie)

- `F01M 11/04` — Means for drainage of separated oil — **korki spustu oleju i ich elementy**
- `F01M 11/00` — Lubrication systems
- `F01M 13/00` — Crankcase ventilation

## Sekcja G — Physics

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| G01B | Measuring length, area, thickness | Metrologia |
| G01D | Measuring not specially adapted | Mierniki ogólne |
| G01F | Measuring volume / flow | Przepływomierze |
| G01M | Testing of machines | Diagnostyka maszyn |
| G01N | Investigating physical/chemical | Spektrometria, analityka |
| G01R | Measuring electric variables | Mierniki elektryczne |
| G01S | Radio direction-finding, radar | Radary, lidar (AV) |
| G01V | Geophysics, gravity | Geofizyka |
| G05B | Control systems | Sterowanie automatyczne |
| G05D | Systems for controlling variables | Regulatory |
| G06F | Electric digital data processing | **Komputery, oprogramowanie** |
| G06N | Computing arrangements based on biological models | **AI / ML / sieci neuronowe** |
| G06Q | Data processing systems for business | Systemy biznesowe (commerce, finance) |
| G06T | Image data processing | Computer vision, obrazowanie |
| G06V | Image / video recognition | Rozpoznawanie obrazów |
| G09C | Cryptography | Kryptografia |

## Sekcja H — Electricity

| Kod | Domena | Typowe użycie w FTO |
|-----|--------|---------------------|
| H01F | Magnets, inductances | Cewki, transformatory |
| H01L | Semiconductor devices | Półprzewodniki, mikroelektronika |
| H01M | Processes for converting chemical to electrical | **Baterie, ogniwa paliwowe — EV** |
| H01R | Electrically-conductive connections | Złącza elektryczne |
| H02J | Circuit arrangements for AC mains | Sieci elektroenergetyczne |
| H02K | Dynamo-electric machines | Silniki / generatory elektryczne |
| H02M | Conversion of AC to DC or vice versa | Przetwornice |
| H02P | Control of electric motors | Sterowanie silnikami elektrycznymi |
| H03K | Pulse technique | Układy impulsowe |
| H04B | Transmission | Radio, transmisja |
| H04J | Multiplex communication | Multipleksowanie |
| H04L | Transmission of digital information | **Sieci, internet, protokoły komunikacyjne** |
| H04N | Pictorial communication | Wideo, telewizja, kompresja |
| H04W | Wireless communication networks | **5G, sieci bezprzewodowe** |
| H05B | Electric heating | Grzejniki elektryczne |
| H05K | Printed circuits | PCB |

## Sekcja Y — General tagging (CPC only)

CPC wprowadziła sekcję `Y` dla cross-cutting technologies (zielone, smart, climate-related):
- `Y02` — Climate change mitigation technologies
- `Y02E` — Reduction of greenhouse gas emissions related to energy
- `Y02T` — Climate change mitigation technologies related to transportation (**EV, hybrid**)
- `Y04S` — Smart grids

W FTO dla zielonych technologii ZAWSZE szukaj również po `Y02*`.

---

## Mapa praktyczna pod typowe produkty Fischer Automotive

| Produkt | Klasy do wyszukania (priorytet) |
|---------|---------------------------------|
| Uszczelka spustu oleju (pierścień Cu/Al) | F16J 15/02, F16J 15/06, F01M 11/04, F16L 19/02, B21D 53/16, C22C 9/00 |
| Element wydechu (rury, kolektory, kolanka) | F01N 13/*, F01N 3/*, B21C 37/*, C22C 38/* |
| Komponent turbosprężarki (kit) | F01D, F02B 37/*, F02C 6/*, F16C 17/*, F16C 33/* |
| Łącznik gwintowy (śruby, nakrętki) | F16B 35/*, F16B 33/*, B21H 3/* |
| Uszczelnienie kołnierzowe (gasket) | F16J 15/08, F16J 15/10, F16L 23/* |
| Pakuły / pierścienie tłokowe | F02F 5/*, F16J 9/* |
| Komponenty układu paliwowego | F02M, F02D 41/* |
| Element zawieszenia | F16F 1/*, F16F 9/*, B60G 11/*, B60G 13/* |

## Mapa praktyczna pod inne typowe domeny FTO

| Domena | Klasy startowe |
|--------|----------------|
| Implant medyczny | A61B 17, A61F 2, A61L |
| Sensor IoT | G01D 21, H04L 67, H04W 4 |
| Algorytm AI / ML | G06N 3, G06N 20, G06F 17, G06F 40 (NLP) |
| Bateria litowo-jonowa | H01M 10, H01M 4, H01M 50 |
| Panel PV | H01L 31, H02S, Y02E 10/50 |
| Drukarka 3D | B29C 64, B33Y |
| Drone | B64C 39, B64U, B64D |
| Robot przemysłowy | B25J 9, B25J 19 |
| Smart contract / blockchain | G06Q 20, H04L 9 |
| Recykling tworzyw | B29B 17, C08J 11, Y02W 30 |

---

## Procedura wyboru klas w analizie

1. Zacznij od mapy dla swojej domeny (powyżej)
2. W Espacenet zrób wstępne wyszukiwanie po słowach kluczowych
3. **Sprawdź klasy CPC** w 5-10 najbardziej trafnych wynikach (lewa kolumna Espacenet pokazuje rozkład wyników po CPC)
4. Te najczęściej występujące klasy = twoje klasy docelowe
5. Wyszukuj ponownie po klasach + ewentualnych dodatkowych filtrach (data, właściciel)

**Praktyczna zasada:** jeśli wstępne wyszukiwanie zwraca >1000 wyników w jednej klasie, dodaj kolejny filtr (datę, słowo kluczowe, podgrupę). Jeśli <10 wyników — rozszerz klasę o jedną hierarchię w górę.
