#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = [
#   "mcp>=2.2,<3",
#   "httpx[http2]>=0.28,<1",
#   "pydantic>=2.13,<3",
#   "pypdf>=6.19,<7",
#   "python-docx>=1.2,<2",
#   "platformdirs>=4",
#   "uvicorn>=0.30",
#   "starlette>=0.40",
# ]
# ///
"""Zunifikowany serwer MCP i REST/OpenAPI: Polski Prawnik AI (polski-prawnik-ai-mcp).

Obsługuje trzy tryby pracy (uniwersalny dla Antigravity, Claude i ChatGPT):
1. Transport STDIO (domyślny):
   - Antigravity (`mcp_config.json`)
   - Claude Code (`.mcp.json`) i Claude Desktop (`claude_desktop_config.json`)
   - OpenAI Codex CLI (`config.toml`)
2. Transport Streamable HTTP (`/mcp`) — flaga `--http` lub zmienna `PORT`:
   - ChatGPT Web / Desktop / Enterprise MCP Connector
   - Claude.ai Custom Connector (zdalny serwer MCP)
3. Interfejs REST + OpenAPI 3.1 (`/api/*` oraz `/openapi.json`) w trybie `--http`:
   - ChatGPT Custom GPT Actions (bezpośredni import schematu OpenAPI)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

from krs_verify import core as krs_core
from legal_cite import core as lc_core
from legal_cite import na_dzien as lc_na_dzien
from prawnik_mcp import service as pm_service
from prawnik_mcp.mcp_server.server import build_server as build_prawnik_server
from prawnik_mcp.store import Store
from pyekw import CourtRegistry, KWUtils
from stillaw import pl as stillaw_pl

# Dodaj ścieżkę do kalkulatorów prawniczych, by udostępnić je także przez MCP i REST/OpenAPI dla ChatGPT
KALK_DIR = Path(__file__).resolve().parents[1] / "skills" / "kalkulatory-i-rejestry" / "scripts"
if str(KALK_DIR) not in sys.path:
    sys.path.insert(0, str(KALK_DIR))
import kalkulatory_prawne as kp  # noqa: E402


def get_store() -> Store:
    default_data = Path(__file__).resolve().parents[3] / ".prawnik-data"
    data_dir = Path(os.environ.get("PRAWNIK_MCP_DATA", str(default_data)))
    return Store(data_dir)


def create_unified_server(store: Store | None = None):
    store = store or get_store()
    mcp = build_prawnik_server(store)

    @mcp.tool(
        description=(
            "Dokładne brzmienie cytowanego przepisu z OFICJALNEGO źródła "
            "(api.sejm.gov.pl dla PL, EUR-Lex/CELLAR dla UE) — zwraca tylko ten artykuł "
            "z NAJNOWSZEGO tekstu jednolitego lub na wskazany dzień (na_dzien='RRRR-MM-DD'). "
            "Obsługuje także teksty jednolite opublikowane wyłącznie w PDF (przez eli2md). "
            "Przykłady: 'art. 471 KC', 'art. 385¹ KC', 'art. 28 ust. 3 RODO', 'art. 5 Dz.U. 2024 poz. 1061'."
        )
    )
    async def verify_article(citation: str, na_dzien: str | None = None) -> str:
        try:
            if na_dzien:
                return await lc_na_dzien.verify_article_na_dzien(citation, na_dzien)
            return await lc_core.verify_article(citation)
        except Exception as e:
            return f"❌ Błąd weryfikacji przepisu ({type(e).__name__}): {e}"

    @mcp.tool(
        description="Lista obsługiwanych skrótów aktów prawnych (PL + UE) dla narzędzia verify_article."
    )
    def list_acts() -> str:
        return lc_core.list_acts()

    @mcp.tool(
        description=(
            "Weryfikuje podmiot gospodarczy w KRS (api-krs.ms.gov.pl) na podstawie numeru KRS. "
            "Zwraca pełną nazwę, formę prawną, KRS/NIP/REGON, adres, organ i sposób reprezentacji, "
            "skład zarządu, kapitał zakładowy i status."
        )
    )
    async def verify_entity_krs(krs_number: str) -> str:
        try:
            return await krs_core.verify_entity(krs_number)
        except Exception as e:
            return f"❌ Błąd weryfikacji KRS ({type(e).__name__}): {e}"

    @mcp.tool(
        description=(
            "Weryfikuje podmiot na podstawie numeru NIP (Biała Lista VAT MF -> KRS API). "
            "Zwraca dane rejestrowe KRS, status VAT oraz rachunki bankowe i pełne nazwiska reprezentantów."
        )
    )
    async def verify_entity_by_nip(nip: str) -> str:
        try:
            return await krs_core.verify_entity_by_nip(nip)
        except Exception as e:
            return f"❌ Błąd weryfikacji NIP ({type(e).__name__}): {e}"

    @mcp.tool(
        description="Weryfikuje podmiot na podstawie numeru REGON (Biała Lista VAT MF -> KRS API)."
    )
    async def verify_entity_by_regon(regon: str) -> str:
        try:
            return await krs_core.verify_entity_by_regon(regon)
        except Exception as e:
            return f"❌ Błąd weryfikacji REGON ({type(e).__name__}): {e}"

    @mcp.tool(
        description=(
            "Deterministycznie sprawdza, czy polski akt prawny (np. 'Dz.U. 2024 poz. 1251', 'DU/1964/93' "
            "lub tytuł ustawy) nadal obowiązuje na dzień `as_of` (RRRR-MM-DD, domyślnie dziś). "
            "Rozróżnia stany: current | superseded | vacatio_legis | undetermined, parsując przepisy "
            "końcowe ustaw zmieniających."
        )
    )
    def stillaw_check(reference: str, as_of: str | None = None) -> dict[str, Any]:
        try:
            return stillaw_pl.check(reference, as_of)
        except Exception as e:
            return {"status": "error", "error": f"{type(e).__name__}: {e}"}

    @mcp.tool(
        description=(
            "Waliduje polski numer Księgi Wieczystej (format XXXX/NNNNNNNN/C, np. 'WA1M/00123456/3'). "
            "Sprawdza kod wydziału sądu rejonowego (ponad 350 sądów), cyfrę kontrolną wagową, "
            "a przy literówce podaje poprawną cyfrę kontrolną."
        )
    )
    def validate_kw(kw_number: str) -> dict[str, Any]:
        utils = KWUtils()
        results = list(utils.validate_multiple_kw_numbers([kw_number], check_court=True, auto_pad=True).values())
        res = dict(results[0]) if results else {"input": kw_number, "is_valid": False}
        info = utils.get_kw_info(kw_number, auto_pad=True)
        if info:
            res["info"] = info if isinstance(info, dict) else getattr(info, "__dict__", str(info))
        if not res.get("is_valid"):
            res["suggestions"] = utils.suggest_corrections(res.get("normalized", kw_number), check_court=True)
        return res

    @mcp.tool(
        description="Wyszukuje i wyodrębnia wszystkie numery Ksiąg Wieczystych z przekazanego tekstu oraz je waliduje."
    )
    def extract_kw_from_text(text: str) -> list[dict[str, Any]]:
        utils = KWUtils()
        found = utils.extract_kw_numbers(text, validate=False)
        return [validate_kw(str(item)) for item in found]

    @mcp.tool(
        description="Wyszukuje kod wydziału Ksiąg Wieczystych sądu rejonowego po nazwie miasta lub kodu (np. 'Warszawa', 'WA1M', 'Kraków')."
    )
    def search_kw_courts(query: str) -> list[dict[str, Any]]:
        reg = CourtRegistry()
        courts = reg.search_courts(query)
        return [c if isinstance(c, dict) else {"court": str(c)} for c in list(courts)[:25]]

    @mcp.tool(
        description=(
            "Deterministyczny kalkulator odsetek ustawowych (art. 359 KC: ustawowe_359), "
            "odsetek ustawowych za opóźnienie (art. 481 KC: opoznienie_481) oraz odsetek "
            "w transakcjach handlowych B2B (ustawa z 08.03.2013 r.: handlowe_b2b + rekompensata 40/70/100 EUR wg NBP)."
        )
    )
    def calculate_interest(
        kwota: float,
        wymagalnosc: str,
        do_dnia: str,
        rezim: str = "opoznienie_481",
        maksymalne: bool = False,
    ) -> dict[str, Any]:
        ns = argparse.Namespace(
            kwota=str(kwota),
            wymagalnosc=wymagalnosc,
            do_dnia=do_dnia,
            rezim=rezim,
            maksymalne=maksymalne,
            stopa_ref=None,
        )
        return kp.cmd_odsetki(ns)

    @mcp.tool(
        description=(
            "Deterministyczny kalkulator opłaty sądowej wg art. 13 i 19 UKSC. "
            "Tryby: zwykly, nakazowy (1/4), epu (1/4), zarzuty_nakazowy (3/4), sprzeciw_zaoczny (1/2), zazalenie (1/5), sprzeciw_upominawczy (0 zł)."
        )
    )
    def calculate_court_fee(wps: float, tryb: str = "zwykly") -> dict[str, Any]:
        ns = argparse.Namespace(wps=str(wps), tryb=tryb)
        return kp.cmd_oplata_sadowa(ns)

    @mcp.tool(
        description=(
            "Deterministyczny kalkulator przedawnienia roszczeń (art. 118 KC, koniec roku kalendarzowego, reforma 2018). "
            "Typy: ogolny_6, gospodarczy_3, sprzedaz_b2b_2, dzielo_2, praca_3, przewoz_1, najem_1."
        )
    )
    def calculate_limitation_period(
        wymagalnosc: str,
        typ: str = "ogolny_6",
        konsument: bool = False,
        na_dzien: str | None = None,
    ) -> dict[str, Any]:
        ns = argparse.Namespace(wymagalnosc=wymagalnosc, typ=typ, konsument=konsument, na_dzien=na_dzien)
        return kp.cmd_przedawnienie(ns)

    @mcp.tool(
        description=(
            "Deterministyczny kalkulator minimalnych kosztów zastępstwa procesowego (radca prawny / adwokat) "
            "wg rozporządzeń MS z 22.10.2015 r. Etapy: pierwsza_instancja, nakazowe_upominawcze_epu, "
            "apelacja_so, apelacja_sa, zazalenie_so, zazalenie_sa, skarga_kasacyjna."
        )
    )
    def calculate_attorney_fees(
        wps: float,
        etap: str = "pierwsza_instancja",
        nowy_pelnomocnik: bool = False,
        z_oplata_skarbowa: bool = True,
    ) -> dict[str, Any]:
        ns = argparse.Namespace(
            wps=str(wps),
            etap=etap,
            nowy_pelnomocnik=nowy_pelnomocnik,
            z_oplata_skarbowa=z_oplata_skarbowa,
        )
        return kp.cmd_koszty_zastepstwa(ns)

    @mcp.tool(
        description=(
            "Deterministyczny kalkulator pobytu w strefie Schengen w kroczącym oknie 90/180 dni "
            "(art. 6 ust. 1 Kodeksu granicznego Schengen). `pobyty` to lista przedziałów 'RRRR-MM-DD:RRRR-MM-DD'."
        )
    )
    def calculate_schengen_90_180(na_dzien: str, pobyty: list[str]) -> dict[str, Any]:
        ns = argparse.Namespace(na_dzien=na_dzien, pobyt=pobyty)
        return kp.cmd_schengen(ns)

    return mcp


def build_openapi_spec(server_url: str = "http://localhost:8080") -> dict[str, Any]:
    """Generuje specyfikację OpenAPI 3.1.0 dla ChatGPT Custom GPT Actions."""
    return {
        "openapi": "3.1.0",
        "info": {
            "title": "Polski Prawnik AI — LegalTech PL/UE API (ChatGPT Actions & MCP)",
            "version": "1.0.0",
            "description": (
                "Oficjalne API dla ChatGPT Custom GPT Actions oraz integracji zewnętrznych. "
                "Zapewnia weryfikację przepisów PL/UE (ELI Sejmu, EUR-Lex), orzecznictwa (SAOS, SN, TK, NSA/WSA, KIO, UODO, EUREKA), "
                "weryfikację podmiotów (KRS, Biała Lista VAT, VIES), walidację Ksiąg Wieczystych oraz deterministyczne kalkulatory prawnicze."
            ),
        },
        "servers": [{"url": server_url}],
        "paths": {
            "/api/verify-article": {
                "post": {
                    "operationId": "verifyArticle",
                    "summary": "Pobierz i zweryfikuj dosłowne brzmienie przepisu prawa polskiego (ELI) lub unijnego (EUR-Lex)",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["citation"],
                                    "properties": {
                                        "citation": {"type": "string", "description": "Np. 'art. 483 § 1 KC', 'art. 28 ust. 3 RODO'"},
                                        "na_dzien": {"type": "string", "description": "Opcjonalna data stanu prawnego RRRR-MM-DD"},
                                    },
                                }
                            }
                        },
                    },
                    "responses": {"200": {"description": "Brzmienie przepisu ze źródła urzędowego"}},
                }
            },
            "/api/search-legal": {
                "post": {
                    "operationId": "searchLegal",
                    "summary": "Wyszukaj ustawy (ELI), akty UE (EUR-Lex) oraz orzeczenia (SAOS, SN, TK, NSA/WSA, KIO, UODO, EUREKA)",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["query"],
                                    "properties": {
                                        "query": {"type": "string"},
                                        "kinds": {"type": "array", "items": {"type": "string"}},
                                        "limit": {"type": "integer", "default": 5},
                                        "live": {"type": "boolean", "default": True},
                                    },
                                }
                            }
                        },
                    },
                    "responses": {"200": {"description": "Lista znalezionych aktów i orzeczeń"}},
                }
            },
            "/api/lookup-entity": {
                "post": {
                    "operationId": "lookupEntity",
                    "summary": "Zweryfikuj podmiot w KRS, Białej Liście Podatników VAT oraz VIES po NIP, REGON lub KRS",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["identifier"],
                                    "properties": {
                                        "identifier": {"type": "string", "description": "NIP, REGON, KRS lub EU VAT"},
                                        "date": {"type": "string", "description": "Data weryfikacji VAT RRRR-MM-DD"},
                                        "bank_account": {"type": "string", "description": "Opcjonalny numer rachunku NRB/IBAN"},
                                    },
                                }
                            }
                        },
                    },
                    "responses": {"200": {"description": "Dane rejestrowe KRS i status VAT"}},
                }
            },
            "/api/kalkulator/odsetki": {
                "post": {
                    "operationId": "calculateInterest",
                    "summary": "Oblicz odsetki ustawowe (art. 359 KC), za opóźnienie (art. 481 KC) lub w transakcjach handlowych B2B (+ 40/70/100 EUR)",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["kwota", "wymagalnosc", "do_dnia"],
                                    "properties": {
                                        "kwota": {"type": "number"},
                                        "wymagalnosc": {"type": "string", "description": "RRRR-MM-DD"},
                                        "do_dnia": {"type": "string", "description": "RRRR-MM-DD"},
                                        "rezim": {"type": "string", "enum": ["opoznienie_481", "ustawowe_359", "handlowe_b2b"], "default": "opoznienie_481"},
                                        "maksymalne": {"type": "boolean", "default": False},
                                    },
                                }
                            }
                        },
                    },
                    "responses": {"200": {"description": "Szczegółowe wyliczenie odsetek i rekompensaty B2B"}},
                }
            },
            "/api/kalkulator/oplata-sadowa": {
                "post": {
                    "operationId": "calculateCourtFee",
                    "summary": "Oblicz opłatę sądową wg art. 13 i 19 UKSC",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["wps"],
                                    "properties": {
                                        "wps": {"type": "number"},
                                        "tryb": {
                                            "type": "string",
                                            "enum": ["zwykly", "nakazowy", "epu", "zarzuty_nakazowy", "sprzeciw_zaoczny", "zazalenie", "sprzeciw_upominawczy"],
                                            "default": "zwykly",
                                        },
                                    },
                                }
                            }
                        },
                    },
                    "responses": {"200": {"description": "Wyliczona opłata sądowa"}},
                }
            },
            "/api/kalkulator/przedawnienie": {
                "post": {
                    "operationId": "calculateLimitationPeriod",
                    "summary": "Oblicz datę przedawnienia roszczenia (art. 118 KC, koniec roku kalendarzowego, reforma 2018)",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["wymagalnosc"],
                                    "properties": {
                                        "wymagalnosc": {"type": "string", "description": "RRRR-MM-DD"},
                                        "typ": {
                                            "type": "string",
                                            "enum": ["ogolny_6", "gospodarczy_3", "sprzedaz_b2b_2", "dzielo_2", "praca_3", "przewoz_1", "najem_1"],
                                            "default": "ogolny_6",
                                        },
                                        "konsument": {"type": "boolean", "default": False},
                                    },
                                }
                            }
                        },
                    },
                    "responses": {"200": {"description": "Data upływu przedawnienia"}},
                }
            },
        },
    }


def run_http_server(host: str, port: int) -> None:
    """Uruchamia serwer hybrydowy: Streamable HTTP MCP (`/mcp`) + REST/OpenAPI (`/api/*`, `/openapi.json`) dla ChatGPT i Claude."""
    import uvicorn
    from starlette.applications import Starlette
    from starlette.requests import Request
    from starlette.responses import JSONResponse
    from starlette.routing import Mount, Route

    store = get_store()
    mcp_srv = create_unified_server(store)

    async def openapi_endpoint(request: Request) -> JSONResponse:
        base = f"{request.url.scheme}://{request.url.netloc}"
        return JSONResponse(build_openapi_spec(base))

    async def api_verify_article(request: Request) -> JSONResponse:
        body = await request.json()
        citation = body.get("citation", "")
        na_dzien = body.get("na_dzien")
        if na_dzien:
            res = await lc_na_dzien.verify_article_na_dzien(citation, na_dzien)
        else:
            res = await lc_core.verify_article(citation)
        return JSONResponse({"citation": citation, "na_dzien": na_dzien, "result": res})

    async def api_search_legal(request: Request) -> JSONResponse:
        body = await request.json()
        res = pm_service.search_legal(
            store,
            query=body.get("query", ""),
            kinds=body.get("kinds"),
            filters=body.get("filters"),
            relevant_date=body.get("relevant_date"),
            limit=int(body.get("limit", 5)),
            live=body.get("live", True),
        ).model_dump(mode="json")
        return JSONResponse(res)

    async def api_lookup_entity(request: Request) -> JSONResponse:
        body = await request.json()
        res = pm_service.lookup_entity(
            store,
            identifier=body.get("identifier", ""),
            date=body.get("date"),
            bank_account=body.get("bank_account"),
        ).model_dump(mode="json")
        return JSONResponse(res)

    async def api_odsetki(request: Request) -> JSONResponse:
        body = await request.json()
        ns = argparse.Namespace(
            kwota=str(body["kwota"]),
            wymagalnosc=body["wymagalnosc"],
            do_dnia=body["do_dnia"],
            rezim=body.get("rezim", "opoznienie_481"),
            maksymalne=bool(body.get("maksymalne", False)),
            stopa_ref=body.get("stopa_ref"),
        )
        return JSONResponse(kp.cmd_odsetki(ns))

    async def api_oplata(request: Request) -> JSONResponse:
        body = await request.json()
        ns = argparse.Namespace(wps=str(body["wps"]), tryb=body.get("tryb", "zwykly"))
        return JSONResponse(kp.cmd_oplata_sadowa(ns))

    async def api_przedawnienie(request: Request) -> JSONResponse:
        body = await request.json()
        ns = argparse.Namespace(
            wymagalnosc=body["wymagalnosc"],
            typ=body.get("typ", "ogolny_6"),
            konsument=bool(body.get("konsument", False)),
            na_dzien=body.get("na_dzien"),
        )
        return JSONResponse(kp.cmd_przedawnienie(ns))

    routes = [
        Route("/openapi.json", openapi_endpoint, methods=["GET"]),
        Route("/api/verify-article", api_verify_article, methods=["POST"]),
        Route("/api/search-legal", api_search_legal, methods=["POST"]),
        Route("/api/lookup-entity", api_lookup_entity, methods=["POST"]),
        Route("/api/kalkulator/odsetki", api_odsetki, methods=["POST"]),
        Route("/api/kalkulator/oplata-sadowa", api_oplata, methods=["POST"]),
        Route("/api/kalkulator/przedawnienie", api_przedawnienie, methods=["POST"]),
    ]

    if hasattr(mcp_srv, "streamable_http_app"):
        routes.append(Mount("/", app=mcp_srv.streamable_http_app()))

    app = Starlette(routes=routes)
    uvicorn.run(app, host=host, port=port)


def main() -> None:
    parser = argparse.ArgumentParser(description="Zunifikowany serwer Polski Prawnik AI (STDIO MCP / HTTP MCP / OpenAPI REST)")
    parser.add_argument("--http", action="store_true", help="Uruchom w trybie Streamable HTTP (/mcp) + OpenAPI REST (/openapi.json)")
    parser.add_argument("--host", default=os.environ.get("HOST", "0.0.0.0"), help="Adres nasłuchiwania HTTP")
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8080")), help="Port HTTP")
    parser.add_argument("--export-openapi", type=str, default=None, help="Zapisz plik openapi.json pod wskazaną ścieżką i zakończ")
    args, _ = parser.parse_known_args()

    if args.export_openapi:
        Path(args.export_openapi).write_text(
            json.dumps(build_openapi_spec(), ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return

    if args.http or os.environ.get("PORT") or os.environ.get("K_SERVICE"):
        run_http_server(args.host, args.port)
    else:
        create_unified_server().run("stdio")


if __name__ == "__main__":
    main()
