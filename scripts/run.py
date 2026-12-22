#!/usr/bin/env python3
"""Runs a board scenario without the owner (for a scheduled task, cron, or launchd).

    python3 scripts/run.py morning-coffee        # every workday morning
    python3 scripts/run.py meeting            # weekly board meeting
    python3 scripts/run.py learning-round        # role learning round (default Monday 4:00), does not need a company

Runs in the repo on the company from the .company file. Never asks anything: the allowed tools are
a fixed base (read, write into the company folder, agents, Python) plus lines from the file
<company>/permissions.txt (one tool pattern per line, e.g. mcp__supabase__execute_sql).
Whatever is not allowed, Claude Code in this mode refuses and the run continues without it.
Output goes to <company>/morning-coffee/ or <company>/meetings/, log to <company>/logs/.
"""
import datetime as dt, json, pathlib, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
BASE = ["Read", "Write", "Edit", "Grep", "Glob", "Agent", "Bash(python3:*)", "Bash(ls:*)", "Bash(mkdir:*)"]


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("morning-coffee", "meeting", "learning-round"):
        sys.exit(__doc__)
    scenario = sys.argv[1]
    f = REPO / ".company"
    if scenario == "learning-round" and not f.exists():
        f = None
    elif not f.exists():
        sys.exit("No connected company (.company is missing). Connect first: open the repo in Claude Code and say hello.")
    if f is None:
        company = REPO / "learning"
        company.mkdir(exist_ok=True)
    else:
        company = pathlib.Path(f.read_text().strip())
        company = company if company.is_absolute() else REPO / company
    today = dt.date.today()
    if scenario == "morning-coffee" and today.weekday() >= 5 and "--weekends-too" not in sys.argv:
        return
    allowed = BASE + [l.strip() for l in (company / "permissions.txt").read_text().splitlines()
                      if l.strip() and not l.startswith("#")] if (company / "permissions.txt").exists() else BASE
    if scenario == "learning-round":
        allowed += ["WebSearch", "WebFetch", "Bash(git status:*)", "Bash(git restore:*)"]
    command = ["claude", "-p", f"/{scenario} {today.isoformat()}\nCOMPANY: {company}\nDATE: {today.isoformat()}\nYou run without the owner: ask no one anything and wait for nothing.",
               "--permission-mode", "dontAsk", "--permission-prompts", "none", "--allowedTools", " ".join(allowed),
               "--add-dir", str(company), "--output-format", "json"]
    (company / "logs").mkdir(exist_ok=True)
    log = company / "logs" / f"{today.isoformat()}_{scenario}.json"
    r = subprocess.run(command, cwd=REPO, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    log.write_text(r.stdout or r.stderr)
    try:
        print(json.loads(r.stdout)["result"])
    except Exception:
        print(f"The run ended with an error, details in {log}")
        sys.exit(1)


if __name__ == "__main__":
    main()
