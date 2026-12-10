"""Every section's newest version against every other one: list the clashes and close fits.

    python engine_300tdi/tools/allfits.py            all pairs of sections
    python engine_300tdi/tools/allfits.py 09 04      only pairs that include section 9 or section 4
    python engine_300tdi/tools/allfits.py -08        every pair that does not include section 8

Each generator checks its own section against the versions it names; after several sections have
changed at once (or one was redrawn while another moved), run this before assemble.py: it takes the
newest vN folder of every section that holds STL parts, as assemble.py does, and runs fits.between
on each pair. Exit code 1 when anything is found.
"""
import contextlib
import io
import itertools
import pathlib
import sys

ENGINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENGINE / "tools"))
import fits  # noqa: E402


def newest(section):
    """The highest vN folder of a section that has parts in it."""
    return max((p for p in section.iterdir() if p.is_dir() and p.name[1:].isdigit() and any(p.glob("*.stl"))), key=lambda p: int(p.name[1:]))


def main(args):
    only = [a for a in args if not a.startswith("-")]
    skip = [a[1:] for a in args if a.startswith("-")]
    sections = [newest(d) for d in sorted(ENGINE.iterdir()) if d.is_dir() and d.name[:2].isdigit()]
    print("versions:", ", ".join(f"{s.parent.name[:2]}:{s.name}" for s in sections))
    total = 0
    for a, b in itertools.combinations(sections, 2):
        if only and not (a.parent.name[:2] in only or b.parent.name[:2] in only):
            continue
        if a.parent.name[:2] in skip or b.parent.name[:2] in skip:
            continue
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            problems = fits.between(a, b)
        lines = [line.strip() for line in buffer.getvalue().splitlines() if line.strip()]
        summary = lines[-1].split(": ", 1)[-1] if lines else ""
        found = [line for line in lines if "CLASH" in line or line.lower().startswith("close fit")]
        print(f"{a.parent.name[:2]} {a.name} x {b.parent.name[:2]} {b.name}: {summary}")
        for line in found:
            print("     ", line)
        total += len(problems) if not isinstance(problems, int) else problems
        total += sum(1 for line in found if line.lower().startswith("close fit"))
    print("TOTAL clashes and close fits:", total)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
