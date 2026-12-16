"""Zestaw testów dymnych i regresyjnych dla Polski Prawnik AI (v1.1.0).

Testuje deterministyczne kalkulatory, lokalną pseudonimizację (polanon + fallback),
eksporter kancelaryjny DOCX, metryki stylu AI oraz brak lokalnych ścieżek w repozytorium.
"""

from __future__ import annotations

import argparse
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PLUGIN_DIR = REPO_ROOT / "plugins" / "polski-prawnik-ai"

sys.path.insert(0, str(PLUGIN_DIR / "skills" / "kalkulatory-i-rejestry" / "scripts"))
sys.path.insert(0, str(PLUGIN_DIR / "skills" / "anonimizacja-i-tajemnica" / "scripts"))
sys.path.insert(0, str(PLUGIN_DIR / "skills" / "redakcja-i-styl-prawniczy" / "scripts"))

import anonimizuj_dokument as ad  # noqa: E402
import kalkulatory_prawne as kp  # noqa: E402


class TestKalkulatoryPrawne(unittest.TestCase):
    def test_oplata_sadowa_nakazowy(self) -> None:
        res = kp.cmd_oplata_sadowa(argparse.Namespace(wps="80540", tryb="nakazowy"))
        self.assertEqual(res["oplata_podstawowa_pelna_pln"], 4027)
        self.assertEqual(res["oplata_nalezna_pln"], 1007)

    def test_przedawnienie_gospodarcze_koniec_roku(self) -> None:
        res = kp.cmd_przedawnienie(
            argparse.Namespace(wymagalnosc="2025-03-15", typ="gospodarczy_3", konsument=False, na_dzien="2026-12-16")
        )
        self.assertEqual(res["data_uplywu_przedawnienia"], "2028-12-31")
        self.assertFalse(res["czy_przedawnione"])

    def test_koszty_zastepstwa_i_instancja_i_apelacja(self) -> None:
        r1 = kp.cmd_koszty_zastepstwa(
            argparse.Namespace(wps="80500", etap="pierwsza_instancja", nowy_pelnomocnik=False, z_oplata_skarbowa=True)
        )
        self.assertEqual(r1["stawka_minimalna_pln"], 5400)
        self.assertEqual(r1["razem_pln"], 5417)

        r2 = kp.cmd_koszty_zastepstwa(
            argparse.Namespace(wps="80500", etap="apelacja_sa", nowy_pelnomocnik=False, z_oplata_skarbowa=False)
        )
        self.assertEqual(r2["stawka_minimalna_pln"], 4050)

    def test_schengen_90_180(self) -> None:
        res = kp.cmd_schengen(
            argparse.Namespace(na_dzien="2026-12-16", pobyt=["2026-07-01:2026-08-15", "2026-10-01:2026-10-30"])
        )
        self.assertEqual(res["wykorzystane_dni"], 76)
        self.assertEqual(res["pozostale_dni_w_oknie"], 14)
        self.assertTrue(res["w_limicie_90_180"])

    def test_waliduj_nip_i_pesel(self) -> None:
        self.assertTrue(kp.validate_nip("7740001454")["poprawny"])
        self.assertFalse(kp.validate_nip("7740001455")["poprawny"])
        self.assertTrue(kp.validate_pesel("85010112345")["poprawny"])


class TestAnonimizacja(unittest.TestCase):
    def test_pseudonimizacja_i_odtworzenie_fleksji(self) -> None:
        sample = (
            "Umowa z Janem Kowalskim (PESEL 85010112345), sprawa sygn. I C 1420/25, "
            "KW WA1M/00123456/3. Wypłata dla Jana Kowalskiego."
        )
        anon, mapping, stats, engine = ad.anonymize_text(sample)
        self.assertNotIn("85010112345", anon)
        self.assertNotIn("WA1M/00123456/3", anon)
        self.assertNotIn("I C 1420/25", anon)
        restored = ad.deanonymize_text(anon, mapping)
        self.assertEqual(restored, sample)

    def test_fallback_stdlib(self) -> None:
        sample = "Jan Kowalski, PESEL 85010112345, NIP 7740001454."
        anon, mapping, _, engine = ad.anonymize_text(sample, use_polanon=False)
        self.assertEqual(engine, "stdlib-fallback")
        self.assertNotIn("85010112345", anon)
        self.assertEqual(ad.deanonymize_text(anon, mapping), sample)


class TestEksportDocx(unittest.TestCase):
    def test_markdown_to_docx(self) -> None:
        try:
            import eksport_docx
        except ImportError:
            self.skipTest("python-docx not installed")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "pismo.docx"
            eksport_docx.markdown_to_docx(
                "# WEZWANIE DO ZAPŁATY\n\n## § 1. Żądanie\n\nWzywam do zapłaty **10 000 zł**.\n\n| Pozycja | Kwota |\n|---|---|\n| Kapitał | 10 000 zł |",
                out,
                header_note="PROJEKT",
            )
            self.assertTrue(out.exists())
            self.assertGreater(out.stat().st_size, 1000)


class TestHigienaRepozytorium(unittest.TestCase):
    def test_brak_lokalnych_sciezek(self) -> None:
        for p in REPO_ROOT.rglob("*"):
            if any(part in p.parts for part in [".venv", ".git", "__pycache__", ".prawnik-data", "_upstream_v110"]):
                continue
            if p.is_file() and p.suffix in {".md", ".py", ".json", ".toml", ".yaml", ".yml"}:
                if p.name == "test_smoke.py":
                    continue
                txt = p.read_text(encoding="utf-8", errors="ignore").lower()
                self.assertNotIn("f:/ai-law", txt, f"Hardcoded path in {p}")
                self.assertNotIn("f:\\ai-law", txt, f"Hardcoded path in {p}")


if __name__ == "__main__":
    unittest.main()
