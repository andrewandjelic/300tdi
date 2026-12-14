"""Pictures of the cylinder head, on its own and on the engine.

    python "engine_300tdi/04 head/v10/render.py"

Run head.py first, and the generators of the other nine sections (this reads their STL parts).

    picture.png             the head with everything on it: cam side, manifold side, bottom face
    picture cover off.png   rocker cover off, the valve gear in the rocker chamber
    picture end on.png      cylinder 1 from the front with the head and block see-through: valve,
                            port, injector, glow plug and pushrod in one view
    picture engine.png      the engine so far
    picture from above.png  the engine from where the crate photo was taken: above, the front at the
                            bottom (the photo the rocker cover, cap and lifting bracket are drawn from)
    picture top.png         the same view of the head alone, close up, and the view of the photo of
                            the cover in a Defender (from the front, manifold side, above)
    picture lifting brackets.png (v8) both lifting brackets close up: the rear one from the rear
                            on the pump side and from the front over the head, the front one from
                            above the front
"""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

def newest(section):
    """The newest version of a section that has its assembly file (v8: other sections change alongside this one)."""
    done = [v for v in (ENGINE / section).iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
    return max(done, key=lambda v: int(v.name[1:]))


BLOCK = newest("01 block")
CRANK = newest("02 crank and pistons")
GEAR = newest("03 valve gear")
REST = [newest(s) for s in ("05 timing case", "06 oil system", "07 cooling", "08 fuel", "09 manifolds", "10 ancillaries")]
COVER = ("rocker cover", "oil filler cap")
NOT_CYL_1 = tuple(f"{name} {n}" for n in range(2, 9) for name in (
    "follower guide", "follower roller", "follower slide", "guide bolt", "guide bolt washer", "pushrod", "rocker", "rocker bush",
    "adjusting screw", "adjusting nut", "inlet valve", "exhaust valve", "valve spring", "spring seat", "spring cap", "stem cap",
    "stem seal", "collet", "valve guide", "inlet seat insert", "exhaust seat insert")) \
    + tuple(f"{name} {n}" for n in (2, 3, 4) for name in ("injector", "glow plug")) \
    + tuple(f"{name} cyl {n}" for n in (2, 3, 4) for name in (
        "piston", "con rod", "con rod cap", "gudgeon pin", "top ring", "second ring", "oil ring", "big-end", "small-end bush", "circlip 1", "circlip 2")) \
    + ("crank pulley", "pulley", "crank key", "flywheel", "starter ring gear", "clutch dowel", "spigot bush", "rocker pedestal", "pedestal",
       "rocker washer", "rocker spacer", "cam thrust plate", "thrust plate bolt", "main cap", "rear oil seal", "seal housing", "head bolt",
       "rocker cover bolt", "oil filler cap", "head core plug")


def main():
    print(look.picture(HERE, size=(1200, 850), views=[("cam side, from above the front", (0.8, -1.3, 0.8)), ("manifold side, from above the front", (0.8, 1.3, 0.7)),
                                                      ("bottom face", (0.1, -0.35, -1.0))]))
    print(look.picture([HERE, GEAR], out=str(HERE / "picture cover off.png"), size=(1300, 900), hide=COVER + ("camshaft", "cam ", "follower", "guide bolt", "thrust plate"),
                       views=[("rocker cover off, from above the cam side", (0.5, -1.0, 1.3)), ("straight down", (0.0, -0.02, 1.0))]))
    print(look.picture([HERE, GEAR, CRANK, BLOCK], out=str(HERE / "picture end on.png"), size=(1000, 1200), ghost=("cylinder head", "cylinder block", "rocker cover", "head gasket"),
                       hide=NOT_CYL_1, views=[("cylinder 1 from the front, head and block see-through", (1.0, 0.0, 0.0))]))
    engine = [HERE, GEAR, CRANK, BLOCK] + REST
    print(look.picture(engine, out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("front-right, above (cam side)", (0.9, -1.3, 0.6)), ("front-left, above (manifold side)", (0.9, 1.3, 0.6))]))
    above = lambda at, direction, dist: tuple(a + d * dist / math.sqrt(sum(c * c for c in direction)) for a, d in zip(at, direction))
    at = (0.0, 0.0, 640.0)
    print(look.picture(engine, out=str(HERE / "picture from above.png"), size=(1300, 1500),
                       views=[("from above, the front at the bottom (the crate photo's view)", above(at, (0.30, 0.02, 1.0), 1500), at, (-1, 0, 0), 30)]))
    at, at2 = (0.0, -5.0, 670.0), (70.0, 20.0, 660.0)
    print(look.picture(HERE, out=str(HERE / "picture top.png"), size=(1100, 1500),
                       views=[("the head from above, the front at the bottom", above(at, (0.30, 0.02, 1.0), 1150), at, (-1, 0, 0), 30),
                              ("from the front, manifold side, above", above(at2, (0.80, 0.62, 0.78), 800), at2, (0, 0, 1), 30)]))
    rear, front = (-250.0, -85.0, 630.0), (225.0, 62.0, 625.0)
    print(look.picture(HERE, out=str(HERE / "picture lifting brackets.png"), size=(1300, 1000),
                       views=[("rear lifting bracket, from the rear on the pump side", above(rear, (-0.8, -0.6, 0.35), 520), rear, (0, 0, 1), 30),
                              ("rear lifting bracket, from the front over the head", above(rear, (0.85, -0.25, 0.5), 520), rear, (0, 0, 1), 30),
                              ("front lifting bracket, from above the front", above(front, (0.45, -0.1, 0.9), 450), front, (0, 0, 1), 30)]))


if __name__ == "__main__":
    main()
