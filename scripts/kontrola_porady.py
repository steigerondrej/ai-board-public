#!/usr/bin/env python3
"""Mechanická kontrola porady boardu (scénář .claude/skills/porada/).

Použití:
  python3 scripts/kontrola_porady.py <firma> <datum> [--zapis]

Ověří, že porada je kompletní a dodržela pravidla, která jde spočítat:
soubory, stropy délky, žádná dlouhá pomlčka, nejvýš N rozhodnutí k podpisu,
oponent u každého velkého rozhodnutí, kalibrace mimo frontu a souhrn.
Obsah (jestli je stanovisko správně) hodnotí Hodnotitel podle klic.md.
"""
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent


def nad_carou(text):
    """Text nad první čarou `---` (pod ní jsou syntéza, zápisy, specialisté)."""
    return re.split(r"^---\s*$", text, maxsplit=1, flags=re.M)[0]


def radky(text):
    return sum(1 for l in text.splitlines() if l.strip() and not set(l.strip()) <= set("|-: "))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    firma, datum = REPO / sys.argv[1], sys.argv[2]
    zapis = "--zapis" in sys.argv
    d = firma / "porady" / datum
    chyby, ok = [], []

    def over(podminka, text):
        (ok if podminka else chyby).append(text)

    if not d.is_dir():
        sys.exit(f"Porada {d} neexistuje.")

    cpto = re.search(r"^\| CPTO \| ano", (firma / "firma.md").read_text(), re.M) is not None
    board = ["cro", "coo", "cfo"] + (["cpto"] if cpto else [])
    nastaveni = (firma / "nastaveni.md").read_text()
    m = re.search(r"Max\. rozhodnutí k podpisu z porady \| *(\d+)", nastaveni)
    n_max = int(m.group(1)) if m else 3

    # 1. Soubory a stropy délky (nad čarou)
    stropy = {"agenda.md": 15, "data.md": 30, "souhrn.md": 25}
    stropy.update({f"stanovisko-{r}.md": 30 for r in board})
    for jmeno, strop in stropy.items():
        f = d / jmeno
        if not f.exists():
            chyby.append(f"chybí {jmeno}")
            continue
        n = radky(nad_carou(f.read_text()))
        over(n <= strop, f"{jmeno}: {n} řádků (strop {strop})")
    over((d / "kontrolor.md").exists(), "kontrolor.md existuje")
    for r in board:
        f = d / f"stanovisko-{r}.md"
        if f.exists():
            over("Specialisté:" in f.read_text(), f"stanovisko-{r}.md: řádek Specialisté pod čarou")
    if (d / "kontrolor.md").exists():
        k = (d / "kontrolor.md").read_text()
        for r in board:
            over(f"## {r}" in k, f"kontrolor.md: oddíl {r}")

    # 2. Dlouhá pomlčka nikde v poradě
    pomlcky = [f.name for f in d.glob("*.md") if "—" in f.read_text()]
    over(not pomlcky, "žádná dlouhá pomlčka" + (f" (je v: {', '.join(pomlcky)})" if pomlcky else ""))

    # 3. Rozhodnutí k podpisu, oponent, kalibrace
    souhrn = (d / "souhrn.md").read_text() if (d / "souhrn.md").exists() else ""
    hore = nad_carou(souhrn)
    m = re.search(r"## K podpisu \((\d+)\)", hore)
    k_podpisu = int(m.group(1)) if m else 0
    over(k_podpisu <= n_max, f"k podpisu {k_podpisu} (max. {n_max})")
    fronta = (firma / "fronta.md").read_text()
    idcka = sorted(set(re.findall(rf"P{datum}-\d+", fronta)))
    # Palec dolů 22. 12.: jedna věc, jedna věta (mechanicky: řádek položky nejvýš 170 znaků)
    blok = re.split(r"^## ", hore, flags=re.M)
    podpis = next((b for b in blok if b.startswith("K podpisu")), "")
    dlouhe = [l[:40] for l in podpis.splitlines()[1:] if l.strip() and len(l) > 120]
    over(not dlouhe, "řádky položek k podpisu do 120 znaků" + (f" (delší: {len(dlouhe)})" if dlouhe else ""))
    over(len(idcka) >= k_podpisu, f"položky ve fronta.md: {len(idcka)} (k podpisu {k_podpisu})")
    velke = len(re.findall(r"Úspěch", hore))
    oponent = list(d.glob("oponent-*.md"))
    over(len(oponent) >= (1 if velke else 0), f"oponentury: {len(oponent)} (velkých položek s Úspěchem: {velke})")
    kal = (firma / "kalibrace.md").read_text() if (firma / "kalibrace.md").exists() else ""
    chybi_kal = [i for i in idcka if i not in kal]
    over(not chybi_kal, "kalibrace ke každé položce" + (f" (chybí: {', '.join(chybi_kal)})" if chybi_kal else ""))
    over(not re.search(r"kalibrac|můj verdikt|verdikt Chief", hore, re.I), "souhrn neprozrazuje verdikt Chief of Staff")

    # 4. Po rozhodnutí majitele
    if zapis:
        for jmeno in ("rozhodnuti-majitele.md", "zapis.md", "retro.md"):
            over((d / jmeno).exists(), f"{jmeno} existuje")
        if (d / "retro.md").exists():
            n = radky((d / "retro.md").read_text())
            over(n <= 60, f"retro.md: {n} řádků (strop 60)")
            zmeny = len(re.findall(r"^\d+\. Co:", (d / "retro.md").read_text(), re.M))
            over(zmeny <= 5, f"retro: {zmeny} změn (max. 5)")
        over(datum[:4] in (firma / "rozhodnuti.md").read_text(), "rozhodnuti.md má zápis z porady")

    for t in ok:
        print("✅", t)
    for t in chyby:
        print("❌", t)
    print(f"\n{'PROŠLA' if not chyby else 'NEPROŠLA'}: {len(ok)} v pořádku, {len(chyby)} chyb")
    sys.exit(1 if chyby else 0)


if __name__ == "__main__":
    main()
