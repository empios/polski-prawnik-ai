#!/usr/bin/env python3
"""Jednokrokowy instalator środowiska dla Polski Prawnik AI (Windows / macOS / Linux).

Tworzy środowisko wirtualne `.venv`, instaluje pakiety MCP na licencjach MIT/Apache-2.0
(`prawnik-mcp`, `pyekw`, `stillaw`, `krs-verify`, `eli2md`, `legal-cite-pl`, `uvicorn`, `starlette`)
oraz przebudowuje paczki dystrybucyjne w `dist/`.

Użycie:
    python instaluj.py
"""

from __future__ import annotations

import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV_DIR = ROOT / ".venv"


def get_venv_python() -> Path:
    win = VENV_DIR / "Scripts" / "python.exe"
    if win.exists():
        return win
    return VENV_DIR / "bin" / "python"


def run(cmd: list[str]) -> None:
    print("->", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> None:
    if not VENV_DIR.exists():
        print(f"Tworzenie środowiska wirtualnego w {VENV_DIR}...")
        venv.create(VENV_DIR, with_pip=True)

    py = str(get_venv_python())
    run([py, "-m", "pip", "install", "--upgrade", "pip"])
    run([
        py, "-m", "pip", "install",
        "git+https://github.com/LK-Technology/prawnik-mcp.git",
        "git+https://github.com/mhajder/pyekw.git",
        "git+https://github.com/pawelkwaczynski/stillaw.git",
        "git+https://github.com/apiotrowski-afk/krs-verify.git",
        "git+https://github.com/boromat/polanon.git",
        "git+https://github.com/PolskiAgentW/eli2md@v0.6.70",
        "uvicorn>=0.30",
        "starlette>=0.40",
    ])
    run([
        py, "-m", "pip", "install", "--no-deps",
        "git+https://github.com/apiotrowski-afk/legal-cite-pl.git",
    ])
    run([py, str(ROOT / "scripts" / "build_universal_bundles.py")])
    print("\nInstalacja zakończona pomyślnie!")


if __name__ == "__main__":
    main()
