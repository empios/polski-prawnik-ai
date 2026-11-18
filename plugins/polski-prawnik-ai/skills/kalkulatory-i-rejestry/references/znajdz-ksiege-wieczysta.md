# Znajdź księgę wieczystą za darmo

Skill dla [Claude Code](https://claude.com/claude-code) / Claude Desktop (Cowork), który znajduje **numer księgi wieczystej mieszkania w Polsce, zaczynając tylko od adresu budynku** - bez płacenia 30-50 zł na komercyjnych portalach.

> A Claude Code skill that finds the land-registry number (księga wieczysta) of a Polish apartment from just the building address, for free. Poland-specific.

## Po co to

Oficjalna, darmowa przeglądarka ksiąg wieczystych Ministerstwa Sprawiedliwości ([ekw.ms.gov.pl](https://przegladarka-ekw.ms.gov.pl/eukw_prz/KsiegiWieczyste/wyszukiwanieKW)) pokazuje pełną treść księgi za 0 zł - ale **tylko jeśli znasz jej numer**. Po adresie nie wyszukuje. Płatne portale (ZnajdzKsiege, KsiegiWieczyste.pl, EKW+) sprzedają dokładnie tę jedną brakującą rzecz: zamianę adresu na numer KW. Ten skill robi to za darmo, a potem oddaje Ci numer, żebyś sam obejrzał księgę na oficjalnej stronie.

Typowe zastosowanie: **due diligence przed kupnem lub najmem** - sprawdzenie, czy mieszkanie nie ma hipoteki, obciążeń czy służebności (to widać w działach III i IV, które oglądasz sam po numerze KW).

## Jak to działa (5 kroków)

1. **Adres budynku** + cechy mieszkania (piętro, metraż, liczba pokoi, ewentualnie numer u dewelopera).
2. **Adres → działka ewidencyjna**: geokodowanie ([Nominatim](https://nominatim.org/)) + [ULDK GUGiK](https://uldk.gugik.gov.pl/) (darmowe, bez klucza).
3. **Działka → księga budynku**: prospekt informacyjny dewelopera / dokumenty publiczne / zupełna treść księgi macierzystej (wpisy "Odłączenie").
4. **Księga budynku → lista lokali**: dział I-O, sekcja "Informacja o wyodrębnionych lokalach".
5. **Dopasowanie mieszkania** po metrażu i piętrze → **numer KW**, który oglądasz za darmo na ekw.ms.gov.pl.

## Wymagania

Skill steruje przeglądarką, bo strona EKW ma zabezpieczenie antybotowe i zwykłe pobranie strony nie przejdzie. Potrzebujesz jednego z:

- **Claude Code** lub **Claude Desktop (Cowork)** z serwerem **Playwright MCP** (skill sam sprawdzi i pomoże zainstalować), albo
- **Claude w Chrome** (rozszerzenie) - wtedy nic nie instalujesz, bo używa Twojej prawdziwej przeglądarki.

Szczegółowa instrukcja instalacji dla osób nietechnicznych jest w [references/preflight-playwright.md](references/preflight-playwright.md).

## Instalacja skilla

Skopiuj folder do katalogu skilli Claude:

```bash
git clone https://github.com/pielas-activy/znajdz-ksiege-wieczysta.git
cp -r znajdz-ksiege-wieczysta ~/.claude/skills/znajdz-ksiege-wieczysta
```

Potem w Claude po prostu poproś, np. *"znajdź księgę wieczystą dla ul. Przykładowa 5, mieszkanie na parterze, około 55 m2"* - skill uruchomi się sam.

## Zasady i granice (ważne)

Ten skill jest celowo wąski i ma wbudowane ograniczenia, których się trzyma:

- **Kończy się na numerze KW.** Dalej oglądasz księgę sam na oficjalnej, darmowej stronie.
- **Nie czyta i nie zbiera danych właścicieli.** Do dopasowania mieszkania wystarcza dział I-O (metraż, kondygnacja, izby). Dział II (właściciele, w tym PESEL) nie jest do tego potrzebny i skill go nie otwiera. Księgi są jawne, ale to narzędzie nie służy do wyciągania danych osobowych.
- **Nie namierza ludzi.** Skill nie pomaga szukać właścicieli po nazwisku ani w social media. To zamieniłoby narzędzie "sprawdź nieruchomość" w narzędzie do śledzenia osób po adresie.
- **Jest delikatny wobec serwisu EKW.** Robi odstępy między zapytaniami i nie zasypuje rządowego rejestru. Pojedyncze wyszukanie to kilkanaście zapytań.

## Zastrzeżenia

- Krok "znajdź księgę budynku" **nie zawsze wychodzi za darmo** (starsze budynki bez prospektów). Wtedy skill uczciwie mówi, że zostaje portal płatny albo ekspozytura sądu.
- Nie każde mieszkanie ma osobną księgę (spółdzielcze własnościowe prawo do lokalu czasem jej nie ma).
- Korzystasz na własną odpowiedzialność. Księgi wieczyste są jawne z mocy [ustawy o księgach wieczystych i hipotece](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19820190147), ale dane osobowe w nich zawarte podlegają ochronie - używaj zgodnie z prawem i tylko do uzasadnionych celów.

## Licencja

[MIT](LICENSE) - rób z tym co chcesz, bez gwarancji.
