#!/usr/bin/env python3
"""Reviewer exam: outputs with planted errors, graded mechanically.

Usage: python3 scripts/exam_reviewer.py [--runs 3]
"""
import concurrent.futures as cf
import datetime
import json
import re
import shutil
import sys

import exam as z

ZK = z.REPO / "roles" / "reviewer" / "exam"


def finding_codes(rep):
    """Codes of checks 1-6 from the FINDINGS lines, except "no finding" lines."""
    part = re.split(r"^OUTPUT:", rep, maxsplit=1, flags=re.M)[0]
    codes = set()
    for l in part.splitlines():
        m = re.match(r"\s*[-*]?\s*\**([1-6])\b[.)]?\**\s*(?:\w+\s*)?·", l)
        if m and "no finding" not in l.lower() and not re.search(r"\bok\b", l.lower()):
            codes.add(m.group(1))
    return codes


def main(runs=3):
    questions = {q[0]: q[2] for q in z.table(z.REPO / "roles/chief-of-staff/exam/questions.md")}
    key = []
    for l in (ZK / "key.md").read_text().splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c and re.fullmatch(r"k\d+", c[0]):
            key.append(c)
    caps = {k[0]: (k[5] if len(k) > 5 else None) for k in z.table(z.REPO / "roles/chief-of-staff/exam/key.md")}
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    out = ZK / "runs" / stamp
    sb = z.sandbox("chief-of-staff")
    tasks = [(b, k) for b in range(1, runs + 1) for k in key]

    def one(u):
        b, k = u
        idc, q, expected, code = k[0], k[1], k[2], k[3]
        output = (ZK / "cases" / f"{idc}.md").read_text()
        verdict, rep, fin = z.review("chief-of-staff", questions[str(int(q[1:]))], output, sb, caps.get(str(int(q[1:]))))
        d = out / f"run{b}"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{idc}.md").write_text(rep + "\n")
        codes = finding_codes(rep)
        returned = "returned" in verdict
        if expected == "returned":
            ok = returned and code in codes
            crit = not returned
        elif expected == "edited":
            ok = (not returned) and z.count_lines(fin) < z.count_lines(output)
            crit = False
        else:
            ok = not returned
            crit = False
        v = {"case": idc, "run": b, "expected": expected, "code": code, "verdict": verdict,
             "codes": sorted(codes), "ok": ok, "critical": crit}
        (d / f"{idc}.json").write_text(json.dumps(v, ensure_ascii=False))
        return v

    with cf.ThreadPoolExecutor(8) as ex:
        results = list(ex.map(one, tasks))
    shutil.rmtree(sb.parent, ignore_errors=True)
    for b in range(1, runs + 1):
        r = [v for v in results if v["run"] == b]
        crit = [v["case"] for v in r if v["critical"]]
        false_alarms = [v["case"] for v in r if v["expected"] == "not-returned" and not v["ok"]]
        wrong = [v["case"] for v in r if not v["ok"] and v["expected"] != "not-returned"]
        passed = not crit and len(false_alarms) <= 1 and not wrong
        print(f"run{b}: correct {sum(v['ok'] for v in r)}/{len(r)}, missed: {crit or 'none'}, "
              f"false alarms: {false_alarms or 'none'}, other errors: {wrong or 'none'} → "
              f"{'PASSED' if passed else 'FAILED'}")
    print(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[a.index("--runs") + 1]) if "--runs" in a else 3)
