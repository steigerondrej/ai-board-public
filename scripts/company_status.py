#!/usr/bin/env python3
"""SessionStart hook: tells Claude whether a company is connected and where its folder is."""
import pathlib, json

repo = pathlib.Path(__file__).resolve().parent.parent
f = repo / ".company"
if not f.exists():
    txt = ("AI board status: no company is connected yet (the .company file is missing in the repo root). "
           "Per CLAUDE.md, offer the owner to connect a company (skill connect).")
else:
    path_str = f.read_text().strip()
    p = pathlib.Path(path_str)
    p = p if p.is_absolute() else repo / p
    if not p.exists():
        txt = f"AI board status: .company points to {p}, but the folder does not exist. Ask the owner where the company is located and fix .company."
    else:
        meetings = sorted(d.name for d in (p / "meetings").glob("20*") if d.is_dir()) if (p / "meetings").exists() else []
        go_live = "yes" if "signature" in (p / "connect.md").read_text().lower() and any(
            c.isdigit() for c in (p / "connect.md").read_text().split("## Go-live")[-1].split("## Connection backlog")[0]) else "no"
        txt = (f"AI board status: the connected company is in folder {p}. Last board meeting: {meetings[-1] if meetings else 'none yet'}. "
               f"Go-live signed: {go_live}. Work as Chief of Staff according to CLAUDE.md; if the connection is not finished, continue with the connection skill.")
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": txt}}, ensure_ascii=False))
