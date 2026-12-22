#!/usr/bin/env python3
"""Updates the public copy of the board (steigerondrej/ai-board-public) with one commit, without history.

    python3 scripts/publish.py "What changed"

Takes the content of the last commit of this repo (git archive HEAD, so only tracked files, nothing
from .gitignore), replaces the content of the public repo with it and pushes. The development history
stays only in the private repo. Run only after a commit and with the product owner's knowledge.
"""
import pathlib, shutil, subprocess, sys, tempfile

REPO = pathlib.Path(__file__).resolve().parent.parent
PUBLIC = "steigerondrej/ai-board-public"


def run(*a, cwd=None, inp=None):
    return subprocess.run(a, cwd=cwd, check=True, input=inp, capture_output=True)


def main():
    message = sys.argv[1] if len(sys.argv) > 1 else "Update"
    if run("git", "status", "--porcelain", cwd=REPO).stdout.strip():
        sys.exit("Commit the changes in the private repo first.")
    d = pathlib.Path(tempfile.mkdtemp(prefix="aiboard-public-"))
    run("gh", "repo", "clone", PUBLIC, str(d / "r"))
    r = d / "r"
    for p in r.iterdir():
        if p.name != ".git":
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    archive = run("git", "archive", "HEAD", cwd=REPO).stdout
    run("tar", "-x", "-C", str(r), inp=archive)
    run("git", "add", "-A", cwd=r)
    if not run("git", "status", "--porcelain", cwd=r).stdout.strip():
        print("The public copy is up to date.")
        return
    run("git", "commit", "-q", "-m", message, cwd=r)
    run("git", "push", "-q", cwd=r)
    print(f"Done: https://github.com/{PUBLIC}")


if __name__ == "__main__":
    main()
