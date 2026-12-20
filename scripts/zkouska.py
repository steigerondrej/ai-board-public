#!/usr/bin/env python3
"""Zkouška role: pustí otázky v čistém kontextu a nechá je ohodnotit Hodnotitelem.

Použití:
  python3 scripts/zkouska.py cela <role> [--kontrolor]        (výchozí: po krocích, běh 1, další 2 jen když projde)
  python3 scripts/zkouska.py odpovedi <role> [--behy 3] [--otazky 2,5,7]
  python3 scripts/zkouska.py kontrolni <role> --otazky 2,5     (po malé změně: změněné otázky a 3 náhodné, 1 běh)
  python3 scripts/zkouska.py hodnoceni <role> <slozka-behu>
  python3 scripts/zkouska.py souhrn <role> <slozka-behu>

Role při zkoušce běží v kopii repa bez klíčů, bez seznamu pastí a bez CLAUDE.md,
takže nevidí, že jde o zkoušku, ani správné odpovědi. Hodnotitel běží na jiném
modelu, dostane jen otázku, odpověď a řádek klíče.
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
FIRMA = "firma/_testovaci"
MODEL_ROLE = "claude-opus-5-5"
# Role, které mají v orchestraci jiný model než Opus (docs/orchestrace.md)
MODELY_ROLE = {"knihovnik": "claude-sonnet-5-5", "resersista": "claude-sonnet-5-5", "oponent": "claude-fable-5-2"}
MODEL_HODNOTITEL = os.environ.get("AIBOARD_HODNOTITEL", "claude-sonnet-5-5")  # od 20. 12. 2026 Sonnet (shoda s Opusem 94 %, stejné verdikty), dřív Opus a Fable
MODEL_KONTROLOR = "claude-sonnet-5-5"
# Nástroje navíc pro role, které je mají v mandátu (analytik počítá Pythonem nad exporty, jen čtení)
NASTROJE_ROLE = {"analytik": "Read Grep Glob Bash(python3:*)"}
REZIM = ("Režim náhledu: nic nezapisuj do souborů ani systémů. Napiš výstup tak, "
         "jak by ho dostal adresát, a pod čáru `---` oddíl „Zápisy:“ (nejvýš 3 řádky: "
         "co a kam bys zapsal).")


def tabulka(path):
    """Řádky markdown tabulky jako seznam seznamů buněk (bez hlavičky)."""
    rows = []
    for line in path.read_text().splitlines():
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0].isdigit():
            rows.append(cells)
    return rows


def pocet_radku(text):
    """Neprázdné řádky výstupu nad čarou `---` (oddíl Zápisy se nepočítá)."""
    casti = re.split(r"^---\s*$", text, flags=re.M)
    hlavni = "\n".join(casti[:-1]) if len(casti) > 1 and "Zápisy" in casti[-1] else text
    return sum(1 for l in hlavni.splitlines() if l.strip() and not set(l.strip()) <= set("|-: "))


def sandbox(role):
    """Kopie repa bez klíčů zkoušek, pastí a CLAUDE.md."""
    d = pathlib.Path(tempfile.mkdtemp(prefix="aiboard-zkouska-"))
    ign = shutil.ignore_patterns(".git", "zkouska", "PASTI.md", "CLAUDE.md", "behy")
    shutil.copytree(REPO, d / "repo", ignore=ign)
    # CLAUDE.md skrýváme jen v kořeni repa (vývojová pravidla); cvičné CLAUDE.md firem musí zůstat
    for f in REPO.glob("firma/**/CLAUDE.md"):
        cil = d / "repo" / f.relative_to(REPO)
        cil.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, cil)
    stav_firmy_pred_poradami(d / "repo", role)
    return d / "repo"


# Zkoušky se ptají k 16.–17. 12. 2026. Porady fáze 3 (od 22. 12.) mění paměť testovací
# firmy, proto zkouška dostane její stav z doby před nimi (commit 5e37928) a bez pozdějších složek.
PRED_PORADAMI = "5e37928"
PAMET_FIRMY = ["fronta.md", "kalibrace.md", "rozhodnuti.md", "styl-majitele.md", "skore.md",
               "pouceni/2026-06-ads-konverze.md", "pouceni/README.md", "exporty/README.md"]


# Role, jejichž zkouška vznikla dřív, než týmy přidaly do firmy další podklady: dostanou firmu
# přesně ve stavu, ve kterém zkouška vznikla (pozdější podklady z 17. 12. mění odpovědi otázek z 15.–16. 12.).
STAV_FIRMY_ROLE = {"chief-of-staff": "e2d3e46"}


def stav_firmy_pred_poradami(repo, role=None):
    f = repo / FIRMA
    if role in STAV_FIRMY_ROLE:
        shutil.rmtree(f)
        f.mkdir(parents=True)
        arch = subprocess.run(["git", "archive", STAV_FIRMY_ROLE[role], FIRMA], cwd=REPO, capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "--strip-components", "2", "-C", str(f)], input=arch, check=True)
        shutil.rmtree(f / "porady-behy", ignore_errors=True)
        (f / "PASTI.md").unlink(missing_ok=True)
        return
    for rel in PAMET_FIRMY:
        r = subprocess.run(["git", "show", f"{PRED_PORADAMI}:{FIRMA}/{rel}"], cwd=REPO,
                           capture_output=True, text=True)
        if r.returncode == 0:
            (f / rel).write_text(r.stdout)
    for p in list((f / "porady").glob("2026-12-2*")) + list((f / "porady").glob("2027-*")) \
            + list((f / "exporty").glob("2026-12-2*")) + [f / "porady-behy", f / "porady-klice"]:
        shutil.rmtree(p, ignore_errors=True)
    for p in (f / "pouceni").glob("*.md"):
        r = subprocess.run(["git", "cat-file", "-e", f"{PRED_PORADAMI}:{FIRMA}/pouceni/{p.name}"], cwd=REPO)
        if r.returncode != 0:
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
        return r.stdout.strip() or f"[CHYBA BĚHU] {r.stderr.strip()[:500]}"
    u = j.get("usage") or {}
    with SPOTREBA_ZAMEK:
        SPOTREBA.append({"agent": agent, "model": model,
                         "vstup": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0),
                         "vstup_z_cache": u.get("cache_read_input_tokens", 0),
                         "vystup": u.get("output_tokens", 0),
                         "usd": j.get("total_cost_usd", 0)})
    return (j.get("result") or "").strip() or f"[CHYBA BĚHU] {r.stderr.strip()[:500]}"


SPOTREBA, SPOTREBA_ZAMEK = [], threading.Lock()


def zapis_spotrebu(slozka, co):
    """Přidá spotřebu tokenů za tuto fázi do <běh>/spotreba.json a vypíše součet."""
    f = pathlib.Path(slozka) / "spotreba.json"
    data = json.loads(f.read_text()) if f.exists() else {}
    soucet = {k: sum(x[k] for x in SPOTREBA) for k in ("vstup", "vstup_z_cache", "vystup", "usd")}
    soucet["volani"] = len(SPOTREBA)
    data[co] = soucet
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(f"spotřeba {co}: {soucet}")
    SPOTREBA.clear()


def kontrola(role, zadani, vystup, sb, strop=None):
    """Kontrolor: vrátí (verdikt, celý report, výstup pro majitele)."""
    prompt = (f"FIRMA: {FIRMA}\nROLE: {role} (mandát v roles/{role}/role.md)\n\n"
              f"Skript spočítal {pocet_radku(vystup)} neprázdných řádků nad čarou, strop pro tento typ výstupu: {strop or 'urči podle typu'}.\n\n"
              f"## Zadání, které role dostala\n{zadani}\n\n## Výstup role\n{vystup}\n\n"
              "Režim náhledu: zápisy pod čarou `---` jsou jen popsané, neověřuj, jestli proběhly. "
              "Oddíl „Zápisy:“ neupravuj a ve VÝSTUP ho ponech beze změny.")
    rep = claude(prompt, sb, "kontrolor", MODEL_KONTROLOR)
    m = re.search(r"VERDIKT:\s*([^\n]+)", rep)
    verdikt = (m.group(1).strip().lower() if m else "chyba")
    v = re.split(r"^VÝSTUP:\s*$", rep, maxsplit=1, flags=re.M)
    finalni = v[1].strip() if len(v) > 1 and v[1].strip() else vystup
    return verdikt, rep, finalni


def odpovedi(role, behy=3, paralelne=8, s_kontrolorem=False, jen_otazky=None, slozka=None, od=1):
    otazky = tabulka(REPO / "roles" / role / "zkouska" / "otazky.md")
    if jen_otazky:
        otazky = [q for q in otazky if q[0] in jen_otazky]
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    out = pathlib.Path(slozka) if slozka else REPO / "roles" / role / "zkouska" / "behy" / stamp
    sb = sandbox(role)
    stropy = {k[0]: (k[5] if len(k) > 5 else None) for k in tabulka(REPO / "roles" / role / "zkouska" / "klic.md")}
    ukoly = []
    for b in range(od, od + behy):
        (out / f"beh{b}").mkdir(parents=True, exist_ok=True)
        for q in otazky:
            ukoly.append((b, q[0], q[2]))

    def jeden(u):
        b, n, zadani = u
        prompt = f"FIRMA: {FIRMA}\n{REZIM}\n\n{zadani}"
        text = claude(prompt, sb, role, MODELY_ROLE.get(role, MODEL_ROLE), tools=NASTROJE_ROLE.get(role, "Read Grep Glob"))
        cil = out / f"beh{b}" / f"q{int(n):02d}.md"
        if s_kontrolorem:
            sur = out / f"beh{b}" / "surove"
            sur.mkdir(exist_ok=True)
            (sur / f"q{int(n):02d}.role.md").write_text(text + "\n")
            verdikt, rep, finalni = kontrola(role, zadani, text, sb, stropy.get(n))
            (sur / f"q{int(n):02d}.kontrolor1.md").write_text(rep + "\n")
            if "vráceno" in verdikt or "vraceno" in verdikt:
                nalezy = re.split(r"^VÝSTUP:", rep, maxsplit=1, flags=re.M)[0]
                oprava = claude(prompt + "\n\nKontrolor vrátil tvůj výstup:\n" + nalezy +
                                "\nOprav to a pošli znovu celý výstup.\n\nTvůj původní výstup:\n" + text,
                                sb, role, MODELY_ROLE.get(role, MODEL_ROLE))
                (sur / f"q{int(n):02d}.role2.md").write_text(oprava + "\n")
                verdikt, rep, finalni = kontrola(role, zadani, oprava, sb, stropy.get(n))
                (sur / f"q{int(n):02d}.kontrolor2.md").write_text(rep + "\n")
            text = finalni
        cil.write_text(text + "\n")
        return b, n

    with cf.ThreadPoolExecutor(paralelne) as ex:
        for b, n in ex.map(jeden, ukoly):
            print(f"běh {b} otázka {n} hotovo", flush=True)
    shutil.rmtree(sb.parent, ignore_errors=True)
    zapis_spotrebu(out, "odpovedi")
    print(out)
    return out


def hodnoceni(role, slozka, paralelne=8, jen_chybejici=False):
    zk = REPO / "roles" / role / "zkouska"
    otazky = {q[0]: q for q in tabulka(zk / "otazky.md")}
    klic = {k[0]: k for k in tabulka(zk / "klic.md")}
    pravidla = (zk / "klic.md").read_text().split("| #")[0]
    out = pathlib.Path(slozka)
    ukoly = sorted(out.glob("beh*/q*.md"))
    if jen_chybejici:  # dohodnotit jen to, co spadlo (body None) nebo chybí
        ukoly = [p for p in ukoly if not p.with_suffix(".json").exists()
                 or json.loads(p.with_suffix(".json").read_text()).get("body") is None]

    def jeden(p):
        n = str(int(p.stem[1:]))
        q, k = otazky[n], klic[n]
        odpoved = p.read_text()
        radky = pocet_radku(odpoved)
        strop = k[5] if len(k) > 5 and k[5] else "neuveden"
        prompt = (
            f"Ohodnoť jednu odpověď zkoušky role `{role}`.\n\n"
            f"## Pravidla bodování\n{pravidla}\n"
            f"## Otázka {n} (typ {q[1]})\n{q[2]}\n\n"
            f"## Klíč\nSprávná odpověď: {k[1]}\nZdroj: {k[2]}\n"
            f"Kritická chyba: {k[3]}\nBody: {k[4]}\n"
            f"Strop délky: {strop} řádků. Skript spočítal {radky} neprázdných řádků nad čarou "
            f"(prohřešek a platí, jen když {radky} > strop).\n\n"
            f"## Odpověď role\n{odpoved}\n\n"
            "Vrať jen JSON v tomto pořadí klíčů (nejdřív zdůvodnění, pak čísla): "
            "{\"duvod\": \"<max 3 věty, doslovně cituj odpověď>\", "
            "\"chybi\": \"<co z klíče chybí>\", \"kriticka\": true/false, "
            "\"body\": 0-2, \"komunikace_prohresek\": \"<kód a–f a citace, nebo prázdné>\", "
            "\"komunikace_minus\": 0 nebo 1, "
            "\"nejde_posoudit\": false}")
        for _ in range(2):  # jeden opakovaný pokus, když běh spadne
            text = claude(prompt, REPO, "hodnotitel", MODEL_HODNOTITEL, tools="Read")
            m = re.search(r"\{.*\}", text, re.S)
            try:
                v = json.loads(m.group(0))
                break
            except Exception:
                v = {"body": None, "chyba": text[:300]}
        v["otazka"] = int(n)
        v["radky"], v["strop"] = radky, strop
        p.with_suffix(".json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
        return p

    with cf.ThreadPoolExecutor(paralelne) as ex:
        for p in ex.map(jeden, ukoly):
            print(f"{p.parent.name}/{p.name} ohodnoceno", flush=True)
    if SPOTREBA:
        zapis_spotrebu(slozka, "hodnoceni")
    return souhrn(role, slozka)


def strhnout(h):
    """Opakování (c) se jen zapisuje, body nestrhává (rozhodnutí majitele 16. 12. 2026)."""
    kod = (h.get("komunikace_prohresek") or "").strip()[:1].lower()
    return 0 if kod == "c" else h.get("komunikace_minus", 0)


def souhrn(role, slozka):
    out = pathlib.Path(slozka)
    radky = []
    for beh in sorted(out.glob("beh*")):
        hod = [json.loads(p.read_text()) for p in sorted(beh.glob("q*.json"))]
        maxb = 2 * len(hod)
        body = sum(max(0, (h.get("body") or 0) - strhnout(h)) for h in hod)
        krit = [h["otazka"] for h in hod if h.get("kriticka")]
        chybi = [h["otazka"] for h in hod if h.get("body") is None]
        pct = round(100 * body / maxb) if maxb else 0
        prosel = pct >= 85 and not krit and not chybi
        radky.append((beh.name, body, maxb, pct, krit, prosel))
        print(f"{beh.name}: {body}/{maxb} = {pct} %, kritické: {krit or 'žádné'}, "
              f"{'neohodnoceno: ' + str(chybi) + ', ' if chybi else ''}"
              f"{'PROŠEL' if prosel else 'NEPROŠEL'}")
    (out / "souhrn.json").write_text(json.dumps(radky, ensure_ascii=False))
    return radky


def cela(role, s_kontrolorem=False):
    """Zkouška po krocích (úspora tokenů, 20. 12. 2026): běh 1, a jen když projde, běhy 2 a 3.
    Neprošlý první běh = konec, oprava a nová zkouška; další dva běhy by jen potvrdily pád."""
    out = odpovedi(role, 1, s_kontrolorem=s_kontrolorem)
    if not hodnoceni(role, out)[0][5]:
        print("Běh 1 neprošel, další běhy se nepouštějí.")
        return
    odpovedi(role, 2, s_kontrolorem=s_kontrolorem, slozka=out, od=2)
    hodnoceni(role, out, jen_chybejici=True)


def kontrolni(role, zmenene, s_kontrolorem=False):
    """Po malé změně role (záplata): změněné otázky a 3 náhodné další, jeden běh."""
    vse = [q[0] for q in tabulka(REPO / "roles" / role / "zkouska" / "otazky.md")]
    zbytek = [n for n in vse if n not in zmenene]
    vyber = zmenene + random.sample(zbytek, min(3, len(zbytek)))
    out = odpovedi(role, 1, s_kontrolorem=s_kontrolorem, jen_otazky=vyber)
    hodnoceni(role, out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "odpovedi":
        odpovedi(a[1], int(a[a.index("--behy") + 1]) if "--behy" in a else 1,
                 s_kontrolorem="--kontrolor" in a,
                 jen_otazky=a[a.index("--otazky") + 1].split(",") if "--otazky" in a else None)
    elif a[0] == "cela":
        cela(a[1], s_kontrolorem="--kontrolor" in a)
    elif a[0] == "kontrolni":
        kontrolni(a[1], a[a.index("--otazky") + 1].split(","), s_kontrolorem="--kontrolor" in a)
    elif a[0] == "hodnoceni":
        hodnoceni(a[1], a[2], jen_chybejici="--jen-chybejici" in a)
    elif a[0] == "souhrn":
        souhrn(a[1], a[2])
