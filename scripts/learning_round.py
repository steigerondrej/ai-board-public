#!/usr/bin/env python3
"""Které role mají kolo učení na řadě (podle rytmu a posledního kola v roles/<role>/sources.md).

    python3 scripts/learning_round.py splatne [RRRR-MM-DD]          # JSON: role na řadě, nejdřív nejvíc po termínu
    python3 scripts/learning_round.py zapsat <role> [RRRR-MM-DD]     # po kole: přepíše „Poslední kolo“

Rytmus: týdně 7 dní, měsíčně 30, čtvrtletně 91, pololetně 182. Kapitoly po platnosti
(„Ověřeno: … · Platnost: N měsíců“) dělají roli splatnou i před termínem rytmu.
"""
import datetime as dt, json, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
DNY = [("týdně", 7), ("měsíčně", 30), ("čtvrtletně", 91), ("pololetně", 182)]
HLAVA = re.compile(r"Rytmus učení:\s*(?P<r>[^·\n]+)·\s*Poslední kolo:\s*(?P<d>\d{4}-\d{2}-\d{2})")


def plus_mesice(d, m):
    y, mm = divmod(d.month - 1 + m, 12)
    return dt.date(d.year + y, mm + 1, min(d.day, 28))


def po_platnosti(role, dnes):
    out = []
    for f in sorted((REPO / "roles" / role / "knowledge").glob("*.md")):
        m = re.search(r"Ověřeno:\s*(\d{4}-\d{2}-\d{2})\s*·\s*Platnost:\s*(\d+)\s*měs", f.read_text())
        if m and plus_mesice(dt.date.fromisoformat(m.group(1)), int(m.group(2))) <= dnes:
            out.append(f.name)
    return out


def splatne(dnes):
    vysl = []
    for z in sorted((REPO / "roles").glob("*/sources.md")):
        role = z.parent.name
        if role.startswith("_"):
            continue
        m = HLAVA.search(z.read_text())
        if not m:
            continue
        rytmus = m.group("r").strip()
        dni = next((n for k, n in DNY if k in rytmus), 91)
        posledni = dt.date.fromisoformat(m.group("d"))
        po_terminu = (dnes - posledni).days - dni
        stare = po_platnosti(role, dnes)
        if po_terminu >= 0 or stare:
            vysl.append({"role": role, "rytmus": rytmus, "posledni_kolo": str(posledni),
                         "dni_po_terminu": po_terminu, "kapitoly_po_platnosti": stare})
    return sorted(vysl, key=lambda r: (-len(r["kapitoly_po_platnosti"]), -r["dni_po_terminu"]))


def zapsat(role, dnes):
    z = REPO / "roles" / role / "sources.md"
    s = z.read_text()
    novy, n = re.subn(r"(Poslední kolo:\s*)\d{4}-\d{2}-\d{2}[^\n]*", rf"\g<1>{dnes}", s, count=1)
    if not n:
        sys.exit(f"V {z} chybí řádek „Poslední kolo“.")
    z.write_text(novy)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("splatne", "zapsat"):
        sys.exit(__doc__)
    if a[0] == "splatne":
        dnes = dt.date.fromisoformat(a[1]) if len(a) > 1 else dt.date.today()
        print(json.dumps(splatne(dnes), ensure_ascii=False, indent=1))
    else:
        zapsat(a[1], dt.date.fromisoformat(a[2]) if len(a) > 2 else dt.date.today())
