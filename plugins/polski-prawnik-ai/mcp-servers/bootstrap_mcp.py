#!/usr/bin/env python3
"""Uniwersalny, wieloplatformowy launcher serwera MCP (Windows / macOS / Linux).

Działa w:
- Antigravity (`mcp_config.json`)
- Claude Code (`.mcp.json`) i Claude Desktop (`claude_desktop_config.json`)
- OpenAI Codex CLI (`config.toml`)
- ChatGPT / Docker / Cloud Run (`--http` lub zmienna środowiskowa `PORT`)

Automatycznie wykrywa lokalne środowisko `.venv` (w katalogu repozytorium lub pluginu)
i uruchamia `polski_prawnik_mcp.py` we właściwym interpreterze Pythona.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def find_venv_python(start_dir: Path) -> Path | None:
    candidates = [
        start_dir.parents[2] / ".venv",  # repo root: <repo>/.venv
        start_dir.parents[1] / ".venv",  # plugin root: plugins/polski-prawnik-ai/.venv
        Path.cwd() / ".venv",
    ]
    for venv in candidates:
        win_py = venv / "Scripts" / "python.exe"
        if win_py.exists():
            return win_py
        posix_py = venv / "bin" / "python"
        if posix_py.exists():
            return posix_py
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    target_script = here / "polski_prawnik_mcp.py"
    repo_root = here.parents[2]

    env = os.environ.copy()
    env.setdefault("PYTHONIOENCODING", "utf-8")
    default_data = repo_root / ".prawnik-data"
    if default_data.exists() and "PRAWNIK_MCP_DATA" not in env:
        env["PRAWNIK_MCP_DATA"] = str(default_data)

    venv_py = find_venv_python(here)
    chosen_py = str(venv_py) if venv_py else sys.executable

    # Jeśli już działamy we właściwym interpreterze .venv, zaimportuj i uruchom bezpośrednio
    if Path(sys.executable).resolve() == Path(chosen_py).resolve():
        os.environ.update(env)
        sys.path.insert(0, str(here))
        import polski_prawnik_mcp
        polski_prawnik_mcp.main()
        return 0

    proc = subprocess.run([chosen_py, str(target_script)] + sys.argv[1:], env=env)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
