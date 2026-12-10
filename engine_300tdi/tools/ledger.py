"""The parts ledger: every part of the 300Tdi in the Land Rover catalogue, checked against the model.

    python engine_300tdi/tools/ledger.py

Reads   ledger/catalogue.txt     the catalogue's 32 engine diagrams, one line per entry
        ledger/model_map.txt     which model parts stand for which catalogue line (kept by hand)
        the newest version folder of every section ("01 block/v7", ...): its .stl part files
Writes  ledger/parts ledger.csv  one row per place on the engine, for sorting and filtering
        ledger/parts ledger.md   the same grouped by model section, totals and the gaps on top

Run it again after any section is built or changed. It stops with a message when a part file is
claimed by two catalogue lines, and lists every part file no line claims.

A "place" is one diagram reference: the catalogue's old and new numbers, early and late engines
and oversizes for the same reference are one row here.
"""
import csv
import fnmatch
import pathlib
import re
import sys

ENGINE = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ENGINE / "ledger"

SECTIONS = {1: "block", 2: "crank and pistons", 3: "valve gear", 4: "head", 5: "timing case", 6: "oil system", 7: "cooling", 8: "fuel",
            9: "manifolds, turbo and breather", 10: "ancillaries and mounts", 0: "not engine parts"}

# the model section each catalogue diagram mostly belongs to (model_map.txt moves single lines)
GROUP_SECTION = {"cylinder-block": 1, "crankshaft-bearings": 2, "piston-connecting-rod-bearings": 2, "flywheel-clutch": 2, "camshaft": 3,
                 "valves-tappets": 3, "rockershaft": 3, "cylinder-head": 4, "rocker-cover": 4, "front-cover": 5, "timing-belt-tensioner": 5,
                 "oil-filter": 6, "sump": 6, "jet-adaptors": 6, "coolant-pump": 7, "cooling-fan-belt": 7, "thermostat-housing": 7,
                 "fuel-pump": 8, "injection-pump": 8, "injectors-pipes": 8, "manifolds": 9, "turbocharger": 9, "engine-breather": 9,
                 "vacuum-pump": 10, "starter-motor": 10, "alternator": 10, "power-steering-pump": 10, "air-conditioning-compressor": 10,
                 "air-conditioning-idlers": 10, "gasket-kits": 0, "engine-short": 0, "engine-stripped": 0}
GROUP_KIND = {"gasket-kits": "not a part", "engine-short": "not a part", "engine-stripped": "not a part",
              "air-conditioning-compressor": "outside", "air-conditioning-idlers": "outside"}
GROUP_REMARK = {"air-conditioning-compressor": "air conditioning: left out at the owner's wish (2026-12-07)",
                "air-conditioning-idlers": "air conditioning: left out at the owner's wish (2026-12-07)"}
# a section built in stages: only these of its groups are drawn so far; its other groups' lines stay "to do"
GROUPS_BUILT = {9: {"manifolds", "turbocharger"}, 10: {"alternator", "power-steering-pump"}}
ORDER = ("modelled", "modelled, to check", "partly", "missing", "to do", "unclear", "variant", "duplicate", "outside the plan", "not a part")


def lines_of(path):
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.startswith("#"):
            yield raw


def read_catalogue():
    """{(group, ref): [(number, name, quantity, superseded by, applies), ...]} in file order."""
    places, group = {}, None
    for raw in pathlib.Path(LEDGER / "catalogue.txt").read_text(encoding="utf-8").splitlines():
        if raw.startswith("## "):
            group = raw[3:].strip()
        elif raw.strip() and not raw.startswith("#"):
            ref, number, name, qty, new, applies = raw.split(";")
            places.setdefault((group, ref), []).append((number, name, qty, new, applies))
    return places


def read_map():
    table = {}
    for raw in lines_of(LEDGER / "model_map.txt"):
        group, ref, section, kind, parts, count, name, remark = raw.split(";", 7)
        table[(group, ref)] = dict(section=int(section) if section else None, kind=kind, patterns=[p for p in parts.split("|") if p],
                                   count=int(count) if count else None, name=name, remark=remark)
    return table


def model_parts():
    """{part name: "01 block/v7"} for the newest version of every section, and the built section numbers."""
    parts, built = {}, set()
    for section in sorted(p for p in ENGINE.iterdir() if p.is_dir() and re.match(r"\d\d ", p.name)):
        versions = sorted((int(m.group(1)), p) for p in section.iterdir() if p.is_dir() and (m := re.fullmatch(r"v(\d+)", p.name)))
        if not versions:
            continue
        folder = versions[-1][1]
        for f in sorted(folder.glob("*.stl")):
            parts[f.stem] = f"{section.name}/{folder.name}"
            built.add(int(section.name[:2]))
    return parts, built


def build():
    places, table, (parts, built) = read_catalogue(), read_map(), model_parts()
    unknown = sorted(k for k in table if k not in places)
    if unknown:
        sys.exit(f"model_map.txt names catalogue lines that do not exist: {unknown}")
    claimed, rows = {}, []
    for (group, ref), entries in places.items():
        m = table.get((group, ref), dict(section=None, kind="", patterns=[], count=None, name="", remark=""))
        current = [e for e in entries if not e[3]] or entries
        older = [e[0] for e in entries if e not in current]
        qty = entries[0][2]
        section = m["section"] if m["section"] is not None else GROUP_SECTION[group]
        kind = m["kind"] or GROUP_KIND.get(group, "")
        want = m["count"] if m["count"] is not None else (int(qty) if qty.isdigit() else 1)
        found = sorted(n for n in parts if any(fnmatch.fnmatchcase(n, p) for p in m["patterns"]))
        for n in found:
            if n in claimed:
                sys.exit(f"'{n}' is claimed by {claimed[n]} and by {(group, ref)}")
            claimed[n] = (group, ref)
        if kind in ("not a part", "duplicate", "variant", "unclear"):
            status = kind
        elif kind == "outside":
            status = "outside the plan"
        elif found and len(found) == want:
            status = "modelled, to check" if kind == "check" else "modelled"
        elif found:
            status = f"partly ({len(found)} of {want})"
        else:
            status = "missing" if section in built and (section not in GROUPS_BUILT or group in GROUPS_BUILT[section] or m["patterns"]) else "to do"
        applies = "; ".join(dict.fromkeys(f"{e[0]}: {e[4]}" if len(current) > 1 else e[4] for e in current if e[4]))
        rows.append(dict(section=section, group=group, ref=ref, numbers=" / ".join(dict.fromkeys(e[0] for e in current)),
                         older=" / ".join(dict.fromkeys(older)), name=m["name"] or current[0][1], qty="as required" if qty == "X" else qty,
                         applies=applies, status=status, modelled=" | ".join(m["patterns"]) if found else "",
                         count=f"{len(found)} of {want}" if m["patterns"] else "", remark=m["remark"] or GROUP_REMARK.get(group, "")))
    loose = sorted(n for n in parts if n not in claimed)
    return rows, loose, parts, built


def key(status):
    return status.split(" (")[0]


def sort_ref(ref):
    m = re.match(r"(\d+)(.*)", ref)
    return (int(m.group(1)), m.group(2))


def write_csv(rows):
    out = LEDGER / "parts ledger.csv"
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["section", "section name", "catalogue diagram", "ref", "part number", "older numbers", "name", "quantity", "applies to", "status",
                    "model parts", "drawn", "remark"])
        for r in rows:
            w.writerow([r["section"], SECTIONS[r["section"]], r["group"], r["ref"], r["numbers"], r["older"], r["name"], r["qty"], r["applies"],
                        r["status"], r["modelled"], r["count"], r["remark"]])
    return out


def cell(text):
    return str(text).replace("|", "/")


def write_md(rows, loose, parts, built):
    out = LEDGER / "parts ledger.md"
    t = ["# 300Tdi parts ledger", "",
         "Every part of the engine in the Land Rover parts catalogue (Defender 300Tdi, 32 diagrams, read from lrworkshop.com on 2026-12-07), "
         "set against the model. Written by `tools/ledger.py` from `catalogue.txt` and `model_map.txt`: change those and run it again, "
         "do not edit this file.", "",
         "One row is one place on the engine: old and new part numbers, early and late engines and oversizes for the same diagram "
         "reference share a row.", "",
         "| status | meaning |", "|---|---|",
         "| modelled | drawn, and the count is right |",
         "| modelled, to check | drawn, but something about it is a choice or disagrees with the catalogue (see the remark) |",
         "| partly | some of them are drawn |",
         "| missing | belongs to a section that is built, and is not drawn |",
         "| to do | belongs to a section not built yet (or, in section 10, to a part of it not built yet) |",
         "| unclear | not settled what this catalogue line is |",
         "| variant | only on some engines (air conditioning, early or late designs) |",
         "| duplicate | the catalogue lists the same place twice |",
         "| outside the plan | not in the ten sections, or left out at the owner's wish (the clutch, air conditioning) |",
         "| not a part | kits, complete engines, sealant |", "",
         "## Totals", "", "| section | places | " + " | ".join(ORDER) + " |", "|---|---|" + "---|" * len(ORDER)]
    for s in list(range(1, 11)) + [0]:
        mine = [r for r in rows if r["section"] == s]
        mark = "" if s == 0 else ((" (partly built)" if s in GROUPS_BUILT else " (built)") if s in built else " (not built)")
        t.append(f"| {s or ''} {SECTIONS[s]}{mark} | {len(mine)} | " + " | ".join(str(sum(key(r['status']) == o for r in mine) or "") for o in ORDER) + " |")
    t.append(f"| all | {len(rows)} | " + " | ".join(str(sum(key(r['status']) == o for r in rows) or "") for o in ORDER) + " |")
    t += ["", f"The model has {len(parts)} part files; {len(parts) - len(loose)} of them stand for a catalogue line.", ""]

    gaps = [r for r in rows if r["section"] in built and key(r["status"]) in ("missing", "partly", "unclear")]
    t += ["## Not drawn in the sections already built", "", "| section | part | number | quantity | status | remark |", "|---|---|---|---|---|---|"]
    t += [f"| {r['section']} {SECTIONS[r['section']]} | {cell(r['name'])} | {r['numbers']} | {r['qty']} | {r['status']} | {cell(r['remark'])} |" for r in sorted(gaps, key=lambda r: r["section"])]
    checks = [r for r in rows if r["status"] == "modelled, to check"]
    t += ["", "## Drawn, but to check against the catalogue", "", "| section | part | number | quantity | model parts | remark |", "|---|---|---|---|---|---|"]
    t += [f"| {r['section']} {SECTIONS[r['section']]} | {cell(r['name'])} | {r['numbers']} | {r['qty']} | {cell(r['modelled'])} | {cell(r['remark'])} |" for r in sorted(checks, key=lambda r: r["section"])]
    t += ["", "## Model parts with no catalogue line", ""]
    t += [f"- {n} ({parts[n]})" for n in loose] or ["None."]

    for s in list(range(1, 11)) + [0]:
        mine = sorted((r for r in rows if r["section"] == s), key=lambda r: (list(GROUP_SECTION).index(r["group"]), sort_ref(r["ref"])))
        if not mine:
            continue
        t += ["", f"## {s or ''} {SECTIONS[s]}".replace("##  ", "## "), "", "| diagram | ref | part | number | older numbers | qty | applies to | status | drawn | remark |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        t += [f"| {r['group']} | {r['ref']} | {cell(r['name'])} | {r['numbers']} | {r['older']} | {r['qty']} | {cell(r['applies'])} | {r['status']} | {r['count']} | {cell(r['remark'])} |"
              for r in mine]
    out.write_text("\n".join(t) + "\n", encoding="utf-8")
    return out


def main():
    rows, loose, parts, built = build()
    print(write_csv(rows))
    print(write_md(rows, loose, parts, built))
    print(f"{len(rows)} places on the engine from {sum(len(v) for v in read_catalogue().values())} catalogue lines; "
          f"{len(parts)} model part files, {len(parts) - len(loose)} matched to a catalogue line")
    for o in ORDER:
        n = sum(key(r["status"]) == o for r in rows)
        if n:
            print(f"  {o:20s} {n}")
    for s in sorted(built):
        mine = [r for r in rows if r["section"] == s]
        gone = [r for r in mine if key(r["status"]) in ("missing", "partly", "unclear")]
        print(f"section {s} {SECTIONS[s]}: {len(mine)} places, {len(gone)} not fully drawn: " + ", ".join(f"{r['name']} x {r['qty']}" for r in gone))
    print("model parts with no catalogue line:", ", ".join(loose) or "none")


if __name__ == "__main__":
    main()
