#!/usr/bin/env python3
"""Which roles are due for a learning round (by rhythm and last round in roles/<role>/sources.md).

    python3 scripts/learning_round.py due [YYYY-MM-DD]          # JSON: roles due, most overdue first
    python3 scripts/learning_round.py record <role> [YYYY-MM-DD]     # after a round: rewrites "Last round"

Rhythm: weekly 7 days, monthly 30, quarterly 91, half-yearly 182. Expired chapters
("Verified: ... · Valid for: N months") make a role due even before its rhythm deadline.
"""
import datetime as dt, json, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
DAYS = [("weekly", 7), ("monthly", 30), ("quarterly", 91), ("half-yearly", 182)]
HEADER = re.compile(r"Learning rhythm:\s*(?P<r>[^·\n]+)·\s*Last round:\s*(?P<d>\d{4}-\d{2}-\d{2})")


def plus_months(d, m):
    y, mm = divmod(d.month - 1 + m, 12)
    return dt.date(d.year + y, mm + 1, min(d.day, 28))


def expired(role, today):
    out = []
    for f in sorted((REPO / "roles" / role / "knowledge").glob("*.md")):
        m = re.search(r"Verified:\s*(\d{4}-\d{2}-\d{2})\s*·\s*Valid for:\s*(\d+)\s*month", f.read_text())
        if m and plus_months(dt.date.fromisoformat(m.group(1)), int(m.group(2))) <= today:
            out.append(f.name)
    return out


def due(today):
    result = []
    for z in sorted((REPO / "roles").glob("*/sources.md")):
        role = z.parent.name
        if role.startswith("_"):
            continue
        m = HEADER.search(z.read_text())
        if not m:
            continue
        rhythm = m.group("r").strip()
        days = next((n for k, n in DAYS if k in rhythm), 91)
        last = dt.date.fromisoformat(m.group("d"))
        days_overdue = (today - last).days - days
        old = expired(role, today)
        if days_overdue >= 0 or old:
            result.append({"role": role, "rhythm": rhythm, "last_round": str(last),
                           "days_overdue": days_overdue, "expired_chapters": old})
    return sorted(result, key=lambda r: (-len(r["expired_chapters"]), -r["days_overdue"]))


def record(role, today):
    z = REPO / "roles" / role / "sources.md"
    s = z.read_text()
    new, n = re.subn(r"(Last round:\s*)\d{4}-\d{2}-\d{2}[^\n]*", rf"\g<1>{today}", s, count=1)
    if not n:
        sys.exit(f"Line \"Last round\" is missing in {z}.")
    z.write_text(new)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("due", "record"):
        sys.exit(__doc__)
    if a[0] == "due":
        today = dt.date.fromisoformat(a[1]) if len(a) > 1 else dt.date.today()
        print(json.dumps(due(today), ensure_ascii=False, indent=1))
    else:
        record(a[1], dt.date.fromisoformat(a[2]) if len(a) > 2 else dt.date.today())
