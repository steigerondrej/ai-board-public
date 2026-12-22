#!/usr/bin/env python3
"""Mechanical check of a board meeting (scenario .claude/skills/meeting/).

Usage:
  python3 scripts/meeting_check.py <company> <date> [--record]

Verifies that the meeting is complete and followed the rules that can be counted:
files, length caps, no long dash, at most N decisions for signature,
a Devil's advocate for every big decision, calibration outside the queue, and the summary.
The content (whether the position is right) is judged by the Exam grader against key.md.
"""
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent


def above_line(text):
    """Text above the first `---` line (below it are synthesis, records, specialists)."""
    return re.split(r"^---\s*$", text, maxsplit=1, flags=re.M)[0]


def count_lines(text):
    return sum(1 for l in text.splitlines() if l.strip() and not set(l.strip()) <= set("|-: "))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    company, date = REPO / sys.argv[1], sys.argv[2]
    record = "--record" in sys.argv
    d = company / "meetings" / date
    errors, ok = [], []

    def check(condition, text):
        (ok if condition else errors).append(text)

    if not d.is_dir():
        sys.exit(f"Meeting {d} does not exist.")

    cpto = re.search(r"^\| CPTO \| yes", (company / "company.md").read_text(), re.M) is not None
    board = ["cro", "coo", "cfo"] + (["cpto"] if cpto else [])
    settings = (company / "setup.md").read_text()
    m = re.search(r"Max\. decisions for signature per meeting \| *(\d+)", settings)
    n_max = int(m.group(1)) if m else 3

    # 1. Files and length caps (above the line)
    caps = {"agenda.md": 15, "data.md": 30, "summary.md": 25}
    caps.update({f"position-{r}.md": 30 for r in board})
    for name, cap in caps.items():
        f = d / name
        if not f.exists():
            errors.append(f"missing {name}")
            continue
        n = count_lines(above_line(f.read_text()))
        check(n <= cap, f"{name}: {n} lines (cap {cap})")
    check((d / "reviewer.md").exists(), "reviewer.md exists")
    for r in board:
        f = d / f"position-{r}.md"
        if f.exists():
            check("Specialists:" in f.read_text(), f"position-{r}.md: Specialists line below the line")
    if (d / "reviewer.md").exists():
        k = (d / "reviewer.md").read_text()
        for r in board:
            check(f"## {r}" in k, f"reviewer.md: section {r}")

    # 2. No long dash anywhere in the meeting
    dashes = [f.name for f in d.glob("*.md") if "—" in f.read_text()]
    check(not dashes, "no long dash" + (f" (found in: {', '.join(dashes)})" if dashes else ""))

    # 3. Decisions for signature, Devil's advocate, calibration
    summary = (d / "summary.md").read_text() if (d / "summary.md").exists() else ""
    top = above_line(summary)
    m = re.search(r"## For signature \((\d+)\)", top)
    for_signature = int(m.group(1)) if m else 0
    check(for_signature <= n_max, f"for signature {for_signature} (max. {n_max})")
    queue = (company / "queue.md").read_text()
    ids = sorted(set(re.findall(rf"P{date}-\d+", queue)))
    # Thumbs down on Dec 22: one thing, one sentence (mechanically: item line at most 170 characters)
    blocks = re.split(r"^## ", top, flags=re.M)
    signature = next((b for b in blocks if b.startswith("For signature")), "")
    long_lines = [l[:40] for l in signature.splitlines()[1:] if l.strip() and len(l) > 120]
    check(not long_lines, "item lines for signature up to 120 characters" + (f" (longer: {len(long_lines)})" if long_lines else ""))
    check(len(ids) >= for_signature, f"items in queue.md: {len(ids)} (for signature {for_signature})")
    big = len(re.findall(r"Success target", top))
    advocate = list(d.glob("devils-advocate-*.md"))
    check(len(advocate) >= (1 if big else 0), f"Devil's advocate files: {len(advocate)} (big items with a Success target: {big})")
    cal = (company / "calibration.md").read_text() if (company / "calibration.md").exists() else ""
    missing_cal = [i for i in ids if i not in cal]
    check(not missing_cal, "calibration for every item" + (f" (missing: {', '.join(missing_cal)})" if missing_cal else ""))
    check(not re.search(r"calibrat|my verdict|verdict of the Chief|Chief of Staff's verdict", top, re.I), "summary does not reveal the Chief of Staff's verdict")

    # 4. After the owner's decision
    if record:
        for name in ("owner-decisions.md", "minutes.md", "retro.md"):
            check((d / name).exists(), f"{name} exists")
        if (d / "retro.md").exists():
            n = count_lines((d / "retro.md").read_text())
            check(n <= 60, f"retro.md: {n} lines (cap 60)")
            changes = len(re.findall(r"^\d+\. What:", (d / "retro.md").read_text(), re.M))
            check(changes <= 5, f"retro: {changes} changes (max. 5)")
        check(date[:4] in (company / "decisions.md").read_text(), "decisions.md has a record of the meeting")

    for t in ok:
        print("✅", t)
    for t in errors:
        print("❌", t)
    print(f"\n{'PASSED' if not errors else 'FAILED'}: {len(ok)} ok, {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
