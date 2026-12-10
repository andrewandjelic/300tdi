"""Pictures of block v12, including two from the viewpoints of the photos it was traced from.

    python -I "engine_300tdi/01 block/v12/render.py"

Run block.py and photo_trace.py first (this reads the STL parts and cameras.json). -I because one
picture is pasted next to a downloaded photo; the libraries live in the user's site-packages,
which -I leaves out, so that folder is added back by hand.

    picture.png            three-quarter views
    picture faces.png      rear face bare, rear face with the seal housing on, sump face
    as photo rear.png      the photo of the bare rear face next to the model seen from the same place
    as photo underside.png the model seen from where the underside photo was taken
"""
import json
import pathlib
import site
import sys
import tempfile

sys.path.append(site.getusersitepackages())
HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
from PIL import Image  # noqa: E402
from partlib import look  # noqa: E402
import tdi300 as E  # noqa: E402

SEAL_PARTS = ("rear oil seal", "seal housing bolt")
REAR_PHOTO = ENGINE / "reference" / "rear face" / "IMG-20120607-00301.jpg"


def side_by_side(paths, out):
    ims = [Image.open(p).convert("RGB") for p in paths]
    h = min(i.height for i in ims)
    ims = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in ims]
    sheet = Image.new("RGB", (sum(i.width for i in ims), h), "white")
    x = 0
    for i in ims:
        sheet.paste(i, (x, 0))
        x += i.width
    sheet.save(out)
    return out


def main():
    cams = json.loads((HERE / "cameras.json").read_text())
    zc, x0 = E.CRANK_Z, E.BLOCK_REAR_X
    look.picture(HERE, views=[("rear-left, above", (-1.0, 1.2, 0.7)), ("rear-right, below", (-1.0, -1.1, -0.8)),
                              ("front-right, above", (1.0, -1.3, 0.8))])
    scratch = tempfile.TemporaryDirectory()
    tmp = [pathlib.Path(scratch.name) / f"{i}.png" for i in range(3)]
    rear_view = ("", (x0 - 1500, 0, zc + 40), (x0, 0, zc + 40), (0, 0, 1), 17)
    look.picture(HERE, out=str(tmp[0]), size=(1000, 1000), hide=SEAL_PARTS, views=[("rear face, seal housing off",) + rear_view[1:]])
    look.picture(HERE, out=str(tmp[1]), size=(1000, 1000), views=[("rear face, seal housing on",) + rear_view[1:]])
    look.picture(HERE, out=str(tmp[2]), size=(1000, 1000),
                 views=[("sump face from below, front at the top", (-9, 0, zc - 1900), (-9, 0, zc), (1, 0, 0), 17)])
    print(side_by_side(tmp, HERE / "picture faces.png"))

    c = cams["rear R2"]
    look.picture(HERE, out=str(tmp[0]), size=(1200, 900), hide=SEAL_PARTS,
                 views=[("model, from where the photo was taken", c["position"], c["target"], c["up"], c["angle"])])
    print(side_by_side([REAR_PHOTO, tmp[0]], HERE / "as photo rear.png"))
    c = cams["underside U1"]
    look.picture(HERE, out=str(HERE / "as photo underside.png"), size=(800, 1200),
                 views=[("model, from where the underside photo was taken", c["position"], c["target"], c["up"], c["angle"])])
    scratch.cleanup()


if __name__ == "__main__":
    main()
