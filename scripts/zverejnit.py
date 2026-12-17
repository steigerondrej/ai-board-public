#!/usr/bin/env python3
"""Aktualizuje veřejnou kopii boardu (steigerondrej/ai-board-public) jedním commitem bez historie.

    python3 scripts/zverejnit.py "Co se změnilo"

Vezme obsah posledního commitu tohoto repa (git archive HEAD, tedy jen verzované soubory,
nic z .gitignore), nahradí jím obsah veřejného repa a pushne. Historie vývoje zůstává
jen v soukromém repu. Spouštět jen po commitu a s vědomím majitele produktu.
"""
import pathlib, shutil, subprocess, sys, tempfile

REPO = pathlib.Path(__file__).resolve().parent.parent
VEREJNE = "steigerondrej/ai-board-public"


def run(*a, cwd=None, inp=None):
    return subprocess.run(a, cwd=cwd, check=True, input=inp, capture_output=True)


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
    run("git", "add", "-A", cwd=r)
    if not run("git", "status", "--porcelain", cwd=r).stdout.strip():
        print("Veřejná kopie je aktuální.")
        return
    run("git", "commit", "-q", "-m", zprava, cwd=r)
    run("git", "push", "-q", cwd=r)
    print(f"Hotovo: https://github.com/{VEREJNE}")


if __name__ == "__main__":
    main()
