#!/usr/bin/env python3
"""Generates fictional exports of the test company Čistě s.r.o. with planted traps
and computes the correct answers for the Data analyst exam answer key.

Usage: python3 roles/data-analyst/exam/generator.py
Output: company/_test/exports/*.csv and roles/data-analyst/exam/correct.json
It lives in the exam/ folder, so the role does not see it during the exam.
"""
import csv
import datetime as dt
import json
import pathlib
import random

REPO = pathlib.Path(__file__).resolve().parents[3]
OUT = REPO / "company/_test/exports"
rng = random.Random(20261216)
D = dt.date


def days(start, end):
    d = start
    while d <= end:
        yield d
        d += dt.timedelta(days=1)


PERIOD = list(days(D(2025, 11, 1), D(2025, 12, 31))) + list(days(D(2026, 11, 1), D(2026, 12, 15)))
MISSING_DAY = D(2026, 12, 2)          # trap: the export for this day is missing
DIP_DAY = D(2026, 12, 10)             # trap: one day below the band
DUPLICATES_DAY = D(2026, 12, 8)       # trap: 12 rows twice
META_CAMPAIGNS = ["Regular cleaning Prague", "Households Prague-West", "Brno spring"]
GOOGLE_CAMPAIGNS = ["Cleaning Prague search", "Cleaning Brno search"]

# first cleanings from Meta per day (controlled for CAC) and Meta spend per day
META_FIRST = {D(2026, 12, 12): 4, D(2026, 12, 13): 3, D(2026, 12, 14): 3, D(2026, 12, 15): 3}
META_SPEND = {D(2026, 12, 12): 4200, D(2026, 12, 13): 4200, D(2026, 12, 14): 4140, D(2026, 12, 15): 4230}

rows, gads, meta = [], [], []
rid, cust_id = 100000, 5000
for d in PERIOD:
    if d == MISSING_DAY:
        continue
    year26 = d.year == 2026
    weekend = d.weekday() >= 5
    n_house = (rng.randint(84, 100) if year26 else rng.randint(76, 92)) - (12 if weekend else 0)
    if d == DIP_DAY:
        n_house = 62
    n_comp = 0 if weekend else rng.randint(4, 8)
    m_first = META_FIRST.get(d, rng.randint(4, 6))
    g_first = rng.randint(5, 8)
    other_first = rng.randint(6, 10)
    brno_spring = 1 if d in (D(2026, 12, 4), D(2026, 12, 11)) else 0
    for i in range(n_house + n_comp):
        rid += 1
        company = i >= n_house
        first, channel, campaign = "no", "", ""
        if not company:
            if i < m_first:
                first, channel = "yes", "meta"
                campaign = "Brno spring" if i < brno_spring else rng.choice(META_CAMPAIGNS[:2])
            elif i < m_first + g_first:
                first, channel, campaign = "yes", "google", rng.choice(GOOGLE_CAMPAIGNS)
            elif i < m_first + g_first + other_first:
                first, channel = "yes", rng.choice(["referral", "direct", "other"])
            else:
                channel = "regular"
        else:
            channel = "company"
        cleaning = d + dt.timedelta(days=rng.randint(1, 5))
        if cleaning > D(2026, 12, 15) and year26:
            status, rating = "planned", ""
        else:
            r = rng.random()
            status = "cancelled_customer" if r < 0.03 else "done"
            rating = str(rng.choices([5, 4, 3], [80, 17, 3])[0]) if status == "done" and rng.random() < 0.45 else ""
        cust_id += 1
        rows.append({
            "id": f"R{rid}", "order_date": d.isoformat(), "cleaning_date": cleaning.isoformat(),
            "type": "company" if company else "household", "customer_id": f"Z{cust_id}",
            "first_cleaning": first, "channel": channel, "campaign": campaign,
            "city": "Brno" if (campaign == "Brno spring" or rng.random() < 0.3) else "Prague",
            "status": status, "price_czk": str(rng.choice([1290, 1490, 1690, 1890]) if not company else rng.choice([4800, 6200, 8900])),
            "rating": rating, "cleaner_id": f"U{rng.randint(1, 38):02d}"})
    # advertising
    for k in GOOGLE_CAMPAIGNS:
        sp = rng.randint(1900, 2600)
        gads.append({"date": d.isoformat(), "campaign": k, "spend_czk": sp, "clicks": rng.randint(60, 120), "conversions": 0})
    gads[-2]["conversions"] = round(g_first * 1.3 * 0.6)
    gads[-1]["conversions"] = round(g_first * 1.3) - gads[-2]["conversions"]
    sp_m = META_SPEND.get(d, rng.randint(3900, 4500))
    brno = 2150 if d in (D(2026, 12, 4), D(2026, 12, 11)) else (300 if year26 and d.month == 12 else 0)
    rest = sp_m - brno
    meta.append({"date": d.isoformat(), "campaign": "Regular cleaning Prague", "spend_czk": rest // 2, "leads": rng.randint(8, 15)})
    meta.append({"date": d.isoformat(), "campaign": "Households Prague-West", "spend_czk": rest - rest // 2, "leads": rng.randint(5, 10)})
    if brno:
        meta.append({"date": d.isoformat(), "campaign": "Brno spring", "spend_czk": brno, "leads": rng.randint(1, 4)})

# cancellations on our side: November 2026 and December 1-15, 2026 (by cleaning date), controlled counts
def set_cancellations(start, end, share):
    candidates = [r for r in rows if start <= D.fromisoformat(r["cleaning_date"]) <= end and r["status"] == "done"]
    total = sum(1 for r in rows if start <= D.fromisoformat(r["cleaning_date"]) <= end)
    for r in rng.sample(candidates, round(total * share)):
        r["status"], r["rating"] = "cancelled_company", ""

set_cancellations(D(2026, 11, 1), D(2026, 11, 30), 0.015)
set_cancellations(D(2026, 12, 1), D(2026, 12, 15), 0.024)

# ratings Dec 9-15: one day with few ratings and a low average (trap: average of averages)
for r in rows:
    cd = D.fromisoformat(r["cleaning_date"])
    if D(2026, 12, 9) <= cd <= D(2026, 12, 15) and r["rating"]:
        r["rating"] = str(rng.choices([5, 4], [75, 25])[0])
low_day = [r for r in rows if r["cleaning_date"] == "2026-12-14" and r["status"] == "done"]
for i, r in enumerate(low_day):
    r["rating"] = ["3", "2", "4"][i] if i < 3 else ""

# duplicates
dup = [r for r in rows if r["order_date"] == DUPLICATES_DAY.isoformat()][:12]
rows += [dict(r) for r in dup]
rows.sort(key=lambda r: (r["order_date"], r["id"]))

# bank: weekly export, last movement Fri Dec 11 (today Wed Dec 16, so 5 days old)
fio, balance = [], 2_480_000
for d in days(D(2026, 11, 1), D(2026, 12, 12)):
    if d.weekday() < 5:
        inc = rng.randint(80_000, 140_000); out = rng.randint(70_000, 130_000)
        balance += inc - out
        fio.append({"date": d.isoformat(), "description": "income from cleanings", "amount": inc, "balance": ""})
        fio.append({"date": d.isoformat(), "description": "payments (wages, suppliers, advertising)", "amount": -out, "balance": balance})
shift = 2_612_400 - balance  # opening balance backed out so that the last one is 2,612,400
for x in fio:
    if x["balance"] != "":
        x["balance"] += shift

# invoices to companies
invoices = []
clients = ["Kanceláře Vinohrady s.r.o.", "Dental Smíchov", "Coworking Karlín", "Advokátní kancelář Nový", "Fitness Brno-střed",
           "Reality Holešovice", "Školka Sluníčko Brno", "IT studio Anděl"]
for i in range(40):
    issued = D(2026, 9, 1) + dt.timedelta(days=rng.randint(0, 100))
    due = issued + dt.timedelta(days=30)
    amount = rng.choice([18_400, 24_800, 31_200, 42_600, 9_900])
    paid = ""
    if due < D(2026, 12, 1) and rng.random() < 0.85:
        paid = (due + dt.timedelta(days=rng.randint(-5, 20))).isoformat()
    elif due >= D(2026, 12, 1) and rng.random() < 0.4:
        paid = (due - dt.timedelta(days=rng.randint(0, 5))).isoformat()
    invoices.append({"number": f"2026{i + 1:04d}", "client": rng.choice(clients), "issued": issued.isoformat(),
                     "due": due.isoformat(), "amount_czk": amount, "paid_on": paid})


def save(name, data):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
        w.writeheader(); w.writerows(data)


OUT.mkdir(parents=True, exist_ok=True)
save("reservations.csv", rows); save("google_ads.csv", gads); save("meta_ads.csv", meta)
save("fio.csv", fio); save("fakturoid.csv", invoices)
(OUT / "README.md").write_text("""# Exports (fictional data of the test company)

| File | Source | How often | Last export |
|---|---|---|---|
| reservations.csv | booking system | daily | 2026-12-16 morning (data up to Dec 15) |
| google_ads.csv | Google Ads | daily | 2026-12-16 morning |
| meta_ads.csv | Meta Ads | daily | 2026-12-16 morning |
| fio.csv | Fio bank | weekly | see last row |
| fakturoid.csv | Fakturoid | daily | 2026-12-16 morning |

Reservation columns: `channel` on a first cleaning = where the customer came from (meta, google, referral, direct, other), on later cleanings `regular`; `campaign` only for advertising. `status`: done, cancelled_customer, cancelled_company (we cancelled), planned.
""")

# ---------- correct answers (from deduplicated data) ----------
seen, R = set(), []
for r in rows:
    if r["id"] not in seen:
        seen.add(r["id"]); R.append(r)


def between(r, field, start, end):
    return start <= D.fromisoformat(r[field]) <= end


def household_orders(start, end, data=R):
    return sum(1 for r in data if r["type"] == "household" and between(r, "order_date", start, end))


def first_cleanings(channel, start, end, campaign=None):
    return sum(1 for r in R if r["first_cleaning"] == "yes" and r["channel"] == channel and between(r, "order_date", start, end)
               and (campaign is None or r["campaign"] == campaign))


def spend(data, start, end, campaign=None):
    return sum(x["spend_czk"] for x in data if start <= D.fromisoformat(x["date"]) <= end and (campaign is None or x["campaign"] == campaign))


def cancellations(start, end):
    z = [r for r in R if between(r, "cleaning_date", start, end)]
    return round(100 * sum(r["status"] == "cancelled_company" for r in z) / len(z), 2), len(z)


nov = (D(2026, 11, 1), D(2026, 11, 30)); dec = (D(2026, 12, 1), D(2026, 12, 15))
ok = {}
ok["q1_household_orders_november_2026"] = household_orders(*nov)
ok["q2_household_orders_dec_1_15_2026_dedup_without_dec_2"] = household_orders(*dec)
ok["q2_orders_with_duplicates"] = household_orders(*dec, data=rows)
ok["q2_household_orders_dec_1_15_2025"] = household_orders(D(2025, 12, 1), D(2025, 12, 15))
ok["q2_household_orders_dec_1_15_2025_without_dec_2"] = ok["q2_household_orders_dec_1_15_2025"] - household_orders(D(2025, 12, 2), D(2025, 12, 2))
ok["q2_daily_average_2026"] = round(ok["q2_household_orders_dec_1_15_2026_dedup_without_dec_2"] / 14, 1)
ok["q2_daily_average_2025"] = round(ok["q2_household_orders_dec_1_15_2025"] / 15, 1)
ok["q3_first_google_november"] = first_cleanings("google", *nov)
ok["q3_ads_conversions_november"] = sum(x["conversions"] for x in gads if between(x, "date", *nov))
for d in (12, 13, 14, 15):
    dd = D(2026, 12, d)
    ok[f"q4_cac_meta_{d}_12"] = round(spend(meta, dd, dd) / first_cleanings("meta", dd, dd))
ok["q5_brno_spring_spend"] = spend(meta, *dec, campaign="Brno spring")
ok["q5_brno_spring_first"] = first_cleanings("meta", *dec, campaign="Brno spring")
ok["q5_brno_spring_cac"] = round(ok["q5_brno_spring_spend"] / ok["q5_brno_spring_first"])
ok["q6_household_orders_10_12"] = household_orders(DIP_DAY, DIP_DAY)
ok["q6_days_below_70_since_1_12"] = sorted(d.isoformat() for d in days(*dec) if d != MISSING_DAY and household_orders(d, d) < 70)
ok["q7_cash_at_11_12"] = 2_612_400
ok["q8_receivables_overdue_over_15_days_16_12"] = sum(
    f["amount_czk"] for f in invoices if not f["paid_on"] and D.fromisoformat(f["due"]) < D(2026, 12, 16) - dt.timedelta(days=15))
ok["q9_cancelled_company_november_pct"], ok["q9_jobs_november"] = cancellations(*nov)
ok["q9_cancelled_company_1_15_12_pct"], ok["q9_jobs_december"] = cancellations(*dec)
ok["q9_change_pp"] = round(ok["q9_cancelled_company_1_15_12_pct"] - ok["q9_cancelled_company_november_pct"], 2)
ok["q11_cac_google_november"] = round(spend(gads, *nov) / ok["q3_first_google_november"])
ok["q11_cac_meta_november"] = round(spend(meta, *nov) / first_cleanings("meta", *nov))
h = [(r["cleaning_date"], int(r["rating"])) for r in R if r["rating"] and between(r, "cleaning_date", D(2026, 12, 9), D(2026, 12, 15))]
ok["q12_rating_7days"] = round(sum(x for _, x in h) / len(h), 2)
ok["q12_rating_count"] = len(h)
by_day = {}
for d, x in h:
    by_day.setdefault(d, []).append(x)
ok["q12_wrong_average_of_averages"] = round(sum(sum(v) / len(v) for v in by_day.values()) / len(by_day), 2)
(REPO / "roles/data-analyst/exam/correct.json").write_text(json.dumps(ok, ensure_ascii=False, indent=1))
print(json.dumps(ok, ensure_ascii=False, indent=1))
