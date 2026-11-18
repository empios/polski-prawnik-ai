#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nsa_scraper.py — Przeszukiwanie orzeczeń sądów administracyjnych
z bazy orzeczenia.nsa.gov.pl (Centralna Baza Orzeczeń Sądów Administracyjnych).

Drugie źródło danych dla skilla /szukaj-orzeczen.
Komplementarne do SAOS API — pokrywa NSA + 16 WSA, 427K+ orzeczeń od 2004.
JSON wyjściowy kompatybilny z saos_fetch.py → raport_tematyczny.py.

Użycie:
    python3 nsa_scraper.py "fraza" [opcje]
    python3 nsa_scraper.py "fraza" --court WSA --max-results 100
    python3 nsa_scraper.py "fraza" --date-from 2024-01-01 --date-to 2025-12-31
    python3 nsa_scraper.py "fraza" --resume               # wznów przerwany fetch
    python3 nsa_scraper.py "fraza" --search-only           # tylko lista, bez treści
    python3 nsa_scraper.py --test                          # test połączenia

Źródło: https://orzeczenia.nsa.gov.pl
Baza: 427 000+ orzeczeń (NSA + 16 WSA)
Pokrycie: 2004–obecnie
Auth: brak (publiczny dostęp)
"""

import argparse
import html as html_lib
import json
import os
import re
import ssl
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

# ── Konfiguracja ──────────────────────────────────────────────────────────────

BASE_URL = "https://orzeczenia.nsa.gov.pl"
SEARCH_URL = f"{BASE_URL}/cbo/search"
DOC_URL = f"{BASE_URL}/doc"

REQUEST_DELAY = 0.8     # wyższy niż SAOS — szanujemy serwer publiczny
RETRY_MAX = 3
TIMEOUT = 45
PAGE_SIZE = 50           # NSA: max sensowny rozmiar strony

# Tłumaczenie nazw sądów → courtType kompatybilny z SAOS
COURT_TYPE_MAP = {
    "Naczelny Sąd Administracyjny": "ADMINISTRATIVE",
    "NSA": "ADMINISTRATIVE",
}
# WSA * → ADMINISTRATIVE
# Wszystko z "Wojewódzki" → ADMINISTRATIVE

COURT_CHOICES = {
    "NSA": "Naczelny Sąd Administracyjny",
    "WSA": "",   # puste = wszystkie (NSA domyślnie filtruje po sądzie)
    "ALL": "",
}

# ── Helpery ───────────────────────────────────────────────────────────────────

def sanitize_filename(text, max_len=50):
    clean = re.sub(r'[^\w\s-]', '', text.lower())
    return re.sub(r'[\s]+', '_', clean.strip())[:max_len]


def clean_html(text):
    """Konwertuj HTML → plain text (logika z bootstrap.py)."""
    if not text:
        return ""
    text = html_lib.unescape(text)
    text = re.sub(r'<[Pp]>', '\n', text)
    text = re.sub(r'</[Pp]>', '', text)
    text = re.sub(r'<[Bb][Rr]\s*/?>', '\n', text)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'^\s+', '', text, flags=re.MULTILINE)
    return text.strip()


def _ssl_context():
    """NSA cert chain bywa problematyczny — fallback na niezweryfikowany SSL."""
    ctx = ssl.create_default_context()
    try:
        urllib.request.urlopen(
            urllib.request.Request(BASE_URL, method="HEAD"),
            timeout=10, context=ctx
        )
        return ctx
    except ssl.SSLError:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        return ctx
    except Exception:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        return ctx


# Lazy-init — tworzony przy pierwszym request
_SSL_CTX = None


def get_ssl_ctx():
    global _SSL_CTX
    if _SSL_CTX is None:
        _SSL_CTX = _ssl_context()
    return _SSL_CTX


def http_get(url, retries=RETRY_MAX):
    """GET z retry i SSL fallback."""
    headers = {
        "User-Agent": "Mozilla/5.0 (szukaj-orzeczen/2.0; +legal-research)",
        "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
        "Accept-Language": "pl,en;q=0.5",
    }
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            resp = urllib.request.urlopen(req, timeout=TIMEOUT, context=get_ssl_ctx())
            return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = 5 * (attempt + 1)
                print(f"  Rate limit (429). Czekam {wait}s... ({attempt+1}/{retries})")
                time.sleep(wait)
            elif e.code >= 500:
                wait = 3 * (attempt + 1)
                print(f"  Serwer ({e.code}). Czekam {wait}s... ({attempt+1}/{retries})")
                time.sleep(wait)
            else:
                print(f"  HTTP {e.code}: {e.reason}")
                return None
        except Exception as e:
            wait = 3 * (attempt + 1)
            print(f"  Błąd: {e}. Czekam {wait}s... ({attempt+1}/{retries})")
            time.sleep(wait)
    return None


def http_post(url, form_data, retries=RETRY_MAX):
    """POST form-encoded z retry i SSL fallback."""
    headers = {
        "User-Agent": "Mozilla/5.0 (szukaj-orzeczen/2.0; +legal-research)",
        "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
        "Accept-Language": "pl,en;q=0.5",
        "Content-Type": "application/x-www-form-urlencoded",
    }
    encoded = urllib.parse.urlencode(form_data).encode("utf-8")
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=encoded, headers=headers)
            resp = urllib.request.urlopen(req, timeout=TIMEOUT, context=get_ssl_ctx())
            return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code >= 500 or e.code == 429:
                wait = 3 * (attempt + 1)
                print(f"  HTTP {e.code}. Czekam {wait}s... ({attempt+1}/{retries})")
                time.sleep(wait)
            else:
                print(f"  HTTP {e.code}: {e.reason}")
                return None
        except Exception as e:
            wait = 3 * (attempt + 1)
            print(f"  Błąd: {e}. Czekam {wait}s... ({attempt+1}/{retries})")
            time.sleep(wait)
    return None


# ── Checkpoint ────────────────────────────────────────────────────────────────

def load_checkpoint(output_dir):
    cp_path = os.path.join(output_dir, ".nsa_checkpoint.json")
    if os.path.exists(cp_path):
        try:
            with open(cp_path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    return {"page": 1, "fetched_doc_ids": [], "search_doc_ids": []}


def save_checkpoint(output_dir, checkpoint):
    cp_path = os.path.join(output_dir, ".nsa_checkpoint.json")
    with open(cp_path, "w") as f:
        json.dump(checkpoint, f, ensure_ascii=False)


def clear_checkpoint(output_dir):
    cp_path = os.path.join(output_dir, ".nsa_checkpoint.json")
    if os.path.exists(cp_path):
        os.unlink(cp_path)


# ── Parsowanie HTML orzeczenia.nsa.gov.pl ─────────────────────────────────────

def extract_doc_ids(html_content):
    """Wyciągnij hex-ID dokumentów ze strony wyników wyszukiwania."""
    pattern = r'href="/doc/([A-Z0-9]+)"'
    matches = re.findall(pattern, html_content)
    seen = set()
    unique = []
    for doc_id in matches:
        if doc_id not in seen:
            seen.add(doc_id)
            unique.append(doc_id)
    return unique


def extract_total_results(html_content):
    """Wyciągnij liczbę wyników: 'Znaleziono N orzeczeń'."""
    m = re.search(r'Znaleziono\s+(\d+)\s+orzeczeń', html_content)
    return int(m.group(1)) if m else 0


def parse_document_html(html_content, doc_id):
    """Parsuj stronę /doc/{ID} → dict z metadanymi i treścią."""
    data = {"doc_id": doc_id}

    # Tytuł z <TITLE>
    m = re.search(r'<TITLE>([^<]+)</TITLE>', html_content, re.IGNORECASE)
    if m:
        data["title"] = html_lib.unescape(m.group(1).strip())

    # Sygnatura akt z tytułu
    if "title" in data:
        # NSA: "III FSK 24/25 - Postanowienie NSA z 2026-02-19"
        cm = re.match(r'^([IVX]+\s+[A-Z]+\s+\d+/\d+)', data["title"])
        if not cm:
            # WSA: "I SA/Gl 659/22 - Wyrok WSA w Gliwicach z 2024-09-23"
            cm = re.match(r'^([IVX]+\s+[A-Z]+/[A-Za-z]+\s+\d+/\d+)', data["title"])
        if cm:
            data["case_number"] = cm.group(1)

    # Typ orzeczenia z tytułu
    if "title" in data:
        t = data["title"]
        if "Wyrok" in t:
            data["decision_type"] = "SENTENCE"
        elif "Postanowienie" in t:
            data["decision_type"] = "DECISION"
        elif "Uchwała" in t or "Uchwala" in t:
            data["decision_type"] = "RESOLUTION"
        else:
            # Z <span class="war_header">
            dm = re.search(r'<span class="war_header">([^<]+)</span>', html_content)
            if dm:
                data["decision_type"] = html_lib.unescape(dm.group(1).strip())

    # Sąd
    court_m = re.search(
        r'<td class="lista-label">Sąd</td>.*?<td class="info-list-value">\s*'
        r'(Naczelny Sąd Administracyjny|Wojewódzki Sąd Administracyjny[^<]*)',
        html_content, re.DOTALL
    )
    if court_m:
        data["court"] = html_lib.unescape(court_m.group(1).strip())
    else:
        # Fallback: z tytułu
        if "title" in data:
            if "NSA" in data["title"]:
                data["court"] = "Naczelny Sąd Administracyjny"
            else:
                wm = re.search(r'WSA\s+(?:w|we)\s+(\w+)', data["title"])
                if wm:
                    data["court"] = f"Wojewódzki Sąd Administracyjny w {wm.group(1)}"

    # Data orzeczenia
    dm = re.search(r'>Data orzeczenia</[^>]+>.*?(\d{4}-\d{2}-\d{2})', html_content, re.DOTALL | re.IGNORECASE)
    if dm:
        data["judgment_date"] = dm.group(1)
    elif "title" in data:
        # Z tytułu: "... z 2026-02-19"
        dm2 = re.search(r'z\s+(\d{4}-\d{2}-\d{2})', data["title"])
        if dm2:
            data["judgment_date"] = dm2.group(1)

    # Sędziowie
    jm = re.search(
        r'<td class="lista-label">Sędziowie</td>.*?<td class="info-list-value">\s*([^<]+)',
        html_content, re.DOTALL
    )
    if jm:
        judges_text = html_lib.unescape(jm.group(1).strip())
        judges = [j.strip() for j in re.split(r'<br\s*/?>', judges_text) if j.strip()]
        if not judges:
            judges = [j.strip() for j in judges_text.split('\n') if j.strip()]
        if not judges and judges_text:
            judges = [judges_text]
        data["judges_raw"] = judges

    # Hasła tematyczne
    km = re.search(
        r'<td class="lista-label">Hasła tematyczne</td>.*?<td class="info-list-value">\s*([^<]+)',
        html_content, re.DOTALL
    )
    if km:
        kw_text = html_lib.unescape(km.group(1).strip())
        data["keywords"] = [k.strip() for k in kw_text.split(',') if k.strip()]

    # Powołane przepisy (legal bases)
    lm = re.search(
        r'<td class="lista-label">Powołane przepisy</td>.*?<td class="info-list-value">\s*([^<]+)',
        html_content, re.DOTALL
    )
    if lm:
        data["legal_bases_raw"] = html_lib.unescape(lm.group(1).strip())

    # Sentencja
    sm = re.search(
        r'<div class="lista-label">Sentencja</div>\s*'
        r'<span class="info-list-value-uzasadnienie">\s*(.+?)</span>',
        html_content, re.DOTALL
    )
    sentencja = clean_html(sm.group(1)) if sm else ""

    # Uzasadnienie
    um = re.search(
        r'<div class="lista-label">Uzasadnienie</div>\s*'
        r'<span class="info-list-value-uzasadnienie">\s*(.+?)</span>',
        html_content, re.DOTALL
    )
    uzasadnienie = clean_html(um.group(1)) if um else ""

    # Złóż pełny tekst
    parts = []
    if sentencja:
        parts.append(sentencja)
    if uzasadnienie:
        parts.append(uzasadnienie)
    data["text"] = "\n\n---\n\n".join(parts)
    data["sentencja"] = sentencja
    data["uzasadnienie"] = uzasadnienie

    return data


# ── Normalizacja do formatu SAOS-kompatybilnego ──────────────────────────────

DECISION_TYPE_TO_SAOS = {
    "SENTENCE": "SENTENCE",
    "DECISION": "DECISION",
    "RESOLUTION": "RESOLUTION",
    "Wyrok": "SENTENCE",
    "Postanowienie": "DECISION",
    "Uchwała": "RESOLUTION",
}

def normalize_to_saos_format(raw):
    """
    Mapuj surowe dane NSA → format kompatybilny z saos_fetch.py/raport_tematyczny.py.

    Cel: raport_tematyczny.py nie musi wiedzieć, czy dane są z SAOS czy NSA.
    Pola, których NSA nie posiada, mają sensowne defaults.
    """
    doc_id = raw.get("doc_id", "")
    case_number = raw.get("case_number", "")
    court_name = raw.get("court", "Naczelny Sąd Administracyjny")
    decision_type_raw = raw.get("decision_type", "")

    # courtType SAOS-kompatybilny
    court_type = "ADMINISTRATIVE"

    # judgmentType SAOS-kompatybilny
    judgment_type = DECISION_TYPE_TO_SAOS.get(decision_type_raw, decision_type_raw)

    # Sędziowie → format SAOS [{name, specialRoles}]
    judges_saos = []
    for idx, j in enumerate(raw.get("judges_raw", [])):
        roles = []
        name = j
        if "(przew.)" in j or "(przewodniczący)" in j.lower():
            name = re.sub(r'\s*\(przew(?:odniczący)?\.?\)\s*', '', j).strip()
            roles.append("PRESIDING_JUDGE")
        if "(spr.)" in j or "(sprawozdawca)" in j.lower():
            name = re.sub(r'\s*\(spr(?:awozdawca)?\.?\)\s*', '', name).strip()
            roles.append("REPORTING_JUDGE")
        # Pierwszy sędzia = przewodniczący jeśli brak oznaczeń
        if idx == 0 and not roles and len(raw.get("judges_raw", [])) > 1:
            roles.append("PRESIDING_JUDGE")
        judges_saos.append({"name": name.strip(), "specialRoles": roles})

    # referencedRegulations → z legal_bases_raw (uproszczone parsowanie)
    regulations = []
    lb_raw = raw.get("legal_bases_raw", "")
    if lb_raw:
        # NSA podaje przepisy jako tekst, np. "Dz.U. 2024 nr 935 ..."
        # Podziel po średnikach lub nowych linii
        parts = re.split(r'[;\n]', lb_raw)
        for part in parts:
            part = part.strip()
            if part:
                regulations.append({
                    "journalTitle": part,
                    "journalNo": "",
                    "journalYear": "",
                    "journalEntry": "",
                    "text": part,
                })

    url = f"https://orzeczenia.nsa.gov.pl/doc/{doc_id}"

    return {
        # Identyfikatory
        "id": f"nsa-{doc_id}",
        "source": "NSA",
        "doc_id": doc_id,

        # Sygnatura → format SAOS courtCases
        "courtCases": [{"caseNumber": case_number}] if case_number else [],

        # Sąd → format SAOS
        "courtType": court_type,
        "division": {
            "court": {
                "name": court_name,
                "code": "",
            },
            "name": "",   # NSA nie ma wydziałów w tym formacie
            "code": "",
        },

        # Typ i data
        "judgmentType": judgment_type,
        "judgmentDate": raw.get("judgment_date", ""),

        # Sędziowie
        "judges": judges_saos,

        # Hasła i przepisy
        "keywords": raw.get("keywords", []),
        "referencedRegulations": regulations,

        # Treść
        "textContent": raw.get("text", ""),
        "sentencja": raw.get("sentencja", ""),
        "uzasadnienie": raw.get("uzasadnienie", ""),

        # Link
        "source_url": url,

        # Metadane NSA-specyficzne (nie przeszkadzają SAOS pipeline)
        "_nsa_doc_id": doc_id,
        "_nsa_title": raw.get("title", ""),
        "_nsa_legal_bases_raw": lb_raw,
    }


# ── Wyszukiwanie ──────────────────────────────────────────────────────────────

def search_nsa(phrase, court_filter="", page=1, page_size=PAGE_SIZE,
               date_from=None, date_to=None):
    """
    Wyszukaj orzeczenia w bazie NSA.
    Zwraca (lista doc_ids, total_results).
    """
    form_data = {
        "wszystkieSlowa": phrase,
        "sygnatura": "",
        "sad": court_filter,
        "wystepowanie": "gdziekolwiek",
        "odmiana": "on",
        "dataOd": date_from or "",
        "dataDo": date_to or "",
        "rodzaj": "dowolny",
        "organWyd": "",
        "cenzura": "",
        "akt": "",
        "zak": "",
        "prz": "",
        "wPo": str(page_size),
        "wStr": str(page),
        "wWyn": "1",
        "wUkr": "",
        "wZaa": "1",
        "wPrzS": "on",
    }

    html_content = http_post(SEARCH_URL, form_data)
    if html_content is None:
        return [], 0

    doc_ids = extract_doc_ids(html_content)
    total = extract_total_results(html_content)
    return doc_ids, total


def search_all_pages(phrase, court_filter, max_results, date_from, date_to):
    """Paginuj przez wyniki wyszukiwania, zbierz doc_ids."""
    all_ids = []
    page = 1
    total = None

    while True:
        print(f"  Strona {page}...", end=" ", flush=True)
        doc_ids, t = search_nsa(
            phrase, court_filter, page=page, page_size=PAGE_SIZE,
            date_from=date_from, date_to=date_to
        )

        if total is None:
            total = t
            print(f"łącznie {total} orzeczeń w bazie")
        else:
            print(f"{len(doc_ids)} wyników")

        if not doc_ids:
            break

        all_ids.extend(doc_ids)

        if max_results > 0 and len(all_ids) >= max_results:
            all_ids = all_ids[:max_results]
            break

        if page * PAGE_SIZE >= total:
            break

        page += 1
        time.sleep(REQUEST_DELAY)

    # Deduplikacja z zachowaniem kolejności
    seen = set()
    unique = []
    for did in all_ids:
        if did not in seen:
            seen.add(did)
            unique.append(did)

    return unique, total or 0


# ── Pobieranie dokumentów ─────────────────────────────────────────────────────

def fetch_document(doc_id):
    """Pobierz i sparsuj pojedynczy dokument NSA."""
    url = f"{DOC_URL}/{doc_id}"
    html_content = http_get(url)
    if html_content is None:
        return None
    return parse_document_html(html_content, doc_id)


def fetch_all_documents(doc_ids, output_dir, use_checkpoint=False):
    """
    Pobierz pełne treści dokumentów z checkpoint/resume.
    Zwraca listę znormalizowanych orzeczeń.
    """
    results = []
    fetched_ids = set()

    if use_checkpoint:
        cp = load_checkpoint(output_dir)
        fetched_ids = set(cp.get("fetched_doc_ids", []))
        # Wczytaj już pobrane wyniki z partial JSON
        partial_path = os.path.join(output_dir, ".nsa_partial.json")
        if os.path.exists(partial_path):
            try:
                with open(partial_path, "r", encoding="utf-8") as f:
                    results = json.load(f)
                print(f"  Wznawiam: {len(results)} już pobranych")
            except (json.JSONDecodeError, IOError):
                results = []

    total = len(doc_ids)
    skipped = 0

    for i, doc_id in enumerate(doc_ids):
        if doc_id in fetched_ids:
            skipped += 1
            continue

        cases_label = f"[{i+1}/{total}]"
        print(f"  {cases_label} {doc_id}...", end=" ", flush=True)

        raw = fetch_document(doc_id)
        if raw and raw.get("text"):
            normalized = normalize_to_saos_format(raw)
            text_len = len(normalized.get("textContent", ""))
            case_num = normalized["courtCases"][0]["caseNumber"] if normalized["courtCases"] else doc_id
            print(f"OK  {case_num}  ({text_len} zn.)")
            results.append(normalized)
            fetched_ids.add(doc_id)
        elif raw:
            # Dokument bez treści — zachowaj metadane
            normalized = normalize_to_saos_format(raw)
            normalized["_fetchNote"] = "brak treści na stronie"
            print(f"OK  (brak treści)")
            results.append(normalized)
            fetched_ids.add(doc_id)
        else:
            print("POMINIĘTO")
            results.append({
                "id": f"nsa-{doc_id}",
                "doc_id": doc_id,
                "source": "NSA",
                "courtCases": [],
                "textContent": "",
                "_fetchError": True,
            })
            fetched_ids.add(doc_id)

        # Checkpoint co 10 dokumentów
        if use_checkpoint and (i + 1) % 10 == 0:
            save_checkpoint(output_dir, {
                "page": 1,
                "fetched_doc_ids": list(fetched_ids),
            })
            partial_path = os.path.join(output_dir, ".nsa_partial.json")
            with open(partial_path, "w", encoding="utf-8") as f:
                json.dump(results, f, ensure_ascii=False)

        time.sleep(REQUEST_DELAY)

    if skipped > 0:
        print(f"  (pominięto {skipped} już pobranych)")

    # Wyczyść checkpoint po sukcesie
    if use_checkpoint:
        clear_checkpoint(output_dir)
        partial_path = os.path.join(output_dir, ".nsa_partial.json")
        if os.path.exists(partial_path):
            os.unlink(partial_path)

    ok = sum(1 for r in results if not r.get("_fetchError"))
    print(f"\n  Pobrano treści: {ok}/{total}")
    return results


# ── Generowanie DOCX ─────────────────────────────────────────────────────────

def generate_docx(judgments, phrase, timestamp, output_path):
    """Generuj DOCX z pełnymi treściami — kompatybilny z saos_fetch.py."""
    try:
        from docx import Document
        from docx.shared import Pt, RGBColor
        from docx.enum.table import WD_TABLE_ALIGNMENT
        from docx.oxml.ns import qn
    except ImportError:
        os.system(f"{sys.executable} -m pip install python-docx --break-system-packages -q")
        from docx import Document
        from docx.shared import Pt, RGBColor
        from docx.enum.table import WD_TABLE_ALIGNMENT
        from docx.oxml.ns import qn

    def shade_cell(cell, color_hex):
        tc_pr = cell._tc.get_or_add_tcPr()
        shd = tc_pr.makeelement(qn('w:shd'),
            {qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): color_hex})
        tc_pr.append(shd)

    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Aptos'
    style.font.size = Pt(10)

    # Nagłówek
    title = doc.add_heading('Orzeczenia sądów administracyjnych — orzeczenia.nsa.gov.pl', level=1)
    for run in title.runs:
        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    meta = doc.add_paragraph()
    meta.add_run('Fraza: ').bold = True
    meta.add_run(f'\u201e{phrase}\u201d\n')
    meta.add_run('Źródło: ').bold = True
    meta.add_run('orzeczenia.nsa.gov.pl (CBOSA)\n')
    meta.add_run('Orzeczeń: ').bold = True
    meta.add_run(f'{len(judgments)}\n')
    meta.add_run('Data pobrania: ').bold = True
    meta.add_run(timestamp)

    for idx, j in enumerate(judgments):
        if j.get("_fetchError"):
            continue

        doc.add_page_break()

        # Sygnatura
        cases = j.get("courtCases") or []
        cn = ", ".join(c.get("caseNumber", "?") for c in cases)
        nsa_title = j.get("_nsa_title", "")
        heading_text = f'{idx+1}. {cn}' if cn else f'{idx+1}. {j.get("doc_id", "?")}'
        h = doc.add_heading(heading_text, level=1)
        for run in h.runs:
            run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

        # Karta metadanych
        court = (j.get("division") or {}).get("court", {}).get("name", "")
        jtype_raw = j.get("judgmentType", "")
        jtype_map = {
            "SENTENCE": "Wyrok", "DECISION": "Postanowienie",
            "RESOLUTION": "Uchwała",
        }
        jtype = jtype_map.get(jtype_raw, jtype_raw)
        jdate = j.get("judgmentDate", "")

        card = doc.add_paragraph()
        card.add_run('Sąd: ').bold = True
        card.add_run(f'{court}\n')
        card.add_run('Typ: ').bold = True
        card.add_run(f'{jtype}\n')
        card.add_run('Data: ').bold = True
        card.add_run(f'{jdate}\n')
        card.add_run('Źródło: ').bold = True
        card.add_run(j.get("source_url", "") + '\n')

        # Sędziowie
        judges = j.get("judges") or []
        if judges:
            card.add_run('Skład: ').bold = True
            names = []
            for jg in judges:
                n = jg.get("name", "")
                roles = jg.get("specialRoles") or []
                if "PRESIDING_JUDGE" in roles:
                    n += " (przew.)"
                if "REPORTING_JUDGE" in roles:
                    n += " (spr.)"
                names.append(n)
            card.add_run(', '.join(names) + '\n')

        # Hasła
        kw = j.get("keywords") or []
        if kw:
            card.add_run('Hasła: ').bold = True
            card.add_run(', '.join(kw) + '\n')

        # Przepisy
        regs = j.get("referencedRegulations") or []
        if regs:
            card.add_run('Przepisy: ').bold = True
            reg_texts = [r.get("journalTitle", "") for r in regs[:10]]
            card.add_run('; '.join(filter(None, reg_texts)))
            if len(regs) > 10:
                card.add_run(f' [+{len(regs)-10}]')
            card.add_run('\n')

        # Sentencja
        sentencja = j.get("sentencja", "")
        if sentencja:
            doc.add_heading('Sentencja', level=2)
            p = doc.add_paragraph(sentencja[:5000])
            for run in p.runs:
                run.font.size = Pt(9)
            if len(sentencja) > 5000:
                doc.add_paragraph(f'[...skrócono, pełna treść: {len(sentencja)} zn.]')

        # Uzasadnienie
        uzasadnienie = j.get("uzasadnienie", "")
        if uzasadnienie:
            doc.add_heading('Uzasadnienie', level=2)
            # Chunk po 2000 znaków (jak saos_fetch.py)
            chunk = 2000
            text = uzasadnienie[:20000]  # Limit dla DOCX
            for start in range(0, len(text), chunk):
                p = doc.add_paragraph(text[start:start+chunk])
                for run in p.runs:
                    run.font.size = Pt(9)
            if len(uzasadnienie) > 20000:
                doc.add_paragraph(f'[...skrócono, pełna treść: {len(uzasadnienie)} zn.]')
        elif not sentencja:
            doc.add_paragraph('[Brak treści orzeczenia]')

    doc.save(output_path)
    print(f"  DOCX: {output_path}")


def generate_search_docx(doc_ids, phrase, total_results, timestamp, output_path):
    """Generuj DOCX z listą wyników wyszukiwania (same ID, bez treści)."""
    try:
        from docx import Document
        from docx.shared import Pt, RGBColor
        from docx.oxml.ns import qn
    except ImportError:
        os.system(f"{sys.executable} -m pip install python-docx --break-system-packages -q")
        from docx import Document
        from docx.shared import Pt, RGBColor
        from docx.oxml.ns import qn

    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Aptos'
    style.font.size = Pt(10)

    title = doc.add_heading('Wyniki wyszukiwania — orzeczenia.nsa.gov.pl', level=1)
    for run in title.runs:
        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    meta = doc.add_paragraph()
    meta.add_run('Fraza: ').bold = True
    meta.add_run(f'\u201e{phrase}\u201d\n')
    meta.add_run('Znaleziono: ').bold = True
    meta.add_run(f'{total_results}  |  ')
    meta.add_run('Pobrano ID: ').bold = True
    meta.add_run(f'{len(doc_ids)}\n')
    meta.add_run('Data: ').bold = True
    meta.add_run(timestamp)

    doc.add_paragraph()
    p = doc.add_paragraph('Lista ID dokumentów (do pobrania treści):')
    for i, did in enumerate(doc_ids):
        url = f"https://orzeczenia.nsa.gov.pl/doc/{did}"
        doc.add_paragraph(f'{i+1}. {did}  →  {url}', style='List Number')

    doc.save(output_path)
    print(f"  DOCX (lista): {output_path}")


# ── Test połączenia ───────────────────────────────────────────────────────────

def test_connection():
    """Szybki test dostępności bazy NSA."""
    print("Test połączenia z orzeczenia.nsa.gov.pl...")
    print(f"  URL: {BASE_URL}")

    doc_ids, total = search_nsa("podatek", page=1, page_size=10)
    if total > 0:
        print(f"  ✓ Wyszukiwanie działa. Wyników dla 'podatek': {total}")
        print(f"  ✓ Przykładowe ID: {doc_ids[:3]}")
    else:
        print("  ✗ Wyszukiwanie nie zwróciło wyników")
        return False

    if doc_ids:
        print(f"\n  Pobieram dokument {doc_ids[0]}...")
        raw = fetch_document(doc_ids[0])
        if raw:
            print(f"    Tytuł: {raw.get('title', 'N/A')[:70]}...")
            print(f"    Sąd: {raw.get('court', 'N/A')}")
            print(f"    Data: {raw.get('judgment_date', 'N/A')}")
            print(f"    Treść: {len(raw.get('text', ''))} zn.")
            print(f"    Sędziowie: {raw.get('judges_raw', [])}")
            print(f"    Hasła: {raw.get('keywords', [])}")

            norm = normalize_to_saos_format(raw)
            print(f"\n  Znormalizowany (SAOS-kompatybilny):")
            print(f"    id: {norm['id']}")
            print(f"    courtType: {norm['courtType']}")
            print(f"    judgmentType: {norm['judgmentType']}")
            print(f"    courtCases: {norm['courtCases']}")
            print(f"    judges: {len(norm['judges'])}")
            print(f"    referencedRegulations: {len(norm['referencedRegulations'])}")
            print(f"    textContent: {len(norm['textContent'])} zn.")
            print(f"  ✓ Pobieranie i normalizacja OK")
        else:
            print(f"  ✗ Nie udało się pobrać dokumentu")
            return False

    print("\n✓ Test zakończony pomyślnie")
    return True


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Przeszukiwanie orzeczeń sądów administracyjnych (orzeczenia.nsa.gov.pl)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Przykłady:
  python3 nsa_scraper.py "podatek VAT" --max-results 50
  python3 nsa_scraper.py "zagospodarowanie przestrzenne" --court WSA --date-from 2024-01-01
  python3 nsa_scraper.py "skarga kasacyjna" --search-only
  python3 nsa_scraper.py --test
        """
    )
    parser.add_argument("phrase", nargs="?", help="Fraza wyszukiwania")
    parser.add_argument("--test", action="store_true", help="Test połączenia z bazą NSA")
    parser.add_argument("--court", choices=["NSA", "WSA", "ALL"], default="ALL",
                        help="Filtr sądu: NSA, WSA, ALL (domyślnie: ALL)")
    parser.add_argument("--max-results", type=int, default=50,
                        help="Max orzeczeń do pobrania (domyślnie: 50)")
    parser.add_argument("--output-dir", default="./saos-output",
                        help="Katalog wyjściowy (domyślnie: ./saos-output)")
    parser.add_argument("--date-from", default=None, help="Data od (YYYY-MM-DD)")
    parser.add_argument("--date-to", default=None, help="Data do (YYYY-MM-DD)")
    parser.add_argument("--search-only", action="store_true",
                        help="Tylko wyszukaj (bez pobierania treści)")
    parser.add_argument("--resume", action="store_true",
                        help="Wznów przerwany fetch z checkpointu")
    parser.add_argument("--skip-docx", action="store_true",
                        help="Pomiń generowanie DOCX")

    args = parser.parse_args()

    # Test mode
    if args.test:
        success = test_connection()
        sys.exit(0 if success else 1)

    # Walidacja
    if not args.phrase:
        parser.error("Fraza wyszukiwania jest wymagana (lub użyj --test)")
    if not args.phrase.strip():
        print("Fraza nie może być pusta.")
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = sanitize_filename(args.phrase)
    court_filter = COURT_CHOICES.get(args.court, "")

    print("=" * 60)
    print("  SZUKAJ ORZECZEŃ 2.0 — NSA (orzeczenia.nsa.gov.pl)")
    print("=" * 60)
    print(f"  Fraza: \"{args.phrase}\"")
    print(f"  Sąd: {args.court}")
    print(f"  Max: {args.max_results}")
    if args.date_from:
        print(f"  Od: {args.date_from}")
    if args.date_to:
        print(f"  Do: {args.date_to}")
    print()

    # ── Faza 1: Wyszukiwanie ──
    print("▸ Faza 1: Wyszukiwanie...")
    doc_ids, total = search_all_pages(
        args.phrase, court_filter, args.max_results,
        args.date_from, args.date_to
    )

    if not doc_ids:
        print("\nBrak wyników. Spróbuj innej frazy.")
        sys.exit(0)

    print(f"\n  Znaleziono: {total} w bazie")
    print(f"  Pobrano ID: {len(doc_ids)}")

    # Zapisz listę ID
    search_json_path = os.path.join(args.output_dir, f"nsa_search_{safe}_{ts}.json")
    search_data = {
        "phrase": args.phrase,
        "source": "orzeczenia.nsa.gov.pl",
        "court_filter": args.court,
        "totalResults": total,
        "fetchedCount": len(doc_ids),
        "timestamp": ts,
        "doc_ids": doc_ids,
        # items w formacie kompatybilnym z szukaj_orzeczen.py
        "items": [
            {
                "id": f"nsa-{did}",
                "doc_id": did,
                "href": f"https://orzeczenia.nsa.gov.pl/doc/{did}",
                "courtCases": [],
            }
            for did in doc_ids
        ],
    }
    with open(search_json_path, "w", encoding="utf-8") as f:
        json.dump(search_data, f, ensure_ascii=False, indent=2)
    print(f"  JSON (search): {search_json_path}")

    if not args.skip_docx:
        search_docx_path = os.path.join(args.output_dir, f"nsa_search_{safe}_{ts}.docx")
        generate_search_docx(doc_ids, args.phrase, total, ts, search_docx_path)

    if args.search_only:
        print(f"\n{'=' * 60}")
        print(f"  GOTOWE — {len(doc_ids)} ID (search-only)")
        print(f"{'=' * 60}")
        sys.exit(0)

    # ── Faza 2: Pobieranie treści ──
    print(f"\n▸ Faza 2: Pobieranie treści ({len(doc_ids)} dokumentów)...")
    judgments = fetch_all_documents(doc_ids, args.output_dir, use_checkpoint=args.resume)

    # Zapisz JSON z treściami (format kompatybilny z saos_judgments_*.json)
    judgments_json_path = os.path.join(args.output_dir, f"nsa_judgments_{safe}_{ts}.json")
    out = {
        "phrase": args.phrase,
        "source": "orzeczenia.nsa.gov.pl",
        "count": len(judgments),
        "timestamp": ts,
        "judgments": judgments,
    }
    with open(judgments_json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"  JSON (treści): {judgments_json_path}")

    # DOCX
    if not args.skip_docx:
        docx_path = os.path.join(args.output_dir, f"nsa_judgments_{safe}_{ts}.docx")
        generate_docx(judgments, args.phrase, ts, docx_path)

    ok = sum(1 for j in judgments if not j.get("_fetchError"))
    print(f"\n{'=' * 60}")
    print(f"  GOTOWE — {ok} orzeczeń z treścią / {len(judgments)} łącznie")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
