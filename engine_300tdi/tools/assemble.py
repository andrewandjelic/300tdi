"""Write engine_300tdi/engine.fsass: every section's newest version in one Workshop assembly.

    python engine_300tdi/tools/assemble.py

Each section folder ("01 block", "02 crank and pistons", ...) holds version folders v1, v2, ...
with one .fsass each. This takes the highest version of every section and joins their part lists,
so Workshop's open button on engine.fsass shows the whole engine so far.
"""
import json
import pathlib
import re

ENGINE = pathlib.Path(__file__).resolve().parent.parent


def newest(section):
    versions = sorted((int(m.group(1)), p) for p in section.iterdir() if p.is_dir() and (m := re.fullmatch(r"v(\d+)", p.name)))
    return versions[-1][1] if versions else None


def main():
    parts, used = [], []
    for section in sorted(p for p in ENGINE.iterdir() if p.is_dir() and re.match(r"\d\d ", p.name)):
        folder = newest(section)
        files = sorted(folder.glob("*.fsass")) if folder else []
        if not files:
            continue
        parts += json.loads(files[0].read_text())["parts"]
        used.append(f"{section.name}/{folder.name}")
    out = ENGINE / "engine.fsass"
    out.write_text(json.dumps({"name": "300Tdi engine", "parts": parts}, indent=1))
    print(f"{out}: {len(parts)} parts from {', '.join(used)}")


if __name__ == "__main__":
    main()
