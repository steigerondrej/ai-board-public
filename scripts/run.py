#!/usr/bin/env python3
"""Pustí scénář boardu bez majitele (pro naplánovanou úlohu, cron nebo launchd).

    python3 scripts/run.py morning-coffee        # každý pracovní den ráno
    python3 scripts/run.py meeting            # týdenní porada
    python3 scripts/run.py learning-round        # kolo učení rolí (výchozí pondělí 4:00), firmu nepotřebuje

Běží v repu nad firmou ze souboru .company. Nikdy se na nic neptá: povolené nástroje jsou
pevný základ (čtení, zápis do složky firmy, agenti, Python) a k tomu řádky ze souboru
<firma>/permissions.txt (jeden vzor nástroje na řádek, třeba mcp__supabase__execute_sql).
Co povolené není, Claude Code v tomto režimu odmítne a běh pokračuje bez toho.
Výstup jde do <firma>/morning-coffee/ nebo <firma>/meetings/, log do <firma>/logs/.
"""
import datetime as dt, json, pathlib, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
ZAKLAD = ["Read", "Write", "Edit", "Grep", "Glob", "Agent", "Bash(python3:*)", "Bash(ls:*)", "Bash(mkdir:*)"]


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("morning-coffee", "meeting", "learning-round"):
        sys.exit(__doc__)
    scenar = sys.argv[1]
    f = REPO / ".company"
    if scenar == "learning-round" and not f.exists():
        f = None
    elif not f.exists():
        sys.exit("Žádná napojená firma (.company chybí). Nejdřív napojení: otevři repo v Claude Code a pozdrav.")
    if f is None:
        firma = REPO / "learning"
        firma.mkdir(exist_ok=True)
    else:
        firma = pathlib.Path(f.read_text().strip())
        firma = firma if firma.is_absolute() else REPO / firma
    dnes = dt.date.today()
    if scenar == "morning-coffee" and dnes.weekday() >= 5 and "--i-o-vikendu" not in sys.argv:
        return
    povolene = ZAKLAD + [l.strip() for l in (firma / "permissions.txt").read_text().splitlines()
                         if l.strip() and not l.startswith("#")] if (firma / "permissions.txt").exists() else ZAKLAD
    if scenar == "learning-round":
        povolene += ["WebSearch", "WebFetch", "Bash(git status:*)", "Bash(git restore:*)"]
    prikaz = ["claude", "-p", f"/{scenar} {dnes.isoformat()}\nFIRMA: {firma}\nDATUM: {dnes.isoformat()}\nBěžíš bez majitele: nikoho se neptej a na nic nečekej.",
              "--permission-mode", "dontAsk", "--permission-prompts", "none", "--allowedTools", " ".join(povolene),
              "--add-dir", str(firma), "--output-format", "json"]
    (firma / "logs").mkdir(exist_ok=True)
    log = firma / "logs" / f"{dnes.isoformat()}_{scenar}.json"
    r = subprocess.run(prikaz, cwd=REPO, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    log.write_text(r.stdout or r.stderr)
    try:
        print(json.loads(r.stdout)["result"])
    except Exception:
        print(f"Běh skončil chybou, detail v {log}")
        sys.exit(1)


if __name__ == "__main__":
    main()
