#!/usr/bin/env node
/**
 * generate_report.js — Generator raportu DOCX dla skilla /analiza-rozumowania
 * =============================================================================
 *
 * Ten skrypt bierze JSON wyprodukowany przez `run_pipeline.py` i wytwarza
 * profesjonalny raport DOCX. Raport ma trzy kluczowe cele:
 *
 * (1) **Raportuje REALNE wyniki GTMØ** dla każdego segmentu:
 *     - Pełne F³ (D, S, E) — decyzje bramki są w ich bezpośrednim kontekście
 *     - Pełne K⁶ (θ_D, φ_D, θ_S, φ_S, θ_E, φ_E) z diagnostyką ρ i flagami
 *       ucieczki Julii. K⁶ jest kanonicznym rozszerzeniem GTMØ — bez niego
 *       raport nie oddaje pełnej informacji przestrzeni fazowej Φ⁹.
 *
 * (2) **Publikuje hashe SHA-256 na pierwszej stronie** (metadane):
 *     - input_hash (kanoniczny hash tekstu wejściowego po normalizacji EOL)
 *     - algorithm_fingerprint (hash wszystkich stałych GTMØ + wersji)
 *     - output_hash (hash pełnego wyniku, z wyłączeniem samego siebie)
 *     - segment_hash (per-segment, w tabeli każdego segmentu)
 *     Te hashe są narzędziem weryfikacji: dwa uruchomienia tego samego tekstu
 *     na tej samej wersji kodu DAJĄ identyczne hashe. Niezgodność = jakaś
 *     zmiana w algorytmie, w kodzie lub w samym dokumencie.
 *
 * (3) **Klasyfikuje argumentację** (wyjścia klasyfikatora):
 *     - Typ wnioskowania (nazwa ludzka + kod kategorii + funktor formalny)
 *     - Pewność (ZAKOTWICZONA | SŁABA | BRAK_SYGNAŁÓW | NIEROZSTRZYGALNY_GTMO)
 *     - Rozpoznane sygnały (z leksykonu, z dopasowanym fragmentem)
 *     - Rekonstrukcja P → W (dla implikacji — oznaczana [REKONSTRUKCJA])
 *     - Luki argumentacyjne (np. "analogia bez ratio legis")
 *
 * Użycie:
 *    node generate_report.js <input_json_path> <output_docx_path>
 *
 * Wymagania:
 *    - Node.js ≥ 14
 *    - biblioteka `docx` (npm install docx lub globalnie)
 */

const fs = require('fs');
const path = require('path');

// Biblioteka docx — próbujemy kilku ścieżek, żeby działała i przy globalnym,
// i przy lokalnym npm install, i w narzędziach typu Claude Code.
let docx;
const candidates = [
  'docx',
  '/usr/lib/node_modules/docx',
  '/usr/local/lib/node_modules/docx',
  path.join(process.env.HOME || '', '.npm-global/lib/node_modules/docx'),
];
for (const c of candidates) {
  try {
    docx = require(c);
    break;
  } catch (e) {
    // ignorujemy, próbujemy następną
  }
}
if (!docx) {
  console.error(
    '[BŁĄD] Biblioteka "docx" niedostępna. Zainstaluj: npm install -g docx'
  );
  process.exit(1);
}

const {
  Document,
  Packer,
  Paragraph,
  TextRun,
  HeadingLevel,
  Table,
  TableRow,
  TableCell,
  AlignmentType,
  BorderStyle,
  WidthType,
  PageBreak,
  LevelFormat,
  ShadingType,
} = docx;

// =============================================================================
// KONFIGURACJA STYLU
// =============================================================================

// Kolory semantyczne dla decyzji bramki — pozwalają błyskawicznie ocenić
// jakość segmentu przy przeglądaniu raportu.
const GATE_COLORS = {
  PASS: '2E7D32',              // zielony: wszystko w porządku
  NIEROZSTRZYGALNY: 'C62828',  // czerwony: segment odrzucony przez GTMØ
  ENTYM_SUSPECTED: 'F57C00',   // pomarańczowy: podejrzenie entymematu
  IMPL_SUSPECTED: 'F57C00',    // pomarańczowy: podejrzenie implikatury
};

const CERTAINTY_COLORS = {
  ZAKOTWICZONA: '2E7D32',
  SLABA: 'F57C00',                 // klucz bez polskich diakrytyków
  BRAK_SYGNALOW: '757575',
  NIEROZSTRZYGALNY_GTMO: 'C62828',
};

// Mapowanie polskich diakrytyków na klucze (Node czasem ma problem z literami)
function certaintyKey(cert) {
  if (!cert) return 'BRAK_SYGNALOW';
  return cert
    .replace(/SŁABA/g, 'SLABA')
    .replace(/BRAK_SYGNAŁÓW/g, 'BRAK_SYGNALOW')
    .replace(/BRAK SYGNAŁÓW/g, 'BRAK_SYGNALOW');
}

// =============================================================================
// POMOCNICZE BUILDERY PARAGRAFÓW
// =============================================================================

function makeText(text, options = {}) {
  return new TextRun({
    text: String(text),
    font: options.font || 'Calibri',
    size: options.size || 22,  // half-points → 11pt
    bold: options.bold || false,
    italic: options.italic || false,
    color: options.color || '000000',
  });
}

function makePara(runs, options = {}) {
  return new Paragraph({
    children: Array.isArray(runs) ? runs : [runs],
    heading: options.heading,
    alignment: options.alignment || AlignmentType.LEFT,
    spacing: options.spacing || { after: 120 },
    indent: options.indent,
  });
}

function makeH1(text) {
  return makePara(makeText(text, { bold: true, size: 32 }),
                  { heading: HeadingLevel.HEADING_1,
                    spacing: { before: 240, after: 240 } });
}

function makeH2(text) {
  return makePara(makeText(text, { bold: true, size: 26 }),
                  { heading: HeadingLevel.HEADING_2,
                    spacing: { before: 200, after: 160 } });
}

function makeH3(text) {
  return makePara(makeText(text, { bold: true, size: 22 }),
                  { heading: HeadingLevel.HEADING_3,
                    spacing: { before: 160, after: 120 } });
}

function makeCodeText(text) {
  return makeText(text, { font: 'Consolas', size: 18 });
}

function makeKeyValuePara(key, value, options = {}) {
  return makePara([
    makeText(key + ': ', { bold: true }),
    options.code ? makeCodeText(String(value))
                 : makeText(String(value), { color: options.color || '000000' }),
  ], { spacing: { after: 60 } });
}

// =============================================================================
// BUDOWANIE KOMPONENTÓW RAPORTU
// =============================================================================

function buildTitlePage(data) {
  const meta = data.meta || {};
  const summary = data.summary || {};
  const children = [];

  // Tytuł główny
  children.push(
    makePara(makeText('Analiza rozumowania', { bold: true, size: 44 }),
             { alignment: AlignmentType.CENTER,
               spacing: { before: 0, after: 240 } }),
  );
  children.push(
    makePara(makeText('Raport GTMØ (Φ⁹ = F³ × K⁶)', { size: 28, color: '555555' }),
             { alignment: AlignmentType.CENTER,
               spacing: { after: 480 } }),
  );

  // Metadane pipeline
  children.push(makeH2('Metadane analizy'));
  children.push(makeKeyValuePara('Wersja pipeline', meta.pipeline_version || '—'));
  children.push(makeKeyValuePara('Wersja GTMØ',     meta.gtmo_version || '—'));
  children.push(makeKeyValuePara('Środowisko',      meta.environment || '—'));
  children.push(makeKeyValuePara('Backend embeddingów',
                                 meta.backend || '—'));
  if (meta.char_ngram_dim) {
    children.push(makeKeyValuePara('Wymiar char-n-gram', meta.char_ngram_dim));
  }
  children.push(makeKeyValuePara('Domena',       meta.domain || 'auto'));
  children.push(makeKeyValuePara('Timestamp UTC', meta.timestamp_utc || '—'));
  children.push(makeKeyValuePara('Czas wykonania (s)',
                                 String(meta.elapsed_sec ?? '—')));
  children.push(makePara(makeText(' '))); // spacer

  // HASHE SHA-256 — centralnie wyeksponowane
  children.push(makeH2('Fingerprints SHA-256 (gwarancja deterministyczności)'));
  children.push(
    makePara(makeText(
      'Poniższe trzy hashe stanowią obiektywny dowód deterministyczności wyniku. '
      + 'Dwa uruchomienia pipeline na identycznym tekście, z identyczną wersją '
      + 'kodu, produkują identyczne hashe. Niezgodność jest sygnałem, że coś '
      + 'się zmieniło: tekst wejściowy, algorytm GTMØ, lub progi bramki.',
      { italic: true, size: 20 }),
      { spacing: { after: 160 } })
  );
  children.push(makeKeyValuePara('Input hash (SHA-256)',
                                 meta.input_hash || '—', { code: true }));
  children.push(makePara(makeText(
    '   Hash kanonicznie znormalizowanego tekstu wejściowego. Normalizacja: '
    + 'EOL → LF, strip białych znaków.',
    { italic: true, size: 18, color: '555555' }),
    { spacing: { after: 120 } }));
  children.push(makeKeyValuePara('Algorithm fingerprint (SHA-256)',
                                 meta.algorithm_fingerprint || '—',
                                 { code: true }));
  children.push(makePara(makeText(
    '   Hash wszystkich stałych GTMØ (Weierstrass, Julia, K⁶) plus progi '
    + 'adaptacyjne i wersja. Zmiana którejkolwiek wartości zmienia fingerprint.',
    { italic: true, size: 18, color: '555555' }),
    { spacing: { after: 120 } }));
  children.push(makeKeyValuePara('Output hash (SHA-256)',
                                 meta.output_hash || '—', { code: true }));
  children.push(makePara(makeText(
    '   Hash całego JSON-a wyniku (z wyłączeniem pól timestamp, elapsed i '
    + 'samych hashów). Globalny fingerprint wszystkich wyników analizy.',
    { italic: true, size: 18, color: '555555' }),
    { spacing: { after: 240 } }));

  // Podsumowanie numeryczne
  children.push(makeH2('Podsumowanie'));
  children.push(makeKeyValuePara('Liczba segmentów', summary.total_segments ?? 0));
  children.push(makeKeyValuePara('Gate PASS',                summary.pass ?? 0));
  children.push(makeKeyValuePara('Gate NIEROZSTRZYGALNY',    summary.nierozstrzygalny ?? 0));
  children.push(makeKeyValuePara('Gate ENTYM_SUSPECTED',     summary.entym_suspected ?? 0));
  children.push(makeKeyValuePara('Gate IMPL_SUSPECTED',      summary.impl_suspected ?? 0));
  children.push(makeKeyValuePara('Klasyfikacje ZAKOTWICZONE', summary.zakotwiczone ?? 0));
  children.push(makeKeyValuePara('Segmenty bez sygnałów',    summary.brak_sygnalow ?? 0));
  children.push(makeKeyValuePara('Łącznie zidentyfikowanych luk argumentacyjnych',
                                 summary.gaps_total ?? 0));

  // Rozkład typów wnioskowań
  const rtc = summary.reasoning_type_counts || {};
  const rtcKeys = Object.keys(rtc);
  if (rtcKeys.length > 0) {
    children.push(makeH3('Rozkład typów wnioskowań'));
    for (const k of rtcKeys.sort()) {
      children.push(makeKeyValuePara('  ' + k, rtc[k]));
    }
  }

  children.push(new Paragraph({ children: [new PageBreak()] }));
  return children;
}

function buildThresholdsSection(data) {
  const children = [];
  const t = data.thresholds || {};

  children.push(makeH2('Progi adaptacyjne bramki GTMØ'));
  children.push(
    makePara(makeText(
      'Bramka GTMØ używa progów wyznaczonych z rozkładu D, S, E w bieżącym '
      + 'dokumencie. Segmenty są klasyfikowane hierarchicznie: D (determinacja) '
      + '→ S (stabilność) → E (entropia). Safety floor ABS_D_MIN=0.40, '
      + 'ABS_S_MIN=0.30 zapobiega zerowym progom dla dokumentów jednorodnych.',
      { italic: true, size: 20 }),
      { spacing: { after: 160 } })
  );

  children.push(makeKeyValuePara(
    'D_thresh (percentyl 10 z D, floor 0.40)',
    (t.D_thresh ?? 0).toFixed(6),
    { code: true }));
  children.push(makeKeyValuePara(
    'S_thresh (percentyl 15 z S, floor 0.30)',
    (t.S_thresh ?? 0).toFixed(6),
    { code: true }));
  children.push(makeKeyValuePara(
    'E_thresh (percentyl 85 z E)',
    (t.E_thresh ?? 0).toFixed(6),
    { code: true }));

  // Percentyle referencyjne
  if (t.D_percentiles) {
    children.push(makePara(makeText(' ')));
    children.push(makeH3('Percentyle rozkładu D/S/E w dokumencie'));
    children.push(makeKeyValuePara(
      'D (p10 / p50 / p90)',
      `${t.D_percentiles.p10} / ${t.D_percentiles.p50} / ${t.D_percentiles.p90}`,
      { code: true }));
    children.push(makeKeyValuePara(
      'S (p15 / p50)',
      `${t.S_percentiles.p15} / ${t.S_percentiles.p50}`,
      { code: true }));
    children.push(makeKeyValuePara(
      'E (p50 / p85)',
      `${t.E_percentiles.p50} / ${t.E_percentiles.p85}`,
      { code: true }));
  }

  return children;
}

function buildSegmentSection(seg, idx) {
  const children = [];
  const cls = seg.classification || {};
  const phi9 = seg.phi9 || {};
  const f3 = phi9.F3 || {};
  const k6 = phi9.K6 || {};
  const k6diag = phi9.K6_diag || {};

  // Nagłówek segmentu z oznaczeniem gate
  const gateColor = GATE_COLORS[seg.gate] || '000000';
  children.push(makePara([
    makeText(`Segment ${seg.id}`, { bold: true, size: 26 }),
    makeText('  ['),
    makeText(seg.gate || '—', { bold: true, color: gateColor }),
    makeText(']'),
  ], { heading: HeadingLevel.HEADING_2,
       spacing: { before: 240, after: 120 } }));

  // Treść segmentu
  children.push(makeH3('Treść'));
  children.push(makePara(makeText(seg.text || '(pusty)'),
                         { spacing: { after: 160 },
                           indent: { left: 360 } }));

  // Metadane segmentu
  children.push(makeH3('Metadane'));
  children.push(makeKeyValuePara('Źródło granicy', seg.source_type || '—'));
  if (seg.meta_marker) {
    children.push(makeKeyValuePara('Meta-marker', seg.meta_marker));
  }
  children.push(makeKeyValuePara('Liczba tokenów słów', seg.n_tokens ?? 0));
  children.push(makeKeyValuePara('Pozycja w oryginale',
                                  `[${seg.char_start}, ${seg.char_end})`));
  children.push(makeKeyValuePara('Backend embeddingów', seg.backend || '—'));
  children.push(makeKeyValuePara('Kształt embeddingów',
                                  seg.embeddings_shape
                                    ? `(${seg.embeddings_shape.join(', ')})`
                                    : '—'));
  children.push(makeKeyValuePara('Segment hash (SHA-256)',
                                  seg.segment_hash || '—',
                                  { code: true }));

  // F³ — kanoniczne trzy wymiary fazowe
  children.push(makeH3('F³ (Determinacja · Stabilność · Entropia)'));
  children.push(
    makePara(makeText(
      'Pełne Φ⁹ kalkulowane z realnych embeddingów 4-warstwowym pipeline\'em '
      + 'GTMØ: RAW → Weierstrass → Consensus → Fusion. Wartości w [0, 1].',
      { italic: true, size: 18, color: '555555' }),
      { spacing: { after: 100 } })
  );
  children.push(makeKeyValuePara('D (Determinacja / kohezja)',
                                  (f3.D ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('S (Stabilność)',
                                  (f3.S ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('E (Entropia / dynamika)',
                                  (f3.E ?? 0).toFixed(6), { code: true }));

  // K⁶ — kierunki ucieczki Julii na trzech przekrojach zespolonych
  children.push(makeH3('K⁶ (kierunki fazowe Julia Set na przekrojach D/S/E)'));
  children.push(
    makePara(makeText(
      'Dla każdej osi F³ liczony jest osobny Julia escape (c = c_base·(1 + α·'
      + '(x+y)/2), c_base = -0.8 + 0.156i, α = 0.1). Kąty θ ∈ [0, π] (polarny), '
      + 'φ ∈ [0, 2π) (azymutalny). Topologicznie K⁶ ≈ S² × S² × S².',
      { italic: true, size: 18, color: '555555' }),
      { spacing: { after: 100 } })
  );
  children.push(makeKeyValuePara('θ_D (polarny, oś D, z₀ = S+iE)',
                                  (k6.theta_D ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('φ_D (azymutalny, oś D)',
                                  (k6.phi_D ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('θ_S (polarny, oś S, z₀ = D+iE)',
                                  (k6.theta_S ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('φ_S (azymutalny, oś S)',
                                  (k6.phi_S ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('θ_E (polarny, oś E, z₀ = D+iS)',
                                  (k6.theta_E ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('φ_E (azymutalny, oś E)',
                                  (k6.phi_E ?? 0).toFixed(6), { code: true }));

  // K⁶ diagnostyka — escape rates i flagi (Φ¹² kandydat)
  children.push(makeH3('K⁶ diagnostyka (Julia escape rates ρ)'));
  children.push(
    makePara(makeText(
      'Escape rate ρ = (1/n_escape)·log(|zₙ|/|z₀|) — miara szybkości ucieczki. '
      + 'Jeśli |zₙ| nie przekroczy 4 przez ' + '1000 iteracji, escaped=False '
      + 'i kąty są konwencjonalne zerami. Parametr ρ jest kandydatem do '
      + 'rozszerzenia Φ¹² (K⁹).',
      { italic: true, size: 18, color: '555555' }),
      { spacing: { after: 100 } })
  );
  children.push(makeKeyValuePara('ρ_D',
                                  (k6diag.rho_D ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('ρ_S',
                                  (k6diag.rho_S ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('ρ_E',
                                  (k6diag.rho_E ?? 0).toFixed(6), { code: true }));
  children.push(makeKeyValuePara('escaped D/S/E',
                                  `${k6diag.escaped_D} / ${k6diag.escaped_S} / ${k6diag.escaped_E}`,
                                  { code: true }));
  children.push(makeKeyValuePara('n_escape D/S/E',
                                  `${k6diag.n_escape_D} / ${k6diag.n_escape_S} / ${k6diag.n_escape_E}`,
                                  { code: true }));

  // Klasyfikacja
  children.push(makeH3('Klasyfikacja argumentacyjna'));
  const certColor = CERTAINTY_COLORS[certaintyKey(cls.certainty)] || '000000';
  children.push(makePara([
    makeText('Typ wnioskowania: ', { bold: true }),
    makeText(cls.reasoning_type || '—', { bold: true, color: '1565C0' }),
  ], { spacing: { after: 60 } }));
  children.push(makeKeyValuePara('Kategoria', cls.primary_kategoria || '—',
                                  { code: true }));
  children.push(makeKeyValuePara('Funktor formalny',
                                  cls.primary_funktor || '—', { code: true }));
  children.push(makePara([
    makeText('Pewność: ', { bold: true }),
    makeText(cls.certainty || '—', { color: certColor, bold: true }),
  ], { spacing: { after: 120 } }));

  // Sygnały
  const sigs = cls.signals || [];
  if (sigs.length > 0) {
    children.push(makeH3(`Rozpoznane sygnały (${sigs.length})`));
    for (const s of sigs) {
      children.push(makePara([
        makeText(`• ${s.id} `, { bold: true }),
        makeText(`(siła ${s.sila}): `),
        makeText(`"${s.matched_text}" — ${s.opis}`, { italic: true }),
      ], { spacing: { after: 60 }, indent: { left: 240 } }));
    }
  }

  // NOWE v3.0 — Gate explanation (synergia klasyfikator ↔ bramka GTMØ)
  const gateExpl = cls.gate_explanation || {};
  if (Object.keys(gateExpl).length > 0) {
    children.push(makeH3('Interpretacja wartości F³ w kontekście kategorii (v3.0)'));
    children.push(makePara(makeText(
      'Klasyfikator leksykonowy dostarcza gate_hints informujące, jak rozumieć '
      + 'wartości D/S/E w kontekście rozpoznanej kategorii. Niska S lub wysoka E '
      + 'może być WŁAŚCIWOŚCIĄ kategorii (np. reguły kolizyjne, klauzule ocenne), '
      + 'a nie anomalią sugerującą entymemat czy implikaturę.',
      { italic: true, size: 18, color: '555555' }),
      { spacing: { after: 80 } }));
    if (gateExpl.expect_low_S) {
      children.push(makePara([
        makeText('• ', { bold: true, color: '1565C0' }),
        makeText('expect_low_S = True', { bold: true }),
        makeText(' — niska stabilność S jest SPODZIEWANĄ właściwością tej kategorii. '
                 + 'Flaga ENTYM_SUSPECTED (jeśli ją pokazano powyżej) nie musi '
                 + 'wskazywać entymematu.'),
      ], { spacing: { after: 80 }, indent: { left: 240 } }));
    }
    if (gateExpl.expect_high_E) {
      children.push(makePara([
        makeText('• ', { bold: true, color: '1565C0' }),
        makeText('expect_high_E = True', { bold: true }),
        makeText(' — wysoka entropia E jest SPODZIEWANĄ właściwością tej kategorii. '
                 + 'Flaga IMPL_SUSPECTED (jeśli ją pokazano powyżej) nie musi '
                 + 'wskazywać implikatury konwersacyjnej.'),
      ], { spacing: { after: 80 }, indent: { left: 240 } }));
    }
    if (gateExpl.gate_suppression_reasons) {
      for (const reason of gateExpl.gate_suppression_reasons) {
        children.push(makePara([
          makeText('▸ ', { color: '1565C0' }),
          makeText(reason, { italic: true }),
        ], { spacing: { after: 60 }, indent: { left: 360 } }));
      }
    }
  }

  // NOWE v3.0 — Force override marker
  if (cls.decided_by_force_override) {
    children.push(makePara([
      makeText('⚡ ', { bold: true, color: 'C62828' }),
      makeText('Klasyfikacja zadecydowana przez force_override', { bold: true }),
      makeText(' — ta kategoria (np. definicja legalna) ma wbudowaną regułę '
               + 'bezwzględnego priorytetu nad innymi sygnałami.', { italic: true }),
    ], { spacing: { after: 120 }, indent: { left: 240 } }));
  }

  // Rekonstrukcja P → W
  const pExpl = cls.premises_explicit || [];
  const pImp = cls.premises_implicit || [];
  const conc = cls.conclusion;
  if (pExpl.length > 0 || pImp.length > 0 || conc) {
    children.push(makeH3('Rekonstrukcja struktury przesłanka → wniosek'));
    children.push(
      makePara(makeText(
        'Poniższe elementy są REKONSTRUKCJĄ automatyczną na podstawie '
        + 'wzorców leksykonowych — mogą wymagać weryfikacji eksperta.',
        { italic: true, size: 18, color: '555555' }),
        { spacing: { after: 100 } })
    );
    if (pExpl.length > 0) {
      children.push(makePara(makeText('Przesłanki explicit:', { bold: true }),
                              { spacing: { after: 60 } }));
      for (const p of pExpl) {
        children.push(makePara(makeText('• ' + p),
                                { spacing: { after: 40 }, indent: { left: 240 } }));
      }
    }
    if (pImp.length > 0) {
      children.push(makePara(makeText('Przesłanki implicit / rekonstruowane:', { bold: true }),
                              { spacing: { after: 60 } }));
      for (const p of pImp) {
        children.push(makePara(makeText('• ' + p),
                                { spacing: { after: 40 }, indent: { left: 240 } }));
      }
    }
    if (conc) {
      children.push(makePara([
        makeText('Wniosek (rekonstruowany): ', { bold: true }),
        makeText(conc, { italic: true }),
      ], { spacing: { after: 120 } }));
    }
  }

  // Luki argumentacyjne
  const gaps = cls.gaps || [];
  if (gaps.length > 0) {
    children.push(makeH3('Luki argumentacyjne / ostrzeżenia'));
    for (const g of gaps) {
      children.push(makePara([
        makeText('⚠ ', { bold: true, color: 'F57C00' }),
        makeText(g),
      ], { spacing: { after: 80 }, indent: { left: 240 } }));
    }
  }

  children.push(makePara(makeText(' '), { spacing: { after: 200 } }));
  return children;
}

function buildConsistencySection(data) {
  const children = [];
  const issues = data.consistency_issues || [];

  children.push(makeH2('Spójność argumentacji dokumentu'));

  if (issues.length === 0) {
    children.push(makePara(makeText(
      'Nie wykryto żadnych konfliktów metodologicznych ani luk globalnych '
      + 'w dokumencie.',
      { color: '2E7D32' })));
    return children;
  }

  children.push(
    makePara(makeText(
      `Wykryto ${issues.length} potencjalnych problemów z spójnością. Każdy `
      + 'wymaga weryfikacji eksperta — klasyfikator heurystyczny flaguje '
      + 'kandydatów, a nie stwierdza definitywnych błędów.',
      { italic: true, size: 20 }),
      { spacing: { after: 160 } })
  );

  for (const issue of issues) {
    const severityColor = issue.severity === 'ERROR' ? 'C62828'
                       : issue.severity === 'WARNING' ? 'F57C00'
                       : '1565C0';
    children.push(makePara([
      makeText(`[${issue.severity}] `, { bold: true, color: severityColor }),
      makeText(issue.type, { bold: true }),
    ], { spacing: { after: 60 } }));
    children.push(makePara(makeText('   ' + issue.description),
                            { spacing: { after: 160 } }));
  }
  return children;
}

function buildInterpretationGuide() {
  const children = [];
  children.push(makeH2('Klucz interpretacyjny'));
  children.push(makePara(makeText(
    'Skrócone wyjaśnienie pojęć używanych w raporcie, dla użytkownika '
    + 'zapoznającego się z metodologią GTMØ po raz pierwszy.',
    { italic: true, size: 20 }),
    { spacing: { after: 160 } }));

  children.push(makeH3('Bramka (gate)'));
  children.push(makePara([makeText('• '), makeText('PASS', { bold: true, color: '2E7D32' }),
    makeText(' — segment przeszedł wszystkie progi; klasyfikator leksykonowy działa normalnie.')]));
  children.push(makePara([makeText('• '),
    makeText('NIEROZSTRZYGALNY', { bold: true, color: 'C62828' }),
    makeText(' — D (determinacja) poniżej progu. Segment zbyt heterogeniczny — klasyfikator nie jest uruchamiany, bo jego wyniki byłyby zaszumione.')]));
  children.push(makePara([makeText('• '),
    makeText('ENTYM_SUSPECTED', { bold: true, color: 'F57C00' }),
    makeText(' — S (stabilność) poniżej progu. Segment może zawierać ukrytą (niewyrażoną) przesłankę — entymemat.')]));
  children.push(makePara([makeText('• '),
    makeText('IMPL_SUSPECTED', { bold: true, color: 'F57C00' }),
    makeText(' — E (entropia) powyżej progu. Segment może komunikować treść nie wprost — implikatura konwersacyjna.'),
  ], { spacing: { after: 200 } }));

  children.push(makeH3('Pewność klasyfikacji'));
  children.push(makePara([makeText('• '), makeText('ZAKOTWICZONA', { bold: true, color: '2E7D32' }),
    makeText(' — przynajmniej jeden sygnał siły A (wysoka pewność leksykonowa).')]));
  children.push(makePara([makeText('• '), makeText('SŁABA', { bold: true, color: 'F57C00' }),
    makeText(' — tylko sygnały siły B (słabsze wzorce, wieloznaczne).')]));
  children.push(makePara([makeText('• '), makeText('BRAK_SYGNAŁÓW', { bold: true, color: '757575' }),
    makeText(' — żaden wzorzec z leksykonu nie pasuje. Segment może być opisowy.')]));
  children.push(makePara([makeText('• '), makeText('NIEROZSTRZYGALNY_GTMO', { bold: true, color: 'C62828' }),
    makeText(' — bramka GTMØ odrzuciła segment; klasyfikacja pominięta.'),
  ], { spacing: { after: 200 } }));

  return children;
}

// =============================================================================
// GŁÓWNA FUNKCJA
// =============================================================================

async function main() {
  if (process.argv.length < 4) {
    console.error('Użycie: node generate_report.js <input_json> <output_docx>');
    process.exit(1);
  }

  const inputPath = process.argv[2];
  const outputPath = process.argv[3];

  if (!fs.existsSync(inputPath)) {
    console.error(`[BŁĄD] Plik wejściowy nie istnieje: ${inputPath}`);
    process.exit(1);
  }

  const jsonText = fs.readFileSync(inputPath, 'utf-8');
  let data;
  try {
    data = JSON.parse(jsonText);
  } catch (e) {
    console.error(`[BŁĄD] JSON niepoprawny: ${e.message}`);
    process.exit(1);
  }

  // Obsługa pustego wyniku
  if (data.error) {
    const doc = new Document({
      sections: [{
        properties: {},
        children: [
          makeH1('Analiza rozumowania — błąd'),
          makePara(makeText(data.error, { color: 'C62828', bold: true })),
        ],
      }]
    });
    const buf = await Packer.toBuffer(doc);
    fs.writeFileSync(outputPath, buf);
    console.log(`[OK] Zapisano raport błędu: ${outputPath}`);
    return;
  }

  // Budujemy pełny raport
  const sectionChildren = [];
  sectionChildren.push(...buildTitlePage(data));
  sectionChildren.push(...buildThresholdsSection(data));

  sectionChildren.push(makeH1('Analiza segmentów'));
  const segments = data.segments || [];
  for (let i = 0; i < segments.length; i++) {
    sectionChildren.push(...buildSegmentSection(segments[i], i));
  }

  sectionChildren.push(...buildConsistencySection(data));
  sectionChildren.push(...buildInterpretationGuide());

  const doc = new Document({
    creator: 'Ønderstand.ai / skill /analiza-rozumowania',
    title: 'Analiza rozumowania — raport GTMØ',
    description: 'Raport z analizy argumentacyjnej polskiego tekstu prawnego',
    sections: [{
      properties: {
        page: {
          margin: { top: 1000, right: 1000, bottom: 1000, left: 1000 },
        },
      },
      children: sectionChildren,
    }],
  });

  const buffer = await Packer.toBuffer(doc);
  fs.writeFileSync(outputPath, buffer);
  console.log(`[OK] Zapisano raport: ${outputPath}`);
  console.log(`  Segmentów: ${segments.length}`);
  console.log(`  Bajtów:    ${buffer.length}`);
  console.log(`  Output hash: ${data.meta?.output_hash?.substring(0, 24)}...`);
}

main().catch(err => {
  console.error('[BŁĄD FATAL]', err);
  process.exit(1);
});
