"""Pictures of the valve gear, on its own and in the engine.

    python "engine_300tdi/03 valve gear/v2/render.py"

Run valve_gear.py first, and the block's and the crank train's generators (this reads their STL parts).

    picture.png             the valve gear on its own
    picture in engine.png   the same with block v6 drawn see-through and the crank train in place
    picture end on.png      looking along the engine from the front at cylinder 1 only: the pushrod
                            line from the cam up to the rocker, and the valve beside the bore
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

BLOCK = ENGINE / "01 block" / "v6"
CRANK = ENGINE / "02 crank and pistons" / "v1"
# for the end-on view: everything that belongs to the other cylinders, and what would hide cylinder 1
NOT_CYL_1 = tuple(f"{name} {n}" for n in range(2, 9) for name in (
    "follower guide", "follower roller", "follower slide", "guide bolt", "guide bolt washer", "pushrod", "rocker", "rocker bush",
    "adjusting screw", "adjusting nut", "inlet valve", "exhaust valve", "valve spring", "spring seat", "spring cap", "stem cap",
    "stem seal", "collet")) + tuple(f"{name} cyl {n}" for n in (2, 3, 4) for name in (
        "piston", "con rod", "con rod cap", "gudgeon pin", "top ring", "second ring", "oil ring", "big-end", "small-end bush", "circlip 1", "circlip 2")) \
    + ("crank pulley", "pulley", "crank key", "flywheel", "starter ring gear", "clutch dowel", "spigot bush", "rocker pedestal", "pedestal",
       "rocker washer", "rocker spacer", "cam thrust plate", "thrust plate bolt", "main cap", "rear oil seal", "seal housing")


def main():
    print(look.picture(HERE, size=(1200, 850), views=[("front-right, above (cam side)", (0.9, -1.3, 0.7)), ("front-left, above (valve side)", (0.9, 1.3, 0.8)),
                                                      ("cam side, level", (0.02, -1.0, 0.05))]))
    print(look.picture([HERE, CRANK, BLOCK], out=str(HERE / "picture in engine.png"), size=(1200, 900), ghost=("cylinder block",),
                       views=[("front-right, above, block see-through", (0.9, -1.3, 0.6)), ("cam side, level", (0.02, -1.0, 0.05)),
                              ("from above", (0.05, -0.25, 1.0))]))
    print(look.picture([HERE, CRANK, BLOCK], out=str(HERE / "picture end on.png"), size=(1000, 1100), ghost=("cylinder block",), hide=NOT_CYL_1,
                       views=[("cylinder 1 from the front, block see-through", (1.0, 0.0, 0.0))]))


if __name__ == "__main__":
    main()
