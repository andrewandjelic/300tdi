"""Build the web page andrewandjelic.com/300tdi/ into the GitHub repo's web folder.

    python engine_300tdi/tools/web_export.py [--out DIR] [--all]

Normally run through tools/publish.py, which also copies the code to the repo and pushes it.

Reads   engine.fsass                      the assembled engine (tools/assemble.py): part files and colours
        ledger/                           the catalogue and model_map.txt, through tools/ledger.py
        encyclopedia/sections.json        a few lines about each section
        encyclopedia/parts.json           what each catalogue line (and some single parts) is and does
        web/                              the page's own files (index.html, viewer.js, viewer.css, lib/)
Writes  DIR/index.html ...                the page, with the parts index filled in
        DIR/model/<n>-<section>.glb       one file per section: every part its own named node ("p4-012"),
                                          crease-angle normals, simplified and meshopt-compressed by gltfpack;
                                          only for sections whose parts changed, unless --all
        DIR/parts.json                    sections, catalogue lines and parts for the page, with each part's
                                          exploded position from tools/explode_layout.py

DIR defaults to the repo's web folder: $ENGINE_REPO/web, ENGINE_REPO defaulting to D:/Coding Projects/300tdi.
Nothing in the engine folders is changed.

gltfpack runs through npx (npm package "gltfpack"); set GLTFPACK to a gltfpack command to use another.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
import trimesh

ENGINE = pathlib.Path(__file__).resolve().parent.parent
PROJECT = ENGINE.parent
sys.path.insert(0, str(ENGINE / "tools"))
import ledger  # noqa: E402
import explode_layout  # noqa: E402

REPO = pathlib.Path(os.environ.get("ENGINE_REPO", "D:/Coding Projects/300tdi"))
REPO_URL = "https://github.com/andrewandjelic/300tdi"
PAGE_SRC = ENGINE / "web"
CREASE = 32.0              # degrees: an edge sharper than this keeps a hard edge in the shading
SIMPLIFY = ("-si", "0.15", "-se", "0.0003")   # target ratio, and the error cap relative to each part's size
GLTFPACK = os.environ.get("GLTFPACK", "npx -y gltfpack@1.3.0")
CATALOGUE_URL = "https://www.lrworkshop.com/diagrams/land-rover-defender-engine/300tdi"

# how shiny each kind of part looks: matched against the part name, first hit wins
FINISH = [(r"gasket|seal|o-ring|ring seal|boot|cap$|hose|grommet|washer", (0.0, 0.75)),
          (r"bolt|screw|nut|stud|washer|clip|spring|pin|dowel", (0.55, 0.45)),
          (r"block|head|cover|housing|sump|case|manifold|pump body|bracket", (0.15, 0.7))]


# The page's system filters. A part belongs to a system when its section, its catalogue diagram or
# its name (a regular expression on the part file name) is listed. A system crosses the model's
# sections on purpose: fuel takes the injectors from the head, cooling the core plugs from the block.
SYSTEMS = [
    dict(id="timing", name="Timing", sections=[5], diagrams=[], names=[r"^(camshaft|crankshaft|injection pump)$"],
         about="The toothed belt at the front turns the camshaft and the injection pump in step with the crankshaft, "
               "both at half engine speed, so the valves open and the fuel arrives at the right moment."),
    dict(id="fuel", name="Fuel", sections=[8], diagrams=["injectors-pipes", "fuel-pump"], names=[r"^(injection pump gear|injection pump hub|pump hub nut)", r"^boost pipe"],
         about="The lift pump draws diesel from the tank, the Bosch VE injection pump raises it to high pressure and meters it, "
               "and the four injectors spray it straight into the cylinders."),
    dict(id="air", name="Air and exhaust", sections=[9], diagrams=["manifolds", "turbocharger"], names=[r"^manifold stud"],
         about="The turbocharger's turbine, spun by the exhaust, drives a compressor that pushes air through the intercooler into the "
               "inlet manifold; a wastegate caps the boost, and a pipe tells the injection pump how much boost there is."),
    dict(id="cooling", name="Cooling", sections=[7], diagrams=["coolant-pump", "cooling-fan-belt", "thermostat-housing"],
         names=[r"core plug", r"^(jacket plug|coolant drain plug|head gasket)"],
         about="The water pump pushes coolant through the jackets in the block and head; the thermostat holds it back "
               "until the engine is warm, then sends it to the radiator."),
    dict(id="belt", name="Belt drive", sections=[10], diagrams=["alternator", "power-steering-pump"],
         names=[r"^(ancillary belt|crank pulley|coolant pump pulley|fan pulley|belt tensioner)"],
         exclude=[r"^(flywheel housing|starter motor|vacuum pump)"],
         about="One ribbed belt from the crankshaft pulley turns the fan, the water pump, the alternator and the power steering pump; "
               "an automatic tensioner keeps it tight."),
    dict(id="oil", name="Lubrication", sections=[6], diagrams=["oil-filter", "sump", "jet-adaptors", "engine-breather"],
         names=[r"oil seal|oil filler cap|^(T seal)$", r"^turbo oil"], exclude=[r"^coolant drain plug"],
         about="The oil pump on the crankshaft draws oil from the sump through a strainer, and sends it through the filter "
               "to the bearings, the camshaft, the valve gear and the jets under the pistons."),
    dict(id="valves", name="Valve train", sections=[3], diagrams=["camshaft", "valves-tappets", "rockershaft"],
         names=[r"^(valve guide|inlet seat insert|exhaust seat insert)"],
         about="The camshaft's lobes lift roller followers and pushrods, the rockers above the head push the valves open, "
               "and the valve springs close them again."),
    dict(id="starting", name="Starting", sections=[], diagrams=["starter-motor"], names=[r"^(starter ring gear|flywheel housing starter stud)$"],
         about="The starter motor in the flywheel housing turns the engine over: its solenoid pushes a small pinion into the ring gear on the "
               "flywheel, and planet gears inside multiply the motor's torque."),
    dict(id="vacuum", name="Brake vacuum", sections=[], diagrams=["vacuum-pump"], names=[],
         about="A diesel has no throttle to make vacuum for the brake servo, so a pump on the cam side makes it, "
               "worked by an eccentric on the camshaft."),
    dict(id="crank", name="Crank and pistons", sections=[2], diagrams=["crankshaft-bearings", "piston-connecting-rod-bearings", "flywheel-clutch"],
         names=[r"^(main cap|main cap bolt|main cap dowel)\b"],
         about="The pistons and connecting rods turn the push of each power stroke into the crankshaft's rotation; "
               "the flywheel at the back smooths the pulses."),
]


def system_members(parts, lines):
    """{system id: [pid, ...]} by the rules in SYSTEMS."""
    out = {}
    for s in SYSTEMS:
        pids = []
        for pid, p in parts.items():
            diagram = lines[p["line"]]["diagram"] if p["line"] in lines else ""
            if any(re.search(n, p["name"]) for n in s.get("exclude", [])):
                continue
            if (p["section"] in s["sections"] or diagram in s["diagrams"]
                    or any(re.search(n, p["name"]) for n in s["names"])):
                pids.append(pid)
        out[s["id"]] = pids
    return out


def base_name(stem):
    """'injector upper spring 3' -> 'injector upper spring': the name a part shares with its copies."""
    return re.sub(r"(\s+\d+[a-z]?)+$", "", stem)


def split_name(name):
    """'Injector (Bosch two-spring nozzle holder, ...)' -> ('Injector', 'Bosch two-spring nozzle holder, ...')."""
    m = re.fullmatch(r"(.+?)\s*\((.+)\)", name)
    return (m.group(1), m.group(2)[0].upper() + m.group(2)[1:]) if m else (name, "")


def public_remark(text):
    """The ledger's remark, minus the model's version labels and dates, in the site's first person."""
    text = re.sub(r"\s*\((?:[^()]*\bv\d+\b[^()]*|\d{4}-\d\d-\d\d)\)", "", text)
    text = text.replace("an owner's post", "a post by another owner").replace("the owner's", "my")
    return text[:1].upper() + text[1:] if text else ""


def finish(stem):
    for pattern, mr in FINISH:
        if re.search(pattern, stem):
            return mr
    return (0.3, 0.6)


def load_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def catalogue_lines():
    """[(line id, row, [part stems])] in ledger order, and {stem: line id}."""
    rows, loose, parts, built = ledger.build()
    table = ledger.read_map()
    lines, owner = [], {}
    for i, r in enumerate(rows):
        m = table.get((r["group"], r["ref"]))
        found = []
        if m and m["patterns"]:
            import fnmatch
            found = sorted(n for n in parts if any(fnmatch.fnmatchcase(n, p) for p in m["patterns"]))
        lid = f"L{i + 1:03d}"
        lines.append((lid, r, found))
        for n in found:
            owner[n] = lid
    return lines, owner, loose


def section_of(path):
    m = re.search(r"engine_300tdi/(\d\d) ([^/]+)/(v\d+)/", path)
    return int(m.group(1)), m.group(2), m.group(3)


def section_source(folder):
    """The script that draws a section version: its .py other than the render and photo helpers."""
    pys = [f for f in (PROJECT / folder).glob("*.py") if f.name != "render.py" and not f.name.startswith(("photo", "test"))]
    return max(pys, key=lambda f: f.stat().st_size).relative_to(PROJECT).as_posix() if pys else ""


def fingerprint(entries):
    """Changes when a section's parts, colours or files change: the GLB is rebuilt only then."""
    import hashlib
    h = hashlib.sha1()
    for pid, path, colour, stem in entries:
        f = PROJECT / path
        h.update(f"{pid}|{path}|{colour}|{f.stat().st_size}|{f.stat().st_mtime_ns}|{SIMPLIFY}|{CREASE}\n".encode())
    return h.hexdigest()[:16]


def copy_page(out):
    """The page's own files into the output folder (the parts index is filled in later)."""
    for f in PAGE_SRC.rglob("*"):
        if f.is_file():
            dst = out / f.relative_to(PAGE_SRC)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)


def part_mesh(path):
    mesh = trimesh.load(PROJECT / path, force="mesh")
    mesh.merge_vertices()
    return trimesh.graph.smooth_shade(mesh, angle=np.radians(CREASE))


def write_section_glb(entries, out_glb, materials):
    """entries: [(pid, path, colour)] -> a GLB with one named node per part (Z up, mm)."""
    scene = trimesh.Scene()
    for pid, path, colour, stem in entries:
        mesh = part_mesh(path)
        key = (colour, finish(stem))
        if key not in materials:
            rgb = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            metal, rough = key[1]
            materials[key] = trimesh.visual.material.PBRMaterial(
                name=f"{colour[1:]}-{metal}-{rough}", baseColorFactor=rgb + [1.0], metallicFactor=metal, roughnessFactor=rough)
        mesh.visual = trimesh.visual.TextureVisuals(material=materials[key])
        scene.add_geometry(mesh, node_name=pid, geom_name=pid)
    scene.export(out_glb)


def gltfpack(src, dst):
    cmd = f'{GLTFPACK} -i "{src}" -o "{dst}" {" ".join(SIMPLIFY)} -cc -kn -km -vp 16'
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode != 0 or not pathlib.Path(dst).exists():
        sys.exit(f"gltfpack failed on {src}:\n{r.stdout}\n{r.stderr}")


def glb_triangles(path):
    """Triangle count of a packed GLB, read from its accessors (no decoding needed)."""
    data = pathlib.Path(path).read_bytes()
    n = int.from_bytes(data[12:16], "little")
    doc = json.loads(data[20:20 + n])
    return sum(doc["accessors"][p["indices"]]["count"] // 3 for m in doc["meshes"] for p in m["primitives"] if "indices" in p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(REPO / "web"))
    ap.add_argument("--all", action="store_true", help="rebuild every section's GLB, changed or not")
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    (out / "model").mkdir(parents=True, exist_ok=True)
    copy_page(out)
    before = load_json(out / "parts.json", {})
    old_prints = {s["id"]: s.get("fingerprint") for s in before.get("sections", [])}

    fsass = json.loads((ENGINE / "engine.fsass").read_text(encoding="utf-8"))
    lines, owner, loose = catalogue_lines()
    # every encyclopedia/*.json may hold "lines" (keyed "diagram;ref"), "parts" (keyed by a part's base
    # name) and "sections" (keyed "1".."10"); later files (by name) win
    # and "notes" (keyed "diagram;ref"): the public wording of the ledger's remark on how it is drawn
    about_parts, about_sections = {"lines": {}, "parts": {}, "notes": {}}, {}
    for f in sorted((ENGINE / "encyclopedia").glob("*.json")):
        d = load_json(f, {})
        for k in ("lines", "parts", "notes"):
            about_parts[k].update(d.get(k, {}))
        about_sections.update(d.get("sections", {}))

    sections, parts, by_section = {}, {}, {}
    for p in fsass["parts"]:
        num, name, version = section_of(p["path"])
        stem = pathlib.Path(p["path"]).stem
        folder = pathlib.Path(p["path"]).parent.as_posix()
        sections.setdefault(num, dict(id=num, name=name, version=version, file=f"model/{num}-{name.replace(' ', '-')}.glb",
                                      source=section_source(folder), parts=0))
        sections[num]["parts"] += 1
        pid = f"p{num}-{sections[num]['parts']:03d}"     # numbered within its section, so one section can be rebuilt alone
        by_section.setdefault(num, []).append((pid, p["path"], p["color"], stem))
        entry = dict(name=stem, section=num, line=owner.get(stem))
        if about_parts["parts"].get(base_name(stem)):
            entry["about"] = about_parts["parts"][base_name(stem)]
        parts[pid] = entry

    # where each part sits at full explosion, clear of every other part
    t = time.time()
    order = list(parts)
    ex = explode_layout.layout([dict(section=parts[pid]["section"], path=fsass["parts"][i]["path"]) for i, pid in enumerate(order)],
                               PROJECT, report=True)
    for pid, o in zip(order, ex):
        parts[pid]["ex"] = [round(float(v), 1) for v in o]
    print(f"  explode layout in {time.time() - t:.0f} s")

    used = {p["line"] for p in parts.values() if p["line"]}
    out_lines = {}
    for lid, r, found in lines:
        if lid not in used:
            continue
        key = f'{r["group"]};{r["ref"]}'
        name, note = split_name(r["name"])
        out_lines[lid] = dict(diagram=r["group"], ref=r["ref"], number=r["numbers"], older=r["older"], name=name, note=note, qty=r["qty"],
                              applies=r["applies"], status=r["status"], remark=about_parts["notes"].get(key, public_remark(r["remark"])), about=about_parts["lines"].get(key, ""))

    materials, total = {}, 0
    with tempfile.TemporaryDirectory() as tmp:
        for num in sorted(by_section):
            s = sections[num]
            dst = out / s["file"]
            s["fingerprint"] = fingerprint(by_section[num])
            if not args.all and dst.exists() and old_prints.get(num) == s["fingerprint"]:
                s["triangles"] = glb_triangles(dst)
                total += s["triangles"]
                print(f"  {s['file']}: unchanged")
                continue
            t = time.time()
            raw = pathlib.Path(tmp) / f"{num}.glb"
            write_section_glb(by_section[num], raw, materials)
            gltfpack(raw, dst)
            s["triangles"] = glb_triangles(dst)
            total += s["triangles"]
            print(f"  {s['file']}: {s['parts']} parts, {s['triangles']:,} triangles, {dst.stat().st_size / 1e6:.1f} MB "
                  f"(from {raw.stat().st_size / 1e6:.0f} MB, {time.time() - t:.0f} s)")

    for s in sections.values():
        s["about"] = about_sections.get(str(s["id"]), "")
    members = system_members(parts, out_lines)
    print("systems: " + ", ".join(f"{s['name']} {len(members[s['id']])}" for s in SYSTEMS))
    for f in (out / "model").glob("*.glb"):           # a section renamed or a version folder gone
        if f"model/{f.name}" not in {s["file"] for s in sections.values()}:
            f.unlink()
    doc = dict(title="Land Rover 300Tdi", built=time.strftime("%Y-%m-%d"), catalogue=CATALOGUE_URL, repo=REPO_URL,
               sections=[sections[k] for k in sorted(sections)], lines=out_lines, parts=parts,
               systems=[dict(id=s["id"], name=s["name"], about=s["about"], parts=members[s["id"]]) for s in SYSTEMS])
    (out / "parts.json").write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    size = sum(f.stat().st_size for f in (out / "model").glob("*.glb"))
    print(f"{len(parts)} parts in {len(sections)} sections, {len(out_lines)} catalogue lines, "
          f"{sum(1 for p in parts.values() if not p['line'])} parts with no catalogue line")
    print(f"{total:,} triangles, {size / 1e6:.1f} MB of model, parts.json {(out / 'parts.json').stat().st_size / 1e3:.0f} kB")
    missing = sorted({lid for lid, l in out_lines.items() if not l["about"]})
    print(f"catalogue lines with no 'about' text yet: {len(missing)}")
    page = out / "index.html"
    if page.exists():
        write_index(page, doc)
        print(f"parts index written into {page}")


INDEX_START = "<!-- parts index: written by engine_300tdi/tools/web_export.py -->"
INDEX_END = "<!-- end of parts index -->"


def write_index(page, doc):
    """The page's static parts index (readable without JavaScript, and by search engines)."""
    from html import escape as e
    counts = {}
    for p in doc["parts"].values():
        if p["line"]:
            counts[p["line"]] = counts.get(p["line"], 0) + 1
    html = []
    for s in doc["sections"]:
        lids = [lid for lid, l in doc["lines"].items() if any(p["line"] == lid and p["section"] == s["id"] for p in doc["parts"].values())]
        # one folder per section, all closed; the shared name lets only one be open at a time
        html.append(f'<details class="index-section" id="section-{s["id"]}" name="index">')
        html.append(f'<summary><h3>{e(s["name"].capitalize())}</h3>'
                    f'<span class="n" data-total="{len(lids)}">{len(lids)} parts</span></summary>')
        if s.get("about"):
            html.append(f'<p>{e(s["about"])}</p>')
        html.append('<table class="parts-table"><thead><tr><th>Part</th><th>Part number</th><th>Fitted</th><th>What it does</th></tr></thead><tbody>')
        for lid in lids:
            l = doc["lines"][lid]
            first = l["number"].split(" / ")[0]
            link = f"#{first}" if first else f"#line={lid}"
            older = f'<small>replaces {e(l["older"])}</small>' if l["older"] else ""
            applies = "".join(f'<small>{e(x)}</small>' for x in (l["note"], l["applies"]) if x)
            html.append(f'<tr><td><a href="{e(link)}">{e(l["name"])}</a>{applies}</td><td>{e(l["number"])}{older}</td>'
                        f'<td>{e(l["qty"])}</td><td>{e(l["about"])}</td></tr>')
        html.append("</tbody></table></details>")
    text = page.read_text(encoding="utf-8")
    a, b = text.index(INDEX_START) + len(INDEX_START), text.index(INDEX_END)
    page.write_text(text[:a] + "\n" + "\n".join(html) + "\n    " + text[b:], encoding="utf-8")


if __name__ == "__main__":
    main()
