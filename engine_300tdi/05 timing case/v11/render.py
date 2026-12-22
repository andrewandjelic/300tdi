"""Pictures of the timing case, on its own and on the engine.

    python "engine_300tdi/05 timing case/v11/render.py"

Run timing.py first, and the generators of the block, the crank train, the valve gear and the head
(this reads their STL parts).

    picture.png             the timing case closed: from the front, and the back of the housing
    picture cover off.png   front cover off: the belt run from straight in front (the view of the
                            photos it was traced from) and from one side
    picture housing.png     the housing alone on the block, nothing in it (the view of photo A)
    picture engine.png      the engine so far
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

BLOCK = ENGINE / "01 block" / "v13"
CRANK = ENGINE / "02 crank and pistons" / "v6"
GEAR = ENGINE / "03 valve gear" / "v4"
HEAD = ENGINE / "04 head" / "v8"
COVER = ("front cover", "pump access plate", "access plate bolt", "access plate gasket")
DRIVE = ("timing belt", "crankshaft gear", "crank gear O-ring", "camshaft gear", "injection pump gear", "injection pump hub", "pump gear", "pump hub nut",
         "tensioner", "idler")


def main():
    print(look.picture(HERE, size=(1300, 900), views=[("from the front, a little to the manifold side", (1.0, 0.35, 0.25)),
                                                      ("the back of the housing (the face on the block)", (-1.0, -0.3, 0.2))]))
    print(look.picture(HERE, out=str(HERE / "picture cover off.png"), size=(1300, 950), hide=COVER,
                       views=[("front cover off, straight from the front", (1.0, 0.0, 0.0)), ("from the cam side, above", (0.8, -1.0, 0.5))]))
    print(look.picture([HERE, BLOCK, CRANK, GEAR], out=str(HERE / "picture housing.png"), size=(1300, 950), hide=COVER + DRIVE + ("crank pulley", "pulley", "crank key"),
                       views=[("the housing on the block, nothing in it", (1.0, 0.05, 0.1))]))
    print(look.picture([HERE, HEAD, GEAR, CRANK, BLOCK], out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("front-right, above (cam side)", (1.0, -1.1, 0.5)), ("front-left, above (manifold side)", (1.0, 1.1, 0.5))]))
    print(look.picture([HERE, HEAD, GEAR, CRANK, BLOCK], out=str(HERE / "picture engine cover off.png"), size=(1300, 950), hide=COVER + ("crank pulley", "pulley washer", "pulley bolt"),
                       views=[("front cover and crank pulley off", (1.0, -0.25, 0.2))]))


if __name__ == "__main__":
    main()
