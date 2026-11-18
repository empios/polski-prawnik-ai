# Polski Prawnik AI (`polski-prawnik-ai`) — Uniwersalny Pakiet (Antigravity · Claude · ChatGPT)

Zunifikowany pakiet prawniczy dla polskiego i unijnego porządku prawnego, zbudowany z otwartych narzędzi z katalogu [`awesome-legaltech-pl`](https://github.com/apiotrowski-afk/awesome-legaltech-pl) **wyłącznie na permisywnych licencjach MIT oraz Apache-2.0**.

Pakiet jest **w 100% wieloplatformowy** i gotowy do użycia w trzech ekosystemach:
1. **Google Antigravity (AGY)** — natywny plugin (`plugin.json` + `.agents/plugins.json` + `mcp_config.json` + `GEMINI.md`).
2. **Anthropic Claude** — natywny plugin **Claude Code** (`.claude-plugin/marketplace.json` + `.mcp.json` + `CLAUDE.md`), **Claude Desktop** (MCP) oraz gotowe paczki `.skill` / `.zip` do wgrania w **Claude.ai** (`dist/claude-skills/`).
3. **OpenAI ChatGPT & Codex** — natywny plugin **OpenAI Codex CLI** (`.codex-plugin/plugin.json` + 17 agentów `.codex/agents/*.toml` + `AGENTS.md`), zdalny konektor **ChatGPT MCP (`/mcp`)** oraz kompletny zestaw do **ChatGPT Custom GPT + Actions + Code Interpreter** (`dist/chatgpt-custom-gpt/`).

---

## Szybka Instalacja per Platforma

### 1. Google Antigravity (AGY)
Po otwarciu katalogu projektu w Antigravity plugin jest wykrywany automatycznie dzięki [.agents/plugins.json](./.agents/plugins.json) oraz [.agents/plugins/marketplace.json](./.agents/plugins/marketplace.json):
- Manifest: [plugins/polski-prawnik-ai/plugin.json](./plugins/polski-prawnik-ai/plugin.json)
- Serwer MCP (STDIO): [plugins/polski-prawnik-ai/mcp_config.json](./plugins/polski-prawnik-ai/mcp_config.json)
- Instrukcje globalne: [GEMINI.md](./GEMINI.md) oraz [plugins/polski-prawnik-ai/rules/AGENTS.md](./plugins/polski-prawnik-ai/rules/AGENTS.md)

### 2. Claude (Claude Code · Claude Desktop · Claude.ai)
- **Claude Code (CLI / IDE):**
  ```bash
  /plugin marketplace add ./
  /plugin install polski-prawnik-ai@polski-prawnik-ai-marketplace
  ```
  Manifesty: [.claude-plugin/marketplace.json](./.claude-plugin/marketplace.json), [plugins/polski-prawnik-ai/.claude-plugin/plugin.json](./plugins/polski-prawnik-ai/.claude-plugin/plugin.json), [plugins/polski-prawnik-ai/.mcp.json](./plugins/polski-prawnik-ai/.mcp.json), [CLAUDE.md](./CLAUDE.md).
- **Claude.ai (Web / Desktop Skills):**
  W katalogu [dist/claude-skills/](./dist/claude-skills) znajduje się 6 gotowych archiwów `.skill` (oraz `.zip`), które można wgrać bezpośrednio w *Settings → Capabilities → Skills*:
  - `prawo-zrodla-i-weryfikacja.skill`
  - `umowy-i-audyt-kontraktow.skill`
  - `kalkulatory-i-rejestry.skill`
  - `proces-i-procedury-specjalne.skill`
  - `anonimizacja-i-tajemnica.skill`
  - `redakcja-i-styl-prawniczy.skill`
- **Claude Desktop (lokalny serwer MCP):**
  Skopiuj wpis z [dist/claude-skills/claude_desktop_config.example.json](./dist/claude-skills/claude_desktop_config.example.json) do swojego pliku `claude_desktop_config.json`.

### 3. ChatGPT i OpenAI Codex
- **OpenAI Codex CLI:**
  Codex automatycznie odczytuje plik [AGENTS.md](./AGENTS.md), manifest [plugins/polski-prawnik-ai/.codex-plugin/plugin.json](./plugins/polski-prawnik-ai/.codex-plugin/plugin.json) oraz **17 wyspecjalizowanych agentów TOML** w [plugins/polski-prawnik-ai/.codex/agents/](./plugins/polski-prawnik-ai/.codex/agents).
- **ChatGPT Custom GPT (Plus / Team / Enterprise / Pro):**
  Wszystkie pliki gotowe do utworzenia własnego Custom GPT znajdują się w [dist/chatgpt-custom-gpt/](./dist/chatgpt-custom-gpt):
  1. W polu **Instructions** wklej zawartość [INSTRUKCJE_CUSTOM_GPT.md](./dist/chatgpt-custom-gpt/INSTRUKCJE_CUSTOM_GPT.md) (4 884 znaki — poniżej limitu 8 000 znaków).
  2. W sekcji **Knowledge** wgraj 6 skonsolidowanych plików z [dist/chatgpt-custom-gpt/knowledge/](./dist/chatgpt-custom-gpt/knowledge) oraz skrypty Python z [dist/chatgpt-custom-gpt/code-interpreter/](./dist/chatgpt-custom-gpt/code-interpreter).
  3. Zaznacz **Web Browsing** oraz **Code Interpreter & Data Analysis** (dzięki temu ChatGPT wykonuje deterministyczne obliczenia przez `kalkulatory_prawne.py` i anonimizację przez `anonimizuj_dokument.py` we własnym piaskownicowym środowisku Pythona).
  4. *(Opcjonalnie — Actions / MCP)*: Uruchom serwer w trybie HTTP (`python plugins/polski-prawnik-ai/mcp-servers/bootstrap_mcp.py --http --port 8080` lub przez [Dockerfile](./Dockerfile)) i zaimportuj schemat [dist/chatgpt-custom-gpt/openapi.json](./dist/chatgpt-custom-gpt/openapi.json) w sekcji **Actions** (lub podłącz endpoint `/mcp` jako **ChatGPT MCP Connector**).

---

## Przebudowa Pakietów Dystrybucyjnych (`dist/`)

Po każdej edycji skilli, referencji lub agentów uruchom:
```bash
python scripts/build_universal_bundles.py
```

---

## Licencje i Uznanie Autorstwa (MIT · Apache-2.0 · CC BY 4.0)

- **Kod, skille, szablony i serwery MCP:** Zintegrowane wyłącznie z komponentów na permisywnych licencjach **Apache-2.0** oraz **MIT**. Pełny rejestr licencji i wykluczeń (GPL-3.0 / AGPL-3.0 / brak licencji) znajduje się w [THIRD_PARTY_LICENSES.md](./THIRD_PARTY_LICENSES.md), [NOTICE](./NOTICE) oraz w katalogu [licenses/](./licenses).
- **Katalog źródłowy (CC BY 4.0):** Dobór komponentów oparto na katalogu [Awesome Legaltech PL („Prawo w kodzie”)](https://github.com/apiotrowski-afk/awesome-legaltech-pl) autorstwa [Adama Piotrowskiego (`@apiotrowski-afk`)](https://github.com/apiotrowski-afk), udostępnionym na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl) ([awesome-legaltech-pl.CC-BY-4.0.txt](./licenses/awesome-legaltech-pl.CC-BY-4.0.txt)) — dokonano selekcji projektów na licencjach MIT/Apache-2.0 i ich integracji w architekturę wieloplatformowego pluginu.
