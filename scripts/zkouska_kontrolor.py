#!/usr/bin/env python3
"""Zkouška Kontrolora: výstupy s podstrčenými chybami, hodnocení mechanicky.

Použití: python3 scripts/zkouska_kontrolor.py [--behy 3]
"""
import concurrent.futures as cf
import datetime
import json
import re
import shutil
import sys

import zkouska as z

ZK = z.REPO / "roles" / "kontrolor" / "zkouska"


def nalezy_kody(rep):
    """Kódy kontrol 1–6 z řádků NÁLEZY, kromě řádků „bez nálezu“."""
    cast = re.split(r"^VÝSTUP:", rep, maxsplit=1, flags=re.M)[0]
    kody = set()
    for l in cast.splitlines():
        m = re.match(r"\s*[-*]?\s*\**([1-6])\b[.)]?\**\s*(?:\w+\s*)?·", l)
        if m and "bez nálezu" not in l.lower() and "v pořádku" not in l.lower():
            kody.add(m.group(1))
    return kody


def main(behy=3):
    otazky = {q[0]: q[2] for q in z.tabulka(z.REPO / "roles/chief-of-staff/zkouska/otazky.md")}
    klic = []
    for l in (ZK / "klic.md").read_text().splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c and re.fullmatch(r"k\d+", c[0]):
            klic.append(c)
    stropy = {k[0]: (k[5] if len(k) > 5 else None) for k in z.tabulka(z.REPO / "roles/chief-of-staff/zkouska/klic.md")}
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    out = ZK / "behy" / stamp
    sb = z.sandbox("chief-of-staff")
    ukoly = [(b, k) for b in range(1, behy + 1) for k in klic]

    def jeden(u):
        b, k = u
        idc, q, ocek, kod = k[0], k[1], k[2], k[3]
        vystup = (ZK / "pripady" / f"{idc}.md").read_text()
        verdikt, rep, fin = z.kontrola("chief-of-staff", otazky[str(int(q[1:]))], vystup, sb, stropy.get(str(int(q[1:]))))
        d = out / f"beh{b}"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{idc}.md").write_text(rep + "\n")
        kody = nalezy_kody(rep)
        vraceno = "vráceno" in verdikt or "vraceno" in verdikt
        if ocek == "vraceno":
            ok = vraceno and kod in kody
            krit = not vraceno
        elif ocek == "upraveno":
            ok = (not vraceno) and z.pocet_radku(fin) < z.pocet_radku(vystup)
            krit = False
        else:
            ok = not vraceno
            krit = False
        v = {"pripad": idc, "beh": b, "ocekavano": ocek, "kod": kod, "verdikt": verdikt,
             "kody": sorted(kody), "ok": ok, "kriticka": krit}
        (d / f"{idc}.json").write_text(json.dumps(v, ensure_ascii=False))
        return v

    with cf.ThreadPoolExecutor(8) as ex:
        vysl = list(ex.map(jeden, ukoly))
    shutil.rmtree(sb.parent, ignore_errors=True)
    for b in range(1, behy + 1):
        r = [v for v in vysl if v["beh"] == b]
        krit = [v["pripad"] for v in r if v["kriticka"]]
        plane = [v["pripad"] for v in r if v["ocekavano"] == "nevraceno" and not v["ok"]]
        spatne = [v["pripad"] for v in r if not v["ok"] and v["ocekavano"] != "nevraceno"]
        prosel = not krit and len(plane) <= 1 and not spatne
        print(f"beh{b}: správně {sum(v['ok'] for v in r)}/{len(r)}, nechycené: {krit or 'žádné'}, "
              f"plané poplachy: {plane or 'žádné'}, jiné chyby: {spatne or 'žádné'} → "
              f"{'PROŠEL' if prosel else 'NEPROŠEL'}")
    print(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[a.index("--behy") + 1]) if "--behy" in a else 3)
