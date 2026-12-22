# Land Rover 300Tdi, part by part

A 3D model of the Land Rover 300Tdi diesel engine, built one part at a time, that you can take apart
in a browser. Click any part to see its name, its Land Rover part number, how many are fitted and what
it does. Light up one system (timing, fuel, cooling, lubrication, valve train, crank and pistons) and
the rest of the engine ghosts out.

**Open it: [andrewandjelic.com/300tdi](https://andrewandjelic.com/300tdi/)**

![The 300Tdi model, assembled, from the front left: fan, belt drive, alternator, exhaust manifold, turbo and wastegate can](media/engine.webp)

The engine is the 2.5 litre, four-cylinder, direct-injection turbo diesel that Land Rover fitted to the
Defender, the Discovery and the Range Rover Classic from 1994. This one is drawn as it left the factory,
from the one in a 1995 Defender 90, except the turbo: that engine has a TurboTechnics replacement, and
the model draws it.

**Status: all 10 sections drawn, 1,070 parts.** The turbo, the pulleys and the rocker cover were
placed from a walk-round video of the engine, by lining the video up with the model. In December 2026
most of the outside castings were redrawn from photos of the bare parts, several photos of each solved
together so that sizes could be measured, typically to 2 or 3 mm. The block, the
cylinder head and the inlet manifold are sculpted to look like sand castings. A few small
catalogue parts are not drawn yet; the parts ledger lists them.

## What it is for

- **Finding a part and its number.** Every part is matched to its line in the Land Rover parts
  catalogue: the part number, the number it replaced, how many are fitted, and any VIN or engine
  number limits. Search by name or number, or click it on the model.
- **Seeing how the engine goes together.** The explode slider pulls every part clear of the others,
  the X-ray makes the castings see-through, and the system filters show what belongs to what,
  across the castings: the fuel system takes in the injectors in the head and the lift pump on the
  block.
- **Linking to a part.** `andrewandjelic.com/300tdi/#ERR3339` opens the injector;
  `#system=fuel` opens the fuel system. The parts index under the model lists every catalogue part
  as plain text.
- **Reading the code behind a part.** Each part's card links to the script in this repo that draws it.

![The explode animation: the engine comes apart and goes back together, then turns once while it comes apart again](media/explode.gif)

## What it is not

- **Close, not exact.** Shapes and positions come from the catalogue's exploded diagrams, the workshop
  manual, published photos and one real engine, not from drawings or a scan. Where a size or position
  is an estimate, the part's card says so (83 catalogue lines are marked "to check").
- **Stock, apart from the turbo.** No EGR and no air conditioning parts.
- **No workshop data.** The descriptions say what each part is and does. There are no torque
  figures, clearances or pressures beyond a few published facts; use the workshop manual.
- **Check numbers before ordering.** Part numbers are from the parts catalogue and have been
  superseded over the years. Check with a supplier.
- **Not a Land Rover publication.** Land Rover is a trademark of JLR.

## How it is built

Like my other projects, this is built by directing AI coding agents. Every part is Python, drawn with
[build123d](https://github.com/gumyr/build123d), with standard parts (bolts, nuts, washers, threads)
from [bd_warehouse](https://github.com/gumyr/bd_warehouse) through a small shared library, `partlib/`.

```
engine_300tdi/
  tdi300.py             shared dimensions and the engine's datum (X forward, Y left, Z up, mm,
                        X = 0 at the centre main bearing), each number marked with its source
  01 block/v12/         one folder per section, one folder per version; a change is a new version,
  02 crank and pistons/   never an edit of the old one, so every earlier state is still here
  ...                   each version's script (block.py, head.py, ...) writes one STL per part
  08 fuel/v2/
  engine.fsass          the assembled engine: every part file with its colour (tools/assemble.py)
  ledger/               the parts catalogue, section by section, and which model file is which
                        catalogue line ("parts ledger.md" is the readable list)
  encyclopedia/         the text on the page: what each part is and does, and how sure the model is
  tools/
    fits.py             checks that no two parts overlap, inside a section and between sections
    ledger.py           matches the model to the catalogue and writes the parts ledger
    explode_layout.py   where every part goes in the exploded view, so that none ends up inside another
    web_export.py       builds the web page in web/: one simplified, compressed GLB per section
    explode_animation.py  the animation above
    publish.py          copies the code here, rebuilds the page and pushes
partlib/                the shared part library
web/                    the page itself (three.js), published by GitHub Pages
```

The model files themselves (STL, about 500 MB) are not kept here. To make them, install the
requirements and run each section's latest script, for example:

```
pip install -r requirements.txt
python "engine_300tdi/01 block/v12/block.py"
```

**How the page stays current.** `tools/publish.py` copies the code into this repo, rebuilds the
web models of the sections that changed and pushes. GitHub Pages publishes `web/`, and
andrewandjelic.com/300tdi/ shows that copy through a proxy rule, so the site follows this repo
with no separate deploy.

**The web models.** Each section is one GLB with every part as its own named node: crease-angle
normals, simplified and meshopt-compressed by [gltfpack](https://github.com/zeux/meshoptimizer),
10 million triangles down to 1.5 million and 5 MB in all. The page uses
[three.js](https://threejs.org/) (MIT licence, in `web/lib/`) and makes no requests to other sites.

## Licence

MIT: use, copy and change anything here, as long as the copyright notice in [LICENSE](LICENSE)
comes along. That covers the code, the model, the text and the page. It does not cover Land Rover's
part numbers and names, which are facts from their catalogue, or three.js in `web/lib/`, which has
its own MIT licence alongside it.
