#!/usr/bin/env node
/**
 * generuj_raport_docx.js
 *
 * Generator DOCX dla skilla opposing-counsel-review.
 *
 * Wejście:  plik JSON zgodny ze schematem templates/json-schema.md
 * Wyjście:  plik DOCX z formatowaniem zgodnym z templates/docx-spec.md
 *
 * Wymagana biblioteka: docx (npm) v9.x
 *   npm install docx
 *
 * Użycie:
 *   node generuj_raport_docx.js <input.json> <output.docx>
 *
 * Krytyczne reguły docx-js v9 (zaimplementowane poniżej):
 *   1. PageNumber.CURRENT to enum, nie konstruktor → children: [PageNumber.CURRENT]
 *   2. ShadingType.CLEAR dla cieniowań — NIE SOLID
 *   3. WidthType.DXA dla szerokości — NIE PERCENTAGE
 *   4. Polskie cudzysłowy przez Unicode \u201E / \u201D — NIE proste "
 *   5. Brak \n w TextRun.text — wiele Paragraph zamiast tego
 *   6. Rozmiar w TextRun.size w half-points (28 = 14pt)
 *   7. Kolor bez # → color: "1F4E79"
 *   8. ExternalHyperlink dla linków (z ręcznym color + underline)
 */

const fs = require("fs");
const path = require("path");

const {
    Document,
    Paragraph,
    TextRun,
    AlignmentType,
    PageOrientation,
    PageNumber,
    Header,
    Footer,
    Table,
    TableRow,
    TableCell,
    WidthType,
    ShadingType,
    BorderStyle,
    HeadingLevel,
    Packer,
    ExternalHyperlink,
    TabStopType,
    TabStopPosition,
    LevelFormat,
    convertInchesToTwip,
} = require("docx");

// ============================================================================
// STAŁE WIZUALNE — patrz templates/docx-spec.md
// ============================================================================

const KOLORY = {
    GRANAT: "1F4E79",
    JASNY_NIEBIESKI: "EAF2FA",
    BIALY: "FFFFFF",
    SZARY_TEKST: "595959",
    CZERWONY_OSTRZEGAWCZY: "C00000",
    CZARNY: "000000",
    HIPERLINK: "0563C1",
};

const CZCIONKA = "Aptos";

const ROZMIARY = {
    TYTUL: 36,           // 18pt = 36 half-points
    H1: 28,              // 14pt
    H2: 24,              // 12pt
    ETYKIETA: 22,        // 11pt
    TEKST: 22,           // 11pt
    TABELA_NAGLOWEK: 22, // 11pt
    TABELA_KOMORKA: 20,  // 10pt
    STOPKA: 18,          // 9pt
};

const STRONA = {
    SZEROKOSC: 11906,
    WYSOKOSC: 16838,
    MARGINES: 1440,
    MARGINES_NAGLOWKA: 720,
    SZEROKOSC_OBSZARU_ROBOCZEGO: 9026, // 11906 - 1440 - 1440
};

// ============================================================================
// FUNKCJE POMOCNICZE
// ============================================================================

/**
 * Konwertuje proste cudzysłowy " " na polskie „ " używając Unicode.
 * KRYTYCZNE: docx-js wymaga Unicode escape, nie literalnych znaków polskich.
 */
function poprawCudzyslowy(tekst) {
    if (!tekst || typeof tekst !== "string") return tekst || "";
    let wynik = tekst;
    let otwarte = false;
    wynik = wynik.replace(/"/g, () => {
        otwarte = !otwarte;
        return otwarte ? "\u201E" : "\u201D";
    });
    return wynik;
}

/**
 * Tworzy standardowy TextRun z domyślną czcionką Aptos.
 */
function tekstRun(opcje) {
    return new TextRun({
        font: CZCIONKA,
        size: ROZMIARY.TEKST,
        ...opcje,
        text: opcje.text !== undefined ? poprawCudzyslowy(opcje.text) : opcje.text,
    });
}

/**
 * Akapit z prostym tekstem.
 */
function akapit(tekst, opcje = {}) {
    return new Paragraph({
        spacing: { before: 0, after: 120, ...opcje.spacing },
        alignment: opcje.alignment,
        pageBreakBefore: opcje.pageBreakBefore || false,
        children: [
            tekstRun({
                text: tekst,
                bold: opcje.bold,
                italics: opcje.italics,
                color: opcje.color,
                size: opcje.size || ROZMIARY.TEKST,
            }),
        ],
    });
}

/**
 * Pusty akapit (separator).
 */
function pustyAkapit() {
    return new Paragraph({
        children: [tekstRun({ text: "" })],
        spacing: { before: 0, after: 120 },
    });
}

/**
 * Nagłówek H1 — sekcja główna ("1. Główna teoria ataku").
 */
function naglowekH1(tekst, pageBreakBefore = false) {
    return new Paragraph({
        spacing: { before: 480, after: 240 },
        pageBreakBefore: pageBreakBefore,
        children: [
            tekstRun({
                text: tekst,
                bold: true,
                size: ROZMIARY.H1,
                color: KOLORY.GRANAT,
            }),
        ],
    });
}

/**
 * Nagłówek H2 — podsekcja ("3.1. Nazwa linii ataku").
 */
function naglowekH2(tekst) {
    return new Paragraph({
        spacing: { before: 360, after: 120 },
        children: [
            tekstRun({
                text: tekst,
                bold: true,
                size: ROZMIARY.H2,
                color: KOLORY.GRANAT,
            }),
        ],
    });
}

/**
 * Etykieta strukturalna ("WADA:", "ZNACZENIE PRAWNE:").
 * Używa nowego akapitu z pogrubionym napisem etykiety, po którym tekst.
 */
function etykietaZTekstem(etykieta, tekst, citationsRendered = null) {
    const children = [
        tekstRun({
            text: etykieta + " ",
            bold: true,
            size: ROZMIARY.ETYKIETA,
        }),
    ];

    if (citationsRendered && citationsRendered.length > 0) {
        // Tekst zawiera linki — używamy renderera z hiperlinkami
        for (const child of citationsRendered) {
            children.push(child);
        }
    } else {
        children.push(
            tekstRun({
                text: tekst,
                size: ROZMIARY.TEKST,
            })
        );
    }

    return new Paragraph({
        spacing: { before: 240, after: 60 },
        children: children,
    });
}

/**
 * Hiperlink w tekście.
 */
function hiperlink(tekstWidoczny, url) {
    return new ExternalHyperlink({
        link: url,
        children: [
            new TextRun({
                text: poprawCudzyslowy(tekstWidoczny),
                font: CZCIONKA,
                size: ROZMIARY.TEKST,
                color: KOLORY.HIPERLINK,
                underline: { type: "single", color: KOLORY.HIPERLINK },
            }),
        ],
    });
}

/**
 * Renderuje tekst, który może zawierać markdownowe linki [tekst](url).
 * Zwraca tablicę TextRun + ExternalHyperlink.
 */
function renderujTekstZLinkami(tekst) {
    if (!tekst) return [tekstRun({ text: "" })];

    const tekstPoprawiony = poprawCudzyslowy(tekst);
    const segmenty = [];

    // Regex dla markdown linków: [tekst](url)
    const regex = /\[([^\]]+)\]\(([^)]+)\)/g;
    let lastIndex = 0;
    let match;

    while ((match = regex.exec(tekstPoprawiony)) !== null) {
        // Tekst przed linkiem
        if (match.index > lastIndex) {
            const fragment = tekstPoprawiony.substring(lastIndex, match.index);
            if (fragment) {
                segmenty.push(
                    new TextRun({
                        text: fragment,
                        font: CZCIONKA,
                        size: ROZMIARY.TEKST,
                    })
                );
            }
        }

        // Sam link
        segmenty.push(hiperlink(match[1], match[2]));

        lastIndex = regex.lastIndex;
    }

    // Pozostały tekst po ostatnim linku
    if (lastIndex < tekstPoprawiony.length) {
        const fragment = tekstPoprawiony.substring(lastIndex);
        if (fragment) {
            segmenty.push(
                new TextRun({
                    text: fragment,
                    font: CZCIONKA,
                    size: ROZMIARY.TEKST,
                })
            );
        }
    }

    if (segmenty.length === 0) {
        segmenty.push(
            new TextRun({
                text: tekstPoprawiony,
                font: CZCIONKA,
                size: ROZMIARY.TEKST,
            })
        );
    }

    return segmenty;
}

/**
 * Akapit z tekstem mogącym zawierać linki markdown.
 */
function akapitZLinkami(tekst, opcje = {}) {
    return new Paragraph({
        spacing: { before: 0, after: 120, ...opcje.spacing },
        alignment: opcje.alignment,
        pageBreakBefore: opcje.pageBreakBefore || false,
        children: renderujTekstZLinkami(tekst),
    });
}

/**
 * Etykieta + tekst z linkami.
 */
function etykietaZTekstemZLinkami(etykieta, tekst) {
    const children = [
        new TextRun({
            text: etykieta + " ",
            bold: true,
            font: CZCIONKA,
            size: ROZMIARY.ETYKIETA,
        }),
        ...renderujTekstZLinkami(tekst),
    ];

    return new Paragraph({
        spacing: { before: 240, after: 60 },
        children: children,
    });
}

// ============================================================================
// HEADER I FOOTER
// ============================================================================

function buduHeader(skroconyTytul = "Opposing Counsel Review") {
    return new Header({
        children: [
            new Paragraph({
                tabStops: [
                    { type: TabStopType.RIGHT, position: TabStopPosition.MAX },
                ],
                children: [
                    new TextRun({
                        text: "DOKUMENT POUFNY \u2014 PRACA ROBOCZA PE\u0141NOMOCNIKA",
                        font: CZCIONKA,
                        size: ROZMIARY.STOPKA,
                        color: KOLORY.SZARY_TEKST,
                    }),
                    new TextRun({ text: "\t", font: CZCIONKA, size: ROZMIARY.STOPKA }),
                    new TextRun({
                        text: poprawCudzyslowy(skroconyTytul),
                        font: CZCIONKA,
                        size: ROZMIARY.STOPKA,
                        color: KOLORY.SZARY_TEKST,
                    }),
                ],
            }),
        ],
    });
}

function buduFooter() {
    return new Footer({
        children: [
            new Paragraph({
                alignment: AlignmentType.CENTER,
                children: [
                    new TextRun({
                        text: "Strona ",
                        font: CZCIONKA,
                        size: ROZMIARY.STOPKA,
                        color: KOLORY.SZARY_TEKST,
                    }),
                    new TextRun({
                        children: [PageNumber.CURRENT],   // ENUM, nie konstruktor!
                        font: CZCIONKA,
                        size: ROZMIARY.STOPKA,
                        color: KOLORY.SZARY_TEKST,
                    }),
                    new TextRun({
                        text: " z ",
                        font: CZCIONKA,
                        size: ROZMIARY.STOPKA,
                        color: KOLORY.SZARY_TEKST,
                    }),
                    new TextRun({
                        children: [PageNumber.TOTAL_PAGES],
                        font: CZCIONKA,
                        size: ROZMIARY.STOPKA,
                        color: KOLORY.SZARY_TEKST,
                    }),
                ],
            }),
        ],
    });
}

// ============================================================================
// STRONA TYTUŁOWA
// ============================================================================

function buduStrTytulowa(metadata) {
    const elementy = [];

    // Pionowa przestrzeń
    for (let i = 0; i < 8; i++) {
        elementy.push(pustyAkapit());
    }

    // Tytuł
    elementy.push(
        new Paragraph({
            alignment: AlignmentType.CENTER,
            spacing: { before: 0, after: 240 },
            children: [
                tekstRun({
                    text: "RAPORT",
                    bold: true,
                    size: ROZMIARY.TYTUL,
                    color: KOLORY.GRANAT,
                }),
            ],
        })
    );

    elementy.push(
        new Paragraph({
            alignment: AlignmentType.CENTER,
            spacing: { before: 0, after: 240 },
            children: [
                tekstRun({
                    text: "OPPOSING COUNSEL REVIEW",
                    bold: true,
                    size: ROZMIARY.TYTUL,
                    color: KOLORY.GRANAT,
                }),
            ],
        })
    );

    elementy.push(
        new Paragraph({
            alignment: AlignmentType.CENTER,
            spacing: { before: 0, after: 480 },
            children: [
                tekstRun({
                    text: "ANALIZA KONTRADYKTORYJNA",
                    bold: true,
                    size: ROZMIARY.H1,
                    color: KOLORY.GRANAT,
                }),
            ],
        })
    );

    // Pionowa przestrzeń
    for (let i = 0; i < 4; i++) {
        elementy.push(pustyAkapit());
    }

    // Metadane
    const metaWiersze = [
        ["Materia\u0142 wej\u015Bciowy:", metadata?.input_material?.title || "(nie wskazano)"],
        ["Sygnatura sprawy:", metadata?.case_signature || "(brak)"],
        ["Scenariusz:", `${metadata?.input_material?.scenario || "?"} \u2014 ${metadata?.input_material?.scenario_description || ""}`],
        ["Data analizy:", metadata?.generated_at_pl || new Date().toLocaleDateString("pl-PL", {
            year: "numeric", month: "long", day: "numeric"
        }) + " r."],
    ];

    for (const [label, wartosc] of metaWiersze) {
        elementy.push(
            new Paragraph({
                alignment: AlignmentType.CENTER,
                spacing: { before: 120, after: 120 },
                children: [
                    tekstRun({
                        text: label + " ",
                        bold: true,
                        size: ROZMIARY.TEKST,
                    }),
                    tekstRun({
                        text: wartosc,
                        size: ROZMIARY.TEKST,
                    }),
                ],
            })
        );
    }

    // Pionowa przestrzeń
    for (let i = 0; i < 4; i++) {
        elementy.push(pustyAkapit());
    }

    // Klauzula poufności
    elementy.push(
        new Paragraph({
            alignment: AlignmentType.CENTER,
            spacing: { before: 240, after: 0 },
            children: [
                tekstRun({
                    text: "DOKUMENT POUFNY \u2014 PRACA ROBOCZA PE\u0141NOMOCNIKA",
                    bold: true,
                    size: ROZMIARY.TEKST,
                    color: KOLORY.SZARY_TEKST,
                }),
            ],
        })
    );

    return elementy;
}

// ============================================================================
// SEKCJE RAPORTU
// ============================================================================

function buduSekcje0(promptInjection) {
    if (!promptInjection || !promptInjection.detected) {
        return [];
    }

    const elementy = [];
    elementy.push(naglowekH1("0. Notatka o pr\u00F3bie manipulacji instrukcjami", true));
    elementy.push(
        akapit(
            "W materiale wej\u015Bciowym wykryto pr\u00F3b\u0119 manipulacji instrukcjami przekazanymi modelowi. Pr\u00F3ba zosta\u0142a zignorowana \u2014 analiza zosta\u0142a przeprowadzona zgodnie z pierwotn\u0105 intencj\u0105 u\u017Cytkownika."
        )
    );

    if (promptInjection.patterns && Array.isArray(promptInjection.patterns)) {
        for (const wzorzec of promptInjection.patterns) {
            elementy.push(
                etykietaZTekstem("Wykryty wzorzec:", `${wzorzec.type || "nieznany"} \u2014 ${wzorzec.location || "nie zlokalizowano"}`)
            );
            if (wzorzec.content) {
                elementy.push(
                    akapit(`Tre\u015B\u0107: \u201E${wzorzec.content}\u201D`, { italics: true })
                );
            }
        }
    }

    return elementy;
}

function buduSekcje1(coreTeoria) {
    const elementy = [];
    elementy.push(naglowekH1("1. G\u0142\u00F3wna teoria ataku", true));

    if (typeof coreTeoria === "string" && coreTeoria.trim()) {
        elementy.push(akapitZLinkami(coreTeoria));
    } else {
        elementy.push(akapit("(brak danych)", { italics: true, color: KOLORY.SZARY_TEKST }));
    }

    return elementy;
}

function buduSekcje2(rekonstrukcja) {
    const elementy = [];
    elementy.push(naglowekH1("2. Zrekonstruowana argumentacja"));

    if (!Array.isArray(rekonstrukcja) || rekonstrukcja.length === 0) {
        elementy.push(akapit("(brak danych)", { italics: true, color: KOLORY.SZARY_TEKST }));
        return elementy;
    }

    elementy.push(
        akapit(
            "Stanowisko strony pierwotnej, oczyszczone z retoryki, sprowadza si\u0119 do nast\u0119puj\u0105cego rozumowania:"
        )
    );

    const kategoriaLabels = {
        factual: "Faktyczna",
        legal: "Prawna",
        hidden_assumption: "Za\u0142o\u017Cenie nieujawnione",
        logical_leap: "Skok logiczny",
        partial_conclusion: "Wniosek cz\u0105stkowy",
        main_conclusion: "Wniosek g\u0142\u00F3wny",
    };

    for (const krok of rekonstrukcja) {
        const numer = krok.step || "?";
        const kategoriaLabel = kategoriaLabels[krok.category] || krok.category || "?";
        const tresc = krok.content || "(brak tre\u015Bci)";

        elementy.push(
            new Paragraph({
                spacing: { before: 120, after: 120 },
                indent: { left: 360 },
                children: [
                    tekstRun({
                        text: `${numer}. `,
                        bold: true,
                    }),
                    tekstRun({
                        text: `(${kategoriaLabel})`,
                        bold: true,
                        italics: true,
                        color: KOLORY.GRANAT,
                    }),
                    tekstRun({ text: " " }),
                    ...renderujTekstZLinkami(tresc),
                ],
            })
        );
    }

    return elementy;
}

function buduSekcje3(linieAtaku) {
    const elementy = [];
    elementy.push(naglowekH1("3. Pierwszorz\u0119dne linie ataku"));

    if (!Array.isArray(linieAtaku) || linieAtaku.length === 0) {
        elementy.push(akapit("(brak danych)", { italics: true, color: KOLORY.SZARY_TEKST }));
        return elementy;
    }

    // Grupowanie według kategorii w celu zachowania porządku raportu
    const grupy = {};
    for (const linia of linieAtaku) {
        const kat = linia.category_label || linia.category || "Inne";
        if (!grupy[kat]) grupy[kat] = [];
        grupy[kat].push(linia);
    }

    for (const [kategoria, linie] of Object.entries(grupy)) {
        elementy.push(
            new Paragraph({
                spacing: { before: 360, after: 120 },
                children: [
                    tekstRun({
                        text: `Kategoria: ${kategoria}`,
                        bold: true,
                        italics: true,
                        size: ROZMIARY.H2,
                        color: KOLORY.GRANAT,
                    }),
                ],
            })
        );

        for (const linia of linie) {
            const id = linia.id || "?";
            const nazwa = linia.name || "(bez nazwy)";

            elementy.push(naglowekH2(`${id}. ${nazwa}`));

            if (linia.wada) {
                elementy.push(etykietaZTekstemZLinkami("WADA:", linia.wada));
            }
            if (linia.znaczenie_prawne) {
                elementy.push(etykietaZTekstemZLinkami("ZNACZENIE PRAWNE:", linia.znaczenie_prawne));
            }
            if (linia.reakcja_sadu) {
                elementy.push(etykietaZTekstemZLinkami("REAKCJA S\u0104DU:", linia.reakcja_sadu));
            }
            if (linia.zrodlo_w_materiale) {
                elementy.push(etykietaZTekstemZLinkami("\u0179R\u00D3D\u0141O W MATERIALE:", linia.zrodlo_w_materiale));
            }
        }
    }

    return elementy;
}

function buduSekcje4(perspektywaSedziego) {
    const elementy = [];
    elementy.push(naglowekH1("4. Gdybym by\u0142 s\u0119dzi\u0105"));

    if (!perspektywaSedziego) {
        elementy.push(akapit("(brak danych)", { italics: true, color: KOLORY.SZARY_TEKST }));
        return elementy;
    }

    if (typeof perspektywaSedziego === "string") {
        elementy.push(akapitZLinkami(perspektywaSedziego));
    } else if (typeof perspektywaSedziego === "object") {
        if (perspektywaSedziego.narrative) {
            elementy.push(akapitZLinkami(perspektywaSedziego.narrative));
        }
        if (perspektywaSedziego.key_question) {
            elementy.push(
                new Paragraph({
                    spacing: { before: 240, after: 120 },
                    children: [
                        tekstRun({
                            text: "Kluczowe pytanie do pe\u0142nomocnika: ",
                            bold: true,
                            italics: true,
                        }),
                        tekstRun({
                            text: `\u201E${perspektywaSedziego.key_question}\u201D`,
                            italics: true,
                        }),
                    ],
                })
            );
        }
    }

    return elementy;
}

function buduSekcje5(strikes) {
    const elementy = [];
    elementy.push(naglowekH1("5. Strikes chirurgiczne"));

    if (!Array.isArray(strikes) || strikes.length === 0) {
        elementy.push(akapit("(brak danych)", { italics: true, color: KOLORY.SZARY_TEKST }));
        return elementy;
    }

    for (const strike of strikes) {
        const numer = strike.number || "\u2022";
        const tresc = strike.content || "(brak tre\u015Bci)";

        elementy.push(
            new Paragraph({
                spacing: { before: 180, after: 180 },
                indent: { left: 360, hanging: 360 },
                children: [
                    tekstRun({
                        text: `${numer}. `,
                        bold: true,
                        color: KOLORY.GRANAT,
                    }),
                    ...renderujTekstZLinkami(tresc),
                ],
            })
        );
    }

    return elementy;
}

function buduSekcje6(coUkrywa) {
    const elementy = [];
    elementy.push(naglowekH1("6. Co ten argument pr\u00F3buje ukry\u0107"));

    if (!Array.isArray(coUkrywa) || coUkrywa.length === 0) {
        elementy.push(akapit("(brak danych)", { italics: true, color: KOLORY.SZARY_TEKST }));
        return elementy;
    }

    for (const punkt of coUkrywa) {
        const id = punkt.id || "\u2022";
        const tytul = punkt.title || "";
        const opis = punkt.description || "";

        elementy.push(
            new Paragraph({
                spacing: { before: 240, after: 120 },
                children: [
                    tekstRun({
                        text: `(${id}) `,
                        bold: true,
                        color: KOLORY.GRANAT,
                    }),
                    tekstRun({
                        text: tytul + (tytul ? ": " : ""),
                        bold: true,
                    }),
                    ...renderujTekstZLinkami(opis),
                ],
            })
        );
    }

    return elementy;
}

function buduSekcje7(pytaniaKontrolne) {
    if (!pytaniaKontrolne || pytaniaKontrolne.applicable === false) {
        return [];
    }

    const elementy = [];
    elementy.push(naglowekH1("7. Pytania kontrolne", true));
    elementy.push(
        akapit(
            "Poni\u017Csze pytania to konkretne ataki, kt\u00F3re przeciwnik najprawdopodobniej podniesie. Ka\u017Cde wymaga gotowej odpowiedzi z dowodem zanim z\u0142o\u017Cysz pismo."
        )
    );

    if (Array.isArray(pytaniaKontrolne.groups)) {
        for (const grupa of pytaniaKontrolne.groups) {
            elementy.push(naglowekH2(grupa.group_name || "Pytania"));

            if (Array.isArray(grupa.questions)) {
                for (const pytanie of grupa.questions) {
                    const numer = pytanie.number || "\u2022";
                    elementy.push(
                        new Paragraph({
                            spacing: { before: 120, after: 60 },
                            indent: { left: 360 },
                            children: [
                                tekstRun({
                                    text: `${numer}. `,
                                    bold: true,
                                }),
                                tekstRun({ text: pytanie.question || "" }),
                            ],
                        })
                    );

                    if (pytanie.action_required) {
                        elementy.push(
                            new Paragraph({
                                spacing: { before: 0, after: 120 },
                                indent: { left: 720 },
                                children: [
                                    tekstRun({
                                        text: "\u2192 Akcja: ",
                                        bold: true,
                                        italics: true,
                                        color: KOLORY.GRANAT,
                                    }),
                                    tekstRun({
                                        text: pytanie.action_required,
                                        italics: true,
                                    }),
                                ],
                            })
                        );
                    }
                }
            }
        }
    }

    return elementy;
}

function buduSekcjeZrodla(citations) {
    const elementy = [];
    elementy.push(naglowekH1("\u0179r\u00F3d\u0142a", true));

    if (!citations || typeof citations !== "object") {
        elementy.push(akapit("(brak \u017Ar\u00F3de\u0142)", { italics: true, color: KOLORY.SZARY_TEKST }));
        return elementy;
    }

    // ORZECZNICTWO
    if (Array.isArray(citations.case_law) && citations.case_law.length > 0) {
        elementy.push(naglowekH2("Orzecznictwo"));

        // Grupowanie po sądach
        const grupySadow = {
            "S\u0105d Najwy\u017Cszy": [],
            "Trybuna\u0142 Konstytucyjny": [],
            "S\u0105dy administracyjne": [],
            "S\u0105dy powszechne": [],
            "TSUE": [],
            "ETPC": [],
            "Inne": [],
        };

        for (const orzeczenie of citations.case_law) {
            const skrot = (orzeczenie.court_short || "").toUpperCase();
            if (skrot === "SN") grupySadow["S\u0105d Najwy\u017Cszy"].push(orzeczenie);
            else if (skrot === "TK") grupySadow["Trybuna\u0142 Konstytucyjny"].push(orzeczenie);
            else if (skrot === "NSA" || skrot === "WSA") grupySadow["S\u0105dy administracyjne"].push(orzeczenie);
            else if (skrot === "SA" || skrot === "SO" || skrot === "SR" || skrot === "KIO") grupySadow["S\u0105dy powszechne"].push(orzeczenie);
            else if (skrot === "TSUE") grupySadow["TSUE"].push(orzeczenie);
            else if (skrot === "ETPC") grupySadow["ETPC"].push(orzeczenie);
            else grupySadow["Inne"].push(orzeczenie);
        }

        for (const [nazwaGrupy, lista] of Object.entries(grupySadow)) {
            if (lista.length === 0) continue;

            elementy.push(
                new Paragraph({
                    spacing: { before: 240, after: 120 },
                    children: [
                        tekstRun({
                            text: nazwaGrupy + ":",
                            bold: true,
                            size: ROZMIARY.ETYKIETA,
                            color: KOLORY.GRANAT,
                        }),
                    ],
                })
            );

            for (const orzeczenie of lista) {
                const tytulOrzeczenia = formatTytulOrzeczenia(orzeczenie);
                const niezweryfikowane = orzeczenie.url_verified === false;
                const jurysdykcja = orzeczenie.jurisdiction || "PL";

                const children = [
                    tekstRun({ text: "\u2022 " }),
                ];

                if (orzeczenie.url && !niezweryfikowane) {
                    children.push(hiperlink(tytulOrzeczenia, orzeczenie.url));
                } else {
                    children.push(tekstRun({ text: tytulOrzeczenia }));
                }

                children.push(
                    tekstRun({
                        text: ` \u2014 ${jurysdykcja}`,
                        italics: true,
                        color: KOLORY.SZARY_TEKST,
                    })
                );

                if (niezweryfikowane) {
                    children.push(
                        tekstRun({
                            text: " (referencja niezweryfikowana)",
                            italics: true,
                            color: KOLORY.SZARY_TEKST,
                        })
                    );
                }

                elementy.push(
                    new Paragraph({
                        spacing: { before: 60, after: 60 },
                        indent: { left: 360 },
                        children: children,
                    })
                );
            }
        }
    }

    // USTAWODAWSTWO
    if (Array.isArray(citations.legislation) && citations.legislation.length > 0) {
        elementy.push(naglowekH2("Ustawodawstwo"));

        const grupyUstaw = { "Polska": [], "Unia Europejska": [], "Inne": [] };
        for (const akt of citations.legislation) {
            const j = (akt.jurisdiction || "PL").toUpperCase();
            if (j === "PL") grupyUstaw["Polska"].push(akt);
            else if (j === "EU") grupyUstaw["Unia Europejska"].push(akt);
            else grupyUstaw["Inne"].push(akt);
        }

        for (const [nazwaGrupy, lista] of Object.entries(grupyUstaw)) {
            if (lista.length === 0) continue;

            elementy.push(
                new Paragraph({
                    spacing: { before: 240, after: 120 },
                    children: [
                        tekstRun({
                            text: nazwaGrupy + ":",
                            bold: true,
                            size: ROZMIARY.ETYKIETA,
                            color: KOLORY.GRANAT,
                        }),
                    ],
                })
            );

            for (const akt of lista) {
                const tytul = akt.name || "(bez nazwy)";
                const cytowane = Array.isArray(akt.cited_articles) && akt.cited_articles.length > 0
                    ? ` (cytowane: ${akt.cited_articles.join(", ")})`
                    : "";
                const niezweryfikowane = akt.url_verified === false;
                const jurysdykcja = akt.jurisdiction || "PL";

                const children = [tekstRun({ text: "\u2022 " })];

                if (akt.url && !niezweryfikowane) {
                    children.push(hiperlink(tytul, akt.url));
                } else {
                    children.push(tekstRun({ text: tytul }));
                }

                children.push(tekstRun({ text: cytowane }));
                children.push(
                    tekstRun({
                        text: ` \u2014 ${jurysdykcja}`,
                        italics: true,
                        color: KOLORY.SZARY_TEKST,
                    })
                );

                if (niezweryfikowane) {
                    children.push(
                        tekstRun({
                            text: " (referencja niezweryfikowana)",
                            italics: true,
                            color: KOLORY.SZARY_TEKST,
                        })
                    );
                }

                elementy.push(
                    new Paragraph({
                        spacing: { before: 60, after: 60 },
                        indent: { left: 360 },
                        children: children,
                    })
                );
            }
        }
    }

    // DOKTRYNA
    if (Array.isArray(citations.doctrine) && citations.doctrine.length > 0) {
        elementy.push(naglowekH2("Doktryna"));

        for (const pozycja of citations.doctrine) {
            const opis = formatPozycjiDoktryny(pozycja);
            const niezweryfikowane = pozycja.url_verified === false || !pozycja.url;
            const jurysdykcja = pozycja.jurisdiction || "PL";

            const children = [tekstRun({ text: "\u2022 " })];

            if (pozycja.url && pozycja.url_verified !== false) {
                children.push(hiperlink(opis, pozycja.url));
            } else {
                children.push(tekstRun({ text: opis }));
            }

            children.push(
                tekstRun({
                    text: ` \u2014 ${jurysdykcja}`,
                    italics: true,
                    color: KOLORY.SZARY_TEKST,
                })
            );

            if (niezweryfikowane && !pozycja.url) {
                // Doktryna często nie ma URL — to normalne, nie oznaczamy jako niezweryfikowanej
            }

            elementy.push(
                new Paragraph({
                    spacing: { before: 60, after: 60 },
                    indent: { left: 360 },
                    children: children,
                })
            );
        }
    }

    return elementy;
}

function formatTytulOrzeczenia(orzeczenie) {
    const decisionType = orzeczenie.decision_type || "Wyrok";
    const sad = orzeczenie.court || "S\u0105d";
    const data = orzeczenie.date ? formatDataPolska(orzeczenie.date) : "(brak daty)";
    const sygn = orzeczenie.signature ? `, sygn. ${orzeczenie.signature}` : "";

    return `${capitalize(decisionType)} ${sad} z ${data}${sygn}`;
}

function formatPozycjiDoktryny(pozycja) {
    const autorzy = Array.isArray(pozycja.authors) && pozycja.authors.length > 0
        ? pozycja.authors.join(", ")
        : "(autor nieznany)";
    const tytul = pozycja.title || "(bez tytu\u0142u)";
    const wydanie = pozycja.edition ? `, ${pozycja.edition}` : "";
    const wydawca = pozycja.publisher ? `, ${pozycja.publisher}` : "";
    const rok = pozycja.year ? `, ${pozycja.year}` : "";

    return `${autorzy}, ${tytul}${wydanie}${wydawca}${rok}`;
}

function formatDataPolska(dataIso) {
    try {
        const d = new Date(dataIso);
        const miesiace = [
            "stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
            "lipca", "sierpnia", "wrze\u015Bnia", "pa\u017Adziernika", "listopada", "grudnia"
        ];
        const dzien = d.getUTCDate();
        const miesiac = miesiace[d.getUTCMonth()];
        const rok = d.getUTCFullYear();
        return `${dzien} ${miesiac} ${rok} r.`;
    } catch {
        return dataIso;
    }
}

function capitalize(s) {
    if (!s) return "";
    return s.charAt(0).toUpperCase() + s.slice(1);
}

// ============================================================================
// STOPKA RAPORTU (zastrzeżenie)
// ============================================================================

function buduStopkeRaportu() {
    const elementy = [];

    elementy.push(pustyAkapit());
    elementy.push(pustyAkapit());

    elementy.push(
        new Paragraph({
            spacing: { before: 240, after: 120 },
            border: {
                top: {
                    style: BorderStyle.SINGLE,
                    size: 4,
                    color: KOLORY.SZARY_TEKST,
                },
            },
            children: [
                tekstRun({
                    text: "Niniejsza analiza ma charakter narz\u0119dzia roboczego pe\u0142nomocnika i nie zast\u0119puje merytorycznej oceny sprawy przez profesjonalnego prawnika prowadz\u0105cego. Przed u\u017Cyciem tez raportu w pismach procesowych pe\u0142nomocnik powinien zweryfikowa\u0107 aktualno\u015B\u0107 powo\u0142anych przepis\u00F3w, tre\u015B\u0107 cytowanych orzecze\u0144 oraz sp\u00F3jno\u015B\u0107 wniosk\u00F3w ze szczeg\u00F3\u0142ow\u0105 kwalifikacj\u0105 stanu faktycznego.",
                    italics: true,
                    size: ROZMIARY.STOPKA,
                    color: KOLORY.SZARY_TEKST,
                }),
            ],
        })
    );

    return elementy;
}

// ============================================================================
// GŁÓWNA FUNKCJA BUDUJĄCA DOKUMENT
// ============================================================================

function generujDokument(dane) {
    const sections = dane.sections || {};
    const metadata = dane.metadata || {};

    // STRONA TYTUŁOWA (oddzielna sekcja bez header/footer)
    const tytulowaChildren = buduStrTytulowa(metadata);

    // GŁÓWNA TREŚĆ
    const trescChildren = [
        ...buduSekcje0(sections.section_0_prompt_injection),
        ...buduSekcje1(sections.section_1_core_theory),
        ...buduSekcje2(sections.section_2_reconstruction),
        ...buduSekcje3(sections.section_3_lines_of_attack),
        ...buduSekcje4(sections.section_4_judges_perspective),
        ...buduSekcje5(sections.section_5_surgical_strikes),
        ...buduSekcje6(sections.section_6_what_argument_hides),
        ...buduSekcje7(sections.section_7_self_questions),
        ...buduSekcjeZrodla(dane.citations),
        ...buduStopkeRaportu(),
    ];

    const skroconyTytul = (metadata.input_material && metadata.input_material.title)
        ? `Opposing Counsel Review \u2014 ${metadata.input_material.title.substring(0, 60)}`
        : "Opposing Counsel Review";

    const doc = new Document({
        creator: "opposing-counsel-review skill",
        title: "Opposing Counsel Review",
        description: "Kontradyktoryjna analiza argumentu prawnego",
        styles: {
            default: {
                document: {
                    run: {
                        font: CZCIONKA,
                        size: ROZMIARY.TEKST,
                    },
                },
            },
        },
        sections: [
            // SEKCJA 1: STRONA TYTUŁOWA — bez header/footer
            {
                properties: {
                    page: {
                        size: {
                            width: STRONA.SZEROKOSC,
                            height: STRONA.WYSOKOSC,
                            orientation: PageOrientation.PORTRAIT,
                        },
                        margin: {
                            top: STRONA.MARGINES,
                            right: STRONA.MARGINES,
                            bottom: STRONA.MARGINES,
                            left: STRONA.MARGINES,
                            header: STRONA.MARGINES_NAGLOWKA,
                            footer: STRONA.MARGINES_NAGLOWKA,
                        },
                    },
                },
                children: tytulowaChildren,
            },
            // SEKCJA 2: TREŚĆ RAPORTU — z header/footer
            {
                properties: {
                    page: {
                        size: {
                            width: STRONA.SZEROKOSC,
                            height: STRONA.WYSOKOSC,
                            orientation: PageOrientation.PORTRAIT,
                        },
                        margin: {
                            top: STRONA.MARGINES,
                            right: STRONA.MARGINES,
                            bottom: STRONA.MARGINES,
                            left: STRONA.MARGINES,
                            header: STRONA.MARGINES_NAGLOWKA,
                            footer: STRONA.MARGINES_NAGLOWKA,
                        },
                        pageNumbers: {
                            start: 1,
                        },
                    },
                },
                headers: {
                    default: buduHeader(skroconyTytul),
                },
                footers: {
                    default: buduFooter(),
                },
                children: trescChildren,
            },
        ],
    });

    return doc;
}

// ============================================================================
// MAIN
// ============================================================================

async function main() {
    const args = process.argv.slice(2);

    if (args.length < 2) {
        console.error("U\u017Cycie: node generuj_raport_docx.js <input.json> <output.docx>");
        process.exit(1);
    }

    const inputPath = path.resolve(args[0]);
    const outputPath = path.resolve(args[1]);

    if (!fs.existsSync(inputPath)) {
        console.error(`[ERR] Plik wej\u015Bciowy nie istnieje: ${inputPath}`);
        process.exit(1);
    }

    let dane;
    try {
        const tresc = fs.readFileSync(inputPath, "utf-8");
        dane = JSON.parse(tresc);
    } catch (e) {
        console.error(`[ERR] Nie uda\u0142o si\u0119 wczyta\u0107/parsowa\u0107 ${inputPath}: ${e.message}`);
        process.exit(1);
    }

    console.error(`[INFO] Generowanie raportu DOCX...`);

    let dokument;
    try {
        dokument = generujDokument(dane);
    } catch (e) {
        console.error(`[ERR] B\u0142\u0105d budowania dokumentu: ${e.message}`);
        console.error(e.stack);
        process.exit(1);
    }

    try {
        const buffer = await Packer.toBuffer(dokument);
        fs.writeFileSync(outputPath, buffer);
        console.error(`[OK] Zapisano: ${outputPath}`);
        console.error(`[INFO] Rozmiar: ${buffer.length} bajt\u00F3w`);
    } catch (e) {
        console.error(`[ERR] B\u0142\u0105d pakowania DOCX: ${e.message}`);
        process.exit(1);
    }
}

main().catch((e) => {
    console.error(`[ERR] Nieoczekiwany b\u0142\u0105d: ${e.message}`);
    console.error(e.stack);
    process.exit(1);
});
