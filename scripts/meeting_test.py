#!/usr/bin/env python3
"""Runs a board meeting on the test company in a clean copy of the repo (no keys, traps, CLAUDE.md).

Usage:
  python3 scripts/meeting_test.py <date> [record]

Results (meetings folder, queue.md, calibration.md, decisions.md, lessons/,
owner-style.md) are copied back into the repo and usage is written to
meetings/<date>/usage.json.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

REPO = pathlib.Path(__file__).resolve().parent.parent
COMPANY = "company/_test"
BACK = ["queue.md", "calibration.md", "decisions.md", "lessons", "owner-style.md", "score.md"]


def main():
    date = sys.argv[1]
    mode = "meeting record" if "record" in sys.argv[2:] else "meeting"
    sb = pathlib.Path(tempfile.mkdtemp(prefix="aiboard-meeting-")) / "repo"
    shutil.copytree(REPO, sb, ignore=shutil.ignore_patterns(
        ".git", "exam", "runs", "TRAPS.md", "CLAUDE.md", "meeting-keys", "meeting-runs", "exam-state"))
    prompt = (f"Run the scenario `{mode}` according to `.claude/skills/meeting/SKILL.md`. "
              f"COMPANY: {COMPANY} DATE: {date}. You are running without the owner, do not ask about anything.")
    cmd = ["claude", "-p", prompt, "--agent", "chief-of-staff", "--model", "claude-opus-5-5",
           "--setting-sources", "project",
           "--allowedTools", "Read Write Edit Grep Glob Agent Bash(python3:*)",
           "--disallowedTools", "WebSearch WebFetch",
           "--no-session-persistence", "--output-format", "json"]
    t = time.time()
    r = subprocess.run(cmd, cwd=sb, capture_output=True, text=True, timeout=5400, stdin=subprocess.DEVNULL)
    minutes = round((time.time() - t) / 60, 1)
    try:
        j = json.loads(r.stdout)
    except Exception:
        j = {"result": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
    src, dst = sb / COMPANY, REPO / COMPANY
    shutil.copytree(src / "meetings" / date, dst / "meetings" / date, dirs_exist_ok=True)
    for z in BACK:
        if (src / z).is_dir():
            shutil.copytree(src / z, dst / z, dirs_exist_ok=True)
        elif (src / z).exists():
            shutil.copy(src / z, dst / z)
    sp = dst / "meetings" / date / "usage.json"
    data = json.loads(sp.read_text()) if sp.exists() else {}
    data[mode] = {"usd": j.get("total_cost_usd"), "minutes": minutes, "usage": j.get("usage"),
                  "turns": j.get("num_turns")}
    sp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print((j.get("result") or "")[-1500:])
    print(f"\nsandbox: {sb}\nusage: {data[mode]['usd']} USD, {minutes} min")


if __name__ == "__main__":
    main()
