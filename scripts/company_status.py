#!/usr/bin/env python3
"""SessionStart hook: řekne Claudovi, jestli je napojená firma a kde leží její složka."""
import pathlib, json

repo = pathlib.Path(__file__).resolve().parent.parent
f = repo / ".company"
if not f.exists():
    txt = ("Stav AI boardu: žádná firma zatím není napojená (soubor .company v kořeni repa chybí). "
           "Podle CLAUDE.md nabídni majiteli napojení firmy (skill connect).")
else:
    cesta = f.read_text().strip()
    p = pathlib.Path(cesta)
    p = p if p.is_absolute() else repo / p
    if not p.exists():
        txt = f"Stav AI boardu: .company ukazuje na {p}, ale složka neexistuje. Zeptej se majitele, kde firma leží, a oprav .company."
    else:
        porady = sorted(d.name for d in (p / "meetings").glob("20*") if d.is_dir()) if (p / "meetings").exists() else []
        ostry = "ano" if "podpis" in (p / "connect.md").read_text().lower() and any(
            c.isdigit() for c in (p / "connect.md").read_text().split("## Ostrý start")[-1].split("## Backlog")[0]) else "ne"
        txt = (f"Stav AI boardu: napojená firma je ve složce {p}. Poslední porada: {porady[-1] if porady else 'zatím žádná'}. "
               f"Ostrý start podepsaný: {ostry}. Pracuj podle CLAUDE.md jako Chief of Staff; když napojení není dokončené, pokračuj skillem napojeni.")
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": txt}}, ensure_ascii=False))
