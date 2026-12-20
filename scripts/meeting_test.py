#!/usr/bin/env python3
"""Pustí poradu boardu na testovací firmě v čisté kopii repa (bez klíčů, pastí, CLAUDE.md).

Použití:
  python3 scripts/meeting_test.py <datum> [zapis]

Výsledky (složka meetings, queue.md, calibration.md, decisions.md, lessons/,
owner-style.md) zkopíruje zpět do repa a spotřebu zapíše do
meetings/<datum>/spotreba.json.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

REPO = pathlib.Path(__file__).resolve().parent.parent
FIRMA = "company/_test"
ZPET = ["queue.md", "calibration.md", "decisions.md", "lessons", "owner-style.md", "score.md"]


def main():
    datum = sys.argv[1]
    rezim = "porada zapis" if "zapis" in sys.argv[2:] else "meeting"
    sb = pathlib.Path(tempfile.mkdtemp(prefix="aiboard-porada-")) / "repo"
    shutil.copytree(REPO, sb, ignore=shutil.ignore_patterns(
        ".git", "exam", "runs", "TRAPS.md", "CLAUDE.md", "meeting-keys", "meeting-runs"))
    prompt = (f"Proveď scénář `{rezim}` podle `.claude/skills/meeting/SKILL.md`. "
              f"FIRMA: {FIRMA} DATUM: {datum}. Běžíš bez majitele, na nic se neptej.")
    cmd = ["claude", "-p", prompt, "--agent", "chief-of-staff", "--model", "claude-opus-5-5",
           "--setting-sources", "project",
           "--allowedTools", "Read Write Edit Grep Glob Agent Bash(python3:*)",
           "--disallowedTools", "WebSearch WebFetch",
           "--no-session-persistence", "--output-format", "json"]
    t = time.time()
    r = subprocess.run(cmd, cwd=sb, capture_output=True, text=True, timeout=5400, stdin=subprocess.DEVNULL)
    minuty = round((time.time() - t) / 60, 1)
    try:
        j = json.loads(r.stdout)
    except Exception:
        j = {"result": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
    src, dst = sb / FIRMA, REPO / FIRMA
    shutil.copytree(src / "meetings" / datum, dst / "meetings" / datum, dirs_exist_ok=True)
    for z in ZPET:
        if (src / z).is_dir():
            shutil.copytree(src / z, dst / z, dirs_exist_ok=True)
        elif (src / z).exists():
            shutil.copy(src / z, dst / z)
    sp = dst / "meetings" / datum / "spotreba.json"
    data = json.loads(sp.read_text()) if sp.exists() else {}
    data[rezim] = {"usd": j.get("total_cost_usd"), "minuty": minuty, "usage": j.get("usage"),
                   "pocet_kol": j.get("num_turns")}
    sp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print((j.get("result") or "")[-1500:])
    print(f"\nsandbox: {sb}\nspotřeba: {data[rezim]['usd']} USD, {minuty} min")


if __name__ == "__main__":
    main()
