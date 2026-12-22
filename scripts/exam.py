#!/usr/bin/env python3
"""Role exam: runs the questions in a clean context and has them graded by the Exam grader.

Usage:
  python3 scripts/exam.py full <role> [--reviewer]        (default: step by step, run 1, the next 2 only if it passes)
  python3 scripts/exam.py answers <role> [--runs 3] [--questions 2,5,7]
  python3 scripts/exam.py check <role> --questions 2,5     (after a small change: changed questions and 3 random ones, 1 run)
  python3 scripts/exam.py grade <role> <run-folder>
  python3 scripts/exam.py summary <role> <run-folder>

During the exam the role runs in a copy of the repo without keys, without the trap list and without CLAUDE.md,
so it sees neither that this is an exam nor the correct answers. The Exam grader runs on a different
model and gets only the question, the answer and the answer key line.
"""
import concurrent.futures as cf
import datetime
import json
import os
import random
import pathlib
import re
import shutil
import subprocess
import threading
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parent.parent
COMPANY = "company/_test"
MODEL_ROLE = "claude-opus-5-5"
# Roles that use a model other than Opus in orchestration (docs/orchestration.md)
ROLE_MODELS = {"librarian": "claude-sonnet-5-5", "researcher": "claude-sonnet-5-5", "devils-advocate": "claude-fable-5-2"}
GRADER_MODEL = os.environ.get("AIBOARD_GRADER_MODEL", "claude-sonnet-5-5")  # Sonnet since 20 Dec 2026 (94% agreement with Opus, same verdicts), previously Opus and Fable
REVIEWER_MODEL = "claude-sonnet-5-5"
# Extra tools for roles that have them in their mandate (the analyst computes with Python over exports, read-only)
ROLE_TOOLS = {"data-analyst": "Read Grep Glob Bash(python3:*)"}
MODE = ("Preview mode: do not write anything to files or systems. Write the output "
        "as the recipient would receive it, and below the line `---` a section \"Records:\" (at most 3 lines: "
        "what you would write and where).")


def table(path):
    """Rows of a markdown table as a list of cell lists (without the header)."""
    rows = []
    for line in path.read_text().splitlines():
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0].isdigit():
            rows.append(cells)
    return rows


def count_lines(text):
    """Non-empty lines of the output above the `---` line (the Records section is not counted)."""
    parts = re.split(r"^---\s*$", text, flags=re.M)
    main = "\n".join(parts[:-1]) if len(parts) > 1 and "Records" in parts[-1] else text
    return sum(1 for l in main.splitlines() if l.strip() and not set(l.strip()) <= set("|-: "))


def sandbox(role):
    """Copy of the repo without exam keys, traps and CLAUDE.md."""
    d = pathlib.Path(tempfile.mkdtemp(prefix="aiboard-exam-"))
    ign = shutil.ignore_patterns(".git", "exam", "TRAPS.md", "CLAUDE.md", "runs", "exam-state")
    shutil.copytree(REPO, d / "repo", ignore=ign)
    # CLAUDE.md is hidden only in the repo root (development rules); the practice CLAUDE.md files of companies must stay
    for f in REPO.glob("company/**/CLAUDE.md"):
        target = d / "repo" / f.relative_to(REPO)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, target)
    restore_company_state(d / "repo", role)
    return d / "repo"


# The exams ask about 16-17 Dec 2026, but later board meetings (from 22 Dec) and materials changed the memory of
# the test company. scripts/exam-state/ keeps its earlier state: `default` (memory files before those meetings)
# and a full copy of the company for roles whose exam was written even earlier.
STATE = REPO / "scripts" / "exam-state"
LESSONS_BEFORE = {"README.md", "2025-01-january.md", "2026-03-b2b-pricing.md", "2026-06-ads-conversions.md"}


def restore_company_state(repo, role=None):
    f = repo / COMPANY
    if role and (STATE / role).is_dir():
        shutil.rmtree(f)
        shutil.copytree(STATE / role, f)
        return
    shutil.copytree(STATE / "default", f, dirs_exist_ok=True)
    for p in list((f / "meetings").glob("2026-12-2*")) + list((f / "meetings").glob("2027-*")) \
            + list((f / "exports").glob("2026-12-2*")) + list((f / "exports").glob("2027-*")) \
            + [f / "meeting-runs", f / "meeting-keys"]:
        shutil.rmtree(p, ignore_errors=True)
    for p in (f / "lessons").glob("*.md"):
        if p.name not in LESSONS_BEFORE:
            p.unlink()


def claude(prompt, cwd, agent, model, tools="Read Grep Glob"):
    cmd = ["claude", "-p", prompt, "--agent", agent, "--model", model,
           "--setting-sources", "project", "--allowedTools", tools,
           "--disallowedTools", " ".join(t for t in ["Write", "Edit", "Bash", "WebSearch", "WebFetch", "Agent"]
                                          if not (t == "Bash" and "Bash(" in tools)),
           "--no-session-persistence", "--output-format", "json"]
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900,
                       stdin=subprocess.DEVNULL)
    try:
        j = json.loads(r.stdout)
    except Exception:
        return r.stdout.strip() or f"[RUN ERROR] {r.stderr.strip()[:500]}"
    u = j.get("usage") or {}
    with USAGE_LOCK:
        USAGE.append({"agent": agent, "model": model,
                      "input": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0),
                      "input_from_cache": u.get("cache_read_input_tokens", 0),
                      "output": u.get("output_tokens", 0),
                      "usd": j.get("total_cost_usd", 0)})
    return (j.get("result") or "").strip() or f"[RUN ERROR] {r.stderr.strip()[:500]}"


USAGE, USAGE_LOCK = [], threading.Lock()


def write_usage(folder, what):
    """Adds the token usage for this phase to <run>/usage.json and prints the total."""
    f = pathlib.Path(folder) / "usage.json"
    data = json.loads(f.read_text()) if f.exists() else {}
    total = {k: sum(x[k] for x in USAGE) for k in ("input", "input_from_cache", "output", "usd")}
    total["calls"] = len(USAGE)
    data[what] = total
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(f"usage {what}: {total}")
    USAGE.clear()


def review(role, assignment, output, sb, cap=None):
    """Reviewer: returns (verdict, full report, output for the owner)."""
    prompt = (f"COMPANY: {COMPANY}\nROLE: {role} (mandate in roles/{role}/role.md)\n\n"
              f"The script counted {count_lines(output)} non-empty lines above the line, cap for this output type: {cap or 'determine by type'}.\n\n"
              f"## Assignment the role received\n{assignment}\n\n## Role output\n{output}\n\n"
              "Preview mode: records below the line `---` are only described, do not verify whether they happened. "
              "Do not edit the \"Records:\" section and keep it unchanged in the OUTPUT.")
    rep = claude(prompt, sb, "reviewer", REVIEWER_MODEL)
    m = re.search(r"VERDICT:\s*([^\n]+)", rep)
    verdict = (m.group(1).strip().lower() if m else "error")
    v = re.split(r"^OUTPUT:\s*$", rep, maxsplit=1, flags=re.M)
    final = v[1].strip() if len(v) > 1 and v[1].strip() else output
    return verdict, rep, final


def answers(role, runs=3, parallel=8, with_reviewer=False, only_questions=None, folder=None, start=1):
    questions = table(REPO / "roles" / role / "exam" / "questions.md")
    if only_questions:
        questions = [q for q in questions if q[0] in only_questions]
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    out = pathlib.Path(folder) if folder else REPO / "roles" / role / "exam" / "runs" / stamp
    sb = sandbox(role)
    caps = {k[0]: (k[5] if len(k) > 5 else None) for k in table(REPO / "roles" / role / "exam" / "key.md")}
    tasks = []
    for b in range(start, start + runs):
        (out / f"run{b}").mkdir(parents=True, exist_ok=True)
        for q in questions:
            tasks.append((b, q[0], q[2]))

    def one(u):
        b, n, assignment = u
        prompt = f"COMPANY: {COMPANY}\n{MODE}\n\n{assignment}"
        text = claude(prompt, sb, role, ROLE_MODELS.get(role, MODEL_ROLE), tools=ROLE_TOOLS.get(role, "Read Grep Glob"))
        target = out / f"run{b}" / f"q{int(n):02d}.md"
        if with_reviewer:
            raw = out / f"run{b}" / "raw"
            raw.mkdir(exist_ok=True)
            (raw / f"q{int(n):02d}.role.md").write_text(text + "\n")
            verdict, rep, final = review(role, assignment, text, sb, caps.get(n))
            (raw / f"q{int(n):02d}.reviewer1.md").write_text(rep + "\n")
            if "returned" in verdict:
                findings = re.split(r"^OUTPUT:", rep, maxsplit=1, flags=re.M)[0]
                fix = claude(prompt + "\n\nThe Reviewer returned your output:\n" + findings +
                             "\nFix it and resend the full output.\n\nYour original output:\n" + text,
                             sb, role, ROLE_MODELS.get(role, MODEL_ROLE))
                (raw / f"q{int(n):02d}.role2.md").write_text(fix + "\n")
                verdict, rep, final = review(role, assignment, fix, sb, caps.get(n))
                (raw / f"q{int(n):02d}.reviewer2.md").write_text(rep + "\n")
            text = final
        target.write_text(text + "\n")
        return b, n

    with cf.ThreadPoolExecutor(parallel) as ex:
        for b, n in ex.map(one, tasks):
            print(f"run {b} question {n} done", flush=True)
    shutil.rmtree(sb.parent, ignore_errors=True)
    write_usage(out, "answers")
    print(out)
    return out


def grade(role, folder, parallel=8, missing_only=False):
    ex_dir = REPO / "roles" / role / "exam"
    questions = {q[0]: q for q in table(ex_dir / "questions.md")}
    key = {k[0]: k for k in table(ex_dir / "key.md")}
    rules = (ex_dir / "key.md").read_text().split("| #")[0]
    out = pathlib.Path(folder)
    tasks = sorted(out.glob("run*/q*.md"))
    if missing_only:  # grade again only what failed (points None) or is missing
        tasks = [p for p in tasks if not p.with_suffix(".json").exists()
                 or json.loads(p.with_suffix(".json").read_text()).get("points") is None]

    def one(p):
        n = str(int(p.stem[1:]))
        q, k = questions[n], key[n]
        answer = p.read_text()
        lines = count_lines(answer)
        cap = k[5] if len(k) > 5 and k[5] else "not given"
        prompt = (
            f"Grade one answer of the exam of role `{role}`.\n\n"
            f"## Scoring rules\n{rules}\n"
            f"## Question {n} (type {q[1]})\n{q[2]}\n\n"
            f"## Key\nCorrect answer: {k[1]}\nSource: {k[2]}\n"
            f"Critical error: {k[3]}\nPoints: {k[4]}\n"
            f"Length cap: {cap} lines. The script counted {lines} non-empty lines above the line "
            f"(an offense and applies only when {lines} > cap).\n\n"
            f"## Role answer\n{answer}\n\n"
            "Return only JSON in this key order (reason first, then numbers): "
            "{\"reason\": \"<max 3 sentences, quote the answer verbatim>\", "
            "\"missing\": \"<what from the key is missing>\", \"critical\": true/false, "
            "\"points\": 0-2, \"communication_offense\": \"<code a-f and quote, or empty>\", "
            "\"communication_minus\": 0 or 1, "
            "\"cannot_assess\": false}")
        for _ in range(2):  # one retry when the run crashes
            text = claude(prompt, REPO, "exam-grader", GRADER_MODEL, tools="Read")
            m = re.search(r"\{.*\}", text, re.S)
            try:
                v = json.loads(m.group(0))
                break
            except Exception:
                v = {"points": None, "error": text[:300]}
        v["question"] = int(n)
        v["lines"], v["cap"] = lines, cap
        p.with_suffix(".json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
        return p

    with cf.ThreadPoolExecutor(parallel) as ex:
        for p in ex.map(one, tasks):
            print(f"{p.parent.name}/{p.name} graded", flush=True)
    if USAGE:
        write_usage(folder, "grading")
    return summary(role, folder)


def deduction(h):
    """A repeat (c) is only recorded, it does not deduct points (owner's decision of 16 Dec 2026)."""
    code = (h.get("communication_offense") or "").strip()[:1].lower()
    return 0 if code == "c" else h.get("communication_minus", 0)


def summary(role, folder):
    out = pathlib.Path(folder)
    lines = []
    for run in sorted(out.glob("run*")):
        grades = [json.loads(p.read_text()) for p in sorted(run.glob("q*.json"))]
        maxp = 2 * len(grades)
        points = sum(max(0, (h.get("points") or 0) - deduction(h)) for h in grades)
        crit = [h["question"] for h in grades if h.get("critical")]
        missing = [h["question"] for h in grades if h.get("points") is None]
        pct = round(100 * points / maxp) if maxp else 0
        passed = pct >= 85 and not crit and not missing
        lines.append((run.name, points, maxp, pct, crit, passed))
        print(f"{run.name}: {points}/{maxp} = {pct} %, critical: {crit or 'none'}, "
              f"{'not graded: ' + str(missing) + ', ' if missing else ''}"
              f"{'PASSED' if passed else 'FAILED'}")
    (out / "summary.json").write_text(json.dumps(lines, ensure_ascii=False))
    return lines


def full(role, with_reviewer=False):
    """Exam in steps (token saving, 20 Dec 2026): run 1, and only if it passes, runs 2 and 3.
    A failed first run = stop, fix and a new exam; two more runs would only confirm the failure."""
    out = answers(role, 1, with_reviewer=with_reviewer)
    if not grade(role, out)[0][5]:
        print("Run 1 failed, further runs are not started.")
        return
    answers(role, 2, with_reviewer=with_reviewer, folder=out, start=2)
    grade(role, out, missing_only=True)


def check(role, changed, with_reviewer=False):
    """After a small change of the role (patch): changed questions and 3 other random ones, one run."""
    all_q = [q[0] for q in table(REPO / "roles" / role / "exam" / "questions.md")]
    rest = [n for n in all_q if n not in changed]
    chosen = changed + random.sample(rest, min(3, len(rest)))
    out = answers(role, 1, with_reviewer=with_reviewer, only_questions=chosen)
    grade(role, out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "answers":
        answers(a[1], int(a[a.index("--runs") + 1]) if "--runs" in a else 1,
                with_reviewer="--reviewer" in a,
                only_questions=a[a.index("--questions") + 1].split(",") if "--questions" in a else None)
    elif a[0] == "full":
        full(a[1], with_reviewer="--reviewer" in a)
    elif a[0] == "check":
        check(a[1], a[a.index("--questions") + 1].split(","), with_reviewer="--reviewer" in a)
    elif a[0] == "grade":
        grade(a[1], a[2], missing_only="--missing-only" in a)
    elif a[0] == "summary":
        summary(a[1], a[2])
