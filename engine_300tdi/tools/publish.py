"""Publish the engine: copy the code to the GitHub repo, rebuild the web page there, commit and push.

    python engine_300tdi/tools/publish.py -m "Section 9: manifolds and turbo"
    python engine_300tdi/tools/publish.py --dry-run          # copy and build, show what changed, push nothing

The repo (github.com/andrewandjelic/300tdi, checked out at $ENGINE_REPO, default D:/Coding Projects/300tdi)
is a published copy of this folder. GitHub Pages serves its web/ folder, and andrewandjelic.com/300tdi/
shows that through a Netlify proxy rule, so a push here updates the site within a minute or two, with no
deploy of the site itself.

This script owns three folders of the repo and makes them match this project exactly:
    engine_300tdi/   the code, the parts ledger, the encyclopedia text, engine.fsass
    partlib/         the shared part library the code uses
    web/             the page, built by tools/web_export.py (only changed sections' models are rebuilt)
Everything else in the repo (README.md, media/, .github/, requirements.txt) is edited in the repo itself.

Left out: model files (STL, STEP; rebuilt by running each section's script), renders and pictures,
the owner's reference photos (engine_300tdi/reference), the animation outputs, caches.
"""
import argparse
import fnmatch
import os
import pathlib
import shutil
import subprocess
import sys
import time

ENGINE = pathlib.Path(__file__).resolve().parent.parent
PROJECT = ENGINE.parent
REPO = pathlib.Path(os.environ.get("ENGINE_REPO", "D:/Coding Projects/300tdi"))

KEEP = ["*.py", "*.md", "*.json", "*.txt", "*.csv", "*.fsass", "*.fs"]
SKIP_DIRS = {"__pycache__", "reference", "animation", "web", ".pytest_cache"}
SKIP = [".explode_hulls.pkl"]
# Words that must never reach the public repo (personal details, local paths), one per line, kept in
# tools/.private_words, which is never copied; every copied file is checked for them before a commit.
PRIVATE_FILE = pathlib.Path(__file__).with_name(".private_words")


def wanted(rel):
    parts = rel.parts
    if any(p in SKIP_DIRS for p in parts[:-1]) or rel.name in SKIP:
        return False
    return any(fnmatch.fnmatch(rel.name, k) for k in KEEP)


def mirror(src, dst):
    """Make dst hold exactly the wanted files of src. Returns (copied, removed)."""
    want = {f.relative_to(src) for f in src.rglob("*") if f.is_file() and wanted(f.relative_to(src))}
    copied = removed = 0
    for rel in sorted(want):
        a, b = src / rel, dst / rel
        if not b.exists() or a.stat().st_size != b.stat().st_size or a.read_bytes() != b.read_bytes():
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(a, b)
            copied += 1
    if dst.exists():
        for f in sorted(dst.rglob("*"), reverse=True):
            if f.is_file() and f.relative_to(dst) not in want:
                f.unlink()
                removed += 1
            elif f.is_dir() and not any(f.iterdir()):
                f.rmdir()
    return copied, removed


def check_private(folders):
    if not PRIVATE_FILE.exists():
        sys.exit(f"{PRIVATE_FILE} is missing: make it (one private word per line) before publishing")
    words = [w.strip() for w in PRIVATE_FILE.read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
    bad = []
    for folder in folders:
        for f in folder.rglob("*"):
            if f.is_file() and f.suffix in {".py", ".md", ".json", ".txt", ".csv", ".fsass", ".html", ".js", ".css"}:
                text = f.read_text(encoding="utf-8", errors="ignore")
                bad += [f"{f}: a private word" for w in words if w in text]
    return bad


def git(*args, check=True):
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stdout}\n{r.stderr}")
    return r.stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-m", "--message", default="", help="what changed, for the commit")
    ap.add_argument("--dry-run", action="store_true", help="copy and build, but do not commit or push")
    ap.add_argument("--all", action="store_true", help="rebuild every section's web model")
    args = ap.parse_args()
    if not (REPO / ".git").is_dir():
        sys.exit(f"no git repo at {REPO} (set ENGINE_REPO, or clone github.com/andrewandjelic/300tdi there)")

    for name, src in (("engine_300tdi", ENGINE), ("partlib", PROJECT / "partlib")):
        c, r = mirror(src, REPO / name)
        print(f"{name}: {c} files copied, {r} removed")

    cmd = [sys.executable, str(ENGINE / "tools" / "web_export.py"), "--out", str(REPO / "web")] + (["--all"] if args.all else [])
    if subprocess.run(cmd).returncode != 0:
        sys.exit("web_export failed: nothing committed")

    bad = check_private([REPO / "engine_300tdi", REPO / "partlib", REPO / "web"])
    if bad:
        sys.exit("private details found, nothing committed:\n  " + "\n  ".join(bad))

    git("add", "-A")
    status = git("status", "--short")
    if not status:
        print("nothing changed: the repo already matches")
        return
    print(status if len(status) < 4000 else status[:4000] + "\n...")
    if args.dry_run:
        print("dry run: changes staged in the repo, not committed")
        return
    msg = args.message or f"Model update {time.strftime('%Y-%m-%d')}"
    git("commit", "-m", msg)
    git("push")
    print(f"pushed: {git('log', '-1', '--format=%h %s')}")
    print("GitHub Pages rebuilds in a minute or two; then https://andrewandjelic.com/300tdi/ shows it")


if __name__ == "__main__":
    main()
