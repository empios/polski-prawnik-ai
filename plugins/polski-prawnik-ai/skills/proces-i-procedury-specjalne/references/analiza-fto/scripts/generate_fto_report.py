#!/usr/bin/env python3
"""
Generator raportu FTO (Freedom to Operate) w formacie DOCX.

Skrypt przyjmuje plik JSON ze strukturyzowanymi danymi raportu i generuje
profesjonalny dokument DOCX zgodnie z szablonem opisanym w
references/report-template.md.

Użycie:
    python generate_fto_report.py <input.json> [output.docx]

Jeśli output nie podano, plik trafia do /mnt/user-data/outputs/fto_<produkt>.docx
"""

import json
import sys
import os
import re
from datetime import datetime
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn, nsmap
    from docx.oxml import OxmlElement
except ImportError:
    print("ERROR: python-docx nie jest zainstalowane.", file=sys.stderr)
    print("Zainstaluj: pip install python-docx --break-system-packages", file=sys.stderr)
    sys.exit(1)


# ============================================================================
# Konfiguracja stylów
# ============================================================================

FONT_MAIN = "Aptos"
FONT_HEADING = "Aptos Display"
SIZE_BODY = 11
SIZE_H1 = 18
SIZE_H2 = 14
SIZE_H3 = 12
COLOR_HEADING = RGBColor(0x1F, 0x3A, 0x5F)  # ciemnoniebieski
COLOR_LINK = RGBColor(0x00, 0x66, 0xCC)
COLOR_RISK_LOW = RGBColor(0x2E, 0x7D, 0x32)     # zielony
COLOR_RISK_MED = RGBColor(0xE6, 0x7E, 0x22)     # pomarańczowy
COLOR_RISK_HIGH = RGBColor(0xC6, 0x28, 0x28)    # czerwony
COLOR_RISK_NONE = RGBColor(0x60, 0x60, 0x60)    # szary

RISK_COLOR_MAP = {
    "niskie": COLOR_RISK_LOW,
    "minimalne": COLOR_RISK_LOW,
    "znikome": COLOR_RISK_LOW,
    "umiarkowane": COLOR_RISK_MED,
    "średnie": COLOR_RISK_MED,
    "wysokie": COLOR_RISK_HIGH,
    "krytyczne": COLOR_RISK_HIGH,
}


# ============================================================================
# Funkcje pomocnicze
# ============================================================================

def set_cell_background(cell, color_hex):
    """Ustaw kolor tła komórki tabeli."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tc_pr.append(shd)


def add_hyperlink(paragraph, url, text):
    """Dodaj klikalny hiperlink do paragrafu."""
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True
    )
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), FONT_MAIN)
    rFonts.set(qn('w:hAnsi'), FONT_MAIN)
    rPr.append(rFonts)
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '0066CC')
    rPr.append(color)
    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rPr.append(u)
    new_run.append(rPr)
    text_elem = OxmlElement('w:t')
    text_elem.text = text
    new_run.append(text_elem)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def set_run_font(run, font_name=FONT_MAIN, size=SIZE_BODY, bold=False,
                 italic=False, color=None):
    """Ustaw font, rozmiar i atrybuty runu."""
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    # Eastern Asia font (na wypadek polskich znaków diakrytycznych)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:cs'), font_name)


def add_heading(doc, text, level=2):
    """Dodaj nagłówek z formatowaniem Aptos."""
    if level == 1:
        size = SIZE_H1
        font = FONT_HEADING
    elif level == 2:
        size = SIZE_H2
        font = FONT_HEADING
    else:
        size = SIZE_H3
        font = FONT_MAIN

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    set_run_font(run, font_name=font, size=size, bold=True, color=COLOR_HEADING)
    return p


def add_body_paragraph(doc, text, italic=False, bold=False):
    """Dodaj paragraf tekstu głównego."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if text:
        run = p.add_run(text)
        set_run_font(run, italic=italic, bold=bold)
    return p


def add_bullet(doc, text):
    """Dodaj punkt listy."""
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    set_run_font(run)
    return p


def risk_color(risk_label):
    """Zwraca kolor RGB dla danej etykiety ryzyka."""
    if not risk_label:
        return COLOR_RISK_NONE
    key = risk_label.lower().strip()
    return RISK_COLOR_MAP.get(key, COLOR_RISK_NONE)


def configure_document(doc):
    """Ustaw marginesy, font domyślny, numerację stron."""
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

    # Domyślny styl
    style = doc.styles['Normal']
    style.font.name = FONT_MAIN
    style.font.size = Pt(SIZE_BODY)

    # Numeracja stron w stopce
    section = doc.sections[0]
    footer = section.footer
    footer_para = footer.paragraphs[0]
    footer_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = footer_para.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'PAGE'
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    set_run_font(run, size=9)


# ============================================================================
# Generowanie sekcji raportu
# ============================================================================

def generate_title_page(doc, metadata):
    """Strona tytułowa."""
    # Wielkie spacing
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(80)

    # Tytuł główny
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(20)
    run = p.add_run("ANALIZA CZYSTOŚCI PATENTOWEJ")
    set_run_font(run, font_name=FONT_HEADING, size=22, bold=True, color=COLOR_HEADING)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run("(Freedom to Operate / FTO)")
    set_run_font(run, font_name=FONT_HEADING, size=14, italic=True, color=COLOR_HEADING)

    # Linia
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(30)
    p.paragraph_format.space_after = Pt(30)
    run = p.add_run("___________________________________________")
    set_run_font(run, color=COLOR_HEADING)

    # Nazwa produktu
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(60)
    run = p.add_run(metadata.get("produkt", "[Produkt]"))
    set_run_font(run, font_name=FONT_HEADING, size=16, bold=True)

    # Tabela metadanych
    table = doc.add_table(rows=4, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    cells_data = [
        ("Klient", metadata.get("klient", "—")),
        ("Data analizy", metadata.get("data", datetime.now().strftime("%Y-%m-%d"))),
        ("Wersja", metadata.get("wersja", "1.0")),
        ("Autor", metadata.get("autor", "Claude (Anthropic)")),
    ]

    for i, (label, value) in enumerate(cells_data):
        row = table.rows[i]
        c1 = row.cells[0]
        c2 = row.cells[1]
        c1.width = Cm(4)
        c2.width = Cm(10)
        c1.paragraphs[0].text = ""
        c2.paragraphs[0].text = ""
        run1 = c1.paragraphs[0].add_run(label)
        set_run_font(run1, bold=True, color=COLOR_HEADING)
        run2 = c2.paragraphs[0].add_run(str(value))
        set_run_font(run2)

    # Klauzula zastrzeżenia na dole
    for _ in range(3):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(40)
    klauzula_default = (
        "Niniejszy dokument ma charakter doradczy i informacyjny. Nie zastępuje opinii "
        "wykwalifikowanego rzecznika patentowego ani innego specjalisty z zakresu własności "
        "intelektualnej. Decyzje biznesowe oparte na tej analizie, szczególnie w obszarach "
        "oznaczonych jako ryzyko umiarkowane lub wysokie, powinny być potwierdzone przez "
        "specjalistę przed wdrożeniem produktu na rynek."
    )
    run = p.add_run(metadata.get("klauzula", klauzula_default))
    set_run_font(run, italic=True, size=10)

    doc.add_page_break()


def generate_executive_summary(doc, summary_text):
    """Streszczenie wykonawcze."""
    add_heading(doc, "Streszczenie wykonawcze", level=1)
    if summary_text:
        for para in summary_text.split("\n\n"):
            if para.strip():
                add_body_paragraph(doc, para.strip())
    else:
        add_body_paragraph(doc,
            "[Streszczenie wykonawcze nie zostało wygenerowane. "
            "Wymaga uzupełnienia po dokończeniu analizy.]", italic=True)
    doc.add_page_break()


def generate_starting_point(doc, text):
    """Punkt wyjścia: co wiemy o produkcie."""
    add_heading(doc, "Punkt wyjścia: co wiemy o produkcie", level=1)
    if text:
        for para in text.split("\n\n"):
            if para.strip():
                add_body_paragraph(doc, para.strip())
    else:
        add_body_paragraph(doc, "[Brak danych wejściowych o produkcie.]", italic=True)


def generate_step_1(doc, krok):
    """Krok 1 — Identyfikacja techniczna."""
    add_heading(doc, "Krok 1 — Identyfikacja i dekonstrukcja techniczna produktu", level=2)

    if not krok:
        add_body_paragraph(doc, "[Brak danych identyfikacyjnych.]", italic=True)
        return

    fields = [
        ("Funkcja", krok.get("funkcja")),
        ("Forma / Geometria", krok.get("forma")),
        ("Materiały", krok.get("materialy")),
        ("Wymiary i tolerancje", krok.get("wymiary")),
        ("Interfejsy", krok.get("interfejsy")),
        ("Normy techniczne", krok.get("normy")),
        ("Cross-references OEM", krok.get("cross_references")),
        ("Cechy 'nowe' (strefy potencjalnego ryzyka)", krok.get("cechy_nowe")),
    ]

    table = doc.add_table(rows=0, cols=2)
    table.style = "Light Grid Accent 1"

    for label, value in fields:
        if value is None:
            continue
        row = table.add_row()
        row.cells[0].width = Cm(5)
        row.cells[1].width = Cm(11)
        row.cells[0].paragraphs[0].text = ""
        row.cells[1].paragraphs[0].text = ""
        r1 = row.cells[0].paragraphs[0].add_run(label)
        set_run_font(r1, bold=True)
        r2 = row.cells[1].paragraphs[0].add_run(str(value))
        set_run_font(r2)


def generate_step_2(doc, krok):
    """Krok 2 — Jurysdykcje."""
    add_heading(doc, "Krok 2 — Jurysdykcje i rynki docelowe", level=2)

    if not krok:
        add_body_paragraph(doc, "[Brak danych o jurysdykcjach.]", italic=True)
        return

    rynki = krok.get("rynki_docelowe", [])
    if rynki:
        add_body_paragraph(doc, "Analiza pokrywa następujące jurysdykcje:")
        for r in rynki:
            add_bullet(doc, r)

    uzasadnienie = krok.get("uzasadnienie")
    if uzasadnienie:
        add_body_paragraph(doc, uzasadnienie)


def generate_step_3(doc, krok):
    """Krok 3 — Klasy IPC/CPC."""
    add_heading(doc, "Krok 3 — Klasy klasyfikacji patentowej (IPC/CPC)", level=2)

    if not krok:
        add_body_paragraph(doc, "[Brak danych o klasach.]", italic=True)
        return

    klasy = krok.get("wybrane_klasy", [])
    if klasy:
        add_body_paragraph(doc, "Wybrane klasy do wyszukiwania:")
        for k in klasy:
            add_bullet(doc, k)

    uzasadnienie = krok.get("uzasadnienie")
    if uzasadnienie:
        add_body_paragraph(doc, uzasadnienie)


def generate_step_4(doc, krok):
    """Krok 4 — Wyszukiwanie patentów."""
    add_heading(doc, "Krok 4 — Wyszukiwanie w bazach patentowych", level=2)

    if not krok:
        add_body_paragraph(doc, "[Wyszukiwań nie wykonano.]", italic=True)
        return

    podsumowanie = krok.get("podsumowanie")
    if podsumowanie:
        for para in podsumowanie.split("\n\n"):
            if para.strip():
                add_body_paragraph(doc, para.strip())

    # Log wyszukiwań — tabela
    log = krok.get("log_wyszukiwan", [])
    if log:
        add_heading(doc, "Log wyszukiwań", level=3)
        table = doc.add_table(rows=1, cols=5)
        table.style = "Light Grid Accent 1"
        hdr = table.rows[0].cells
        for i, h in enumerate(["Baza", "Zapytanie", "Data", "Trafienia", "URL"]):
            hdr[i].paragraphs[0].text = ""
            r = hdr[i].paragraphs[0].add_run(h)
            set_run_font(r, bold=True, size=10)
            set_cell_background(hdr[i], "DCE6F2")

        for entry in log:
            row = table.add_row()
            cells = row.cells
            cells[0].paragraphs[0].text = ""
            cells[1].paragraphs[0].text = ""
            cells[2].paragraphs[0].text = ""
            cells[3].paragraphs[0].text = ""
            cells[4].paragraphs[0].text = ""
            set_run_font(cells[0].paragraphs[0].add_run(str(entry.get("baza", ""))), size=10)
            set_run_font(cells[1].paragraphs[0].add_run(str(entry.get("query", ""))), size=10)
            set_run_font(cells[2].paragraphs[0].add_run(str(entry.get("data", ""))), size=10)
            set_run_font(cells[3].paragraphs[0].add_run(str(entry.get("trafienia", ""))), size=10)
            url = entry.get("url", "")
            if url:
                add_hyperlink(cells[4].paragraphs[0], url, url[:60] + ("..." if len(url) > 60 else ""))
            else:
                set_run_font(cells[4].paragraphs[0].add_run("—"), size=10)


def generate_step_5(doc, krok):
    """Krok 5 — Claim mapping."""
    add_heading(doc, "Krok 5 — Analiza claimów (claim mapping)", level=2)

    if not krok or not krok.get("analizowane_patenty"):
        add_body_paragraph(doc,
            "W ramach tej analizy nie przeprowadzono pełnego claim mappingu — wymaga to "
            "dostępu do pełnotekstowych dokumentów patentowych i jest zwykle wykonywane "
            "ręcznie przez rzecznika patentowego dla wybranych top wyników z Kroku 4. "
            "Lista potencjalnie kolizyjnych patentów do dalszej analizy znajduje się w "
            "Aneksie A (log wyszukiwań).",
            italic=True)
        return

    for i, patent in enumerate(krok.get("analizowane_patenty", []), 1):
        add_heading(doc, f"Patent {i}: {patent.get('numer', '[brak numeru]')}", level=3)

        info = [
            ("Tytuł", patent.get("tytul")),
            ("Właściciel", patent.get("wlasciciel")),
            ("Data zgłoszenia", patent.get("data_zgloszenia")),
            ("Status prawny", patent.get("status")),
        ]
        for label, value in info:
            if value:
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(2)
                r1 = p.add_run(f"{label}: ")
                set_run_font(r1, bold=True)
                r2 = p.add_run(str(value))
                set_run_font(r2)

        url = patent.get("url")
        if url:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            r1 = p.add_run("Źródło: ")
            set_run_font(r1, bold=True)
            add_hyperlink(p, url, url)

        claim = patent.get("niezalezny_claim")
        if claim:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            r1 = p.add_run("Niezależny claim: ")
            set_run_font(r1, bold=True)
            p2 = doc.add_paragraph()
            p2.paragraph_format.left_indent = Cm(1)
            r2 = p2.add_run(claim)
            set_run_font(r2, italic=True)

        tabela = patent.get("tabela_elementow", [])
        if tabela:
            p = doc.add_paragraph()
            r1 = p.add_run("Mapowanie elementów claim → produkt:")
            set_run_font(r1, bold=True)

            table = doc.add_table(rows=1, cols=3)
            table.style = "Light Grid Accent 1"
            hdr = table.rows[0].cells
            for j, h in enumerate(["Element claim", "Realizowany?", "Uwagi"]):
                hdr[j].paragraphs[0].text = ""
                r = hdr[j].paragraphs[0].add_run(h)
                set_run_font(r, bold=True, size=10)
                set_cell_background(hdr[j], "DCE6F2")

            for entry in tabela:
                row = table.add_row()
                row.cells[0].paragraphs[0].text = ""
                row.cells[1].paragraphs[0].text = ""
                row.cells[2].paragraphs[0].text = ""
                set_run_font(row.cells[0].paragraphs[0].add_run(str(entry.get("element", ""))), size=10)
                realiz = entry.get("realizowany", "")
                r = row.cells[1].paragraphs[0].add_run(str(realiz))
                color = COLOR_RISK_LOW if realiz.upper() == "NIE" else COLOR_RISK_HIGH if realiz.upper() == "TAK" else COLOR_RISK_MED
                set_run_font(r, bold=True, size=10, color=color)
                set_run_font(row.cells[2].paragraphs[0].add_run(str(entry.get("uwagi", ""))), size=10)

        wniosek = patent.get("wniosek")
        if wniosek:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            r1 = p.add_run("Wniosek: ")
            set_run_font(r1, bold=True)
            r2 = p.add_run(wniosek)
            set_run_font(r2)


def generate_step_6(doc, krok):
    """Krok 6 — Prior art."""
    add_heading(doc, "Krok 6 — Stan techniki jako tarcza defensywna", level=2)

    if not krok:
        add_body_paragraph(doc, "[Brak danych o stanie techniki.]", italic=True)
        return

    podsumowanie = krok.get("podsumowanie")
    if podsumowanie:
        add_body_paragraph(doc, podsumowanie)

    normy = krok.get("normy_techniczne", [])
    if normy:
        add_heading(doc, "Normy techniczne", level=3)
        for n in normy:
            add_bullet(doc, n)

    katalogi = krok.get("katalogi_historyczne", [])
    if katalogi:
        add_heading(doc, "Katalogi historyczne i materiały producenckie", level=3)
        for k in katalogi:
            add_bullet(doc, k)

    wygasle = krok.get("wygasle_patenty", [])
    if wygasle:
        add_heading(doc, "Wygasłe patenty w domenie publicznej", level=3)
        for w in wygasle:
            add_bullet(doc, w)


def generate_step_7(doc, krok):
    """Krok 7 — Ocena ryzyka."""
    add_heading(doc, "Krok 7 — Ocena ryzyka i wnioski", level=2)

    if not krok:
        add_body_paragraph(doc, "[Brak oceny ryzyka.]", italic=True)
        return

    macierz = krok.get("macierz_ryzyka", [])
    if macierz:
        add_heading(doc, "Macierz ryzyka", level=3)
        table = doc.add_table(rows=1, cols=3)
        table.style = "Light Grid Accent 1"
        hdr = table.rows[0].cells
        for i, h in enumerate(["Scenariusz", "Ryzyko", "Główne ustalenia"]):
            hdr[i].paragraphs[0].text = ""
            r = hdr[i].paragraphs[0].add_run(h)
            set_run_font(r, bold=True, size=10)
            set_cell_background(hdr[i], "DCE6F2")

        for entry in macierz:
            row = table.add_row()
            row.cells[0].paragraphs[0].text = ""
            row.cells[1].paragraphs[0].text = ""
            row.cells[2].paragraphs[0].text = ""
            set_run_font(row.cells[0].paragraphs[0].add_run(str(entry.get("scenariusz", ""))), size=10)
            ryzyko = str(entry.get("ryzyko", ""))
            r = row.cells[1].paragraphs[0].add_run(ryzyko)
            set_run_font(r, bold=True, size=10, color=risk_color(ryzyko))
            set_run_font(row.cells[2].paragraphs[0].add_run(str(entry.get("uwagi", ""))), size=10)

    wnioski = krok.get("wnioski")
    if wnioski:
        add_heading(doc, "Wnioski końcowe", level=3)
        for para in wnioski.split("\n\n"):
            if para.strip():
                add_body_paragraph(doc, para.strip())


def generate_recommendations(doc, recs):
    """Rekomendacje operacyjne."""
    add_heading(doc, "Rekomendacje operacyjne", level=1)
    if not recs:
        add_body_paragraph(doc, "[Brak rekomendacji.]", italic=True)
        return
    for i, r in enumerate(recs, 1):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(f"{i}. {r}")
        set_run_font(run)


def generate_limitations(doc, limitations):
    """Ograniczenia analizy."""
    add_heading(doc, "Ograniczenia analizy", level=1)

    add_body_paragraph(doc,
        "Niniejsza sekcja deklaruje jawnie, co model wykonał, a czego nie wykonał w trakcie "
        "tej analizy. Klient powinien być świadom tych ograniczeń przed podjęciem decyzji "
        "biznesowych w oparciu o ten raport.")

    if not limitations:
        add_body_paragraph(doc,
            "[Sekcja ograniczeń nie została wypełniona — wymaga uzupełnienia.]", italic=True)
        return

    przeszukane = limitations.get("bazy_przeszukane", [])
    if przeszukane:
        add_heading(doc, "Bazy patentowe realnie przeszukane", level=3)
        for b in przeszukane:
            add_bullet(doc, b)

    nieprzeszukane = limitations.get("bazy_nieprzeszukane", [])
    if nieprzeszukane:
        add_heading(doc, "Bazy patentowe NIE przeszukane (poza zakresem analizy)", level=3)
        for b in nieprzeszukane:
            add_bullet(doc, b)

    uwagi = limitations.get("uwagi")
    if uwagi:
        add_heading(doc, "Uwagi dodatkowe", level=3)
        add_body_paragraph(doc, uwagi)


def generate_appendices(doc, data):
    """Aneksy A, B, C."""
    doc.add_page_break()
    add_heading(doc, "Aneks A — Log wyszukiwań patentowych", level=1)

    log = data.get("kroki", {}).get("krok_4_wyszukiwanie", {}).get("log_wyszukiwan", [])
    if log:
        add_body_paragraph(doc,
            "Pełna tabela wszystkich zapytań wykonanych do baz patentowych w ramach tej analizy.")
        # Tabela już wygenerowana w Kroku 4 — tu może być podsumowanie statystyczne
        add_body_paragraph(doc, f"Łącznie wykonano {len(log)} zapytań w bazach patentowych.")
    else:
        add_body_paragraph(doc, "[Log wyszukiwań niedostępny.]", italic=True)

    add_heading(doc, "Aneks B — Stan techniki (prior art)", level=1)
    prior_art = data.get("kroki", {}).get("krok_6_prior_art", {})
    if prior_art:
        wszystko = (
            prior_art.get("normy_techniczne", []) +
            prior_art.get("katalogi_historyczne", []) +
            prior_art.get("wygasle_patenty", [])
        )
        if wszystko:
            for item in wszystko:
                add_bullet(doc, item)
        else:
            add_body_paragraph(doc, "[Brak zidentyfikowanego prior art.]", italic=True)
    else:
        add_body_paragraph(doc, "[Sekcja prior art nie została wypełniona.]", italic=True)


def generate_disclaimer(doc):
    """Klauzula końcowa."""
    doc.add_page_break()
    add_heading(doc, "Klauzula zastrzeżenia (Disclaimer)", level=1)

    klauzula = (
        "Niniejsza analiza Freedom to Operate (FTO) została przygotowana z wykorzystaniem "
        "narzędzi automatycznych i ma charakter doradczy. Mimo dołożonej staranności w "
        "doborze baz patentowych, składni zapytań i analizie wyników, analiza ta nie "
        "zastępuje opinii wykwalifikowanego rzecznika patentowego, prawnika z dziedziny IP "
        "ani konsultanta technicznego z odpowiednim doświadczeniem branżowym.\n\n"
        "Wyniki tej analizy są ważne na dzień jej wykonania. Status prawny patentów (w "
        "tym opłaty, wygaśnięcia, postępowania sprzeciwowe, walidacje krajowe) może ulec "
        "zmianie. Dla decyzji biznesowych o wysokim ryzyku zalecana jest aktualizacja "
        "analizy bezpośrednio przed wdrożeniem produktu.\n\n"
        "Niniejszy raport nie jest opinią prawną. Nie powinien być cytowany jako podstawa "
        "do roszczeń sądowych, sporów handlowych ani innych postępowań formalnych bez "
        "weryfikacji przez wykwalifikowanego specjalistę. Autor (Claude / Anthropic) oraz "
        "operator narzędzia nie ponoszą odpowiedzialności za skutki decyzji biznesowych "
        "podjętych w oparciu o tę analizę."
    )

    for para in klauzula.split("\n\n"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(para)
        set_run_font(run, italic=True, size=10)


# ============================================================================
# Główny generator
# ============================================================================

def generate_report(data, output_path):
    """Generuj kompletny raport FTO."""
    doc = Document()
    configure_document(doc)

    metadata = data.get("metadata", {})

    # 1. Strona tytułowa
    generate_title_page(doc, metadata)

    # 2. Executive summary
    generate_executive_summary(doc, data.get("executive_summary", ""))

    # 3. Punkt wyjścia
    generate_starting_point(doc, data.get("punkt_wyjscia", ""))

    # 4. Kroki 1–7
    add_heading(doc, "Analiza krok po kroku", level=1)
    kroki = data.get("kroki", {})
    generate_step_1(doc, kroki.get("krok_1_identyfikacja"))
    generate_step_2(doc, kroki.get("krok_2_jurysdykcje"))
    generate_step_3(doc, kroki.get("krok_3_klasy_ipc_cpc"))
    generate_step_4(doc, kroki.get("krok_4_wyszukiwanie"))
    generate_step_5(doc, kroki.get("krok_5_claim_mapping"))
    generate_step_6(doc, kroki.get("krok_6_prior_art"))
    generate_step_7(doc, kroki.get("krok_7_ocena_ryzyka"))

    # 5. Rekomendacje
    doc.add_page_break()
    generate_recommendations(doc, data.get("rekomendacje", []))

    # 6. Ograniczenia
    generate_limitations(doc, data.get("ograniczenia_analizy", {}))

    # 7. Aneksy
    generate_appendices(doc, data)

    # 8. Disclaimer
    generate_disclaimer(doc)

    # Zapis
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    return output_path


def slugify(text):
    """Bezpieczna nazwa pliku."""
    text = re.sub(r'[^\w\s-]', '', text.lower())
    text = re.sub(r'[-\s]+', '-', text).strip('-')
    return text[:50] or "fto-report"


def main():
    if len(sys.argv) < 2:
        print("Użycie: python generate_fto_report.py <input.json> [output.docx]", file=sys.stderr)
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"ERROR: plik {input_path} nie istnieje.", file=sys.stderr)
        sys.exit(1)

    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Wybór ścieżki wyjściowej
    if len(sys.argv) >= 3:
        output_path = Path(sys.argv[2])
    else:
        produkt = data.get("metadata", {}).get("produkt", "produkt")
        slug = slugify(produkt)
        output_dir = Path("/mnt/user-data/outputs")
        if not output_dir.exists():
            output_dir = Path.cwd()
        output_path = output_dir / f"fto_{slug}.docx"

    result_path = generate_report(data, output_path)
    print(f"OK: raport zapisany w {result_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
