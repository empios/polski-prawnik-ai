# Plugin: Polski Prawnik AI (`polski-prawnik-ai`)

Kompletny pakiet prawniczy dla Antigravity obejmujący prawo polskie i unijne (źródła prawa, orzecznictwo, umowy, kalkulatory, rejestry publiczne, strategię procesową, lokalną anonimizację oraz redakcję stylu prawniczego).

## Zawartość Pakietu

- **Serwer MCP (`polski-prawnik-ai-mcp`):** 20 narzędzi łączących `prawnik-mcp` (MIT), `legal-cite-pl` (Apache-2.0), `krs-verify` (Apache-2.0), `stillaw` (MIT) oraz `pyekw` (MIT).
- **6 Skilli Domenowych (`skills/`):**
  1. `prawo-zrodla-i-weryfikacja`
  2. `umowy-i-audyt-kontraktow`
  3. `kalkulatory-i-rejestry`
  4. `proces-i-procedury-specjalne`
  5. `anonimizacja-i-tajemnica`
  6. `redakcja-i-styl-prawniczy`
- **17 Agentów Specjalistycznych (`agents/`):** przygotowywanie pozwów, odpowiedzi na pozew, apelacji, wniosków procesowych, opinii prawnych, egzekucji, windykacji, spraw rodzinnych, spadkowych, pracowniczych, konsumenckich, RODO i arbitrażu.
- **Zawsze Aktywne Reguły (`rules/AGENTS.md`):** żelazny zakaz halucynacji przepisów i sygnatur, obowiązek weryfikacji czasowej (`as_of`), bramka *ius cogens* i ochrona tajemnicy zawodowej.
