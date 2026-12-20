#!/usr/bin/env python3
"""Aktualizuje veřejnou kopii boardu (steigerondrej/ai-board-public) jedním commitem bez historie.

    python3 scripts/zverejnit.py "Co se změnilo"

Vezme obsah posledního commitu tohoto repa (git archive HEAD, tedy jen verzované soubory,
nic z .gitignore), nahradí jím obsah veřejného repa a pushne. Historie vývoje zůstává
jen v soukromém repu. Spouštět jen po commitu a s vědomím majitele produktu.

Veřejná kopie je jen anglicky (rozhodnutí 20. 12. 2026): anglické verze z `en/` nahradí
české `docs/*.md` a `CLAUDE.md`, české README a české obrázky mapy se vynechají.
Role, příručky a zkoušky zůstávají česky (v README je to napsané).
"""
import pathlib, shutil, subprocess, sys, tempfile

REPO = pathlib.Path(__file__).resolve().parent.parent
VEREJNE = "steigerondrej/ai-board-public"


def run(*a, cwd=None, inp=None):
    return subprocess.run(a, cwd=cwd, check=True, input=inp, capture_output=True)


def anglicky(r):
    en = r / "en"
    if not en.exists():
        sys.exit("Chybí složka en/ s anglickými verzemi dokumentů.")
    for f in en.rglob("*.md"):
        cil = r / f.relative_to(en)
        cil.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(f, cil)
    shutil.rmtree(en)
    (r / "README.cs.md").unlink(missing_ok=True)
    for f in (r / "docs" / "img").glob("mapa-cs-*"):
        f.unlink()
    readme = r / "README.md"
    readme.write_text("\n".join(l for l in readme.read_text().splitlines() if "README.cs.md" not in l) + "\n")
    ceske = [f.name for f in (r / "docs").glob("*.md") if not (REPO / "en" / "docs" / f.name).exists()]
    if ceske:
        print("Zůstává česky (bez anglické verze v en/docs/):", ", ".join(sorted(ceske)))


def main():
    zprava = sys.argv[1] if len(sys.argv) > 1 else "Aktualizace"
    if run("git", "status", "--porcelain", cwd=REPO).stdout.strip():
        sys.exit("Nejdřív commitni změny v soukromém repu.")
    d = pathlib.Path(tempfile.mkdtemp(prefix="aiboard-verejne-"))
    run("gh", "repo", "clone", VEREJNE, str(d / "r"))
    r = d / "r"
    for p in r.iterdir():
        if p.name != ".git":
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    arch = run("git", "archive", "HEAD", cwd=REPO).stdout
    run("tar", "-x", "-C", str(r), inp=arch)
    anglicky(r)
    run("git", "add", "-A", cwd=r)
    if not run("git", "status", "--porcelain", cwd=r).stdout.strip():
        print("Veřejná kopie je aktuální.")
        return
    run("git", "commit", "-q", "-m", zprava, cwd=r)
    run("git", "push", "-q", cwd=r)
    print(f"Hotovo: https://github.com/{VEREJNE}")


if __name__ == "__main__":
    main()
