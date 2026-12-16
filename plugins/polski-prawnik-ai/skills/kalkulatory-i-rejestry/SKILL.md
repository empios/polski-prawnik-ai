---
name: kalkulatory-i-rejestry
description: >-
  Deterministyczne obliczenia prawnicze oraz weryfikacja w polskich rejestrach publicznych:
  przedawnienie roszczeń (art. 117–125 KC, koniec roku kalendarzowego, reforma 2018), odsetki ustawowe
  (art. 359 KC), za opóźnienie (art. 481 KC) i w transakcjach handlowych B2B (ustawa z 08.03.2013 r. +
  rekompensata 40/70/100 EUR wg kursu NBP), opłaty sądowe (UKSC art. 13 i 19), Wartość Przedmiotu Sporu
  (WPS art. 19–26 KPC), terminy procesowe i materialne (KC/KPC, KPA, Ordynacja podatkowa z dniami wolnymi),
  alimenty, KRS, Biała Lista Podatników VAT, VIES oraz Księgi Wieczyste (walidacja pyekw i ustalanie KW po adresie).
---

# Kalkulatory Prawnicze i Rejestry Publiczne (KRS, VAT, NBP, Księgi Wieczyste)

Modele językowe mylą się w arytmetyce dat, odsetek i sum kontrolnych. Ten skill zastępuje zgadywanie deterministycznym kodem oraz bezpośrednimi zapytaniami do rejestrów publicznych (licencje **MIT** i **Apache-2.0**).

---

## Żelazna Reguła: Policz Skryptem lub Narzędziem MCP, Nigdy w Pamięci

Każde wyliczenie odsetek, opłaty sądowej, terminu procesowego, daty przedawnienia, kursu waluty NBP lub sumy kontrolnej (NIP, REGON, PESEL, KRS, IBAN, KW) **musi** zostać wykonane przez skrypt [scripts/kalkulatory_prawne.py](./scripts/kalkulatory_prawne.py) albo narzędzie serwera MCP `polski-prawnik-ai-mcp`.

---

## 1. Deterministyczny Skrypt CLI (`scripts/kalkulatory_prawne.py`)

Uruchamiaj z poziomu katalogu skilla (`python scripts/kalkulatory_prawne.py <podkomenda>`):

### A. Odsetki (`odsetki`) — 3 reżimy + rekompensata 40/70/100 EUR z tabelą NBP
Automatycznie dzieli okres opóźnienia na podokresy według historycznych uchwał RPP (stopy referencyjnej NBP), a dla transakcji handlowych B2B stosuje stopę z 1 stycznia / 1 lipca oraz pobiera kurs średni EUR z ostatniego dnia roboczego miesiąca poprzedzającego miesiąc wymagalności:
```bash
python scripts/kalkulatory_prawne.py odsetki \
  --kwota 25000 --wymagalnosc 2025-03-15 --do-dnia 2026-11-18 --rezim handlowe_b2b
```
- Dostępne reżimy (`--rezim`): `opoznienie_481` (art. 481 § 2 KC: ref + 5,5 pp), `ustawowe_359` (art. 359 § 2 KC: ref + 3,5 pp), `handlowe_b2b` (art. 4a ustawy z 08.03.2013 r.: ref + 8 pp + rekompensata 40/70/100 EUR). Dodaj `--maksymalne` dla stawek maksymalnych (2×).

### B. Opłata Sądowa (`oplata-sadowa`) — art. 13 i 19 UKSC
Oblicza opłatę z uwzględnieniem zaokrąglenia WPS w górę do pełnego złotego (art. 21 KPC), progów z art. 13 ust. 1 UKSC (do 20 000 zł), opłaty stosunkowej 5% powyżej 20 000 zł (max 200 000 zł) oraz ułamków procesowych:
```bash
python scripts/kalkulatory_prawne.py oplata-sadowa \
  --wps 48500 --tryb nakazowy
```
- Dostępne tryby (`--tryb`): `zwykly` (1/1), `nakazowy` (1/4), `epu` (1/4), `zarzuty_nakazowy` (3/4), `sprzeciw_zaoczny` (1/2), `zazalenie` (1/5), `sprzeciw_upominawczy` (0 zł).

### C. Przedawnienie Roszczeń (`przedawnienie`) — art. 118 KC i szczególne
Uwzględnia skrócenie terminu z 10 do 6 lat (reforma z 09.07.2018 r.), regułę końca roku kalendarzowego dla terminów $\ge 2$ lat, wyłączenie reguły końca roku w prawie pracy (art. 291 KP) oraz badanie przedawnienia z urzędu wobec konsumenta (art. 117 § $2^1$ KC):
```bash
python scripts/kalkulatory_prawne.py przedawnienie \
  --wymagalnosc 2022-05-10 --typ gospodarczy_3 --konsument
```
- Dostępne typy (`--typ`): `ogolny_6`, `gospodarczy_3`, `sprzedaz_b2b_2`, `dzielo_2`, `praca_3`, `przewoz_1`, `najem_1`.

### D. Terminy Ustawowe i Procesowe (`termin`) — KC/KPC, KPA, Ordynacja podatkowa
Oblicza ostatni dzień terminu z przesunięcie z soboty, niedzieli lub dnia ustawowo wolnego od pracy (w tym Wielkanocy, Poniedziałku Wielkanocnego, Bożego Ciała oraz wolnej Wigilii od 2025 r.) na kolejny dzień roboczy:
```bash
python scripts/kalkulatory_prawne.py termin \
  --zdarzenie 2026-04-20 --ilosc 14 --jednostka dni --rezim kc_kpc
```

### E. Walidacja Numerów Rejestrowych i Ksiąg Wieczystych (`waliduj`)
Sprawdza sumy kontrolne NIP, REGON (9/14), PESEL (wraz z datą urodzenia i płcią), IBAN/NRB oraz numerów Ksiąg Wieczystych (kod sądu z ponad 350 wydziałów + cyfra kontrolna `pyekw`):
```bash
python scripts/kalkulatory_prawne.py waliduj WA1M/00123456/4
```

### F. Koszty Zastępstwa Procesowego (`koszty-zastepstwa`) — Rozporządzenia MS z 22.10.2015 r.
Oblicza stawki minimalne radcowskie/adwokackie dla I instancji (§ 2), postępowania upominawczego/nakazowego/EPU (§ 3), apelacji, zażalenia i skargi kasacyjnej (§ 10) wraz z opłatą skarbową od pełnomocnictwa (17 zł):
```bash
python scripts/kalkulatory_prawne.py koszty-zastepstwa --wps 80500 --etap pierwsza_instancja --z-oplata-skarbowa
```

### G. Kalkulator Pobytu w Strefie Schengen 90/180 (`schengen`) — `denis-solodov/migrant-pl` (MIT)
Oblicza liczbę wykorzystanych i pozostałych dni legalnego pobytu w kroczącym oknie 180 dni:
```bash
python scripts/kalkulatory_prawne.py schengen --na-dzien 2026-12-16 --pobyt 2026-07-01:2026-08-15 --pobyt 2026-10-01:2026-11-10
```

---

## 2. Narzędzia Rejestrowe i Kalkulacyjne w Serwerze MCP (`polski-prawnik-ai-mcp`)

| Narzędzie MCP | Co robi |
|---|---|
| `lookup_entity` | Kompleksowa karta podmiotu po NIP, REGON, KRS lub EU VAT: odpis KRS (reprezentacja, zarząd, prokura, upadłość/restrukturyzacja, sprawozdania), status na Białej Liście VAT na dzień `date`, weryfikacja rachunku bankowego `bank_account` (TAK/NIE) oraz VIES. |
| `verify_entity_krs` / `verify_entity_by_nip` / `verify_entity_by_regon` | Bezpośredni odczyt z API KRS Ministerstwa Sprawiedliwości i Białej Listy MF (z pełnymi imionami i nazwiskami reprezentantów z WL MF). |
| `validate_kw` / `extract_kw_from_text` / `search_kw_courts` | Walidacja numeru Księgi Wieczystej, wyliczanie poprawnej cyfry kontrolnej przy literówce, ekstrakcja KW z tekstu i wyszukiwanie kodów wydziałów wieczystoksięgowych. |
| `compute_deadline` | Kalkulator terminów procesowych i podatkowych wprost w serwerze MCP. |
| `exchange_rate` | Pobranie kursu średniego NBP (Tabela A lub B) z ostatniego dnia roboczego przed zdarzeniem (pod art. 358 KC, art. 31a ustawy o VAT, art. 11a PIT). |

---

## 3. Referencje Merytoryczne (Progressive Disclosure)

Przed zastosowaniem kalkulatora w złożonym stanie faktycznym przeczytaj odpowiednią referencję:
- **Przedawnienie roszczeń (przerwanie, zawieszenie, przepisy przejściowe 2018, zarzut vs z urzędu):** [references/checking-przedawnienie.md](./references/checking-przedawnienie.md)
- **Trzy reżimy odsetek, anatocyzm (art. 482 KC), odsetki od kar umownych i rekompensata B2B:** [references/calculating-odsetki.md](./references/calculating-odsetki.md)
- **Opłaty sądowe UKSC (zwolnienia ustawowe art. 95–96, wniosek o zwolnienie art. 102, zwrot opłaty art. 79):** [references/calculating-oplata-sadowa.md](./references/calculating-oplata-sadowa.md)
- **Ustalanie Wartości Przedmiotu Sporu (WPS — art. 19–26 KPC, świadczenia powtarzające się, kumulacja):** [references/determining-wps.md](./references/determining-wps.md)
- **Wyliczanie i dochodzenie alimentów (art. 133–135 KRO):** [references/calculating-alimenty.md](./references/calculating-alimenty.md)
- **Wyszukiwanie w KRS i interpretacja odpisu pełnego/aktualnego:** [references/searching-krs.md](./references/searching-krs.md)
- **Ustalanie numeru Księgi Wieczystej po samym adresie budynku (Nominatim + ULDK GUGiK + księga macierzysta):** [references/znajdz-ksiege-wieczysta.md](./references/znajdz-ksiege-wieczysta.md)
