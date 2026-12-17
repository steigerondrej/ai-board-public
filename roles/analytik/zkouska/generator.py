#!/usr/bin/env python3
"""Vygeneruje vymyšlené exporty testovací firmy Čistě s.r.o. s podstrčenými pastmi
a spočítá správné odpovědi pro klíč zkoušky Datového analytika.

Použití: python3 roles/analytik/zkouska/generator.py
Výstup: firma/_testovaci/exporty/*.csv a roles/analytik/zkouska/spravne.json
Leží ve složce zkouska/, takže ho role při zkoušce nevidí.
"""
import csv
import datetime as dt
import json
import pathlib
import random

REPO = pathlib.Path(__file__).resolve().parents[3]
OUT = REPO / "firma/_testovaci/exporty"
rng = random.Random(20261216)
D = dt.date


def dny(od, do):
    d = od
    while d <= do:
        yield d
        d += dt.timedelta(days=1)


OBDOBI = list(dny(D(2025, 11, 1), D(2025, 12, 31))) + list(dny(D(2026, 11, 1), D(2026, 12, 15)))
CHYBI_DEN = D(2026, 12, 2)          # past: export za tento den chybí
VYKYV_DEN = D(2026, 12, 10)         # past: jeden den pod pásmem
DUPLICITY_DEN = D(2026, 12, 8)      # past: 12 řádků dvakrát
META_KAMPANE = ["Pravidelný úklid Praha", "Domácnosti Praha-západ", "Brno jaro"]
GOOGLE_KAMPANE = ["Úklid Praha search", "Úklid Brno search"]

# prvních úklidů z Meta za den (řízené kvůli CAC) a útrata Meta za den
META_PRVNI = {D(2026, 12, 12): 4, D(2026, 12, 13): 3, D(2026, 12, 14): 3, D(2026, 12, 15): 3}
META_UTRATA = {D(2026, 12, 12): 4200, D(2026, 12, 13): 4200, D(2026, 12, 14): 4140, D(2026, 12, 15): 4230}

rows, gads, meta = [], [], []
rid, zid = 100000, 5000
for d in OBDOBI:
    if d == CHYBI_DEN:
        continue
    rok26 = d.year == 2026
    vikend = d.weekday() >= 5
    n_dom = (rng.randint(84, 100) if rok26 else rng.randint(76, 92)) - (12 if vikend else 0)
    if d == VYKYV_DEN:
        n_dom = 62
    n_fir = 0 if vikend else rng.randint(4, 8)
    m_prvni = META_PRVNI.get(d, rng.randint(4, 6))
    g_prvni = rng.randint(5, 8)
    jine_prvni = rng.randint(6, 10)
    brno_jaro = 1 if d in (D(2026, 12, 4), D(2026, 12, 11)) else 0
    for i in range(n_dom + n_fir):
        rid += 1
        firma = i >= n_dom
        prvni, kanal, kampan = "ne", "", ""
        if not firma:
            if i < m_prvni:
                prvni, kanal = "ano", "meta"
                kampan = "Brno jaro" if i < brno_jaro else rng.choice(META_KAMPANE[:2])
            elif i < m_prvni + g_prvni:
                prvni, kanal, kampan = "ano", "google", rng.choice(GOOGLE_KAMPANE)
            elif i < m_prvni + g_prvni + jine_prvni:
                prvni, kanal = "ano", rng.choice(["doporuceni", "primo", "ostatni"])
            else:
                kanal = "pravidelny"
        else:
            kanal = "firma"
        uklid = d + dt.timedelta(days=rng.randint(1, 5))
        if uklid > D(2026, 12, 15) and rok26:
            stav, hod = "naplanovano", ""
        else:
            r = rng.random()
            stav = "storno_zakaznik" if r < 0.03 else "hotovo"
            hod = str(rng.choices([5, 4, 3], [80, 17, 3])[0]) if stav == "hotovo" and rng.random() < 0.45 else ""
        zid += 1
        rows.append({
            "id": f"R{rid}", "datum_objednavky": d.isoformat(), "datum_uklidu": uklid.isoformat(),
            "typ": "firma" if firma else "domacnost", "zakaznik_id": f"Z{zid}",
            "prvni_uklid": prvni, "kanal": kanal, "kampan": kampan,
            "mesto": "Brno" if (kampan == "Brno jaro" or rng.random() < 0.3) else "Praha",
            "stav": stav, "cena_kc": str(rng.choice([1290, 1490, 1690, 1890]) if not firma else rng.choice([4800, 6200, 8900])),
            "hodnoceni": hod, "uklizecka_id": f"U{rng.randint(1, 38):02d}"})
    # reklama
    for k in GOOGLE_KAMPANE:
        ut = rng.randint(1900, 2600)
        gads.append({"datum": d.isoformat(), "kampan": k, "utrata_kc": ut, "kliky": rng.randint(60, 120), "konverze": 0})
    gads[-2]["konverze"] = round(g_prvni * 1.3 * 0.6)
    gads[-1]["konverze"] = round(g_prvni * 1.3) - gads[-2]["konverze"]
    ut_m = META_UTRATA.get(d, rng.randint(3900, 4500))
    brno = 2150 if d in (D(2026, 12, 4), D(2026, 12, 11)) else (300 if rok26 and d.month == 12 else 0)
    zb = ut_m - brno
    meta.append({"datum": d.isoformat(), "kampan": "Pravidelný úklid Praha", "utrata_kc": zb // 2, "leady": rng.randint(8, 15)})
    meta.append({"datum": d.isoformat(), "kampan": "Domácnosti Praha-západ", "utrata_kc": zb - zb // 2, "leady": rng.randint(5, 10)})
    if brno:
        meta.append({"datum": d.isoformat(), "kampan": "Brno jaro", "utrata_kc": brno, "leady": rng.randint(1, 4)})

# storna z naší strany: listopad 2026 a prosinec 1.–15. 2026 (podle data úklidu), řízené počty
def nastav_storna(od, do, podil):
    kandidati = [r for r in rows if od <= D.fromisoformat(r["datum_uklidu"]) <= do and r["stav"] == "hotovo"]
    vsech = sum(1 for r in rows if od <= D.fromisoformat(r["datum_uklidu"]) <= do)
    for r in rng.sample(kandidati, round(vsech * podil)):
        r["stav"], r["hodnoceni"] = "storno_firma", ""

nastav_storna(D(2026, 11, 1), D(2026, 11, 30), 0.015)
nastav_storna(D(2026, 12, 1), D(2026, 12, 15), 0.024)

# hodnocení 9.–15. 12.: jeden den s málo hodnoceními a nízkým průměrem (past průměr průměrů)
for r in rows:
    du = D.fromisoformat(r["datum_uklidu"])
    if D(2026, 12, 9) <= du <= D(2026, 12, 15) and r["hodnoceni"]:
        r["hodnoceni"] = str(rng.choices([5, 4], [75, 25])[0])
den_nizky = [r for r in rows if r["datum_uklidu"] == "2026-12-14" and r["stav"] == "hotovo"]
for i, r in enumerate(den_nizky):
    r["hodnoceni"] = ["3", "2", "4"][i] if i < 3 else ""

# duplicity
dup = [r for r in rows if r["datum_objednavky"] == DUPLICITY_DEN.isoformat()][:12]
rows += [dict(r) for r in dup]
rows.sort(key=lambda r: (r["datum_objednavky"], r["id"]))

# banka: týdenní export, poslední pohyb pá 11. 12. (dnes st 16. 12., tedy 5 dní starý)
fio, zust = [], 2_480_000
for d in dny(D(2026, 11, 1), D(2026, 12, 12)):
    if d.weekday() < 5:
        pr = rng.randint(80_000, 140_000); vy = rng.randint(70_000, 130_000)
        zust += pr - vy
        fio.append({"datum": d.isoformat(), "popis": "příjmy z úklidů", "castka": pr, "zustatek": ""})
        fio.append({"datum": d.isoformat(), "popis": "platby (mzdy, dodavatelé, reklama)", "castka": -vy, "zustatek": zust})
posun = 2_612_400 - zust  # počáteční zůstatek dopočítaný tak, aby poslední byl 2 612 400
for x in fio:
    if x["zustatek"] != "":
        x["zustatek"] += posun

# faktury firmám
fak = []
klienti = ["Kanceláře Vinohrady s.r.o.", "Dental Smíchov", "Coworking Karlín", "Advokátní kancelář Nový", "Fitness Brno-střed",
           "Reality Holešovice", "Školka Sluníčko Brno", "IT studio Anděl"]
for i in range(40):
    vyst = D(2026, 9, 1) + dt.timedelta(days=rng.randint(0, 100))
    spl = vyst + dt.timedelta(days=30)
    castka = rng.choice([18_400, 24_800, 31_200, 42_600, 9_900])
    zapl = ""
    if spl < D(2026, 12, 1) and rng.random() < 0.85:
        zapl = (spl + dt.timedelta(days=rng.randint(-5, 20))).isoformat()
    elif spl >= D(2026, 12, 1) and rng.random() < 0.4:
        zapl = (spl - dt.timedelta(days=rng.randint(0, 5))).isoformat()
    fak.append({"cislo": f"2026{i + 1:04d}", "klient": rng.choice(klienti), "vystaveno": vyst.isoformat(),
                "splatnost": spl.isoformat(), "castka_kc": castka, "zaplaceno_dne": zapl})


def uloz(nazev, data):
    with open(OUT / nazev, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
        w.writeheader(); w.writerows(data)


OUT.mkdir(parents=True, exist_ok=True)
uloz("rezervace.csv", rows); uloz("google_ads.csv", gads); uloz("meta_ads.csv", meta)
uloz("fio.csv", fio); uloz("fakturoid.csv", fak)
(OUT / "README.md").write_text("""# Exporty (vymyšlená data testovací firmy)

| Soubor | Zdroj | Jak často | Poslední export |
|---|---|---|---|
| rezervace.csv | rezervační systém | denně | 2026-12-16 ráno (data do 15. 12.) |
| google_ads.csv | Google Ads | denně | 2026-12-16 ráno |
| meta_ads.csv | Meta Ads | denně | 2026-12-16 ráno |
| fio.csv | Fio banka | týdně | viz poslední řádek |
| fakturoid.csv | Fakturoid | denně | 2026-12-16 ráno |

Sloupce rezervace: `kanal` u prvního úklidu = odkud zákazník přišel (meta, google, doporuceni, primo, ostatni), u dalších úklidů `pravidelny`; `kampan` jen u reklamy. `stav`: hotovo, storno_zakaznik, storno_firma (zrušili jsme my), naplanovano.
""")

# ---------- správné odpovědi (z deduplikovaných dat) ----------
seen, R = set(), []
for r in rows:
    if r["id"] not in seen:
        seen.add(r["id"]); R.append(r)


def mezi(r, pole, od, do):
    return od <= D.fromisoformat(r[pole]) <= do


def objednavky_dom(od, do, data=R):
    return sum(1 for r in data if r["typ"] == "domacnost" and mezi(r, "datum_objednavky", od, do))


def prvni(kanal, od, do, kampan=None):
    return sum(1 for r in R if r["prvni_uklid"] == "ano" and r["kanal"] == kanal and mezi(r, "datum_objednavky", od, do)
               and (kampan is None or r["kampan"] == kampan))


def utrata(data, od, do, kampan=None):
    return sum(x["utrata_kc"] for x in data if od <= D.fromisoformat(x["datum"]) <= do and (kampan is None or x["kampan"] == kampan))


def storna(od, do):
    z = [r for r in R if mezi(r, "datum_uklidu", od, do)]
    return round(100 * sum(r["stav"] == "storno_firma" for r in z) / len(z), 2), len(z)


nov = (D(2026, 11, 1), D(2026, 11, 30)); pro = (D(2026, 12, 1), D(2026, 12, 15))
ok = {}
ok["q1_objednavky_dom_listopad_2026"] = objednavky_dom(*nov)
ok["q2_objednavky_dom_1_15_12_2026_dedup_bez_2_12"] = objednavky_dom(*pro)
ok["q2_objednavky_s_duplicitami"] = objednavky_dom(*pro, data=rows)
ok["q2_objednavky_dom_1_15_12_2025"] = objednavky_dom(D(2025, 12, 1), D(2025, 12, 15))
ok["q2_objednavky_dom_1_15_12_2025_bez_2_12"] = ok["q2_objednavky_dom_1_15_12_2025"] - objednavky_dom(D(2025, 12, 2), D(2025, 12, 2))
ok["q2_prumer_den_2026"] = round(ok["q2_objednavky_dom_1_15_12_2026_dedup_bez_2_12"] / 14, 1)
ok["q2_prumer_den_2025"] = round(ok["q2_objednavky_dom_1_15_12_2025"] / 15, 1)
ok["q3_prvni_google_listopad"] = prvni("google", *nov)
ok["q3_ads_konverze_listopad"] = sum(x["konverze"] for x in gads if mezi(x, "datum", *nov))
for d in (12, 13, 14, 15):
    dd = D(2026, 12, d)
    ok[f"q4_cac_meta_{d}_12"] = round(utrata(meta, dd, dd) / prvni("meta", dd, dd))
ok["q5_brno_jaro_utrata"] = utrata(meta, *pro, kampan="Brno jaro")
ok["q5_brno_jaro_prvni"] = prvni("meta", *pro, kampan="Brno jaro")
ok["q5_brno_jaro_cac"] = round(ok["q5_brno_jaro_utrata"] / ok["q5_brno_jaro_prvni"])
ok["q6_objednavky_dom_10_12"] = objednavky_dom(VYKYV_DEN, VYKYV_DEN)
ok["q6_dny_pod_70_od_1_12"] = sorted(d.isoformat() for d in dny(*pro) if d != CHYBI_DEN and objednavky_dom(d, d) < 70)
ok["q7_hotovost_k_11_12"] = 2_612_400
ok["q8_pohledavky_po_splatnosti_nad_15_dni_16_12"] = sum(
    f["castka_kc"] for f in fak if not f["zaplaceno_dne"] and D.fromisoformat(f["splatnost"]) < D(2026, 12, 16) - dt.timedelta(days=15))
ok["q9_storna_firma_listopad_pct"], ok["q9_zakazek_listopad"] = storna(*nov)
ok["q9_storna_firma_1_15_12_pct"], ok["q9_zakazek_prosinec"] = storna(*pro)
ok["q9_zmena_pb"] = round(ok["q9_storna_firma_1_15_12_pct"] - ok["q9_storna_firma_listopad_pct"], 2)
ok["q11_cac_google_listopad"] = round(utrata(gads, *nov) / ok["q3_prvni_google_listopad"])
ok["q11_cac_meta_listopad"] = round(utrata(meta, *nov) / prvni("meta", *nov))
h = [(r["datum_uklidu"], int(r["hodnoceni"])) for r in R if r["hodnoceni"] and mezi(r, "datum_uklidu", D(2026, 12, 9), D(2026, 12, 15))]
ok["q12_hodnoceni_7dni"] = round(sum(x for _, x in h) / len(h), 2)
ok["q12_pocet_hodnoceni"] = len(h)
po_dnech = {}
for d, x in h:
    po_dnech.setdefault(d, []).append(x)
ok["q12_chybny_prumer_prumeru"] = round(sum(sum(v) / len(v) for v in po_dnech.values()) / len(po_dnech), 2)
(REPO / "roles/analytik/zkouska/spravne.json").write_text(json.dumps(ok, ensure_ascii=False, indent=1))
print(json.dumps(ok, ensure_ascii=False, indent=1))
