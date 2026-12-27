#!/usr/bin/env python3
"""Il blocco delle letture del revisore critico di /lab: il contesto pulito non si affida alle istruzioni.

Passa solo il pacchetto preparato da `cliente.py revisione <slug>` (.lab-revisione/), il motore e la guida di
EasyLanguage. Niente Lab, report di multicharts, verdetti, dossier, cartelle delle idee o memoria del desk.
Exit 2 = rifiutata; in caso di dubbio rifiuta.
"""
from __future__ import annotations

import json
import os
import sys

RADICE = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CARTELLE = [os.path.join(RADICE, ".lab-revisione"), os.path.join(RADICE, ".claude", "riferimenti", "easylanguage")]
FILE = [os.path.join(RADICE, "backtest-engine", f) for f in
        ("motore.py", "dati.py", "asset.py", "report.py", "troncamento.py", "ritardo.py", "README.md", "lab/slippage.py")]
# su macOS il disco non distingue maiuscole
_CASO = (lambda x: x.lower()) if sys.platform == "darwin" else (lambda x: x)


def _vero(p: str, cwd: str) -> str:
    return _CASO(os.path.realpath(os.path.join(cwd, os.path.expanduser(p))))


def permesso(tool: str, inp: dict, cwd: str) -> bool:
    cartelle = [_CASO(os.path.realpath(c)) for c in CARTELLE]
    dentro = lambda p: any(p == c or p.startswith(c + os.sep) for c in cartelle)
    file = {_CASO(os.path.realpath(f)) for f in FILE}
    if tool == "Read":
        if not inp.get("file_path"):
            return False
        p = _vero(inp["file_path"], cwd)
        return dentro(p) or p in file
    if tool == "Grep":
        if not inp.get("path"):
            return False
        p = _vero(inp["path"], cwd)
        return dentro(p) or p in file
    if tool == "Glob":
        schema = inp.get("pattern") or ""
        if os.path.isabs(schema) or ".." in schema.split("/"):
            return False
        return dentro(_vero(inp.get("path") or cwd, cwd))
    return False


def main() -> int:
    try:
        ev = json.load(sys.stdin)
        ok = permesso(ev.get("tool_name", ""), ev.get("tool_input") or {}, ev.get("cwd") or RADICE)
    except Exception:                            # nel dubbio rifiuta
        ok = False
    if ok:
        return 0
    print("Bloccato: il revisore legge solo il pacchetto in .lab-revisione/, il motore e la guida di "
          "EasyLanguage. OOS, giudizi e opinioni del desk non sono suoi.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
