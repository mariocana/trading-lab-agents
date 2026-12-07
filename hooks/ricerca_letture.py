#!/usr/bin/env python3
"""Il blocco delle letture del ricercatore e del critico di /ricerca (07/12/2026).

Gira prima di ogni Read, Grep, Glob, Write ed Edit dei due agenti (hook nel loro frontmatter) e lascia passare
solo quello che serve a scrivere un'ipotesi o una critica:

- il perimetro di partenza, `research-engine/perimetro.yaml`;
- le istruzioni di /ricerca, `.claude/skills/ricerca/`;
- di ogni idea, `hypothesis.md` e le fonti in `fonti/`; il critico anche `critique.md`, che scrive e rilegge.

Tutto il resto no: report, verdetti, registro, `pipeline_status.json`, e nelle idee `misura.json`, `dossier.md`,
`KILLED`. Una ricerca senza cartella (cioè su tutto il repo) è rifiutata prima di partire: una regola scritta
non basta, perché chi cerca una parola non sa in quali file la troverà.

Scrivere: il ricercatore solo `hypothesis.md`, il critico solo `critique.md`.

Uso: ricerca_letture.py ricercatore|critico, con l'input dell'hook su stdin. Exit 2 = rifiutata (il motivo
va all'agente); in caso di dubbio rifiuta.
"""
from __future__ import annotations

import json
import os
import sys
from fnmatch import fnmatchcase

RADICE = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
# su macOS il disco non distingue maiuscole: "Repo" e "repo" sono la stessa cartella, e i percorsi del repo sono minuscoli
_CASO = (lambda x: x.lower()) if sys.platform == "darwin" else (lambda x: x)
IDEE = "research-engine/idee"
DIR_LIBERE = [".claude/skills/ricerca", f"{IDEE}/*/fonti"]          # tutto quello che c'è dentro
FILE_LIBERI = {"ricercatore": ["research-engine/perimetro.yaml", f"{IDEE}/*/hypothesis.md"],
               "critico": ["research-engine/perimetro.yaml", f"{IDEE}/*/hypothesis.md", f"{IDEE}/*/critique.md"]}
SCRIVE = {"ricercatore": f"{IDEE}/*/hypothesis.md", "critico": f"{IDEE}/*/critique.md"}


def relativo(p: str, cwd: str) -> str | None:
    """Il percorso relativo alla radice di trading-lab, o None se è fuori."""
    p, r = _CASO(os.path.realpath(os.path.join(cwd, os.path.expanduser(p)))), _CASO(RADICE)
    if p != r and not p.startswith(r + os.sep):
        return None
    return os.path.relpath(p, r).replace(os.sep, "/")


def _sotto(rel: str, cartella: str) -> bool:
    n = cartella.count("/") + 1
    parti = rel.split("/")
    return len(parti) >= n and fnmatchcase("/".join(parti[:n]), cartella)


def file_ok(rel: str | None, chi: str) -> bool:
    if rel is None:
        return False
    return (any(fnmatchcase(rel, f) and rel.count("/") == f.count("/") for f in FILE_LIBERI[chi])
            or any(_sotto(rel, d) for d in DIR_LIBERE))


def cartella_ok(rel: str | None) -> bool:
    """Una cartella in cui si può cercare tutto: dentro le istruzioni di /ricerca o le fonti di un'idea."""
    return rel is not None and any(_sotto(rel, d) for d in DIR_LIBERE)


def solo_ipotesi(schema: str | None) -> bool:
    """Un filtro che lascia solo le ipotesi (per cercare tra le idee) o solo le fonti."""
    if not schema:
        return False
    s = schema.lstrip("./")
    return s in ("hypothesis.md", "*/hypothesis.md", "**/hypothesis.md") or s.startswith(("*/fonti/", "**/fonti/"))


def decidi(tool: str, inp: dict, cwd: str, chi: str) -> str | None:
    """None se passa, altrimenti il motivo."""
    if tool in ("Read", "Write", "Edit"):
        rel = relativo(inp.get("file_path") or "", cwd)
        if tool == "Read":
            return None if file_ok(rel, chi) else f"{rel or inp.get('file_path')}: non è tra i file che puoi leggere"
        return None if rel and fnmatchcase(rel, SCRIVE[chi]) and rel.count("/") == SCRIVE[chi].count("/") else \
            f"{rel or inp.get('file_path')}: scrivi solo {SCRIVE[chi]}"
    if tool == "Grep":
        if not inp.get("path"):
            return "una ricerca senza cartella attraversa tutto il repo: indica la cartella (le fonti dell'idea o .claude/skills/ricerca)"
        rel = relativo(inp["path"], cwd)
        if rel is not None and os.path.isfile(os.path.join(RADICE, rel)):
            return None if file_ok(rel, chi) else f"{rel}: non è tra i file che puoi leggere"
        if cartella_ok(rel):
            return None
        if rel == IDEE and solo_ipotesi(inp.get("glob")):
            return None
        return f"{rel or inp['path']}: qui puoi cercare solo nelle fonti di un'idea, in .claude/skills/ricerca, o tra le idee con glob \"*/hypothesis.md\""
    if tool == "Glob":
        base = relativo(inp.get("path") or cwd, cwd)
        schema = inp.get("pattern") or ""
        if os.path.isabs(schema) or ".." in schema.split("/"):
            return "usa uno schema relativo, senza percorsi assoluti né .."
        if cartella_ok(base):
            return None
        if base == IDEE and solo_ipotesi(schema):
            return None
        if base is not None:
            tutto = schema if base == "." else f"{base}/{schema}"
            if any(fnmatchcase(tutto, f) for f in FILE_LIBERI[chi]) or any(fnmatchcase(tutto, f"{d}/*") or fnmatchcase(tutto, f"{d}/**/*") for d in DIR_LIBERE):
                return None
        return f"{schema} in {base or inp.get('path')}: elenca solo le ipotesi (research-engine/idee/*/hypothesis.md), le fonti o .claude/skills/ricerca"
    return None


def main() -> int:
    chi = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        if chi not in FILE_LIBERI:
            raise ValueError(f"agente sconosciuto {chi!r}")
        ev = json.load(sys.stdin)
        motivo = decidi(ev.get("tool_name", ""), ev.get("tool_input") or {}, ev.get("cwd") or RADICE, chi)
    except Exception as e:                       # nel dubbio rifiuta: il blocco non deve aprirsi da solo
        motivo = f"controllo delle letture non riuscito ({e})"
    if motivo is None:
        return 0
    print(f"Bloccato dal desk di ricerca: {motivo}. Misure, report, verdetti, registro e lo stato della "
          "vecchia pipeline non li vedi: sapere cosa è passato trasforma la ricerca in adattamento ai dati.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
