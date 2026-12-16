#!/usr/bin/env python3
"""Deterministyczne kalkulatory prawnicze i walidatory rejestrów (Python stdlib + opcjonalnie pyekw/prawnik_mcp).

Obsługiwane podkomendy:
  odsetki        — wylicza odsetki ustawowe (art. 359 KC), za opóźnienie (art. 481 KC) lub w transakcjach handlowych B2B (ustawa 2013 + rekompensata 40/70/100 EUR)
  oplata-sadowa  — wylicza opłatę sądową wg art. 13 i 19 UKSC (zwykły, nakazowy, EPU, zarzuty, wyrok zaoczny, zażalenie)
  przedawnienie  — wylicza datę upływu terminu przedawnienia (art. 118 KC, koniec roku kalendarzowego, reforma 09.07.2018)
  termin         — wylicza koniec terminu ustawowego / procesowego (KC/KPC art. 115, KPA art. 57, Ordynacja podatkowa art. 12) z uwzględnieniem sobót i świąt
  waliduj        — sprawdza sumy kontrolne NIP, REGON, PESEL, KRS, IBAN/NRB oraz numeru Księgi Wieczystej (EKW)
"""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import math
import re
import sys
import urllib.request
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

# Historyczne stopy referencyjne NBP (obowiązujące od wskazanej daty)
NBP_REF_HISTORY: list[tuple[dt.date, Decimal]] = [
    (dt.date(2020, 5, 29), Decimal("0.10")),
    (dt.date(2021, 10, 7), Decimal("0.50")),
    (dt.date(2021, 11, 4), Decimal("1.25")),
    (dt.date(2021, 12, 9), Decimal("1.75")),
    (dt.date(2022, 1, 5), Decimal("2.25")),
    (dt.date(2022, 2, 9), Decimal("2.75")),
    (dt.date(2022, 3, 9), Decimal("3.50")),
    (dt.date(2022, 4, 7), Decimal("4.50")),
    (dt.date(2022, 5, 6), Decimal("5.25")),
    (dt.date(2022, 6, 9), Decimal("6.00")),
    (dt.date(2022, 7, 8), Decimal("6.50")),
    (dt.date(2022, 9, 8), Decimal("6.75")),
    (dt.date(2023, 9, 7), Decimal("6.00")),
    (dt.date(2023, 10, 5), Decimal("5.75")),
]

MARGINS = {
    "ustawowe_359": Decimal("3.50"),       # art. 359 § 2 KC
    "opoznienie_481": Decimal("5.50"),     # art. 481 § 2 KC
    "handlowe_b2b": Decimal("8.00"),       # art. 4a ust. 1 pkt 2 ustawy z 08.03.2013 r. (podmioty niebędące podmiotami leczniczymi)
    "handlowe_lecznicze": Decimal("8.00"), # art. 4a ust. 1 pkt 1 (stopa z 1 stycznia / 1 lipca)
}


def easter_sunday(year: int) -> dt.date:
    """Algorytm Meeusa/Jonesa/Butchera dla Niedzieli Wielkanocnej."""
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l_val = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_val) // 451
    month = (h + l_val - 7 * m + 114) // 31
    day = ((h + l_val - 7 * m + 114) % 31) + 1
    return dt.date(year, month, day)


def polish_holidays(year: int) -> set[dt.date]:
    """Dni ustawowo wolne od pracy w Polsce (ustawa z dnia 18 stycznia 1951 r.)."""
    easter = easter_sunday(year)
    easter_monday = easter + dt.timedelta(days=1)
    pentecost = easter + dt.timedelta(days=49)
    corpus_christi = easter + dt.timedelta(days=60)
    fixed = {
        dt.date(year, 1, 1),
        dt.date(year, 1, 6),
        dt.date(year, 5, 1),
        dt.date(year, 5, 3),
        dt.date(year, 8, 15),
        dt.date(year, 11, 1),
        dt.date(year, 11, 11),
        dt.date(year, 12, 25),
        dt.date(year, 12, 26),
        easter,
        easter_monday,
        pentecost,
        corpus_christi,
    }
    if year >= 2025:
        fixed.add(dt.date(year, 12, 24))  # Wigilia ustawowo wolna od 2025 r. (Dz.U. 2024 poz. 1965)
    return fixed


def is_day_off(d: dt.date) -> bool:
    return d.weekday() >= 5 or d in polish_holidays(d.year)


def get_ref_rate_on(d: dt.date, override_ref: Decimal | None = None) -> Decimal:
    if override_ref is not None:
        return override_ref
    rate = NBP_REF_HISTORY[0][1]
    for start_d, r in NBP_REF_HISTORY:
        if d >= start_d:
            rate = r
        else:
            break
    return rate


def fetch_nbp_eur_rate_last_bday_prev_month(due_date: dt.date) -> dict[str, Any]:
    """Pobiera kurs średni EUR z tabeli A NBP z ostatniego dnia roboczego miesiąca poprzedzającego miesiąc wymagalności (art. 10 ust. 1a ustawy z 08.03.2013 r.)."""
    first_of_due = due_date.replace(day=1)
    last_prev = first_of_due - dt.timedelta(days=1)
    for offset in range(10):
        cand = last_prev - dt.timedelta(days=offset)
        url = f"https://api.nbp.pl/api/exchangerates/rates/A/EUR/{cand.isoformat()}/?format=json"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "polski-prawnik-ai/1.0"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                rate_info = data["rates"][0]
                return {
                    "ok": True,
                    "effective_date": rate_info["effectiveDate"],
                    "table_no": rate_info["no"],
                    "mid": Decimal(str(rate_info["mid"])),
                }
        except Exception:
            continue
    return {"ok": False, "error": "Brak połączenia z api.nbp.pl lub brak tabeli z tego okresu"}


def cmd_odsetki(args: argparse.Namespace) -> dict[str, Any]:
    principal = Decimal(str(args.kwota))
    due_date = dt.date.fromisoformat(args.wymagalnosc)
    pay_date = dt.date.fromisoformat(args.do_dnia)
    if pay_date <= due_date:
        return {"error": "Data końcowa (do_dnia) musi być późniejsza niż data wymagalności."}

    override_ref = Decimal(str(args.stopa_ref)) if args.stopa_ref is not None else None
    margin = MARGINS[args.rezim]

    # Odsetki naliczamy od dnia następującego po dniu wymagalności do dnia zapłaty włącznie
    cur = due_date + dt.timedelta(days=1)
    periods: list[dict[str, Any]] = []

    while cur <= pay_date:
        if args.rezim == "handlowe_b2b":
            # Art. 4a ust. 2 ustawy z 08.03.2013 r.: stopa referencyjna NBP z 1 stycznia (dla I półrocza) lub 1 lipca (dla II półrocza)
            anchor = dt.date(cur.year, 1, 1) if cur.month <= 6 else dt.date(cur.year, 7, 1)
            period_end = dt.date(cur.year, 6, 30) if cur.month <= 6 else dt.date(cur.year, 12, 31)
            ref = get_ref_rate_on(anchor, override_ref)
            end_d = min(pay_date, period_end)
        else:
            ref = get_ref_rate_on(cur, override_ref)
            end_d = pay_date
            if override_ref is None:
                for start_d, _ in NBP_REF_HISTORY:
                    if start_d > cur and start_d - dt.timedelta(days=1) < end_d:
                        end_d = start_d - dt.timedelta(days=1)
                        break

        annual_rate = ref + margin
        if args.maksymalne:
            annual_rate = annual_rate * Decimal("2")
        days = (end_d - cur).days + 1
        interest = (principal * (annual_rate / Decimal("100")) * Decimal(days) / Decimal("365")).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        periods.append({
            "od": cur.isoformat(),
            "do": end_d.isoformat(),
            "dni": days,
            "stopa_ref_nbp_proc": str(ref),
            "stawka_roczna_proc": str(annual_rate),
            "odsetki_pln": str(interest),
        })
        cur = end_d + dt.timedelta(days=1)

    total_interest = sum(Decimal(p["odsetki_pln"]) for p in periods)
    total_days = sum(p["dni"] for p in periods)

    out: dict[str, Any] = {
        "kwota_glowna_pln": str(principal.quantize(Decimal("0.01"))),
        "data_wymagalnosci": due_date.isoformat(),
        "data_koncowa": pay_date.isoformat(),
        "rezim": args.rezim,
        "lacznie_dni_opoznienia": total_days,
        "podokresy": periods,
        "odsetki_lacznie_pln": str(total_interest.quantize(Decimal("0.01"))),
        "suma_z_odsetkami_pln": str((principal + total_interest).quantize(Decimal("0.01"))),
    }

    if args.rezim == "handlowe_b2b":
        if principal < Decimal("5000"):
            eur_comp = Decimal("40")
            basis = "art. 10 ust. 1 pkt 1 ustawy z 08.03.2013 r. (< 5 000 zł)"
        elif principal < Decimal("50000"):
            eur_comp = Decimal("70")
            basis = "art. 10 ust. 1 pkt 2 ustawy z 08.03.2013 r. (5 000 zł – 50 000 zł)"
        else:
            eur_comp = Decimal("100")
            basis = "art. 10 ust. 1 pkt 3 ustawy z 08.03.2013 r. (≥ 50 000 zł)"

        nbp_info = fetch_nbp_eur_rate_last_bday_prev_month(due_date)
        comp_block: dict[str, Any] = {
            "kwota_eur": str(eur_comp),
            "podstawa_prawna": basis,
        }
        if nbp_info.get("ok"):
            comp_pln = (eur_comp * nbp_info["mid"]).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            comp_block.update({
                "kurs_nbp_eur": str(nbp_info["mid"]),
                "tabela_nbp": nbp_info["table_no"],
                "data_kursu_nbp": nbp_info["effective_date"],
                "rekompensata_pln": str(comp_pln),
            })
            out["suma_z_odsetkami_i_rekompensata_pln"] = str(
                (principal + total_interest + comp_pln).quantize(Decimal("0.01"))
            )
        else:
            comp_block["uwaga"] = nbp_info.get("error")
        out["rekompensata_b2b"] = comp_block

    return out


def cmd_oplata_sadowa(args: argparse.Namespace) -> dict[str, Any]:
    wps_raw = Decimal(str(args.wps))
    # Art. 21 KPC: WPS zaokrągla się w górę do pełnego złotego
    wps = int(math.ceil(wps_raw))
    if wps <= 500:
        base_fee = Decimal("30")
        rule = "art. 13 ust. 1 pkt 1 UKSC (do 500 zł)"
    elif wps <= 1500:
        base_fee = Decimal("100")
        rule = "art. 13 ust. 1 pkt 2 UKSC (ponad 500 zł do 1 500 zł)"
    elif wps <= 4000:
        base_fee = Decimal("200")
        rule = "art. 13 ust. 1 pkt 3 UKSC (ponad 1 500 zł do 4 000 zł)"
    elif wps <= 7500:
        base_fee = Decimal("400")
        rule = "art. 13 ust. 1 pkt 4 UKSC (ponad 4 000 zł do 7 500 zł)"
    elif wps <= 10000:
        base_fee = Decimal("500")
        rule = "art. 13 ust. 1 pkt 5 UKSC (ponad 7 500 zł do 10 000 zł)"
    elif wps <= 15000:
        base_fee = Decimal("750")
        rule = "art. 13 ust. 1 pkt 6 UKSC (ponad 10 000 zł do 15 000 zł)"
    elif wps <= 20000:
        base_fee = Decimal("1000")
        rule = "art. 13 ust. 1 pkt 7 UKSC (ponad 15 000 zł do 20 000 zł)"
    else:
        # Art. 13 ust. 2 + art. 21 UKSC: 5% WPS, zaokrąglone w górę do pełnego złotego, max 200 000 zł
        raw_5 = (Decimal(wps) * Decimal("0.05")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        base_fee = min(Decimal(int(math.ceil(raw_5))), Decimal("200000"))
        rule = "art. 13 ust. 2 UKSC (5% WPS, max 200 000 zł)"

    multipliers = {
        "zwykly": (Decimal("1"), "pełna opłata (pozew / apelacja)"),
        "nakazowy": (Decimal("0.25"), "1/4 opłaty — pozew w postępowaniu nakazowym (art. 19 ust. 2 pkt 1 UKSC)"),
        "epu": (Decimal("0.25"), "1/4 opłaty — pozew w EPU (art. 19 ust. 2 pkt 2 UKSC)"),
        "zarzuty_nakazowy": (Decimal("0.75"), "3/4 opłaty — zarzuty od nakazu zapłaty (art. 19 ust. 4 UKSC)"),
        "sprzeciw_zaoczny": (Decimal("0.50"), "1/2 opłaty — sprzeciw od wyroku zaocznego (art. 19 ust. 1 UKSC)"),
        "zazalenie": (Decimal("0.20"), "1/5 opłaty — zażalenie (art. 19 ust. 3 pkt 2 UKSC)"),
        "sprzeciw_upominawczy": (Decimal("0"), "0 zł — sprzeciw od nakazu zapłaty w postępowaniu upominawczym / EPU"),
    }
    mult, tryb_opis = multipliers[args.tryb]
    if mult == Decimal("0"):
        final_fee = 0
    else:
        calc = int(math.ceil(base_fee * mult))
        final_fee = max(30, min(calc, 200000))

    return {
        "wps_podany": str(wps_raw),
        "wps_zaokraglony_art21_kpc": wps,
        "oplata_podstawowa_pelna_pln": int(base_fee),
        "podstawa_skali": rule,
        "tryb": args.tryb,
        "opis_trybu": tryb_opis,
        "oplata_nalezna_pln": final_fee,
    }


def add_years_clamped(d: dt.date, years: int) -> dt.date:
    y = d.year + years
    m = d.month
    day = min(d.day, calendar.monthrange(y, m)[1])
    return dt.date(y, m, day)


def cmd_przedawnienie(args: argparse.Namespace) -> dict[str, Any]:
    due = dt.date.fromisoformat(args.wymagalnosc)
    check_on = dt.date.fromisoformat(args.na_dzien) if args.na_dzien else dt.date.today()
    reforma_2018 = dt.date(2018, 7, 9)

    years_map = {
        "ogolny_6": (6, True, "art. 118 KC — termin ogólny 6 lat (koniec roku kalendarzowego)"),
        "gospodarczy_3": (3, True, "art. 118 KC — działalność gospodarcza / świadczenia okresowe 3 lata (koniec roku kalendarzowego)"),
        "sprzedaz_b2b_2": (2, True, "art. 554 KC — roszczenia z tytułu sprzedaży w zakresie działalności przedsiębiorstwa 2 lata (koniec roku kalendarzowego)"),
        "dzielo_2": (2, True, "art. 646 KC — roszczenia wynikające z umowy o dzieło 2 lata od oddania dzieła (koniec roku kalendarzowego)"),
        "praca_3": (3, False, "art. 291 § 1 KP — roszczenia ze stosunku pracy 3 lata (UWAGA: art. 118 KC o końcu roku nie stosuje się do KP!)"),
        "przewoz_1": (1, False, "art. 778 KC — roszczenia z umowy przewozu 1 rok (termin < 2 lat, bez wydłużenia do końca roku)"),
        "najem_1": (1, False, "art. 677 KC — roszczenia szczególne z najmu 1 rok od zwrotu rzeczy (termin < 2 lat)"),
    }
    years, eoy_rule, basis = years_map[args.typ]

    raw_end = add_years_clamped(due, years)
    expiry = dt.date(raw_end.year, 12, 31) if eoy_rule else raw_end
    notes: list[str] = []

    if args.typ == "ogolny_6" and due < reforma_2018:
        old_10 = add_years_clamped(due, 10)
        from_reform = dt.date(2024, 12, 31)  # 6 lat od 09.07.2018 r. na koniec roku (lub stary 10-letni jeśli wcześniejszy)
        expiry = min(old_10, from_reform)
        notes.append(
            f"Roszczenie wymagalne przed 09.07.2018 r. (art. 5 ustawy nowelizującej Dz.U. 2018 poz. 1104): "
            f"porównano dawny termin 10-letni ({old_10.isoformat()}) z nowym 6-letnim liczonym od wejścia w życie nowelizacji ({from_reform.isoformat()})."
        )

    if args.konsument:
        notes.append("Dłużnik jest konsumentem: sąd bada upływ przedawnienia Z URZĘDU (art. 117 § 2¹ KC).")
    else:
        notes.append("Obrót B2B / C2C: sąd uwzględnia przedawnienie wyłącznie NA ZARZUT dłużnika (art. 117 § 2 KC).")

    return {
        "typ_roszczenia": args.typ,
        "podstawa_prawna": basis,
        "data_wymagalnosci": due.isoformat(),
        "koniec_roku_kalendarzowego": eoy_rule,
        "data_uplywu_przedawnienia": expiry.isoformat(),
        "sprawdzono_na_dzien": check_on.isoformat(),
        "czy_przedawnione": check_on > expiry,
        "uwagi": notes,
    }


def cmd_termin(args: argparse.Namespace) -> dict[str, Any]:
    start = dt.date.fromisoformat(args.zdarzenie)
    n = args.ilosc
    if args.jednostka == "dni":
        raw_end = start + dt.timedelta(days=n)
    elif args.jednostka == "tygodnie":
        raw_end = start + dt.timedelta(weeks=n)
    elif args.jednostka == "miesiace":
        month = start.month - 1 + n
        year = start.year + month // 12
        month = month % 12 + 1
        day = min(start.day, calendar.monthrange(year, month)[1])
        raw_end = dt.date(year, month, day)
    else:
        raw_end = add_years_clamped(start, n)

    shifted = raw_end
    shifted_reasons: list[str] = []
    while is_day_off(shifted):
        if shifted.weekday() == 5:
            shifted_reasons.append(f"{shifted.isoformat()} (sobota)")
        elif shifted.weekday() == 6:
            shifted_reasons.append(f"{shifted.isoformat()} (niedziela)")
        else:
            shifted_reasons.append(f"{shifted.isoformat()} (dzień ustawowo wolny od pracy)")
        shifted += dt.timedelta(days=1)

    regime_basis = {
        "kc_kpc": "art. 111–115 KC w zw. z art. 165 § 1 KPC",
        "kpa": "art. 57 § 1–4 KPA",
        "podatkowy": "art. 12 § 1–5 Ordynacji podatkowej",
    }[args.rezim]

    return {
        "data_zdarzenia": start.isoformat(),
        "termin": f"{n} {args.jednostka}",
        "rezim": args.rezim,
        "podstawa_prawna": regime_basis,
        "koniec_nominalny": raw_end.isoformat(),
        "przesuniety_przez_dni_wolne": shifted_reasons,
        "ostatni_dzien_terminu": shifted.isoformat(),
    }


def validate_nip(v: str) -> dict[str, Any]:
    digits = re.sub(r"\D", "", v)
    if len(digits) != 10:
        return {"typ": "NIP", "wartosc": v, "poprawny": False, "powod": "Wymagane 10 cyfr"}
    weights = [6, 5, 7, 2, 3, 4, 5, 6, 7]
    chk = sum(int(digits[i]) * weights[i] for i in range(9)) % 11
    ok = chk == int(digits[9]) and digits != "0000000000"
    return {"typ": "NIP", "wartosc": digits, "poprawny": ok}


def validate_regon(v: str) -> dict[str, Any]:
    digits = re.sub(r"\D", "", v)
    if len(digits) == 9:
        w = [8, 9, 2, 3, 4, 5, 6, 7]
        chk = sum(int(digits[i]) * w[i] for i in range(8)) % 11
        if chk == 10:
            chk = 0
        return {"typ": "REGON-9", "wartosc": digits, "poprawny": chk == int(digits[8])}
    if len(digits) == 14:
        w = [2, 4, 8, 5, 0, 9, 7, 3, 6, 1, 2, 4, 8]
        chk = sum(int(digits[i]) * w[i] for i in range(13)) % 11
        if chk == 10:
            chk = 0
        return {"typ": "REGON-14", "wartosc": digits, "poprawny": chk == int(digits[13])}
    return {"typ": "REGON", "wartosc": v, "poprawny": False, "powod": "Wymagane 9 lub 14 cyfr"}


def validate_pesel(v: str) -> dict[str, Any]:
    digits = re.sub(r"\D", "", v)
    if len(digits) != 11:
        return {"typ": "PESEL", "wartosc": v, "poprawny": False, "powod": "Wymagane 11 cyfr"}
    w = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]
    chk = (10 - (sum(int(digits[i]) * w[i] for i in range(10)) % 10)) % 10
    ok = chk == int(digits[10])
    out: dict[str, Any] = {"typ": "PESEL", "wartosc": digits, "poprawny": ok}
    if ok:
        yy, mm, dd = int(digits[0:2]), int(digits[2:4]), int(digits[4:6])
        if 1 <= mm <= 12:
            year, month = 1900 + yy, mm
        elif 21 <= mm <= 32:
            year, month = 2000 + yy, mm - 20
        elif 41 <= mm <= 52:
            year, month = 2100 + yy, mm - 40
        elif 81 <= mm <= 92:
            year, month = 1800 + yy, mm - 80
        else:
            year, month = 0, 0
        try:
            out["data_urodzenia"] = dt.date(year, month, dd).isoformat()
            out["plec"] = "M" if int(digits[9]) % 2 == 1 else "K"
        except ValueError:
            out["poprawny"] = False
            out["powod"] = "Nieprawidłowa zakodowana data urodzenia"
    return out


def validate_iban(v: str) -> dict[str, Any]:
    raw = re.sub(r"\s+", "", v).upper()
    if re.fullmatch(r"\d{26}", raw):
        raw = "PL" + raw
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{10,30}", raw):
        return {"typ": "IBAN/NRB", "wartosc": v, "poprawny": False}
    rearranged = raw[4:] + raw[:4]
    numeric = "".join(str(ord(c) - 55) if c.isalpha() else c for c in rearranged)
    return {"typ": "IBAN/NRB", "wartosc": raw, "poprawny": int(numeric) % 97 == 1}


def cmd_waliduj(args: argparse.Namespace) -> dict[str, Any]:
    val = args.wartosc.strip()
    if "/" in val:
        try:
            from pyekw import KWUtils
            utils = KWUtils()
            results = list(utils.validate_multiple_kw_numbers([val], check_court=True, auto_pad=True).values())
            res = dict(results[0]) if results else {"wartosc": val, "is_valid": False}
            out: dict[str, Any] = {
                "typ": "KW",
                "wartosc": val,
                "znormalizowany": res.get("normalized"),
                "poprawny": res.get("is_valid", False),
                "blad": res.get("error"),
                "wydzial_kod": res.get("court_code"),
                "wydzial_nazwa": res.get("court_name"),
            }
            if not out["poprawny"]:
                out["podpowiedz_poprawnego_numeru"] = utils.suggest_corrections(res.get("normalized", val), check_court=True)
            return out
        except Exception as e:
            return {"typ": "KW", "wartosc": val, "poprawny": False, "powod": str(e)}

    digits = re.sub(r"\D", "", val)
    if args.typ == "nip" or (args.typ == "auto" and len(digits) == 10):
        return validate_nip(val)
    if args.typ == "pesel" or (args.typ == "auto" and len(digits) == 11):
        return validate_pesel(val)
    if args.typ == "regon" or (args.typ == "auto" and len(digits) in (9, 14)):
        return validate_regon(val)
    if args.typ == "iban" or (args.typ == "auto" and (len(digits) == 26 or val.upper().startswith("PL"))):
        return validate_iban(val)
    return {"wartosc": val, "poprawny": False, "powod": "Nie rozpoznano formatu (użyj --typ nip|pesel|regon|iban|kw)"}


def cmd_koszty_zastepstwa(args: argparse.Namespace) -> dict[str, Any]:
    """Stawki minimalne radców prawnych / adwokatów wg rozporządzeń MS z 22.10.2015 r. (§ 2, § 3, § 10)."""
    wps = Decimal(str(args.wps))
    if wps <= 500:
        base, prog = 90, "do 500 zł (§ 2 pkt 1)"
        nak_base = 60
    elif wps <= 1500:
        base, prog = 270, "powyżej 500 zł do 1 500 zł (§ 2 pkt 2)"
        nak_base = 180
    elif wps <= 5000:
        base, prog = 900, "powyżej 1 500 zł do 5 000 zł (§ 2 pkt 3)"
        nak_base = 600
    elif wps <= 10000:
        base, prog = 1800, "powyżej 5 000 zł do 10 000 zł (§ 2 pkt 4)"
        nak_base = 1200
    elif wps <= 50000:
        base, prog = 3600, "powyżej 10 000 zł do 50 000 zł (§ 2 pkt 5)"
        nak_base = 2400
    elif wps <= 200000:
        base, prog = 5400, "powyżej 50 000 zł do 200 000 zł (§ 2 pkt 6)"
        nak_base = 3600
    elif wps <= 2000000:
        base, prog = 10800, "powyżej 200 000 zł do 2 000 000 zł (§ 2 pkt 7)"
        nak_base = 7200
    elif wps <= 5000000:
        base, prog = 15000, "powyżej 2 000 000 zł do 5 000 000 zł (§ 2 pkt 8)"
        nak_base = 7200
    else:
        base, prog = 25000, "powyżej 5 000 000 zł (§ 2 pkt 9)"
        nak_base = 7200

    etap = args.etap
    nowy = bool(args.nowy_pelnomocnik)
    if etap == "pierwsza_instancja":
        kwota = base
        opis = f"I instancja — 100% stawki minimalnej ({prog})"
    elif etap == "nakazowe_upominawcze_epu":
        kwota = nak_base
        opis = "Postępowanie upominawcze / nakazowe / EPU (§ 3 ust. 1)"
    elif etap == "apelacja_so":
        kwota = max(120, int(base * (0.75 if nowy else 0.50)))
        opis = f"Apelacja w Sądzie Okręgowym — {'75%' if nowy else '50%'} stawki (§ 10 ust. 1 pkt 1)"
    elif etap == "apelacja_sa":
        kwota = max(240, int(base * (1.00 if nowy else 0.75)))
        opis = f"Apelacja w Sądzie Apelacyjnym — {'100%' if nowy else '75%'} stawki (§ 10 ust. 1 pkt 2)"
    elif etap == "zazalenie_so":
        kwota = max(120, int(base * (0.50 if nowy else 0.25)))
        opis = f"Zażalenie w Sądzie Okręgowym — {'50%' if nowy else '25%'} stawki (§ 10 ust. 2 pkt 1)"
    elif etap == "zazalenie_sa":
        kwota = max(240, int(base * (0.75 if nowy else 0.50)))
        opis = f"Zażalenie w Sądzie Apelacyjnym / SN — {'75%' if nowy else '50%'} stawki (§ 10 ust. 2 pkt 2)"
    else:  # skarga_kasacyjna
        kwota = max(240, int(base * (0.75 if nowy else 0.50)))
        opis = f"Skarga kasacyjna (sporządzenie i wniesienie) — {'75%' if nowy else '50%'} stawki (§ 10 ust. 4 pkt 2)"

    oplata_skarbowa = 17 if args.z_oplata_skarbowa else 0
    return {
        "wps_pln": str(wps),
        "stawka_bazowa_par2_pln": base,
        "etap": etap,
        "nowy_pelnomocnik": nowy,
        "opis": opis,
        "stawka_minimalna_pln": kwota,
        "oplata_skarbowa_pelnomocnictwo_pln": oplata_skarbowa,
        "razem_pln": kwota + oplata_skarbowa,
        "podstawa_prawna": "Rozporządzenie MS z 22.10.2015 r. w sprawie opłat za czynności radców prawnych / adwokackie",
    }


def cmd_schengen(args: argparse.Namespace) -> dict[str, Any]:
    """Deterministyczny kalkulator pobytu 90/180 dni w strefie Schengen (zaadaptowany z denis-solodov/migrant-pl, MIT)."""
    check_date = dt.date.fromisoformat(args.na_dzien)
    stays: list[tuple[dt.date, dt.date]] = []
    for raw in args.pobyt:
        a_s, b_s = raw.split(":", 1)
        a, b = dt.date.fromisoformat(a_s.strip()), dt.date.fromisoformat(b_s.strip())
        if a > b:
            return {"error": f"Nieprawidłowy przedział dat (początek > koniec): {raw}"}
        stays.append((a, b))

    merged: list[tuple[dt.date, dt.date]] = []
    for a, b in sorted(stays):
        if merged and (a - merged[-1][1]).days <= 1:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))

    window_start = check_date - dt.timedelta(days=179)
    clipped = [(max(a, window_start), min(b, check_date)) for a, b in merged if a <= check_date and b >= window_start]
    used = sum((b - a).days + 1 for a, b in clipped)
    return {
        "okno_180_dni_od": window_start.isoformat(),
        "okno_180_dni_do": check_date.isoformat(),
        "wykorzystane_dni": used,
        "pozostale_dni_w_oknie": max(0, 90 - used),
        "przekroczenie_dni": max(0, used - 90),
        "w_limicie_90_180": used <= 90,
        "podstawa_prawna": "Art. 6 ust. 1 Kodeksu granicznego Schengen (Rozporządzenie (UE) 2016/399)",
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Deterministyczne kalkulatory prawnicze i walidatory rejestrów PL")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_ods = sub.add_parser("odsetki", help="Oblicz odsetki ustawowe / za opóźnienie / w transakcjach handlowych B2B")
    p_ods.add_argument("--kwota", type=str, required=True, help="Kwota główna w PLN (np. 10000.00)")
    p_ods.add_argument("--wymagalnosc", type=str, required=True, help="Data wymagalności RRRR-MM-DD")
    p_ods.add_argument("--do-dnia", type=str, required=True, help="Data zapłaty / obliczenia RRRR-MM-DD")
    p_ods.add_argument("--rezim", choices=["opoznienie_481", "ustawowe_359", "handlowe_b2b"], default="opoznienie_481")
    p_ods.add_argument("--maksymalne", action="store_true", help="Wylicz odsetki maksymalne (2x stawka ustawowa)")
    p_ods.add_argument("--stopa-ref", type=str, default=None, help="Opcjonalne ręczne nadpisanie stopy referencyjnej NBP")

    p_opl = sub.add_parser("oplata-sadowa", help="Oblicz opłatę sądową wg UKSC")
    p_opl.add_argument("--wps", type=str, required=True, help="Wartość przedmiotu sporu w PLN")
    p_opl.add_argument(
        "--tryb",
        choices=["zwykly", "nakazowy", "epu", "zarzuty_nakazowy", "sprzeciw_zaoczny", "zazalenie", "sprzeciw_upominawczy"],
        default="zwykly",
    )

    p_prz = sub.add_parser("przedawnienie", help="Oblicz termin przedawnienia roszczenia (art. 118 KC i szczególne)")
    p_prz.add_argument("--wymagalnosc", type=str, required=True, help="Data wymagalności RRRR-MM-DD")
    p_prz.add_argument(
        "--typ",
        choices=["ogolny_6", "gospodarczy_3", "sprzedaz_b2b_2", "dzielo_2", "praca_3", "przewoz_1", "najem_1"],
        default="ogolny_6",
    )
    p_prz.add_argument("--konsument", action="store_true", help="Czy dłużnik jest konsumentem (art. 117 § 2¹ KC)")
    p_prz.add_argument("--na-dzien", type=str, default=None, help="Data weryfikacji RRRR-MM-DD (domyślnie dziś)")

    p_ter = sub.add_parser("termin", help="Oblicz koniec terminu ustawowego / procesowego (KC/KPC, KPA, OP)")
    p_ter.add_argument("--zdarzenie", type=str, required=True, help="Data doręczenia / zdarzenia RRRR-MM-DD")
    p_ter.add_argument("--ilosc", type=int, required=True, help="Liczba dni/tygodni/miesięcy/lat")
    p_ter.add_argument("--jednostka", choices=["dni", "tygodnie", "miesiace", "lata"], default="dni")
    p_ter.add_argument("--rezim", choices=["kc_kpc", "kpa", "podatkowy"], default="kc_kpc")

    p_wal = sub.add_parser("waliduj", help="Waliduj NIP, REGON, PESEL, IBAN/NRB lub numer Księgi Wieczystej")
    p_wal.add_argument("wartosc", type=str, help="Numer do walidacji")
    p_wal.add_argument("--typ", choices=["auto", "nip", "pesel", "regon", "iban", "kw"], default="auto")

    p_kzp = sub.add_parser("koszty-zastepstwa", help="Oblicz minimalne koszty zastępstwa procesowego (radca prawny / adwokat)")
    p_kzp.add_argument("--wps", type=str, required=True, help="Wartość przedmiotu sporu / zaskarżenia w PLN")
    p_kzp.add_argument(
        "--etap",
        choices=[
            "pierwsza_instancja",
            "nakazowe_upominawcze_epu",
            "apelacja_so",
            "apelacja_sa",
            "zazalenie_so",
            "zazalenie_sa",
            "skarga_kasacyjna",
        ],
        default="pierwsza_instancja",
    )
    p_kzp.add_argument("--nowy-pelnomocnik", action="store_true", help="Czy w II instancji / SN występuje nowy pełnomocnik")
    p_kzp.add_argument("--z-oplata-skarbowa", action="store_true", help="Dolicz 17 zł opłaty skarbowej od pełnomocnictwa")

    p_sch = sub.add_parser("schengen", help="Oblicz liczbę dni pobytu w strefie Schengen w kroczącym oknie 90/180 dni")
    p_sch.add_argument("--na-dzien", type=str, required=True, help="Data kontroli RRRR-MM-DD")
    p_sch.add_argument("--pobyt", action="append", default=[], help="Przedział pobytu RRRR-MM-DD:RRRR-MM-DD (można podać wielokrotnie)")

    args = p.parse_args()
    dispatch = {
        "odsetki": cmd_odsetki,
        "oplata-sadowa": cmd_oplata_sadowa,
        "przedawnienie": cmd_przedawnienie,
        "termin": cmd_termin,
        "waliduj": cmd_waliduj,
        "koszty-zastepstwa": cmd_koszty_zastepstwa,
        "schengen": cmd_schengen,
    }
    res = dispatch[args.cmd](args)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
