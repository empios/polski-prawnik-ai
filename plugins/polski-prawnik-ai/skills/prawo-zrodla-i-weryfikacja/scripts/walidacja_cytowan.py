#!/usr/bin/env python3
"""
Walidacja TREŚCI cytowań prawnych — skill analiza-kontradyktoryjna (v2).

Dlaczego nie HEAD / kod HTTP
----------------------------
Kod HTTP mówi, co odpowiedział serwer — nie co jest pod adresem.
  * ISAP stoi za WAF-em Imperva Incapsula. Odpowiedź (200 / 302 / 403) zależy od
    WAF-a, nie od tego, czy akt istnieje: zmyślony WDU20259999999 potrafi dostać 200,
    a prawdziwy akt 403.
  * EUR-Lex odpowiada 202 (challenge WAF-a) także dla prawdziwego RODO.
  * SAOS w czasie przerwy technicznej odpowiada 200 dla każdego adresu.
  * Nawet uczciwe 200 nie mówi, że wyrok ma sygnaturę ani tezę przypisaną mu w piśmie.

Dlatego v2 nie pyta frontów baz, tylko ich API, pobiera treść i porównuje ją
z tym, co deklaruje pismo.

Źródła treści
-------------
  akty PL (ISAP, ELI, Dz.U., M.P.)   → api.sejm.gov.pl/eli: metadane + tekst
                                        ujednolicony ISAP (aktualny) / tekst pierwotny
  akty i orzeczenia UE (EUR-Lex)     → CELLAR: publications.europa.eu/resource/celex/…
  orzeczenia PL (SN, sądy powsz., TK,
  KIO, NSA/WSA)                      → API SAOS (po ID z linku albo po sygnaturze)
  orzeczenia.nsa.gov.pl/doc/…        → strona dokumentu CBOSA (parsowana)
  inne domeny                         → adapter ogólny (GET + treść); bez dosłownego
                                        cytatu nigdy nie daje ZWERYFIKOWANE

Werdykty (pole „werdykt”)
-------------------------
  ZWERYFIKOWANE      treść pobrana z API, deklarowana tożsamość zgodna, cytat (jeśli
                     podany) występuje dosłownie w tekście (i we wskazanej jednostce)
  NIEZGODNE          dokument istnieje, ale deklarowany Dz.U. / CELEX / numer / tytuł /
                     sygnatura / data / sąd / rodzaj / cytat / jednostka się nie zgadza
  NIE_ISTNIEJE       rejestr (ELI, CELLAR, ID SAOS) nie zna identyfikatora albo link
                     jest martwy (404/410/strona błędu)
  DO_OCENY           wymaga decyzji prawnika: teza-parafraza, cytat z różnicami
                     typograficznymi, brzmienie nieaktualne, brak deklarowanej tożsamości
  NIEROZSTRZYGNIETE  treści nie udało się pobrać (WAF, przerwa techniczna, timeout,
                     brak adaptera, brak tekstu PL) — to NIE jest wynik pozytywny

passed = true wyłącznie dla ZWERYFIKOWANE.

Wejście (JSON): lista obiektów albo {"citations": [...]}; także plik raportu skilla
(sekcja "citations" z case_law/legislation) i stary format {"id","url","label"}.

    {
      "id": "c001",
      "label": "art. 471 k.c.",                 # opis do raportu
      "url": "https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19640160093",
      # --- tożsamość deklarowana w piśmie (podaj wszystko, co pismo twierdzi) ---
      "dz_u": "Dz.U. 1964 nr 16 poz. 93",       # akt PL
      "tytul": "Kodeks cywilny",                # albo skrót: "k.c.", "RODO"
      "celex": "32016R0679",                    # akt / orzeczenie UE
      "numer_aktu": "2016/679",                 # numer aktu UE z tekstu pisma
      "sygnatura": "III CZP 21/20",             # orzeczenie
      "data": "2020-09-25",                     # albo „25 września 2020 r.” / 25.09.2020
      "sad": "Sąd Najwyższy",                   # SN, TK, KIO, NSA, „SA w Warszawie”…
      "rodzaj": "uchwała",                      # wyrok / postanowienie / uchwała
      # --- treść ---
      "jednostka": "art. 471",                  # zawęża cytat do artykułu
      "cytat": "Dłużnik obowiązany jest (...) do naprawienia szkody",
      "teza": "parafraza tezy przypisanej orzeczeniu",
      "brzmienie": "aktualne"                   # albo "pierwotne" (akty PL)
    }

Użycie:
    python3 walidacja_cytowan.py --input cytowania.json --output walidacja.json
    python3 walidacja_cytowan.py --url URL [--sygnatura S] [--data D] [--cytat C] [--jednostka J]
    python3 walidacja_cytowan.py --input urls.txt           # stary format: tylko istnienie

Kod wyjścia: 0 — wszystkie ZWERYFIKOWANE; 1 — co najmniej jedno NIEZGODNE lub
NIE_ISTNIEJE; 2 — brak twardych błędów, ale są DO_OCENY / NIEROZSTRZYGNIETE.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Callable
from urllib.parse import unquote, urlencode, urljoin, urlparse

VERSION = "2.0.0"
USER_AGENT = "AnalizaKontradyktoryjna-WalidacjaCytowan/2.0 (+weryfikacja tresci cytowan prawnych)"

ZWERYFIKOWANE = "ZWERYFIKOWANE"
NIEZGODNE = "NIEZGODNE"
NIE_ISTNIEJE = "NIE_ISTNIEJE"
DO_OCENY = "DO_OCENY"
NIEROZSTRZYGNIETE = "NIEROZSTRZYGNIETE"
WAGA = {ZWERYFIKOWANE: 0, DO_OCENY: 1, NIEROZSTRZYGNIETE: 2, NIEZGODNE: 3, NIE_ISTNIEJE: 4}

ELI_API = "https://api.sejm.gov.pl/eli/acts"
CELLAR = "https://publications.europa.eu/resource/celex"
SAOS_API = "https://www.saos.org.pl/api"


# ══════════════════════════════════════════════════════════════════════════════
# HTTP
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class Odpowiedz:
    status: int | None
    headers: dict = field(default_factory=dict)      # klucze małymi literami
    body: bytes = b""
    url: str = ""
    blad: str | None = None

    @property
    def content_type(self) -> str:
        return self.headers.get("content-type", "").split(";")[0].strip().lower()

    @property
    def tekst(self) -> str:
        m = re.search(r"charset=([\w.-]+)", self.headers.get("content-type", ""), re.I)
        kod = m.group(1) if m else "utf-8"
        try:
            return self.body.decode(kod, errors="replace")
        except LookupError:
            return self.body.decode("utf-8", errors="replace")

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.body).hexdigest() if self.body else ""


class HttpKlient:
    """GET z limitem rozmiaru. Celowo bez HEAD: o werdykcie decyduje treść."""

    def __init__(self, timeout: int = 30, max_bytes: int = 40_000_000, retries: int = 2):
        self.timeout, self.max_bytes, self.retries = timeout, max_bytes, retries

    def get(self, url: str, accept: str | None = None, jezyk: str | None = None,
            przekierowania: bool = True) -> Odpowiedz:
        try:
            import requests
        except ImportError:
            return Odpowiedz(None, url=url, blad="Brak biblioteki requests — pip install requests")
        headers = {"User-Agent": USER_AGENT, "Accept-Language": jezyk or "pl,en;q=0.7"}
        if accept:
            headers["Accept"] = accept
        ostatni = None
        for proba in range(self.retries + 1):
            if proba:
                time.sleep(1.0 * proba)
            try:
                r = requests.get(url, headers=headers, timeout=self.timeout,
                                 allow_redirects=przekierowania, stream=True)
                kawalki, rozmiar = [], 0
                for k in r.iter_content(262144):
                    kawalki.append(k)
                    rozmiar += len(k)
                    if rozmiar >= self.max_bytes:
                        break
                r.close()
                return Odpowiedz(r.status_code, {k.lower(): v for k, v in r.headers.items()},
                                 b"".join(kawalki)[: self.max_bytes], str(r.url))
            except requests.exceptions.Timeout:
                ostatni = f"timeout po {self.timeout}s"
            except requests.exceptions.ConnectionError as e:
                ostatni = f"błąd połączenia: {str(e)[:160]}"
            except requests.exceptions.RequestException as e:
                ostatni = f"błąd żądania: {str(e)[:160]}"
                break
        return Odpowiedz(None, url=url, blad=ostatni)


class KlientFixture:
    """Odtwarza nagrane odpowiedzi (testy offline). index.json: lista
    {"url", "accept"?, "status", "headers", "body_file"} — body_file może być .gz."""

    def __init__(self, katalog: Path):
        self.katalog = Path(katalog)
        self.wpisy = json.loads((self.katalog / "index.json").read_text(encoding="utf-8"))
        self.zadania: list[tuple[str, str | None]] = []

    def get(self, url: str, accept: str | None = None, jezyk: str | None = None,
            przekierowania: bool = True) -> Odpowiedz:
        self.zadania.append((url, accept))
        kandydaci = [w for w in self.wpisy if w["url"] == url]
        dokladne = [w for w in kandydaci if w.get("accept") == accept]
        w = (dokladne or [w for w in kandydaci if "accept" not in w] or [None])[0]
        if w is None:
            return Odpowiedz(None, url=url, blad=f"brak nagrania (fixture) dla {url} [{accept}]")
        body = b""
        if w.get("body_file"):
            p = self.katalog / w["body_file"]
            body = gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes()
        return Odpowiedz(w["status"], {k.lower(): v for k, v in w.get("headers", {}).items()},
                         body, w.get("final_url", url))


HTTP = HttpKlient(retries=1)
_CACHE: dict = {}
_HOSTY_PADLE: dict = {}     # host → błąd; po timeoucie nie czekamy na ten host ponownie


def ustaw_klienta(klient) -> None:
    global HTTP
    HTTP = klient
    _CACHE.clear()
    _TEKSTY.clear()
    _HOSTY_PADLE.clear()


def _get(url: str, accept: str | None = None, jezyk: str | None = None,
         przekierowania: bool = True) -> Odpowiedz:
    klucz = (url, accept, jezyk, przekierowania)
    if klucz not in _CACHE:
        u = urlparse(url)
        usluga = u.netloc.lower() + "/".join(u.path.split("/")[:3])   # np. www.saos.org.pl/api/search
        if usluga in _HOSTY_PADLE:
            return Odpowiedz(None, url=url, blad=f"{usluga} nie odpowiada w tym uruchomieniu ({_HOSTY_PADLE[usluga]})")
        o = HTTP.get(url, accept=accept, jezyk=jezyk, przekierowania=przekierowania)
        if o.status is None and o.blad and ("timeout" in o.blad or "połączenia" in o.blad):
            _HOSTY_PADLE[usluga] = o.blad
        _CACHE[klucz] = o
    return _CACHE[klucz]


def _dowod(endpoint: str, o: Odpowiedz, opis: str | None = None) -> dict:
    d = {"endpoint": endpoint, "http": o.status}
    if opis:
        d["opis"] = opis
    if o.body:
        d["sha256"] = o.sha256
        d["bajty"] = len(o.body)
    if o.blad:
        d["blad"] = o.blad
    return d


# ══════════════════════════════════════════════════════════════════════════════
# BRAMKI (WAF, challenge, przerwa techniczna) I SOFT-404
# ══════════════════════════════════════════════════════════════════════════════

_TYTUL_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
_H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S | re.I)
_TAG_RE = re.compile(r"<[^>]+>")


def _czysty(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAG_RE.sub(" ", fragment))).strip()


def tytul_strony(body: str) -> str:
    m = _TYTUL_RE.search(body or "")
    return _czysty(m.group(1)) if m else ""


ZNACZNIKI_BRAMKI = (
    "pardon our interruption", "attention required", "just a moment",
    "checking your browser", "access denied", "request rejected", "security check",
    "too many requests", "przerwa techniczna", "prace serwisowe", "prace techniczne",
    "service unavailable", "under maintenance", "maintenance",
)


def wykryj_bramke(o: Odpowiedz) -> str | None:
    """Opis bramki, jeśli odpowiedź pochodzi od WAF-a / strony serwisowej, nie od zasobu."""
    if o.status is None:
        return None
    h = o.headers or {}
    body = o.tekst if o.content_type.startswith(("text/", "application/xhtml", "application/json")) or not o.content_type else ""
    low = body[:20000].lower()
    tytul = tytul_strony(body).lower()
    cookies = h.get("set-cookie", "").lower()
    if h.get("x-amzn-waf-action"):
        return f"AWS WAF ({h['x-amzn-waf-action']})"
    if h.get("cf-mitigated"):
        return f"Cloudflare ({h['cf-mitigated']})"
    if "incapsula incident id" in low or "pardon our interruption" in tytul:
        return "Imperva Incapsula (challenge)"
    incapsula = "x-iinfo" in h or "visid_incap" in cookies or "incap_ses" in cookies
    if incapsula and o.status in (403, 429, 503):
        return f"Imperva Incapsula (HTTP {o.status})"
    if incapsula and "_incapsula_resource" in low and len(body) < 10000:
        return "Imperva Incapsula (challenge)"
    serwer = h.get("server", "").lower()
    if "cloudflare" in serwer and o.status in (403, 429, 503):
        return f"Cloudflare (HTTP {o.status})"
    if "akamai" in serwer and o.status == 403:
        return "Akamai (HTTP 403)"
    if o.status == 429:
        return "limit zapytań (HTTP 429)"
    if o.status == 202 and not o.body.strip():
        return "HTTP 202 bez treści (challenge WAF)"
    for znacznik in ZNACZNIKI_BRAMKI:
        if znacznik in tytul:
            return f"strona bramki/serwisowa: „{tytul_strony(body)[:70]}”"
    return None


_SOFT404 = ("nie znaleziono", "not found", "nie istnieje", "brak dokumentu", "nie odnaleziono",
            "błąd strony", "strona nie została", "page does not exist", "document does not exist")
_KOD404_RE = re.compile(r"^\s*404\s*$|(?:error|błąd|kod|http)\s*404|404\s*(?:not found|nie znaleziono|error|[-–|:])")


def wykryj_soft404(o: Odpowiedz) -> str | None:
    """Strona błędu podana z kodem 2xx — tylko <title> i pierwszy <h1>."""
    body = o.tekst
    kandydaci = [tytul_strony(body)]
    m = _H1_RE.search(body)
    if m:
        kandydaci.append(_czysty(m.group(1)))
    for k in kandydaci:
        kl = k.lower()
        if kl and (_KOD404_RE.search(kl) or any(z in kl for z in _SOFT404)):
            return k[:80]
    return None


def _powod_niedostepnosci(o: Odpowiedz, oczekiwano: str) -> str:
    if o.status is None:
        return o.blad or "brak odpowiedzi"
    bramka = wykryj_bramke(o)
    if bramka:
        return f"HTTP {o.status} od bramki, nie od zasobu — {bramka}"
    return f"HTTP {o.status}, {o.content_type or 'brak typu'} zamiast {oczekiwano}"


def _json(o: Odpowiedz):
    if o.status != 200:
        return None
    try:
        return json.loads(o.tekst)
    except (ValueError, TypeError):
        return None


# ══════════════════════════════════════════════════════════════════════════════
# TEKST: HTML / PDF → tekst, normalizacja, jednostki
# ══════════════════════════════════════════════════════════════════════════════

_BLOKI = r"(?:p|div|h[1-6]|li|ul|ol|tr|table|tbody|br|section|article|header|footer|dt|dd|blockquote|center)"


def html_do_tekstu(s: str) -> str:
    s = re.sub(r"(?is)<(script|style|noscript|head)\b.*?</\1>", " ", s)
    s = re.sub(r"(?is)<!--.*?-->", " ", s)
    s = re.sub(r"(?is)<sup\b[^>]*>\s*(\d{1,3})\s*</sup>", r"^\1", s)
    s = re.sub(rf"(?is)</?{_BLOKI}\b[^>]*/?>", "\n", s)
    s = re.sub(r"(?is)<t[dh]\b[^>]*>", " ", s)
    s = _TAG_RE.sub("", s)
    s = html.unescape(s)
    linie = (re.sub(r"[ \t   ]+", " ", l).strip() for l in s.split("\n"))
    return "\n".join(l for l in linie if l)


_STOPKI_PDF = [re.compile(p) for p in (
    r"^©\s*Kancelaria Sejmu\s*$",              # ISAP
    r"^s\.\s*\d+\s*/\s*\d+\s*$",               # ISAP: „s. 2/243”
    r"^\d{4}-\d{2}-\d{2}$",                     # ISAP: data wydruku
    r"^L\s*\d+\s*/\s*\d+\s*$",                  # Dz.U. UE: „L 95/29”
    r"^Dziennik Urz[eę]dowy .*$",
)]


def pdf_do_tekstu(dane: bytes) -> tuple[str | None, str | None]:
    """(tekst, błąd). pdftotext (poppler) → fallback pdfplumber."""
    tekst = None
    exe = shutil.which("pdftotext")
    if exe:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "dok.pdf"
            p.write_bytes(dane)
            try:
                r = subprocess.run([exe, "-enc", "UTF-8", str(p), "-"], capture_output=True, timeout=180)
                if r.returncode == 0:
                    tekst = r.stdout.decode("utf-8", errors="replace")
            except (subprocess.TimeoutExpired, OSError):
                tekst = None
    if tekst is None:
        try:
            import io
            import pdfplumber
            with pdfplumber.open(io.BytesIO(dane)) as pdf:
                tekst = "\f".join((s.extract_text() or "") for s in pdf.pages)
        except Exception as e:  # noqa: BLE001 — każdy błąd = brak tekstu
            return None, f"nie udało się wyciągnąć tekstu z PDF ({type(e).__name__}: {str(e)[:80]})"
    linie = []
    for l in tekst.replace("\f", "\n").split("\n"):
        ls = l.strip()
        if any(p.match(ls) for p in _STOPKI_PDF):
            continue
        linie.append(ls)
    tekst = "\n".join(l for l in linie if l)
    tekst = re.sub(r"(\d)\[(\d{1,2})\]", r"\1^\2", tekst)        # Art. 442[1] → 442^1
    tekst = re.sub(r"(\w)-\n(\w)", r"\1-\2", tekst)             # zachowaj łącznik złożeń
    if len(tekst.strip()) < 200:
        return None, "PDF bez warstwy tekstowej (skan?) — brak tekstu do porównania"
    return tekst, None


def tekst_z_odpowiedzi(o: Odpowiedz) -> tuple[str | None, str | None]:
    if o.content_type == "application/pdf" or o.body[:5] == b"%PDF-":
        return pdf_do_tekstu(o.body)
    if o.content_type in ("application/json",):
        return None, "odpowiedź JSON zamiast dokumentu"
    return html_do_tekstu(o.tekst), None


_SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹"
_SUP_RE = re.compile(f"[{_SUP}]+")
_MYSLNIKI = re.compile("[\u2010\u2011\u2012\u2013\u2014\u2015\u2212\u2043\ufe58\ufe63\uff0d]")
_CUDZ_PODW = re.compile("[\u201e\u201d\u201c\u00ab\u00bb\u201f\u2033\u301d\u301e]")
_CUDZ_POJ = re.compile("[\u201a\u2018\u2019\u201b\u2032\u2039\u203a`]")


def znormalizuj(s: str) -> str:
    """Normalizacja typograficzna: wynik nadal jest „dosłowny” (wielkość liter,
    słowa i interpunkcja zostają), ujednolicone są tylko warianty znaków."""
    s = _SUP_RE.sub(lambda m: "^" + "".join(str(_SUP.index(c)) for c in m.group(0)), s or "")
    s = re.sub(r"(\d)\[(\d{1,2})\]", r"\1^\2", s)
    s = unicodedata.normalize("NFKC", s)
    for z in ("\u00ad", "\u200b", "\u200c", "\u200d", "\ufeff"):   # miękki dywiz, znaki zerowej szerokości
        s = s.replace(z, "")
    s = _MYSLNIKI.sub("-", s)
    s = _CUDZ_PODW.sub('"', s)
    s = _CUDZ_POJ.sub("'", s)
    s = re.sub(r"\s*\^\s*(\d)", r"^\1", s)
    return re.sub(r"\s+", " ", s).strip()


def luzny_z_mapa(s: str) -> tuple[str, list[int]]:
    """Forma luźna (małe litery, same słowa) + mapa indeksów do tekstu wejściowego."""
    out, mapa, spacja = [], [], True
    for i, ch in enumerate(s):
        if ch.isalnum():
            out.append(ch.lower()[0])
            mapa.append(i)
            spacja = False
        elif not spacja:
            out.append(" ")
            mapa.append(i)
            spacja = True
    if out and out[-1] == " ":
        out.pop()
        mapa.pop()
    return "".join(out), mapa


def luzny(s: str) -> str:
    return luzny_z_mapa(s)[0]


# --- cytat: segmenty (pominięcia i wstawki redakcyjne) -------------------------

_LUKA_RE = re.compile(r"\(\s*(?:\.{2,}|…)\s*\)|\[\s*(?:\.{2,}|…)\s*\]|\.{3,}|…|\[[^\]]{1,40}\]")
_ZEWN_CUDZ = "\"'„”“«»‚‘’ \t\n"


@dataclass
class Segment:
    tekst: str
    lewa_granica: bool = True      # wymagany początek słowa (False po wstawce [D]łużnik)
    prawa_granica: bool = True


def segmenty_cytatu(cytat: str) -> tuple[list[Segment], list[str]]:
    """Dzieli cytat na fragmenty rozdzielone pominięciami (…), (...), […] i wstawkami
    redakcyjnymi [x]. Każdy fragment musi wystąpić w źródle dosłownie i w tej kolejności."""
    uwagi = []
    c = znormalizuj(cytat).strip(_ZEWN_CUDZ)
    wstawki = [m.group(0) for m in _LUKA_RE.finditer(c) if m.group(0).startswith("[") and "." not in m.group(0)]
    if wstawki:
        uwagi.append(f"Cytat zawiera wstawki redakcyjne {', '.join(wstawki[:3])} — pominięte przy porównaniu")
    segmenty, poz, po_wstawce = [], 0, False
    for m in list(_LUKA_RE.finditer(c)) + [None]:
        koniec = m.start() if m else len(c)
        wstawka = bool(m) and m.group(0).startswith("[") and "." not in m.group(0)
        surowy = c[poz:koniec]
        t = surowy.strip(" ,;:")
        if t:
            segmenty.append(Segment(t, lewa_granica=not (po_wstawce and not surowy[:1].isspace()),
                                    prawa_granica=not (wstawka and not surowy[-1:].isspace())))
        po_wstawce = wstawka
        poz = m.end() if m else poz
    pelne = [s for s in segmenty if len(s.tekst.split()) >= 2 or len(s.tekst) >= 12]
    pominiete = [s.tekst for s in segmenty if s not in pelne]
    if pominiete:
        uwagi.append(f"Pominięto zbyt krótkie fragmenty między lukami: {pominiete[:3]}")
    if not pelne:
        pelne = [Segment(_LUKA_RE.sub(" ", c).strip())]
    return pelne, uwagi


def _granica(tekst: str, i: int) -> bool:
    return i <= 0 or i >= len(tekst) or not tekst[i - 1].isalnum() or not tekst[i].isalnum()


def _znajdz_kolejno(tekst: str, segmenty: list, granice: bool = True) -> list[tuple[int, int]] | None:
    """Szuka fragmentów po kolei. Fragment nie może zaczynać ani kończyć się w środku
    słowa (chyba że przylega do wstawki redakcyjnej)."""
    poz, zakresy = 0, []
    for s in segmenty:
        wzor = s.tekst if isinstance(s, Segment) else s
        lewa = granice and (s.lewa_granica if isinstance(s, Segment) else True)
        prawa = granice and (s.prawa_granica if isinstance(s, Segment) else True)
        i = tekst.find(wzor, poz)
        while i >= 0 and ((lewa and not _granica(tekst, i)) or (prawa and not _granica(tekst, i + len(wzor)))):
            i = tekst.find(wzor, i + 1)
        if i < 0:
            return None
        zakresy.append((i, i + len(wzor)))
        poz = i + len(wzor)
    return zakresy


def _najblizszy(cyt_luzny: str, tekst: str) -> tuple[str, float]:
    """Najbliższy fragment tekstu (do raportu przy niezgodności) i podobieństwo 0–1."""
    tl, mapa = luzny_z_mapa(tekst)
    q = cyt_luzny.split()
    slowa = [(m.start(), m.end(), m.group()) for m in re.finditer(r"\S+", tl)]
    n = len(q)
    if not slowa or not n:
        return "", 0.0
    qc = Counter(q)
    krok = max(1, n // 3)

    def wynik(i: int) -> int:
        okno = Counter(w for _, _, w in slowa[i:i + n])
        return sum((okno & qc).values())

    zakres = range(0, max(1, len(slowa) - n + 1), krok)
    najl = max(zakres, key=wynik)
    lok = range(max(0, najl - krok), min(len(slowa) - 1, najl + krok) + 1)
    najl = max(lok, key=lambda i: SequenceMatcher(None, q, [w for _, _, w in slowa[i:i + n]]).ratio())
    okno = slowa[najl:najl + n]
    podob = SequenceMatcher(None, q, [w for _, _, w in okno]).ratio()
    a, b = mapa[okno[0][0]], mapa[okno[-1][1] - 1] + 1
    return tekst[a:b], round(podob, 3)


def dopasuj_cytat(cytat: str, tekst_norm: str) -> dict:
    """Porównanie dosłowne. tekst_norm — już po znormalizuj().
    Wynik: zgodny | zgodny_z_roznicami | niezgodny."""
    segmenty, uwagi = segmenty_cytatu(cytat)
    if _znajdz_kolejno(tekst_norm, segmenty):
        return {"wynik": "zgodny", "uwagi": uwagi}
    tl, mapa = luzny_z_mapa(tekst_norm)
    segl = [Segment(luzny(s.tekst), s.lewa_granica, s.prawa_granica) for s in segmenty if luzny(s.tekst)]
    zakresy = _znajdz_kolejno(tl, segl) if segl else None
    if zakresy:
        a, b = mapa[zakresy[0][0]], mapa[zakresy[-1][1] - 1] + 1
        return {"wynik": "zgodny_z_roznicami", "fragment_zrodla": tekst_norm[a:b], "uwagi": uwagi}
    frag, podob = _najblizszy(" ".join(s.tekst for s in segl), tekst_norm)
    return {"wynik": "niezgodny", "najblizszy_fragment": frag, "podobienstwo": podob, "uwagi": uwagi}


# --- jednostki redakcyjne ------------------------------------------------------

_NAGL_PL = re.compile(r"(?m)^Art\.\s*(\d+[a-z]{0,3})(?:\s*\^\s*(\d+))?\s*\.")
_NAGL_UE = re.compile(r"(?m)^Artykuł\s+(\d+[a-z]{0,3})\s*$")


def parsuj_jednostke(s: str | None) -> str | None:
    if not s:
        return None
    t = znormalizuj(s)
    m = re.search(r"\bart(?:ykuł|ykul|\.)?\s*(\d+[a-z]{0,3})\s*(?:\^(\d+)|\((\d+)\))?", t, re.I)
    if not m:
        return None
    sup = m.group(2) or m.group(3)
    return m.group(1).lower() + (f"^{sup}" if sup else "")


def podziel_na_artykuly(surowy: str, ue: bool) -> list[tuple[str | None, str]]:
    wzor = _NAGL_UE if ue else _NAGL_PL
    znaczniki = []
    for m in wzor.finditer(surowy):
        klucz = m.group(1).lower()
        if not ue and m.group(2):
            klucz += f"^{m.group(2)}"
        znaczniki.append((m.start(), klucz))
    if not znaczniki:
        return [(None, surowy)]
    czesci = [(None, surowy[: znaczniki[0][0]])]
    for i, (poz, klucz) in enumerate(znaczniki):
        koniec = znaczniki[i + 1][0] if i + 1 < len(znaczniki) else len(surowy)
        czesci.append((klucz, surowy[poz:koniec]))
    return czesci


@dataclass
class Tekst:
    """Tekst dokumentu w jednej wersji, z podziałem na artykuły (dla aktów)."""
    wersja: str
    surowy: str
    akt: bool
    ue: bool = False
    _czesci: list | None = None

    @property
    def czesci(self) -> list[tuple[str | None, str]]:
        if self._czesci is None:
            podzial = podziel_na_artykuly(self.surowy, self.ue) if self.akt else [(None, self.surowy)]
            self._czesci = [(k, znormalizuj(t)) for k, t in podzial]
        return self._czesci

    @property
    def calosc(self) -> str:
        return " ".join(t for _, t in self.czesci)

    @property
    def ma_artykuly(self) -> bool:
        return any(k for k, _ in self.czesci)

    def jednostka(self, klucz: str | None) -> str | None:
        if not klucz:
            return None
        trafienia = [t for k, t in self.czesci if k == klucz]
        return " ".join(trafienia) if trafienia else None

    def gdzie(self, cytat: str) -> list[str]:
        segmenty, _ = segmenty_cytatu(cytat)
        return [k for k, t in self.czesci if k and _znajdz_kolejno(t, segmenty)]


# ══════════════════════════════════════════════════════════════════════════════
# NORMALIZACJA DEKLARACJI: daty, sygnatury, Dz.U., sądy
# ══════════════════════════════════════════════════════════════════════════════

MIESIACE = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca",
            "sierpnia", "września", "października", "listopada", "grudnia"]


def parsuj_date(s) -> date | None:
    if not s:
        return None
    t = znormalizuj(str(s)).lower()
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        return _data(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r"(\d{1,2})\s*[./]\s*(\d{1,2})\s*[./]\s*(\d{4})", t)
    if m:
        return _data(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    m = re.search(r"(\d{1,2})\s+([a-ząćęłńóśźż]+)\s+(\d{4})", t)
    if m and m.group(2) in MIESIACE:
        return _data(int(m.group(3)), MIESIACE.index(m.group(2)) + 1, int(m.group(1)))
    return None


def _data(r: int, m: int, d: int) -> date | None:
    try:
        return date(r, m, d)
    except ValueError:
        return None


def data_slownie(d: date) -> str:
    return f"{d.day} {MIESIACE[d.month - 1]} {d.year}"


def normalizuj_sygnature(s: str | None) -> str:
    t = znormalizuj(s or "").upper()
    t = re.sub(r"^(SYGN\.?\s*(AKT)?:?\s*)", "", t)
    t = re.sub(r"\s*/\s*", "/", t)
    return re.sub(r"\s+", " ", t).strip(" .,")


_DZU_RE = re.compile(
    r"(Dz\.?\s*U\.?|M\.?\s*P\.?)\s*(?:z\s*)?(\d{4})\s*(?:r\.?)?\s*,?\s*(?:Nr\s*(\d+)\s*,?\s*)?poz\.?\s*(\d+)", re.I)
_DZU_KROTKI_RE = re.compile(r"(Dz\.?\s*U\.?|M\.?\s*P\.?)\s*(\d{4})\s*\.\s*(\d+)\s*\.\s*(\d+)|(Dz\.?\s*U\.?|M\.?\s*P\.?)\s*(\d{4})\s*\.\s*(\d+)\b", re.I)


def parsuj_dz_u(s: str | None) -> dict | None:
    if not s:
        return None
    t = znormalizuj(s)
    m = _DZU_RE.search(t)
    if m:
        pub = "MP" if m.group(1).upper().startswith("M") else "DU"
        return {"publisher": pub, "rok": int(m.group(2)),
                "nr": int(m.group(3)) if m.group(3) else None, "poz": int(m.group(4))}
    m = _DZU_KROTKI_RE.search(t)
    if m:
        if m.group(1):
            pub = "MP" if m.group(1).upper().startswith("M") else "DU"
            return {"publisher": pub, "rok": int(m.group(2)), "nr": int(m.group(3)), "poz": int(m.group(4))}
        pub = "MP" if m.group(5).upper().startswith("M") else "DU"
        return {"publisher": pub, "rok": int(m.group(6)), "nr": None, "poz": int(m.group(7))}
    return None


SKROTY_AKTOW = {
    "k.c.": "Kodeks cywilny", "kc": "Kodeks cywilny",
    "k.p.c.": "Kodeks postępowania cywilnego", "kpc": "Kodeks postępowania cywilnego",
    "k.k.": "Kodeks karny", "kk": "Kodeks karny",
    "k.p.k.": "Kodeks postępowania karnego", "kpk": "Kodeks postępowania karnego",
    "k.k.w.": "Kodeks karny wykonawczy", "k.w.": "Kodeks wykroczeń",
    "k.k.s.": "Kodeks karny skarbowy", "k.p.": "Kodeks pracy", "kp": "Kodeks pracy",
    "k.p.a.": "Kodeks postępowania administracyjnego", "kpa": "Kodeks postępowania administracyjnego",
    "k.s.h.": "Kodeks spółek handlowych", "ksh": "Kodeks spółek handlowych",
    "k.r.o.": "Kodeks rodzinny i opiekuńczy", "kro": "Kodeks rodzinny i opiekuńczy",
    "p.p.s.a.": "postępowaniu przed sądami administracyjnymi",
    "o.p.": "Ordynacja podatkowa", "p.z.p.": "Prawo zamówień publicznych", "pzp": "Prawo zamówień publicznych",
    "konstytucja rp": "Konstytucja Rzeczypospolitej Polskiej", "konstytucja": "Konstytucja Rzeczypospolitej Polskiej",
    "u.o.k.k.": "ochronie konkurencji i konsumentów", "p.u.s.p.": "Prawo o ustroju sądów powszechnych",
    "u.p.d.o.f.": "podatku dochodowym od osób fizycznych", "u.p.d.o.p.": "podatku dochodowym od osób prawnych",
    "u.p.t.u.": "podatku od towarów i usług",
}
SKROTY_UE = {
    "rodo": "2016/679", "gdpr": "2016/679", "bruksela i bis": "1215/2012",
    "rzym i": "593/2008", "rzym ii": "864/2007", "ai act": "2024/1689", "akt w sprawie sztucznej inteligencji": "2024/1689",
}

TYPY_SAOS = {
    "wyrok": {"SENTENCE", "REASONS"}, "uzasadnienie": {"REASONS", "SENTENCE"},
    "postanowienie": {"DECISION"}, "uchwała": {"RESOLUTION"}, "uchwala": {"RESOLUTION"},
    "zarządzenie": {"REGULATION"},
}
SADY_SAOS = [
    (re.compile(r"\b(SN|Sąd Najwyższy|Sądu Najwyższego)\b", re.I), "SUPREME"),
    (re.compile(r"\b(TK|Trybunał Konstytucyjny|Trybunału Konstytucyjnego)\b", re.I), "CONSTITUTIONAL_TRIBUNAL"),
    (re.compile(r"\b(KIO|Krajowa Izba Odwoławcza|Krajowej Izby Odwoławczej)\b", re.I), "NATIONAL_APPEAL_CHAMBER"),
    (re.compile(r"\b(NSA|WSA|Naczelny Sąd Administracyjny|Wojewódzki Sąd Administracyjny|"
                r"Naczelnego Sądu Administracyjnego|Wojewódzkiego Sądu Administracyjnego)\b", re.I), "ADMINISTRATIVE"),
]
_SAD_SKROTY = [(r"^SA\b", "Sąd Apelacyjny"), (r"^SO\b", "Sąd Okręgowy"), (r"^SR\b", "Sąd Rejonowy")]
_TSUE_SYGN_RE = re.compile(r"^([CTF])\s*-\s*(\d{1,4})\s*/\s*(\d{2})(?:\s*P)?$", re.I)


def typ_sadu(sad: str | None) -> str | None:
    if not sad:
        return None
    for wzor, typ in SADY_SAOS:
        if wzor.search(sad):
            return typ
    return "COMMON"


def rozwin_sad(sad: str) -> str:
    t = znormalizuj(sad)
    for wzor, pelne in _SAD_SKROTY:
        t = re.sub(wzor, pelne, t)
    return t


# ══════════════════════════════════════════════════════════════════════════════
# ROZPOZNAWANIE ŹRÓDŁA
# ══════════════════════════════════════════════════════════════════════════════

ISAP_ID_RE = re.compile(r"W(DU|MP)(\d{4})(\d{3})(\d{4})")
ELI_PL_RE = re.compile(r"(?:eli\.gov\.pl/eli|api\.sejm\.gov\.pl/eli/acts|dziennikustaw\.gov\.pl|monitorpolski\.gov\.pl)"
                       r"/(DU|MP)/(\d{4})/(\d+)", re.I)
CELEX_RE = re.compile(r"^[0-9][0-9A-Z]{5,14}(?:-\d{8})?(?:\(\d{1,3}\))?$")
CELEX_URL_RE = re.compile(r"CELEX(?::|%3A)\s*([0-9][0-9A-Z]{5,14}(?:-\d{8})?(?:\(\d{1,3}\))?)", re.I)
EURLEX_ELI_RE = re.compile(r"eur-lex\.europa\.eu/eli/(reg|dir|dec)(?:_impl|_del)?/(\d{4})/(\d+)", re.I)
SAOS_URL_RE = re.compile(r"saos\.org\.pl/(?:api/)?judgments/(\d+)", re.I)
NSA_URL_RE = re.compile(r"orzeczenia\.nsa\.gov\.pl/doc/([0-9A-Fa-f]+)", re.I)


def rozpoznaj_url(url: str | None) -> dict | None:
    if not url:
        return None
    u = unquote(url)
    host = urlparse(url).netloc.lower().split(":")[0]
    if host.endswith("isap.sejm.gov.pl"):
        m = ISAP_ID_RE.search(u)
        if m:
            return {"zrodlo": "eli", "publisher": m.group(1).upper(), "rok": int(m.group(2)),
                    "nr": int(m.group(3)) or None, "poz": int(m.group(4))}
        return {"zrodlo": "nieznany_isap"}
    m = ELI_PL_RE.search(u)
    if m:
        return {"zrodlo": "eli", "publisher": m.group(1).upper(), "rok": int(m.group(2)), "nr": None,
                "poz": int(m.group(3))}
    if host.endswith("eur-lex.europa.eu") or host.endswith("publications.europa.eu"):
        m = CELEX_URL_RE.search(u) or re.search(r"resource/celex/([0-9][0-9A-Z]{5,14}(?:-\d{8})?)", u, re.I)
        if m:
            return {"zrodlo": "cellar", "celex": m.group(1).upper()}
        m = EURLEX_ELI_RE.search(u)
        if m:
            return {"zrodlo": "cellar",
                    "celex": f"3{m.group(2)}{ {'reg': 'R', 'dir': 'L', 'dec': 'D'}[m.group(1).lower()] }{int(m.group(3)):04d}"}
        return {"zrodlo": "ogolny"}
    m = SAOS_URL_RE.search(u)
    if m:
        return {"zrodlo": "saos", "saos_id": int(m.group(1))}
    m = NSA_URL_RE.search(u)
    if m:
        return {"zrodlo": "nsa"}
    return {"zrodlo": "ogolny"}


def celex_z_sygnatury_tsue(sygnatura: str, rodzaj: str | None) -> list[str]:
    m = _TSUE_SYGN_RE.match(normalizuj_sygnature(sygnatura))
    if not m:
        return []
    sad, nr, rr = m.group(1).upper(), int(m.group(2)), int(m.group(3))
    rok = 1900 + rr if rr >= 50 else 2000 + rr
    r = (rodzaj or "wyrok").lower()
    if sad == "C":
        desk = ["CO"] if r.startswith("post") else ["CC"] if r.startswith("opin") else ["CJ"]
    elif sad == "T":
        desk = ["TO"] if r.startswith("post") else ["TJ"]
    else:
        desk = ["FJ"]
    return [f"6{rok}{d}{nr:04d}" for d in desk]


# ══════════════════════════════════════════════════════════════════════════════
# WYNIK
# ══════════════════════════════════════════════════════════════════════════════

POLA_DEKLARACJI = ("dz_u", "tytul", "celex", "numer_aktu", "sygnatura", "data", "sad", "rodzaj",
                   "jednostka", "cytat", "teza", "brzmienie")


class Wynik:
    def __init__(self, c: dict):
        self.d = {"id": c.get("id"), "label": c.get("label"), "url": c.get("url"),
                  "deklarowane": {k: c[k] for k in POLA_DEKLARACJI if c.get(k)},
                  "werdykt": ZWERYFIKOWANE, "passed": False, "komunikat": "",
                  "zrodlo_tresci": None, "url_do_raportu": None, "tozsamosc_w_zrodle": {},
                  "kontrole": [], "ostrzezenia": [], "dowod": []}
        self.powody: list[tuple[str, str]] = []

    def flaga(self, werdykt: str, powod: str) -> None:
        self.powody.append((werdykt, powod))

    def kontrola(self, pole: str, deklarowane, w_zrodle, wynik: str, uwaga: str | None = None) -> None:
        k = {"pole": pole, "deklarowane": deklarowane, "w_zrodle": w_zrodle, "wynik": wynik}
        if uwaga:
            k["uwaga"] = uwaga
        self.d["kontrole"].append(k)
        if wynik == "niezgodne":
            self.flaga(NIEZGODNE, f"{pole}: pismo „{deklarowane}”, źródło „{w_zrodle}”" + (f" ({uwaga})" if uwaga else ""))
        elif wynik == "do_oceny":
            self.flaga(DO_OCENY, f"{pole}: {uwaga or 'wymaga oceny'}")

    def zamknij(self, domyslny_komunikat: str) -> dict:
        if self.powody:
            werdykt = max((w for w, _ in self.powody), key=lambda w: WAGA[w])
            glowne = [p for w, p in self.powody if w == werdykt]
            self.d["werdykt"] = werdykt
            self.d["komunikat"] = "; ".join(dict.fromkeys(glowne))
        else:
            self.d["werdykt"] = ZWERYFIKOWANE
            self.d["komunikat"] = domyslny_komunikat
        self.d["passed"] = self.d["werdykt"] == ZWERYFIKOWANE
        # Link do raportu tylko wtedy, gdy dokument potwierdzono treścią (DO_OCENY: dokument
        # potwierdzony, decyzja co do cytatu/tezy należy do prawnika).
        if self.d["werdykt"] not in (ZWERYFIKOWANE, DO_OCENY):
            self.d["url_do_raportu"] = None
        self.d["ostrzezenia"] = list(dict.fromkeys(self.d["ostrzezenia"]))
        return self.d


# ══════════════════════════════════════════════════════════════════════════════
# SPRAWDZANIE TREŚCI (wspólne dla wszystkich źródeł)
# ══════════════════════════════════════════════════════════════════════════════

def sprawdz_tresc(w: Wynik, c: dict, wersje: list[tuple[str, Callable[[], tuple[Tekst | None, str | None]]]],
                  wersje_dodatkowe: list | None = None, ue: bool = False, akt: bool = True,
                  twardy: bool = True) -> None:
    """Cytat, jednostka, teza. `wersje` — leniwe pobieranie tekstu w kolejności
    priorytetu (pierwsza dostępna = podstawa porównania). `wersje_dodatkowe` — inne
    brzmienia (np. pierwotne) sprawdzane tylko, gdy cytat nie pasuje do podstawowego.
    twardy=False (adapter ogólny): niezgodność cytatu → DO_OCENY, nie NIEZGODNE."""
    cytat, teza = (c.get("cytat") or "").strip(), (c.get("teza") or "").strip()
    jednostka = parsuj_jednostke(c.get("jednostka"))
    if c.get("jednostka") and not jednostka and akt:
        w.d["ostrzezenia"].append(f"Nie rozpoznano jednostki „{c['jednostka']}” — cytat sprawdzany w całym tekście")
    if not cytat and not teza and not jednostka:
        return

    tekst, bledy = None, []
    for opis, pobierz in wersje:
        t, blad = pobierz()
        if t is not None:
            tekst = t
            break
        bledy.append(f"{opis}: {blad}")
    if tekst is None:
        w.flaga(NIEROZSTRZYGNIETE, "nie udało się pobrać treści do porównania — " + "; ".join(bledy))
        return
    w.d["wersja_tekstu"] = tekst.wersja

    zakres, zakres_opis = tekst.calosc, "cały tekst"
    if jednostka and akt:
        if not tekst.ma_artykuly:
            w.d["ostrzezenia"].append(f"Nie wykryto podziału na artykuły w „{tekst.wersja}” — cytat sprawdzany w całym tekście")
        else:
            tj = tekst.jednostka(jednostka)
            if tj is None:
                w.kontrola("jednostka", c.get("jednostka"), "brak w tekście", "niezgodne",
                           f"w wersji „{tekst.wersja}” nie ma art. {jednostka}")
            else:
                zakres, zakres_opis = tj, f"art. {jednostka}"
                if _UCHYLONY_RE.match(tj.strip()):
                    w.kontrola("jednostka", c.get("jednostka"), "uchylony", "do_oceny",
                               f"art. {jednostka} jest uchylony w wersji „{tekst.wersja}” — ustal brzmienie właściwe temporalnie")
                else:
                    w.kontrola("jednostka", c.get("jednostka"), f"art. {jednostka} istnieje", "zgodne")

    if cytat:
        wyn = dopasuj_cytat(cytat, zakres)
        info = {"wynik": wyn["wynik"], "wersja": tekst.wersja, "zakres": zakres_opis}
        w.d["ostrzezenia"].extend(wyn.get("uwagi", []))
        w.d["cytat"] = info
        if wyn["wynik"] == "zgodny_z_roznicami":
            info["fragment_zrodla"] = wyn["fragment_zrodla"]
            w.flaga(DO_OCENY, "cytat zgodny co do słów, ale różni się interpunkcją/wielkością liter — "
                              "przepisz dosłownie z pola cytat.fragment_zrodla")
        elif wyn["wynik"] == "niezgodny":
            info.update({"najblizszy_fragment": wyn["najblizszy_fragment"], "podobienstwo": wyn["podobienstwo"]})
            gdzie = tekst.gdzie(cytat) if (akt and zakres_opis != "cały tekst") else []
            inne = None
            if not gdzie:
                for _, pobierz in (wersje_dodatkowe or []):
                    t2, _blad = pobierz()
                    if t2 is None:
                        continue
                    zakres2 = t2.jednostka(jednostka) or t2.calosc
                    if dopasuj_cytat(cytat, zakres2)["wynik"] != "niezgodny":
                        inne = t2.wersja
                        break
            if gdzie:
                info["wystepuje_w"] = [f"art. {g}" for g in gdzie]
                w.flaga(NIEZGODNE if twardy else DO_OCENY,
                        f"cytat nie pochodzi z {zakres_opis}, tylko z {', '.join(info['wystepuje_w'])}")
            elif inne:
                info["zgodny_z_wersja"] = inne
                w.flaga(DO_OCENY, f"cytat nie odpowiada wersji „{tekst.wersja}”, ale odpowiada „{inne}” — "
                                  "ustal brzmienie właściwe temporalnie")
            else:
                w.flaga(NIEZGODNE if twardy else DO_OCENY,
                        f"cytatu nie ma w źródle ({zakres_opis}, {tekst.wersja}); najbliższy fragment "
                        f"(podobieństwo {wyn['podobienstwo']:.0%}): „{wyn['najblizszy_fragment'][:160]}”")
    if teza:
        w.d["teza"] = {"fragmenty_do_oceny": fragmenty_do_tezy(teza, zakres), "zakres": zakres_opis}
        w.flaga(DO_OCENY, "teza (parafraza) nie jest weryfikowalna dosłownie — przeczytaj "
                          "teza.fragmenty_do_oceny i zastąp ją dosłownym cytatem albo usuń")


_UCHYLONY_RE = re.compile(r"^Art\.\s*\S+?\.?\s*\((uchylony|uchylona|pominięty|skreślony|wygasł)\)\.?$", re.I)


def _rdzenie(s: str) -> set[str]:
    return {w[:6] for w in luzny(s).split() if len(w) >= 4}


def fragmenty_do_tezy(teza: str, tekst: str, ile: int = 3) -> list[dict]:
    """Fragmenty źródła najbliższe tezie — do przeczytania przez prawnika. Ranking:
    pokrycie rdzeni słów tezy ważone rzadkością (rzadkie słowa niosą treść tezy)."""
    import math
    zdania = re.split(r"(?<=[.;:])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ0-9„\"(])", tekst)
    rt = _rdzenie(teza)
    if not rt or not zdania:
        return []
    rdz_zdan = [_rdzenie(z) for z in zdania]
    df = Counter(r for rz in rdz_zdan for r in rz & rt)
    waga = {r: math.log((len(zdania) + 1) / (1 + df[r])) + 1 for r in rt}
    suma = sum(waga.values())
    oceny = []
    for i in range(len(zdania)):
        trafione = rt & (rdz_zdan[i] | (rdz_zdan[i + 1] if i + 1 < len(zdania) else set()))
        if trafione:
            oceny.append((sum(waga[r] for r in trafione) / suma, " ".join(zdania[i:i + 2])))
    oceny.sort(key=lambda x: -x[0])
    wynik, widziane = [], set()
    for wsp, okno in oceny:
        if okno[:80] in widziane:
            continue
        widziane.add(okno[:80])
        wynik.append({"pokrycie_slow": round(wsp, 2), "fragment": okno[:900]})
        if len(wynik) == ile:
            break
    return wynik


def _sprawdz_date(w: Wynik, c: dict, w_zrodle: date | None, tekst_naglowka: str | None = None,
                  twarde: bool = True) -> None:
    dek = c.get("data")
    if not dek:
        return
    d = parsuj_date(dek)
    if d is None:
        w.d["ostrzezenia"].append(f"Nie rozpoznano daty „{dek}” — pominięto kontrolę daty")
        return
    if w_zrodle is not None:
        if d == w_zrodle:
            w.kontrola("data", d.isoformat(), w_zrodle.isoformat(), "zgodne")
        else:
            w.kontrola("data", d.isoformat(), w_zrodle.isoformat(), "niezgodne" if twarde else "do_oceny")
        return
    if tekst_naglowka is not None:
        jest = data_slownie(d) in tekst_naglowka.lower() or d.isoformat() in tekst_naglowka
        w.kontrola("data", d.isoformat(), "w nagłówku dokumentu" if jest else "brak tej daty w nagłówku",
                   "zgodne" if jest else ("niezgodne" if twarde else "do_oceny"))


# ══════════════════════════════════════════════════════════════════════════════
# ADAPTER: AKTY PL — API Sejmu (ELI)
# ══════════════════════════════════════════════════════════════════════════════

_TEKSTY: dict = {}      # url → (Tekst | None, błąd) — tekst aktu parsowany raz na uruchomienie


def _eli_tekst(pub: str, rok: int, poz: int, typ: str, plik: str | None, wersja: str):
    url = (f"{ELI_API}/{pub}/{rok}/{poz}/text.html" if typ == "H"
           else f"{ELI_API}/{pub}/{rok}/{poz}/text/{typ}/{plik}")

    def pobierz():
        o = _get(url)
        WYNIK_BIEZACY.d["dowod"].append(_dowod(url, o, f"tekst: {wersja}"))
        if url not in _TEKSTY:
            if o.status != 200 or wykryj_bramke(o):
                _TEKSTY[url] = (None, _powod_niedostepnosci(o, "tekstu aktu"))
            else:
                tekst, blad = tekst_z_odpowiedzi(o)
                _TEKSTY[url] = (Tekst(wersja, tekst, akt=True), None) if tekst else (None, blad)
        return _TEKSTY[url]
    return pobierz


def waliduj_akt_pl(w: Wynik, c: dict, rozp: dict | None) -> None:
    dek = parsuj_dz_u(c.get("dz_u"))
    if c.get("dz_u") and not dek:
        w.d["ostrzezenia"].append(f"Nie rozpoznano oznaczenia „{c['dz_u']}” — pominięto kontrolę Dz.U.")
    cel = rozp if (rozp and rozp.get("zrodlo") == "eli") else dek
    if not cel:
        w.flaga(NIEROZSTRZYGNIETE, "brak identyfikatora aktu (URL ISAP/ELI albo dz_u)")
        return
    pub, rok, poz = cel["publisher"], cel["rok"], cel["poz"]
    endpoint = f"{ELI_API}/{pub}/{rok}/{poz}"
    o = _get(endpoint, accept="application/json")
    w.d["dowod"].append(_dowod(endpoint, o, "metadane aktu (ELI)"))
    w.d["zrodlo_tresci"] = "api.sejm.gov.pl/eli"
    if o.status == 404:
        w.flaga(NIE_ISTNIEJE, f"API Sejmu (ELI): akt {pub} {rok} poz. {poz} nie istnieje")
        return
    meta = _json(o)
    if not isinstance(meta, dict) or "address" not in meta:
        w.flaga(NIEROZSTRZYGNIETE, f"API Sejmu (ELI) niedostępne: {_powod_niedostepnosci(o, 'JSON')}")
        return

    w.d["tozsamosc_w_zrodle"] = {k: meta.get(k) for k in ("displayAddress", "address", "title", "announcementDate",
                                                           "inForce", "status", "changeDate")}
    w.d["url_do_raportu"] = f"https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id={meta['address']}"
    if meta.get("inForce") not in (None, "IN_FORCE"):
        w.d["ostrzezenia"].append(f"Akt nie obowiązuje w całości (ELI inForce={meta.get('inForce')}, status: {meta.get('status')})")

    # tożsamość
    nr_url = rozp.get("nr") if rozp and rozp.get("zrodlo") == "eli" else None
    if nr_url and meta.get("volume") not in (None, 0) and int(meta["volume"]) != int(nr_url):
        w.kontrola("url", f"Nr {nr_url} poz. {poz}", meta.get("displayAddress"), "niezgodne",
                   "identyfikator ISAP w linku ma inny numer Dziennika niż akt pod tą pozycją")
    if dek:
        ten_sam = (dek["publisher"], dek["rok"], dek["poz"]) == (pub, rok, poz)
        nr_ok = not dek.get("nr") or meta.get("volume") in (None, 0) or int(meta["volume"]) == dek["nr"]
        tj = {r.get("id") for r in (meta.get("references") or {}).get("Inf. o tekście jednolitym", [])}
        if ten_sam and nr_ok:
            w.kontrola("dz_u", c["dz_u"], meta.get("displayAddress"), "zgodne")
        elif f"{dek['publisher']}/{dek['rok']}/{dek['poz']}" in tj:
            w.kontrola("dz_u", c["dz_u"], meta.get("displayAddress"), "zgodne",
                       "pismo powołuje tekst jednolity tego aktu (wg ELI)")
        else:
            w.kontrola("dz_u", c["dz_u"], meta.get("displayAddress"), "niezgodne",
                       "link prowadzi do innego aktu niż powołany w piśmie" if rozp else "błędny numer Dziennika")
    if c.get("tytul"):
        dek_t = SKROTY_AKTOW.get(c["tytul"].strip().lower(), c["tytul"])
        jest = luzny(dek_t) in luzny(meta.get("title", ""))
        w.kontrola("tytul", c["tytul"], meta.get("title"), "zgodne" if jest else "niezgodne")
    if c.get("data"):
        if (meta.get("title") or "").lower().startswith("obwieszczenie"):
            w.d["ostrzezenia"].append("Pozycja to obwieszczenie (tekst jednolity) — data aktu bazowego nie jest tu sprawdzana")
        else:
            _sprawdz_date(w, c, parsuj_date(meta.get("announcementDate")))
    if not any(k in c for k in ("dz_u", "tytul", "data")) and not c.get("cytat") and not c.get("jednostka"):
        w.flaga(DO_OCENY, f"pismo nie deklaruje, jaki to akt (dz_u/tytul) — sprawdzono tylko, że link "
                          f"prowadzi do: {meta.get('displayAddress')} „{(meta.get('title') or '')[:90]}”")

    # teksty: aktualny (ujednolicony ISAP) i pierwotny
    pliki = {t.get("type"): t.get("fileName") for t in meta.get("texts") or []}
    html_ok = bool(meta.get("textHTML"))
    aktualne, pierwotne = [], []
    stan = (meta.get("changeDate") or "")[:10]
    if "U" in pliki:
        aktualne.append(("tekst ujednolicony ISAP", _eli_tekst(pub, rok, poz, "U", pliki["U"],
                                                               f"tekst ujednolicony ISAP (stan z {stan})")))
        if html_ok:
            pierwotne.append(("tekst ogłoszony (HTML)", _eli_tekst(pub, rok, poz, "H", None, "tekst ogłoszony (pierwotny)")))
        elif "O" in pliki:
            pierwotne.append(("tekst ogłoszony (PDF)", _eli_tekst(pub, rok, poz, "O", pliki["O"], "tekst ogłoszony (pierwotny)")))
    else:
        if html_ok:
            aktualne.append(("tekst aktu (HTML)", _eli_tekst(pub, rok, poz, "H", None, "tekst aktu")))
        for typ in ("T", "O"):
            if typ in pliki:
                aktualne.append((f"tekst aktu (PDF {typ})", _eli_tekst(pub, rok, poz, typ, pliki[typ], "tekst aktu")))
    if (c.get("brzmienie") or "").lower().startswith("pierw") and pierwotne:
        aktualne, pierwotne = pierwotne, aktualne
    if not aktualne and (c.get("cytat") or c.get("teza") or c.get("jednostka")):
        w.flaga(NIEROZSTRZYGNIETE, "ELI nie udostępnia tekstu tego aktu (brak HTML/PDF)")
        return
    sprawdz_tresc(w, c, aktualne, pierwotne, ue=False, akt=True)


# ══════════════════════════════════════════════════════════════════════════════
# ADAPTER: UE — CELLAR (zamiast frontu EUR-Lex)
# ══════════════════════════════════════════════════════════════════════════════

_FORMATY_CELLAR = ("application/xhtml+xml", "text/html", "application/pdf")


def cellar_pobierz(celex: str) -> dict:
    """{'stan': 'ok'|'brak'|'bez_tekstu'|'nieznany', 'tekst', 'format', 'powod'}"""
    url = f"{CELLAR}/{celex}"
    powody = []
    for fmt in _FORMATY_CELLAR:
        o = _get(url, accept=fmt, jezyk="pol")
        WYNIK_BIEZACY.d["dowod"].append(_dowod(url, o, f"CELLAR, Accept: {fmt}, język: pol"))
        if o.status == 300:
            linki = re.findall(r'href="([^"]+)"', o.tekst)
            doc = [l for l in linki if "DOC_" in l] or linki
            if doc:
                u2 = urljoin(o.url or url, doc[0])
                o = _get(u2, accept=fmt, jezyk="pol")
                WYNIK_BIEZACY.d["dowod"].append(_dowod(u2, o, "CELLAR — wybór z 300 Multiple Choices"))
        if o.status == 404:
            txt = o.tekst.lower()
            if "not found" in txt and "content datastream" not in txt:
                return {"stan": "brak", "powod": f"CELLAR: brak dokumentu CELEX {celex}"}
            powody.append(f"{fmt}: brak tej postaci dokumentu")
            continue
        if o.status == 200 and not wykryj_bramke(o):
            tekst, blad = tekst_z_odpowiedzi(o)
            if tekst:
                return {"stan": "ok", "tekst": tekst, "format": fmt}
            powody.append(f"{fmt}: {blad}")
            continue
        powody.append(f"{fmt}: {_powod_niedostepnosci(o, 'dokumentu')}")
        if o.status is None or wykryj_bramke(o) or (o.status or 0) >= 500:
            return {"stan": "nieznany", "powod": "; ".join(powody)}
    if powody and all("brak tej postaci" in p for p in powody):
        return {"stan": "bez_tekstu", "powod": f"CELEX {celex} istnieje, ale CELLAR nie ma polskiego tekstu w HTML/PDF"}
    return {"stan": "nieznany", "powod": "; ".join(powody)}


def _naglowek_orzeczenia_ue(tekst: str) -> str:
    m = re.search(r"W\s+spraw(?:ie|ach)\s+(?:połączonych\s+)?", tekst[:15000])
    if m:
        return tekst[m.start(): m.start() + 300]
    return tekst[:2500]


_DATA_TYTULU_RE = re.compile(r"(?:z dnia|w dniu)\s+(\d{1,2}\s+[a-ząćęłńóśźż]+\s+\d{4})", re.I)


def _data_dokumentu_ue(naglowek: str) -> date | None:
    """Data z tytułu dokumentu („… z dnia 16 lipca 2020 r.”) — pierwsza w nagłówku,
    a nie dowolna (dalej są daty postanowień sądu odsyłającego, wpływu itd.)."""
    m = _DATA_TYTULU_RE.search(naglowek[:2000])
    return parsuj_date(m.group(1)) if m else None


def waliduj_ue(w: Wynik, c: dict, rozp: dict | None) -> None:
    celex_url = rozp.get("celex") if rozp else None
    celex_dek = (c.get("celex") or "").strip().upper().replace("CELEX:", "") or None
    if celex_dek and not CELEX_RE.match(celex_dek):
        w.kontrola("celex", celex_dek, "niepoprawny format", "niezgodne")
        return
    kandydaci = [x for x in [celex_url or celex_dek] if x]
    if not kandydaci and c.get("sygnatura"):
        kandydaci = celex_z_sygnatury_tsue(c["sygnatura"], c.get("rodzaj"))
        if kandydaci:
            w.d["ostrzezenia"].append(f"CELEX wyprowadzony z sygnatury ({kandydaci[0]}) — zweryfikowany treścią poniżej")
    if not kandydaci:
        w.flaga(NIEROZSTRZYGNIETE, "brak identyfikatora UE (CELEX w linku/polu albo sygnatura TSUE)")
        return
    celex = kandydaci[0]
    if celex_url and celex_dek and celex_url != celex_dek:
        w.kontrola("celex", celex_dek, celex_url, "niezgodne", "link prowadzi do innego dokumentu niż deklarowany CELEX")

    w.d["zrodlo_tresci"] = "CELLAR (publications.europa.eu)"
    wynik = cellar_pobierz(celex)
    if wynik["stan"] == "brak":
        w.flaga(NIE_ISTNIEJE, wynik["powod"])
        return
    w.d["url_do_raportu"] = f"https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:{celex}"
    if wynik["stan"] != "ok":
        w.flaga(NIEROZSTRZYGNIETE, wynik["powod"])
        return

    orzeczenie = celex.startswith("6")
    tekst = Tekst("tekst PL z CELLAR", wynik["tekst"], akt=not orzeczenie, ue=True)
    pelny = tekst.calosc
    naglowek = pelny[:3000]
    w.d["tozsamosc_w_zrodle"] = {"celex": celex, "naglowek": naglowek[:300]}

    if orzeczenie:
        if c.get("sygnatura"):
            reg = normalizuj_sygnature(_naglowek_orzeczenia_ue(pelny))
            dek = normalizuj_sygnature(c["sygnatura"])
            jest = re.search(rf"(?<![\w-]){re.escape(dek)}(?![\w/])", reg) is not None
            w.kontrola("sygnatura", c["sygnatura"], _naglowek_orzeczenia_ue(pelny)[:120],
                       "zgodne" if jest else "niezgodne",
                       None if jest else "sygnatury nie ma w oznaczeniu sprawy w nagłówku wyroku")
        if c.get("rodzaj"):
            r = c["rodzaj"].lower()
            slowo = "POSTANOWIENIE" if r.startswith("post") else "OPINIA" if r.startswith("opin") else "WYROK"
            jest = slowo in naglowek[:600].upper()
            w.kontrola("rodzaj", c["rodzaj"], naglowek[:60], "zgodne" if jest else "niezgodne")
    else:
        numer = c.get("numer_aktu") or SKROTY_UE.get((c.get("tytul") or "").strip().lower())
        if numer:
            num = re.search(r"\d{2,4}/\d{1,4}(?:/[A-ZĄĆĘŁŃÓŚŹŻ]+)?", znormalizuj(numer))
            if num:
                jest = re.search(rf"(?<![\d/]){re.escape(num.group(0))}(?!\d)", naglowek[:1500]) is not None
                w.kontrola("numer_aktu", numer, naglowek[:120], "zgodne" if jest else "niezgodne")
        if c.get("tytul") and not SKROTY_UE.get(c["tytul"].strip().lower()):
            jest = luzny(c["tytul"]) in luzny(naglowek[:1500])
            w.kontrola("tytul", c["tytul"], naglowek[:120], "zgodne" if jest else "niezgodne")
    data_dok = _data_dokumentu_ue(naglowek)
    if data_dok:
        _sprawdz_date(w, c, data_dok)
    elif c.get("data"):
        w.d["ostrzezenia"].append("Nie odczytano daty z tytułu dokumentu UE — sprawdzono tylko jej obecność w nagłówku")
        _sprawdz_date(w, c, None, naglowek[:1500], twarde=False)
    if not celex_dek and not any(c.get(k) for k in ("sygnatura", "numer_aktu", "tytul", "data", "cytat", "jednostka")):
        w.flaga(DO_OCENY, f"pismo nie deklaruje tożsamości dokumentu — sprawdzono tylko istnienie CELEX {celex}: "
                          f"„{naglowek[:100]}”")

    sprawdz_tresc(w, c, [("CELLAR", lambda: (tekst, None))], ue=True, akt=not orzeczenie)


# ══════════════════════════════════════════════════════════════════════════════
# ADAPTER: ORZECZENIA PL — API SAOS
# ══════════════════════════════════════════════════════════════════════════════

def _saos_sygnatury(d: dict) -> list[str]:
    return [x.get("caseNumber", "") for x in d.get("courtCases") or [] if x.get("caseNumber")]


def _saos_sad(d: dict) -> str:
    div = d.get("division") or {}
    court = (div.get("court") or {}).get("name") or ""
    izba = (div.get("chamber") or {}).get("name") or ""            # SN: Izba Karna / Wydział VI
    if not court and d.get("courtType") == "SUPREME":
        court = "Sąd Najwyższy"
    return " / ".join(x for x in (court, izba, div.get("name") or "") if x) or d.get("courtType", "")


def _saos_ocen(w: Wynik, c: dict, dane: dict, saos_id: int) -> None:
    """Kontrole tożsamości i treści dla jednego dokumentu SAOS."""
    w.d["tozsamosc_w_zrodle"] = {"saos_id": saos_id, "sygnatury": _saos_sygnatury(dane),
                                 "data": dane.get("judgmentDate"), "rodzaj": dane.get("judgmentType"),
                                 "typ_sadu": dane.get("courtType"), "sad": _saos_sad(dane)}
    w.d["url_do_raportu"] = f"https://www.saos.org.pl/judgments/{saos_id}"
    if c.get("sygnatura"):
        dek = normalizuj_sygnature(c["sygnatura"])
        sygn = [normalizuj_sygnature(s) for s in _saos_sygnatury(dane)]
        w.kontrola("sygnatura", c["sygnatura"], ", ".join(_saos_sygnatury(dane)),
                   "zgodne" if dek in sygn else "niezgodne")
    _sprawdz_date(w, c, parsuj_date(dane.get("judgmentDate")))
    if c.get("rodzaj"):
        dozw = TYPY_SAOS.get(c["rodzaj"].strip().lower().split()[0])
        if dozw:
            w.kontrola("rodzaj", c["rodzaj"], dane.get("judgmentType"),
                       "zgodne" if dane.get("judgmentType") in dozw else "niezgodne")
    if c.get("sad"):
        typ = typ_sadu(c["sad"])
        ok = typ == dane.get("courtType")
        if ok and typ == "COMMON":
            ok = luzny(rozwin_sad(c["sad"])) in luzny(_saos_sad(dane))
        w.kontrola("sad", c["sad"], _saos_sad(dane), "zgodne" if ok else "niezgodne")
    tekst_html = dane.get("textContent") or ""
    t = Tekst(f"SAOS #{saos_id}", html_do_tekstu(tekst_html), akt=False) if tekst_html.strip() else None
    sprawdz_tresc(w, c, [("SAOS textContent", lambda: (t, None if t else "SAOS nie ma treści tego orzeczenia"))],
                  akt=False)


def _saos_pobierz(saos_id: int) -> tuple[str, dict | None, str]:
    url = f"{SAOS_API}/judgments/{int(saos_id)}"
    o = _get(url, accept="application/json")
    WYNIK_BIEZACY.d["dowod"].append(_dowod(url, o, "SAOS API — orzeczenie po ID"))
    if o.status == 404:
        return "brak", None, f"SAOS: brak orzeczenia o ID {saos_id}"
    d = _json(o)
    if not isinstance(d, dict) or not isinstance(d.get("data"), dict):
        return "nieznany", None, f"SAOS niedostępny: {_powod_niedostepnosci(o, 'JSON')}"
    return "ok", d["data"], ""


def waliduj_saos(w: Wynik, c: dict, rozp: dict | None) -> None:
    w.d["zrodlo_tresci"] = "SAOS API (saos.org.pl/api)"
    if rozp and rozp.get("saos_id"):
        stan, dane, powod = _saos_pobierz(rozp["saos_id"])
        if stan == "brak":
            w.flaga(NIE_ISTNIEJE, powod)
        elif stan == "nieznany":
            w.flaga(NIEROZSTRZYGNIETE, powod)
        else:
            if not any(c.get(k) for k in ("sygnatura", "data", "sad", "rodzaj", "cytat", "teza")):
                w.flaga(DO_OCENY, f"pismo nie deklaruje sygnatury/daty — link prowadzi do: "
                                  f"{', '.join(_saos_sygnatury(dane))} z {dane.get('judgmentDate')}")
            _saos_ocen(w, c, dane, rozp["saos_id"])
        return

    # Bez linku: wyszukanie po sygnaturze. SAOS jest niekompletny — brak trafienia ≠ brak orzeczenia.
    if not c.get("sygnatura"):
        w.flaga(NIEROZSTRZYGNIETE, "brak linku SAOS i brak sygnatury do wyszukania")
        return
    q = {"caseNumber": c["sygnatura"], "pageSize": 20}
    url = f"{SAOS_API}/search/judgments?{urlencode(q)}"
    o = _get(url, accept="application/json")
    w.d["dowod"].append(_dowod(url, o, "SAOS API — wyszukiwanie po sygnaturze"))
    d = _json(o)
    if not isinstance(d, dict) or "items" not in d:
        w.flaga(NIEROZSTRZYGNIETE, f"SAOS niedostępny: {_powod_niedostepnosci(o, 'JSON')}")
        return
    cel = normalizuj_sygnature(c["sygnatura"])
    trafienia = [it for it in d["items"] if cel in [normalizuj_sygnature(s) for s in _saos_sygnatury(it)]]
    if c.get("sad"):
        typ = typ_sadu(c["sad"])
        trafienia = [it for it in trafienia if it.get("courtType") in (None, typ)]
    if not trafienia:
        w.flaga(NIEROZSTRZYGNIETE, f"SAOS nie zawiera orzeczenia o sygnaturze {c['sygnatura']} "
                                   f"(baza niekompletna — sprawdź sn.pl / orzeczenia.ms.gov.pl / orzeczenia.nsa.gov.pl)")
        return
    proby = []
    for it in trafienia[:5]:
        sw = Wynik(c)
        stan, dane, powod = _saos_pobierz(int(it["id"]))     # dowód trafia do wyniku głównego
        if stan != "ok":
            sw.flaga(NIEROZSTRZYGNIETE, powod)
        else:
            _saos_ocen(sw, c, dane, int(it["id"]))
        proby.append(sw)
    najlepszy = min(proby, key=lambda s: max([WAGA[x] for x, _ in s.powody] or [0]))
    if len([p for p in proby if not p.powody]) > 1:
        najlepszy.d["ostrzezenia"].append("Kilka orzeczeń w SAOS spełnia wszystkie kryteria — podaj sąd, by zawęzić")
    w.d.update({k: v for k, v in najlepszy.d.items() if k not in ("id", "label", "url", "dowod", "ostrzezenia")})
    w.d["ostrzezenia"].extend(najlepszy.d["ostrzezenia"])
    w.powody.extend(najlepszy.powody)
    w.d["kandydaci_saos"] = [p.d["tozsamosc_w_zrodle"] for p in proby]


# ══════════════════════════════════════════════════════════════════════════════
# ADAPTER: orzeczenia.nsa.gov.pl (CBOSA)
# ══════════════════════════════════════════════════════════════════════════════

_NSA_TYTUL_RE = re.compile(r"^\s*(.+?)\s+-\s+(Wyrok|Postanowienie|Uchwała|Uchwala)\b(.*?)\s+z\s+(\d{4}-\d{2}-\d{2})", re.I)


def waliduj_nsa(w: Wynik, c: dict) -> None:
    url = c["url"]
    w.d["zrodlo_tresci"] = "orzeczenia.nsa.gov.pl (strona dokumentu)"
    o = _get(url)
    w.d["dowod"].append(_dowod(url, o, "CBOSA — strona orzeczenia"))
    if o.status in (404, 410):
        w.flaga(NIE_ISTNIEJE, f"CBOSA: HTTP {o.status} — brak dokumentu pod tym adresem")
        return
    if o.status != 200 or wykryj_bramke(o):
        w.flaga(NIEROZSTRZYGNIETE, f"CBOSA niedostępna: {_powod_niedostepnosci(o, 'strony orzeczenia')}")
        return
    if wykryj_soft404(o):
        w.flaga(NIE_ISTNIEJE, f"CBOSA zwróciła stronę błędu: „{wykryj_soft404(o)}”")
        return
    body = o.tekst
    m = _NSA_TYTUL_RE.search(tytul_strony(body))
    if not m:
        w.flaga(NIEROZSTRZYGNIETE, "nie rozpoznano struktury strony CBOSA (tytuł bez sygnatury/daty)")
        return
    sygn, rodzaj, sad_t, data_t = m.group(1).strip(), m.group(2), m.group(3).strip(), m.group(4)
    md = re.search(r">\s*Data orzeczenia\s*<.*?(\d{4}-\d{2}-\d{2})", body, re.S | re.I)
    ms = re.search(r">\s*Sąd\s*</td>.*?<td[^>]*>\s*([^<]+)", body, re.S | re.I)
    data_o = md.group(1) if md else data_t
    sad = (ms.group(1).strip() if ms else sad_t) or sad_t
    w.d["tozsamosc_w_zrodle"] = {"sygnatura": sygn, "rodzaj": rodzaj, "data": data_o, "sad": sad}
    w.d["url_do_raportu"] = url
    if c.get("sygnatura"):
        ok = normalizuj_sygnature(c["sygnatura"]) == normalizuj_sygnature(sygn)
        w.kontrola("sygnatura", c["sygnatura"], sygn, "zgodne" if ok else "niezgodne")
    _sprawdz_date(w, c, parsuj_date(data_o))
    if c.get("rodzaj"):
        ok = c["rodzaj"].strip().lower()[:5] == rodzaj.lower()[:5]
        w.kontrola("rodzaj", c["rodzaj"], rodzaj, "zgodne" if ok else "niezgodne")
    if c.get("sad"):
        typ = typ_sadu(c["sad"])
        ok = typ == "ADMINISTRATIVE" and (
            ("NSA" in c["sad"].upper() or "NACZELN" in c["sad"].upper()) == ("Naczelny" in sad or "NSA" in sad))
        w.kontrola("sad", c["sad"], sad, "zgodne" if ok else "niezgodne")
    if not any(c.get(k) for k in ("sygnatura", "data", "sad", "rodzaj", "cytat", "teza")):
        w.flaga(DO_OCENY, f"pismo nie deklaruje sygnatury/daty — link prowadzi do: {sygn} z {data_o}")
    t = Tekst("CBOSA", html_do_tekstu(body), akt=False)
    sprawdz_tresc(w, c, [("CBOSA", lambda: (t, None))], akt=False)


# ══════════════════════════════════════════════════════════════════════════════
# ADAPTER OGÓLNY (TK, CURIA, HUDOC, doktryna…)
# ══════════════════════════════════════════════════════════════════════════════

def waliduj_ogolny(w: Wynik, c: dict) -> None:
    url = c["url"]
    w.d["zrodlo_tresci"] = f"strona {urlparse(url).netloc} (adapter ogólny — bez API)"
    o = _get(url)
    w.d["dowod"].append(_dowod(url, o, "GET strony (adapter ogólny)"))
    if o.status is None or wykryj_bramke(o):
        w.flaga(NIEROZSTRZYGNIETE, f"nie pobrano treści: {_powod_niedostepnosci(o, 'dokumentu')}")
        return
    if o.status in (404, 410):
        w.flaga(NIE_ISTNIEJE, f"link martwy (HTTP {o.status}) — nie wstawiaj go do raportu")
        return
    if not 200 <= o.status < 300 or not o.body.strip():
        w.flaga(NIEROZSTRZYGNIETE, f"nie pobrano treści: HTTP {o.status}")
        return
    if wykryj_soft404(o):
        w.flaga(NIE_ISTNIEJE, f"link prowadzi do strony błędu: „{wykryj_soft404(o)}”")
        return
    tekst, blad = tekst_z_odpowiedzi(o)
    if not tekst:
        w.flaga(NIEROZSTRZYGNIETE, blad or "brak tekstu")
        return
    t = Tekst(f"strona {urlparse(url).netloc}", tekst, akt=False)
    w.d["url_do_raportu"] = url
    pelny = t.calosc
    if c.get("sygnatura"):
        jest = normalizuj_sygnature(c["sygnatura"]) in normalizuj_sygnature(pelny)
        w.kontrola("sygnatura", c["sygnatura"], "występuje na stronie" if jest else "brak na stronie",
                   "zgodne" if jest else "do_oceny", None if jest else "strona może ładować treść dynamicznie")
    if c.get("data"):
        d = parsuj_date(c["data"])
        if d:
            jest = any(x in pelny.lower() for x in (data_slownie(d), d.isoformat(), d.strftime("%d.%m.%Y")))
            w.kontrola("data", d.isoformat(), "występuje na stronie" if jest else "brak na stronie",
                       "zgodne" if jest else "do_oceny")
    if not c.get("cytat"):
        w.flaga(DO_OCENY, "adapter ogólny potwierdza tylko, że strona istnieje i zawiera deklarowane oznaczenia — "
                          "bez dosłownego cytatu brak weryfikacji treści")
    sprawdz_tresc(w, c, [("strona", lambda: (t, None))], akt=False, twardy=False)


# ══════════════════════════════════════════════════════════════════════════════
# DISPATCHER
# ══════════════════════════════════════════════════════════════════════════════

WYNIK_BIEZACY: Wynik = Wynik({})

ALIASY = {
    "signature": "sygnatura", "case_number": "sygnatura", "caseNumber": "sygnatura",
    "date": "data", "quote": "cytat", "thesis": "teza", "holding": "teza", "court": "sad",
    "decision_type": "rodzaj", "unit": "jednostka", "article": "jednostka",
    "dziennik_ustaw": "dz_u", "journal": "dz_u", "act_number": "numer_aktu", "title": "tytul",
    "name": "tytul", "sąd": "sad", "tytuł": "tytul", "wording": "brzmienie",
}


def _ujednolic(c: dict) -> dict:
    wynik = {}
    for k, v in c.items():
        wynik[ALIASY.get(k, k)] = v
    if isinstance(wynik.get("data"), str) and len(wynik["data"]) == 4 and wynik["data"].isdigit():
        wynik.pop("data")          # sam rok to nie data
    return {k: v for k, v in wynik.items() if v not in (None, "", [])}


def waliduj_cytowanie(cytowanie: dict) -> dict:
    global WYNIK_BIEZACY
    c = _ujednolic(cytowanie)
    w = Wynik(c)
    WYNIK_BIEZACY = w
    rozp = rozpoznaj_url(c.get("url"))
    zrodlo = rozp["zrodlo"] if rozp else None
    typ = (c.get("typ") or "").lower()
    try:
        if zrodlo == "eli" or (not rozp and (c.get("dz_u") or typ == "akt_pl")):
            waliduj_akt_pl(w, c, rozp)
        elif zrodlo == "cellar" or (not rozp and (c.get("celex") or typ in ("akt_ue", "orzeczenie_ue")
                                                  or _TSUE_SYGN_RE.match(normalizuj_sygnature(c.get("sygnatura"))))):
            waliduj_ue(w, c, rozp)
        elif zrodlo == "saos" or (not rozp and c.get("sygnatura")):
            waliduj_saos(w, c, rozp)
        elif zrodlo == "nsa":
            waliduj_nsa(w, c)
        elif zrodlo == "nieznany_isap":
            w.flaga(NIEROZSTRZYGNIETE, "link ISAP bez identyfikatora WDU/WMP — podaj dz_u albo link DocDetails")
        elif zrodlo == "ogolny":
            waliduj_ogolny(w, c)
        else:
            w.flaga(NIEROZSTRZYGNIETE, "brak URL i identyfikatora (dz_u / celex / sygnatura) — nie ma czego sprawdzić")
    except Exception as e:  # noqa: BLE001 — błąd walidatora nigdy nie daje „zgodne”
        w.flaga(NIEROZSTRZYGNIETE, f"błąd walidatora: {type(e).__name__}: {str(e)[:160]}")
    return w.zamknij("treść pobrana z API; tożsamość" + (" i cytat zgodne" if c.get("cytat") else " zgodna"))


def waliduj_url(url: str, **deklaracje) -> dict:
    """Zgodność wsteczna: pojedynczy URL (+ opcjonalne deklaracje)."""
    return waliduj_cytowanie({"url": url, **deklaracje})


# ══════════════════════════════════════════════════════════════════════════════
# WEJŚCIE / WYJŚCIE
# ══════════════════════════════════════════════════════════════════════════════

def wczytaj_cytowania(sciezka: Path) -> list[dict]:
    if sciezka.suffix.lower() != ".json":
        linie = sciezka.read_text(encoding="utf-8").splitlines()
        return [{"id": f"u{i + 1:03d}", "url": l.strip()} for i, l in enumerate(linie)
                if l.strip() and not l.strip().startswith("#")]
    dane = json.loads(sciezka.read_text(encoding="utf-8"))
    if isinstance(dane, list):
        return dane
    if isinstance(dane, dict) and isinstance(dane.get("citations"), list):
        return dane["citations"]
    if isinstance(dane, dict) and isinstance(dane.get("citations"), dict):      # raport skilla
        wynik = []
        for c in dane["citations"].get("case_law", []):
            wynik.append({"id": c.get("id"), "url": c.get("url"), "sygnatura": c.get("signature"),
                          "data": c.get("date"), "sad": c.get("court"), "rodzaj": c.get("decision_type"),
                          "cytat": c.get("quote"), "teza": c.get("thesis"),
                          "label": f"{c.get('court_short', '')} {c.get('signature', '')}".strip()})
        for c in dane["citations"].get("legislation", []):
            arts = c.get("cited_articles") or []
            wynik.append({"id": c.get("id"), "url": c.get("url"), "dz_u": c.get("dziennik_ustaw"),
                          "celex": c.get("celex"), "tytul": c.get("name_short") or c.get("name"),
                          "jednostka": arts[0] if len(arts) == 1 else None, "cytat": c.get("quote"),
                          "label": c.get("name_short") or c.get("name")})
        return wynik
    raise ValueError("Nieobsługiwany format wejścia (oczekiwano listy cytowań)")


def waliduj_liste(cytowania: list[dict]) -> dict:
    wyniki = [waliduj_cytowanie(c) for c in cytowania]
    licz = Counter(r["werdykt"] for r in wyniki)
    return {
        "validated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "validator": f"walidacja_cytowan.py {VERSION} (weryfikacja treści przez API)",
        "summary": {
            "total": len(wyniki),
            "zweryfikowane": licz[ZWERYFIKOWANE], "niezgodne": licz[NIEZGODNE],
            "nie_istnieje": licz[NIE_ISTNIEJE], "do_oceny": licz[DO_OCENY],
            "nierozstrzygniete": licz[NIEROZSTRZYGNIETE],
            "passed": licz[ZWERYFIKOWANE], "failed": len(wyniki) - licz[ZWERYFIKOWANE],
        },
        "results": wyniki,
    }


def kod_wyjscia(raport: dict) -> int:
    s = raport["summary"]
    if s["niezgodne"] or s["nie_istnieje"]:
        return 1
    return 0 if s["zweryfikowane"] == s["total"] else 2


def drukuj_podsumowanie(raport: dict) -> None:
    s = raport["summary"]
    print(f"[INFO] Cytowania: {s['total']} | ZWERYFIKOWANE {s['zweryfikowane']} | NIEZGODNE {s['niezgodne']} | "
          f"NIE_ISTNIEJE {s['nie_istnieje']} | DO_OCENY {s['do_oceny']} | NIEROZSTRZYGNIETE {s['nierozstrzygniete']}",
          file=sys.stderr)
    for r in raport["results"]:
        if r["werdykt"] != ZWERYFIKOWANE:
            print(f"  [{r['werdykt']}] {r.get('id') or ''} {r.get('label') or r.get('url') or ''}: {r['komunikat'][:220]}",
                  file=sys.stderr)


def main() -> int:
    p = argparse.ArgumentParser(description="Walidacja TREŚCI cytowań prawnych (ELI / CELLAR / SAOS)")
    p.add_argument("--input", type=Path, help="Plik .json z cytowaniami (albo .txt z URL-ami)")
    p.add_argument("--output", type=Path, help="Plik wyjściowy JSON (domyślnie stdout)")
    p.add_argument("--url", help="Pojedynczy URL")
    for pole in ("sygnatura", "data", "sad", "rodzaj", "cytat", "teza", "jednostka", "dz_u", "celex",
                 "numer_aktu", "tytul", "brzmienie"):
        p.add_argument(f"--{pole}", help=f"Deklarowane: {pole} (tryb --url)")
    p.add_argument("--timeout", type=int, default=30, help="Timeout żądania w s (domyślnie 30)")
    p.add_argument("--fixtures", type=Path, help="Katalog nagranych odpowiedzi (testy offline)")
    a = p.parse_args()

    if a.fixtures:
        ustaw_klienta(KlientFixture(a.fixtures))
    else:
        ustaw_klienta(HttpKlient(timeout=a.timeout))

    if a.input:
        if not a.input.exists():
            print(f"[ERR] Plik nie istnieje: {a.input}", file=sys.stderr)
            return 1
        cytowania = wczytaj_cytowania(a.input)
    elif a.url or a.sygnatura or a.dz_u or a.celex:
        cytowania = [{"id": "c001", "url": a.url, **{k: getattr(a, k) for k in (
            "sygnatura", "data", "sad", "rodzaj", "cytat", "teza", "jednostka", "dz_u", "celex",
            "numer_aktu", "tytul", "brzmienie") if getattr(a, k)}}]
    else:
        p.print_help()
        return 1

    raport = waliduj_liste(cytowania)
    wyjscie = json.dumps(raport, ensure_ascii=False, indent=2)
    if a.output:
        a.output.write_text(wyjscie, encoding="utf-8")
        print(f"[OK] Zapisano: {a.output}", file=sys.stderr)
    else:
        print(wyjscie)
    drukuj_podsumowanie(raport)
    return kod_wyjscia(raport)


if __name__ == "__main__":
    sys.exit(main())
