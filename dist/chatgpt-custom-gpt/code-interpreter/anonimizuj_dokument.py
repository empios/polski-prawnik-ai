#!/usr/bin/env python3
"""Lokalna, odwracalna pseudonimizacja i anonimizacja polskich dokumentów prawnych (100% offline).

Silnik główny (gdy zainstalowany pakiet `polanon`, MIT — boromat/polanon):
- Rozpoznaje polskie imiona i nazwiska we wszystkich 7 przypadkach gramatycznych (fleksja:
  `<OSOBA_1>`, `<OSOBA_1:dopełniacz>`, `<OSOBA_1:celownik>` itd.) bez modelu ML.
- Waliduje sumy kontrolne PESEL, NIP, REGON, numerów dowodów osobistych i IBAN/NRB.
- Rozszerzony o deterministyczne wzorce prawnicze: Księgi Wieczyste (`[KW_N]`) oraz
  sygnatury akt sądowych i komorniczych (`[SYGNATURA_N]`).

Silnik zapasowy (Python stdlib, bez zależności — np. dla ChatGPT Code Interpreter):
- Łączy wzorce z `anon-legal-pl` (Apache-2.0), `cenzor` (MIT) i słownik imion GUS z `niewidka` (MIT).

Obsługuje pliki .txt, .md oraz .docx.

Użycie:
  python anonimizuj_dokument.py anonimizuj --input umowa.txt --output umowa_anon.txt --map mapa.json
  python anonimizuj_dokument.py deanonimizuj --input odpowiedz_ai.txt --output finalne_pismo.txt --map mapa.json
"""

from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

try:
    from polanon import Anonymizer as PolanonAnonymizer
    from polanon import default_guards as polanon_default_guards
    HAS_POLANON = True
except ImportError:
    HAS_POLANON = False


def _valid_pesel(d: str) -> bool:
    if len(d) != 11 or not d.isdigit():
        return False
    w = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]
    chk = (10 - (sum(int(d[i]) * w[i] for i in range(10)) % 10)) % 10
    return chk == int(d[10])


def _valid_nip(d: str) -> bool:
    digits = re.sub(r"\D", "", d)
    if len(digits) != 10 or digits == "0000000000":
        return False
    w = [6, 5, 7, 2, 3, 4, 5, 6, 7]
    return (sum(int(digits[i]) * w[i] for i in range(9)) % 11) == int(digits[9])


def _load_first_names() -> set[str]:
    names_file = Path(__file__).resolve().parent / "imiona_gus.txt"
    out = {
        "Jan", "Janem", "Jana", "Janowi", "Anna", "Anny", "Annie", "Annę", "Anną",
        "Piotr", "Piotra", "Piotrowi", "Piotrem", "Katarzyna", "Katarzyny", "Katarzynie", "Katarzynę",
        "Michał", "Michała", "Michałowi", "Michałem", "Małgorzata", "Małgorzaty", "Małgorzacie",
        "Tomasz", "Tomasza", "Tomaszowi", "Tomaszem", "Agnieszka", "Agnieszki", "Agnieszce",
        "Paweł", "Pawła", "Pawłowi", "Pawłem", "Magdalena", "Magdaleny", "Magdalenie",
        "Krzysztof", "Krzysztofa", "Krzysztofowi", "Marcin", "Marcina", "Marcinowi",
    }
    if names_file.exists():
        for line in names_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            w = line.strip()
            if len(w) >= 3 and not w.startswith("#"):
                out.add(w.capitalize())
    return out


LEGAL_ONLY_PATTERNS: list[tuple[str, re.Pattern[str], object]] = [
    ("KW", re.compile(r"\b[A-Z]{2}\d[A-Z]/\d{8}/\d\b"), None),
    ("SYGNATURA", re.compile(r"\b(?:[IVX]{1,6}\s+[A-Za-z]{1,6}\s+\d{1,6}/\d{2,4}|KM\s+\d{1,6}/\d{2,4}|Gkm\s+\d{1,6}/\d{2,4})\b"), None),
    ("KRS", re.compile(r"\b0000\d{6}\b"), None),
]

FALLBACK_PATTERNS: list[tuple[str, re.Pattern[str], object]] = [
    ("IBAN", re.compile(r"\b(?:PL\s*)?(?:\d{2}[\s-]?)(?:\d{4}[\s-]?){5}\d{4}\b"), None),
    ("KW", re.compile(r"\b[A-Z]{2}\d[A-Z]/\d{8}/\d\b"), None),
    ("PESEL", re.compile(r"\b\d{11}\b"), _valid_pesel),
    ("NIP", re.compile(r"\b(?:\d{3}-\d{3}-\d{2}-\d{2}|\d{3}-\d{2}-\d{2}-\d{3}|\d{10})\b"), _valid_nip),
    ("KRS", re.compile(r"\b0000\d{6}\b"), None),
    ("DOWOD", re.compile(r"\b[A-Z]{3}\s?\d{6}\b"), None),
    ("SYGNATURA", re.compile(r"\b(?:[IVX]{1,6}\s+[A-Za-z]{1,6}\s+\d{1,6}/\d{2,4}|KM\s+\d{1,6}/\d{2,4}|Gkm\s+\d{1,6}/\d{2,4})\b"), None),
    ("EMAIL", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), None),
    ("TELEFON", re.compile(r"(?:\+48[\s-]?)?\b\d{3}[\s-]?\d{3}[\s-]?\d{3}\b"), None),
    ("ADRES", re.compile(r"\b(?:ul\.|al\.|os\.|pl\.)\s+[A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż0-9\s.-]{2,35}\s+\d+[A-Za-z]?(?:/\d+)?(?:,\s*\d{2}-\d{3}\s+[A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż -]+)?"), None),
]


def anonymize_text(
    text: str,
    existing_map: dict[str, str] | None = None,
    use_polanon: bool = True,
) -> tuple[str, dict[str, str], dict[str, int], str]:
    rev_map: dict[str, str] = {}
    token_to_orig: dict[str, str] = dict(existing_map or {})
    for tok, orig in token_to_orig.items():
        rev_map[orig] = tok

    counts: dict[str, int] = {}

    def get_token(cat: str, val: str) -> str:
        norm = val.strip()
        if norm in rev_map:
            return rev_map[norm]
        idx = sum(1 for k in token_to_orig if k.startswith(f"[{cat}_")) + 1
        tok = f"[{cat}_{idx}]"
        rev_map[norm] = tok
        token_to_orig[tok] = norm
        counts[cat] = counts.get(cat, 0) + 1
        return tok

    out = text

    if use_polanon and HAS_POLANON:
        # Krok 1: wzorce czysto prawnicze (KW, sygnatury akt, KRS)
        for cat, regex, validator in LEGAL_ONLY_PATTERNS:
            def _repl_leg(m: re.Match[str]) -> str:
                v = m.group(0)
                if validator is not None and not validator(v):
                    return v
                return get_token(cat, v)
            out = regex.sub(_repl_leg, out)

        # Krok 2: silnik polanon (7 przypadków polskich imion i nazwisk + sumy kontrolne)
        anonymizer = PolanonAnonymizer(polanon_default_guards(with_ner=False))
        res = anonymizer.anonymize_sync(out)
        out = res.anonymized
        for tok, orig in res.mapping.items():
            if tok not in token_to_orig:
                token_to_orig[tok] = orig
                cat_m = re.match(r"<([A-Z_]+)_\d+>", tok)
                cat = cat_m.group(1) if cat_m else "POLANON"
                counts[cat] = counts.get(cat, 0) + 1
        return out, token_to_orig, counts, "polanon+legal"

    # Tryb zapasowy (100% stdlib, bez zależności)
    for cat, regex, validator in FALLBACK_PATTERNS:
        def _repl(m: re.Match[str]) -> str:
            v = m.group(0)
            if validator is not None and not validator(v):
                return v
            return get_token(cat, v)
        out = regex.sub(_repl, out)

    first_names = _load_first_names()
    name_pat = re.compile(
        r"\b([A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż]{2,15})\s+"
        r"([A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż]{2,25}(?:-[A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż]{2,25})?)\b"
    )
    stopwords = {
        "Kodeks", "Sąd", "Sądu", "Ustawa", "Ustawy", "Dziennik", "Monitor",
        "Skarb", "Rzeczpospolita", "Prezes", "Minister",
    }

    def _name_repl(m: re.Match[str]) -> str:
        first, last = m.group(1), m.group(2)
        if first in stopwords or last in stopwords:
            return m.group(0)
        if first in first_names:
            return get_token("OSOBA", m.group(0))
        return m.group(0)

    out = name_pat.sub(_name_repl, out)
    return out, token_to_orig, counts, "stdlib-fallback"


def deanonymize_text(text: str, token_to_orig: dict[str, str]) -> str:
    out = text
    if HAS_POLANON:
        polanon_map = {k: v for k, v in token_to_orig.items() if k.startswith("<") and k.endswith(">")}
        if polanon_map:
            out = PolanonAnonymizer.restore(out, polanon_map)
    for tok in sorted(token_to_orig.keys(), key=len, reverse=True):
        out = out.replace(tok, token_to_orig[tok])
    return out


def read_input_file(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as z:
            xml_bytes = z.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paras = []
        for p in root.findall(".//w:p", ns):
            texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
            if texts:
                paras.append("".join(texts))
        return "\n".join(paras)
    return path.read_text(encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Lokalna anonimizacja i deanonimizacja polskich pism i umów")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_a = sub.add_parser("anonimizuj", help="Zastąp dane osobowe i rejestrowe odwracalnymi tokenami")
    p_a.add_argument("--input", required=True, help="Ścieżka do pliku wejściowego (.txt, .md, .docx)")
    p_a.add_argument("--output", required=True, help="Ścieżka do pliku wyjściowego (.txt, .md)")
    p_a.add_argument("--map", required=True, help="Ścieżka do pliku JSON z mapą podmian (pozostaje wyłącznie lokalnie)")
    p_a.add_argument("--stdlib-only", action="store_true", help="Wymuś tryb stdlib bez silnika polanon")

    p_d = sub.add_parser("deanonimizuj", help="Przywróć oryginalne dane w tekście wygenerowanym przez AI (w tym fleksję)")
    p_d.add_argument("--input", required=True, help="Ścieżka do pliku z tokenami")
    p_d.add_argument("--output", required=True, help="Ścieżka do pliku wynikowego")
    p_d.add_argument("--map", required=True, help="Ścieżka do pliku JSON z mapą podmian")

    args = parser.parse_args()
    in_path = Path(args.input)
    out_path = Path(args.output)
    map_path = Path(args.map)

    if args.cmd == "anonimizuj":
        raw = read_input_file(in_path)
        existing = json.loads(map_path.read_text(encoding="utf-8")) if map_path.exists() else {}
        anon_txt, mapping, stats, engine = anonymize_text(raw, existing, use_polanon=not args.stdlib_only)
        out_path.write_text(anon_txt, encoding="utf-8")
        map_path.write_text(json.dumps(mapping, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps({
            "status": "ok",
            "engine": engine,
            "input": str(in_path),
            "output": str(out_path),
            "map_file": str(map_path),
            "ukryte_elementy_nowe": stats,
            "lacznie_tokenow_w_mapie": len(mapping),
        }, ensure_ascii=False, indent=2))
    else:
        raw = read_input_file(in_path)
        mapping = json.loads(map_path.read_text(encoding="utf-8"))
        restored = deanonymize_text(raw, mapping)
        out_path.write_text(restored, encoding="utf-8")
        print(json.dumps({
            "status": "ok",
            "restored_output": str(out_path),
            "uzyte_tokeny": len(mapping),
        }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
