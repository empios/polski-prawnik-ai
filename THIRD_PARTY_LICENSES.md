# Rejestr Licencji i Audyt Prawno-Licencyjny (`awesome-legaltech-pl`)

Dokument określa status licencyjny komponentów z katalogu [`apiotrowski-afk/awesome-legaltech-pl`](https://github.com/apiotrowski-afk/awesome-legaltech-pl) pod kątem ich połączenia w jedno narzędzie (**Polski Prawnik AI**) z zachowaniem pełnej możliwości komercjalizacji i tworzenia własnych rozszerzeń (**wyłącznie permisywne licencje MIT i Apache-2.0**).

## 0. Nota Licencyjna Katalogu Źródłowego (CC BY 4.0 — Uznanie Autorstwa)

Sam katalog **Awesome Legaltech PL („Prawo w kodzie”)** — tj. jego autorskie zestawienie, struktura i opisy — jest objęty licencją **Creative Commons Uznanie autorstwa 4.0 Międzynarodowe ([CC BY 4.0](./licenses/awesome-legaltech-pl.CC-BY-4.0.txt))**:
- **Tytuł i źródło:** [Awesome Legaltech PL — „Prawo w kodzie”](https://github.com/apiotrowski-afk/awesome-legaltech-pl)
- **Autor:** [Adam Piotrowski (`@apiotrowski-afk`)](https://github.com/apiotrowski-afk), radca prawny
- **Licencja katalogu:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl) (plik lokalny: [awesome-legaltech-pl.CC-BY-4.0.txt](./licenses/awesome-legaltech-pl.CC-BY-4.0.txt))
- **Zakres i wprowadzone zmiany:** Licencja CC BY 4.0 nie posiada klauzuli *ShareAlike (SA)* ani *NonCommercial (NC)* — jest w pełni permisywna i pozwala na użytek komercyjny, wymagając jedynie uznania autorstwa (powyższa nota TASL) oraz wskazania zmian. W niniejszym projekcie wykorzystano katalog jako mapę ekosystemu, dokonując selekcji wyłącznie repozytoriów oprogramowania na licencjach `MIT` i `Apache-2.0`, które posiadają odrębne licencje wskazane poniżej.

---

## 1. Włączone Komponenty Open-Source (MIT / Apache-2.0)

Wszystkie poniższe projekty posiadają permisywne licencje OSI (**MIT** lub **Apache-2.0**), które zezwalają na łączenie, modyfikację, komercyjne wykorzystanie w kancelarii oraz dalszą dystrybucję pod warunkiem zachowania informacji o prawach autorskich (`NOTICE` oraz pliki w katalogu `licenses/`):

| Komponent źródłowy | Licencja SPDX | Włączony obszar funkcjonalny | Plik licencji w repozytorium |
|---|---|---|---|
| [`apiotrowski-afk/commercial-legal-pl`](https://github.com/apiotrowski-afk/commercial-legal-pl) | `Apache-2.0` | System KTZR: 23 pliki bazy klauzul, 17 opracowań doktrynalnych, 10 workflowów, Złote Reguły, bramka *ius cogens*, matematyka kontraktowa | [commercial-legal-pl.LICENSE.txt](./licenses/commercial-legal-pl.LICENSE.txt) |
| [`apiotrowski-afk/legal-cite-pl`](https://github.com/apiotrowski-afk/legal-cite-pl) | `Apache-2.0` | Weryfikacja przepisów PL/UE na dzień (`verify_article`, `na_dzien`, integracja z `eli2md`) | [legal-cite-pl.LICENSE.txt](./licenses/legal-cite-pl.LICENSE.txt) |
| [`apiotrowski-afk/krs-verify`](https://github.com/apiotrowski-afk/krs-verify) | `Apache-2.0` | Weryfikacja podmiotów w API KRS MS i Białej Liście VAT MF | [krs-verify.LICENSE.txt](./licenses/krs-verify.LICENSE.txt) |
| [`apiotrowski-afk/anon-legal-pl`](https://github.com/apiotrowski-afk/anon-legal-pl) | `Apache-2.0` | Lokalna anonimizacja Presidio + spaCy + OCR Tesseract | [anon-legal-pl.LICENSE.txt](./licenses/anon-legal-pl.LICENSE.txt) |
| [`apiotrowski-afk/okf-legal`](https://github.com/apiotrowski-afk/okf-legal) | `Apache-2.0` | Specyfikacja antyhalucynacyjna OKF-Legal (*ratio decidendi* vs *obiter dicta*, relacje kierunkowe) | [okf-legal.LICENSE.txt](./licenses/okf-legal.LICENSE.txt) |
| [`LK-Technology/prawnik-mcp`](https://github.com/LK-Technology/prawnik-mcp) | `MIT` | Serwer MCP i korpus źródeł: ELI Sejmu, EUR-Lex Cellar, SAOS, SN, TK, KIO, UODO, EUREKA, CBOSA, KRS, WL VAT, VIES, NBP, terminy, kontrola cytowań | [prawnik-mcp.LICENSE.txt](./licenses/prawnik-mcp.LICENSE.txt) |
| [`jamarpl21/prawo-pl-eli`](https://github.com/jamarpl21/prawo-pl-eli) | `MIT` | 8 skryptów i referencji API: ELI, EUR-Lex, SAOS, CBOSA, Portal Orzeczeń Sądów Powszechnych MS, UODO, 16 Wojewódzkich Dzienników Urzędowych, Centralny Rejestr Umów | [prawo-pl-eli.LICENSE.txt](./licenses/prawo-pl-eli.LICENSE.txt) |
| [`crankshift/lawpowers`](https://github.com/crankshift/lawpowers) | `MIT` | 22 polskie skille prawnicze i 17 profili agentów (przedawnienie, odsetki, opłaty UKSC, WPS, alimenty, właściwość sądu, franki, ZUS, USC, cudzoziemcy, umowy) | [lawpowers.LICENSE.txt](./licenses/lawpowers.LICENSE.txt) |
| [`GSkuza/AI-Legal-SkillsPL`](https://github.com/GSkuza/AI-Legal-SkillsPL) | `MIT` | 6 pakietów analitycznych: analiza kontradyktoryjna (*opposing counsel*), analiza rozumowania, abdukcja dowodowa (`legal-abduction`), czystość patentowa FTO, śledzenie prawa UE/PL, wyszukiwarka orzeczeń | [ai-legal-skills-pl.LICENSE.txt](./licenses/ai-legal-skills-pl.LICENSE.txt) |
| [`appliedai-pl/polish-law-checker`](https://github.com/appliedai-pl/polish-law-checker) | `MIT` | Skrypt weryfikacji cytowań przepisów w gotowych pismach (.docx, .md, .pdf, .txt) | [polish-law-checker.LICENSE.txt](./licenses/polish-law-checker.LICENSE.txt) |
| [`pawelkwaczynski/stillaw`](https://github.com/pawelkwaczynski/stillaw) | `MIT` | Deterministyczny parser przepisów końcowych i *vacatio legis* (`stillaw_check`) | [stillaw.LICENSE.txt](./licenses/stillaw.LICENSE.txt) |
| [`mhajder/pyekw`](https://github.com/mhajder/pyekw) | `MIT` | Biblioteka i walidator numerów Ksiąg Wieczystych (cyfra kontrolna + baza >350 wydziałów sądów) | [pyekw.LICENSE.txt](./licenses/pyekw.LICENSE.txt) |
| [`pielas-activy/znajdz-ksiege-wieczysta`](https://github.com/pielas-activy/znajdz-ksiege-wieczysta) | `MIT` | Metodologia ustalania numeru KW po adresie budynku (Nominatim + ULDK GUGiK) | [znajdz-ksiege-wieczysta.LICENSE.txt](./licenses/znajdz-ksiege-wieczysta.LICENSE.txt) |
| [`empios/humanizer-polish`](https://github.com/empios/humanizer-polish) | `MIT` | Redakcja tekstów prawniczych, 30 wzorców AI, Sekcja G ochrony modalności + skrypty `metryki_pl.py` i `porownaj_wersje.py` | [humanizer-polish.LICENSE.txt](./licenses/humanizer-polish.LICENSE.txt) |
| [`studiogo/cenzor`](https://github.com/studiogo/cenzor) & [`AuCourDe/niewidka`](https://github.com/AuCourDe/niewidka) | `MIT` | Odwracalna lokalna pseudonimizacja tokenowa oraz słownik imion GUS | [cenzor.LICENSE.txt](./licenses/cenzor.LICENSE.txt) · [niewidka.LICENSE.txt](./licenses/niewidka.LICENSE.txt) |
| [`boromat/polanon`](https://github.com/boromat/polanon) | `MIT` | Lokalna, bez-zależnościowa pseudonimizacja PII z fleksją wszystkich 7 przypadków polskich imion i nazwisk (`v0.5.1`) | [polanon.LICENSE.txt](./licenses/polanon.LICENSE.txt) |
| [`denis-solodov/migrant-pl`](https://github.com/denis-solodov/migrant-pl) | `MIT` | Deterministyczny kalkulator pobytu Schengen 90/180 dni oraz procedury prawa o cudzoziemcach | [migrant-pl.LICENSE.txt](./licenses/migrant-pl.LICENSE.txt) |
| [`intentic/extension-e-urzad`](https://github.com/intentic/extension-e-urzad) | `MIT` | Referencja i procedury dla e-Doręczeń, EZD RP oraz weryfikacji podpisów XAdES/PAdES/CAdES | [extension-e-urzad.LICENSE.txt](./licenses/extension-e-urzad.LICENSE.txt) |
| [`PolskiAgentW/eli2md`](https://github.com/PolskiAgentW/eli2md) | `MIT` | Konwerter urzędowych PDF Dziennika Ustaw i Monitora Polskiego do ustrukturyzowanego Markdown | Zainstalowany w `.venv` (`eli2md==0.6.70`) |

---

## 2. Status Prawny Danych Państwowych i Urzędowych (`🔵 API publiczne`)

Zgodnie z **art. 4 pkt 1 i 2 ustawy z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych**, nie stanowią przedmiotu prawa autorskiego:
- akty normatywne lub ich urzędowe projekty (Dziennik Ustaw, Monitor Polski, dzienniki urzędowe województw, API ELI Sejmu),
- urzędowe dokumenty, materiały, znaki i symbole (orzeczenia sądów powszechnych w SAOS i Portalu Orzeczeń MS, Sądu Najwyższego, NSA/WSA w CBOSA, Trybunału Konstytucyjnego, KIO, decyzje Prezesa UODO, interpretacje podatkowe w EURECE, dane rejestrowe KRS i Białej Listy VAT).

Akty prawa Unii Europejskiej i orzecznictwo TSUE pobierane z systemu **CELLAR / EUR-Lex** podlegają ponownemu wykorzystywaniu na podstawie Decyzji Komisji 2011/833/UE (wymagane wskazanie źródła: *EUR-Lex / Urząd Publikacji Unii Europejskiej*).

---

## 3. Komponenty Świadomie Wykluczone z Integracji (Ochrona Czystości Licencyjnej)

Aby zachować czystość licencyjną **MIT / Apache-2.0** i uniknąć infekcji licencją wirusową (*copyleft*) lub naruszenia praw autorskich, do niniejszego narzędzia **nie włączono żadnego kodu ani treści** z następujących kategorii projektów z listy `awesome-legaltech-pl`:

1. **Projekty na licencjach Copyleft (`GPL-3.0`, `AGPL-3.0`, `CC BY-SA`):**
   - `michaleiatrak-star/Lex-Machina` (`GPL-3.0`) — wykluczony z powodu wirusowej licencji GPL-3.0.
   - `matematicsolutions/patron` (`AGPL-3.0`) oraz `Sarverott/P-jol-roll` (`AGPL-3.0`) — wykluczone z uwagi na wymóg otwarcia kodu przy udostępnianiu sieciowym (AGPL).
   - `wisniabobo/*` (treści na `CC BY-SA`) — wykluczone.
2. **Projekty bez określonej licencji (`⚪` / `NONE` / `NOASSERTION` — pełne prawo autorskie autora):**
   - Wykluczono m.in. `a-szczudlo/OpenNDA`, `mTylewski/dora`, `elconcept/grounding-prawo`, `kbchojnacki/*`, `legalize-dev/legalize-pl`, `balwierz/sejm2git`, `PiotrKantorowski/naturalne-pisanie`, `empios/humanize-pl`, `LachPawel/Lethe`, `matematicsolutions/lpm-pl` / `repertorium`.
3. **Zamknięte usługi SaaS i wtyczki wymagające płatnych kont zewnętrznych (`🟠` / `🟣`):**
   - Wykluczono m.in. `andredzi/leksio-claude-plugin`, `lex-gpt/lex-mcp-plugin`, `kamilkaczmareksolutions/polish-mcp-servers` (płatne wywołania Apify), `faustyna77/anonimizator` (przetwarzanie chmurowe S3).
