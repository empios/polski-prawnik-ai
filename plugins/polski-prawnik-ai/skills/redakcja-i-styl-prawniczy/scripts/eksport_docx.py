#!/usr/bin/env python3
"""Eksporter kancelaryjny: konwertuje pismo procesowe, umowę lub opinię z Markdown (.md) do sformatowanego pliku Word (.docx).

Standard formatowania kancelaryjnego:
- Format A4, marginesy 2,5 cm ze wszystkich stron
- Czcionka: Georgia lub Calibri / Aptos 11 pt (tekst), granatowe nagłówki (#1F4E79)
- Justowanie akapitów z czytelną interlinią (1.15) i odstępem po akapicie (6 pt)
- Obsługa nagłówków (#, ##, ###), wyliczeń (- / * / 1.), tabel Markdown, cytatów (>) oraz pogrubień (**tekst**)
- Automatyczna numeracja stron w stopce

Wymaga: `python-docx` (zainstalowane w `.venv`).

Użycie:
  python eksport_docx.py --input projekt_umowy.md --output projekt_umowy.docx [--naglowek "PROJEKT — DO WERYFIKACJI"]
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

NAVY = RGBColor(0x1F, 0x4E, 0x79)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x59, 0x59, 0x59)


def _add_page_number(run) -> None:
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "separate")
    fld_char3 = OxmlElement("w:fldChar")
    fld_char3.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)
    run._r.append(fld_char3)


def _append_inline_runs(paragraph, text: str, font_name: str, font_size: int) -> None:
    """Obsługuje proste formatowanie inline: **bold** oraz *italic*."""
    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            r.bold = True
        elif tok.startswith("*") and tok.endswith("*"):
            r = paragraph.add_run(tok[1:-1])
            r.italic = True
        else:
            r = paragraph.add_run(tok)
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.color.rgb = DARK


def markdown_to_docx(md_text: str, output_path: Path, header_note: str | None = None, font_name: str = "Calibri") -> Path:
    doc = Document()

    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

        if header_note:
            hp = section.header.paragraphs[0]
            hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            hr = hp.add_run(header_note)
            hr.font.name = font_name
            hr.font.size = Pt(8.5)
            hr.font.color.rgb = MUTED

        fp = section.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fr1 = fp.add_run("Strona ")
        fr1.font.name = font_name
        fr1.font.size = Pt(9)
        fr1.font.color.rgb = MUTED
        fr_num = fp.add_run()
        fr_num.font.name = font_name
        fr_num.font.size = Pt(9)
        fr_num.font.color.rgb = MUTED
        _add_page_number(fr_num)

    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Tabela Markdown
        if stripped.startswith("|") and stripped.endswith("|"):
            table_rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"[-:\s]+", c) for c in cells):
                    table_rows.append(cells)
                i += 1
            if table_rows:
                cols = max(len(r) for r in table_rows)
                tbl = doc.add_table(rows=len(table_rows), cols=cols)
                tbl.style = "Table Grid"
                for r_idx, row in enumerate(table_rows):
                    for c_idx in range(cols):
                        val = row[c_idx] if c_idx < len(row) else ""
                        cell_p = tbl.cell(r_idx, c_idx).paragraphs[0]
                        _append_inline_runs(cell_p, val, font_name, 10)
                        if r_idx == 0:
                            for run in cell_p.runs:
                                run.bold = True
                                run.font.color.rgb = NAVY
            continue

        # Nagłówki
        if stripped.startswith("# "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(12)
            r = p.add_run(stripped[2:].strip())
            r.bold = True
            r.font.name = font_name
            r.font.size = Pt(15)
            r.font.color.rgb = NAVY
        elif stripped.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(stripped[3:].strip())
            r.bold = True
            r.font.name = font_name
            r.font.size = Pt(12.5)
            r.font.color.rgb = NAVY
        elif stripped.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(stripped[4:].strip())
            r.bold = True
            r.font.name = font_name
            r.font.size = Pt(11.5)
            r.font.color.rgb = DARK
        elif stripped.startswith(("- ", "* ")):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            _append_inline_runs(p, stripped[2:].strip(), font_name, 11)
        elif re.match(r"^\d+\.\s+", stripped):
            p = doc.add_paragraph(style="List Number")
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            clean = re.sub(r"^\d+\.\s+", "", stripped)
            _append_inline_runs(p, clean, font_name, 11)
        elif stripped.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(stripped[2:].strip())
            r.italic = True
            r.font.name = font_name
            r.font.size = Pt(10.5)
            r.font.color.rgb = MUTED
        else:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.15
            _append_inline_runs(p, stripped, font_name, 11)

        i += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Konwerter Markdown -> kancelaryjny DOCX (A4)")
    parser.add_argument("--input", required=True, help="Plik źródłowy .md")
    parser.add_argument("--output", required=True, help="Plik wynikowy .docx")
    parser.add_argument("--naglowek", default=None, help="Opcjonalny tekst w nagłówku strony")
    parser.add_argument("--czcionka", default="Calibri", help="Nazwa czcionki (domyślnie Calibri)")
    args = parser.parse_args()

    md_text = Path(args.input).read_text(encoding="utf-8")
    out = markdown_to_docx(md_text, Path(args.output), header_note=args.naglowek, font_name=args.czcionka)
    print(f"Zapisano dokument DOCX: {out}")


if __name__ == "__main__":
    main()
