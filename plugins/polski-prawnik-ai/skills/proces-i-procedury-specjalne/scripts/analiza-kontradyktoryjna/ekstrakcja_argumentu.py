#!/usr/bin/env python3
"""
Ekstrakcja materiału wejściowego dla skill opposing-counsel-review.

Obsługuje:
- PDF text-native (pdfplumber)
- PDF skan (pytesseract + pdf2image, lang=pol)
- DOCX (python-docx)
- TXT (bezpośrednie wczytanie)

Zachowuje numerację stron i akapitów dla precyzyjnych odwołań w analizie.

Użycie:
    python3 ekstrakcja_argumentu.py <input_path> [--output <output_path>] [--force-ocr]

Wynik:
    Tekst wyekstrahowany z metadanymi (numer strony, długość, metoda) zapisany w JSON.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Optional


def ekstraktuj_pdf_textnative(input_path: Path) -> Optional[dict]:
    """Ekstrakcja text-native z PDF poprzez pdfplumber.

    Zwraca dict z polami: text, pages, method, success.
    Jeżeli PDF nie zawiera warstwy tekstowej (skan), zwraca None.
    """
    try:
        import pdfplumber
    except ImportError:
        print("[ERR] pdfplumber niezainstalowany. Uruchom: pip install pdfplumber", file=sys.stderr)
        return None

    pages_data = []
    full_text = []
    total_chars = 0

    try:
        with pdfplumber.open(input_path) as pdf:
            for page_num, page in enumerate(pdf.pages, start=1):
                page_text = page.extract_text() or ""
                pages_data.append({
                    "page_number": page_num,
                    "char_count": len(page_text),
                    "text": page_text,
                })
                full_text.append(page_text)
                total_chars += len(page_text)
    except Exception as e:
        print(f"[ERR] pdfplumber zawiódł: {e}", file=sys.stderr)
        return None

    # Heurystyka skanu: jeżeli średnio mniej niż 50 znaków na stronę, prawdopodobnie skan
    avg_chars = total_chars / len(pages_data) if pages_data else 0
    if avg_chars < 50:
        print(f"[INFO] Średnio {avg_chars:.0f} znaków/stronę — prawdopodobnie skan, fallback na OCR", file=sys.stderr)
        return None

    return {
        "text": "\n\n".join(full_text),
        "pages": pages_data,
        "method": "pdfplumber",
        "success": True,
        "total_chars": total_chars,
        "page_count": len(pages_data),
    }


def ekstraktuj_pdf_ocr(input_path: Path, lang: str = "pol") -> Optional[dict]:
    """OCR z PDF poprzez pytesseract + pdf2image.

    Dla skanów lub PDF z niedostępną warstwą tekstową.
    Wymaga zainstalowanego Tesseract z pakietem językowym (poppler dla pdf2image).
    """
    try:
        import pytesseract
        from pdf2image import convert_from_path
    except ImportError as e:
        print(f"[ERR] Brak zależności: {e}. Uruchom: pip install pytesseract pdf2image", file=sys.stderr)
        return None

    pages_data = []
    full_text = []

    try:
        # 300 DPI to dobry kompromis jakość/wydajność dla OCR
        images = convert_from_path(input_path, dpi=300)
    except Exception as e:
        print(f"[ERR] pdf2image zawiódł: {e}", file=sys.stderr)
        return None

    for page_num, img in enumerate(images, start=1):
        try:
            page_text = pytesseract.image_to_string(img, lang=lang)
        except pytesseract.TesseractError as e:
            print(f"[WRN] OCR zawiódł na stronie {page_num}: {e}", file=sys.stderr)
            page_text = ""

        pages_data.append({
            "page_number": page_num,
            "char_count": len(page_text),
            "text": page_text,
        })
        full_text.append(page_text)

    total_chars = sum(p["char_count"] for p in pages_data)

    return {
        "text": "\n\n".join(full_text),
        "pages": pages_data,
        "method": f"ocr_tesseract_{lang}",
        "success": True,
        "total_chars": total_chars,
        "page_count": len(pages_data),
    }


def ekstraktuj_docx(input_path: Path) -> Optional[dict]:
    """Ekstrakcja z DOCX poprzez python-docx.

    Zachowuje strukturę akapitów. DOCX nie ma natywnej numeracji stron przy
    wczytywaniu — używamy numeracji akapitów jako referencji.
    """
    try:
        from docx import Document
    except ImportError:
        print("[ERR] python-docx niezainstalowany. Uruchom: pip install python-docx", file=sys.stderr)
        return None

    paragraphs = []
    full_text = []

    try:
        doc = Document(input_path)
    except Exception as e:
        print(f"[ERR] python-docx zawiódł: {e}", file=sys.stderr)
        return None

    for idx, para in enumerate(doc.paragraphs, start=1):
        text = para.text
        if text.strip():
            paragraphs.append({
                "paragraph_number": idx,
                "char_count": len(text),
                "text": text,
                "style": para.style.name if para.style else None,
            })
            full_text.append(text)

    # Również tabele — istotne w pismach procesowych (np. zestawienia roszczeń)
    tables_data = []
    for table_idx, table in enumerate(doc.tables, start=1):
        rows = []
        for row in table.rows:
            cells = [cell.text for cell in row.cells]
            rows.append(cells)
        tables_data.append({
            "table_number": table_idx,
            "rows": rows,
        })

    return {
        "text": "\n\n".join(full_text),
        "paragraphs": paragraphs,
        "tables": tables_data,
        "method": "python-docx",
        "success": True,
        "total_chars": sum(p["char_count"] for p in paragraphs),
        "paragraph_count": len(paragraphs),
        "table_count": len(tables_data),
    }


def ekstraktuj_txt(input_path: Path, encoding: str = "utf-8") -> dict:
    """Bezpośrednie wczytanie pliku tekstowego.

    Jeżeli UTF-8 zawiedzie, próbuje cp1250 (Windows-1250 — częste w polskich plikach).
    """
    try:
        text = input_path.read_text(encoding=encoding)
    except UnicodeDecodeError:
        try:
            text = input_path.read_text(encoding="cp1250")
            encoding = "cp1250"
        except Exception as e:
            return {
                "text": "",
                "method": "txt_failed",
                "success": False,
                "error": str(e),
            }

    return {
        "text": text,
        "method": f"direct_read_{encoding}",
        "success": True,
        "total_chars": len(text),
        "encoding": encoding,
    }


def ekstraktuj(input_path: Path, force_ocr: bool = False, ocr_lang: str = "pol") -> dict:
    """Główny dispatcher — wybiera metodę na podstawie rozszerzenia i zawartości.

    Strategia:
    1. Rozszerzenie .pdf:
       a) jeżeli --force-ocr → bezpośrednio OCR
       b) wpp pdfplumber; jeżeli detekcja skanu → fallback na OCR
    2. Rozszerzenie .docx → python-docx
    3. Rozszerzenie .txt / inne → bezpośrednie wczytanie
    """
    if not input_path.exists():
        return {
            "success": False,
            "error": f"Plik nie istnieje: {input_path}",
        }

    suffix = input_path.suffix.lower()

    if suffix == ".pdf":
        if force_ocr:
            print("[INFO] Wymuszone OCR (--force-ocr)", file=sys.stderr)
            result = ekstraktuj_pdf_ocr(input_path, lang=ocr_lang)
        else:
            result = ekstraktuj_pdf_textnative(input_path)
            if result is None:
                # Fallback na OCR
                print("[INFO] Fallback na OCR (pdfplumber zwrócił niewystarczający tekst)", file=sys.stderr)
                result = ekstraktuj_pdf_ocr(input_path, lang=ocr_lang)

        if result is None:
            return {
                "success": False,
                "error": "Ekstrakcja PDF zawiodła zarówno text-native jak i OCR",
            }
        return result

    elif suffix == ".docx":
        result = ekstraktuj_docx(input_path)
        if result is None:
            return {
                "success": False,
                "error": "Ekstrakcja DOCX zawiodła",
            }
        return result

    elif suffix in (".txt", ".md", ""):
        return ekstraktuj_txt(input_path)

    else:
        return {
            "success": False,
            "error": f"Nieobsługiwane rozszerzenie: {suffix}",
        }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ekstrakcja materiału wejściowego dla opposing-counsel-review"
    )
    parser.add_argument(
        "input_path",
        type=Path,
        help="Ścieżka do pliku wejściowego (PDF / DOCX / TXT)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Ścieżka do pliku wyjściowego JSON (domyślnie: stdout)",
    )
    parser.add_argument(
        "--force-ocr",
        action="store_true",
        help="Wymuś OCR również dla PDF text-native",
    )
    parser.add_argument(
        "--ocr-lang",
        default="pol",
        help="Język OCR Tesseract (domyślnie: pol)",
    )

    args = parser.parse_args()

    result = ekstraktuj(args.input_path, force_ocr=args.force_ocr, ocr_lang=args.ocr_lang)

    output = json.dumps(result, ensure_ascii=False, indent=2)

    if args.output:
        args.output.write_text(output, encoding="utf-8")
        print(f"[OK] Zapisano: {args.output}", file=sys.stderr)
    else:
        print(output)

    return 0 if result.get("success") else 1


if __name__ == "__main__":
    sys.exit(main())
