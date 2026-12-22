"""Pictures of the oil system, on its own and on the engine.

    python "engine_300tdi/06 oil system/v6/render.py"

Run oil_system.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the oil system's own parts: from the cam side below, and from above
    picture pump.png        the oil pump in the back of the timing gear housing, cover plate off
    picture underside.png   the engine from below with the sump drawn see-through
    picture engine.png      the engine so far
    picture dipstick.png    the dipstick (v3): from below on the manifold side, as the owner's photo of
                            the block shows it; from above at the front, as his photo of the new engine
                            shows the handle; and square-on with block, sump and head see-through
"""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

BLOCK = ENGINE / "01 block" / "v15"
CRANK = ENGINE / "02 crank and pistons" / "v6"
GEAR = ENGINE / "03 valve gear" / "v4"
HEAD = ENGINE / "04 head" / "v11"
TIMING = ENGINE / "05 timing case" / "v10"
COOLING = ENGINE / "07 cooling" / "v7"
NOT_PUMP = ("sump", "oil pick-up", "oil drain", "breather drain", "oil filter", "oil thermostat", "waxstat", "oil pressure", "piston cooling", "oil dipstick",
            "oil pump cover", "timing belt", "housing gasket", "housing bolt", "housing locating", "injection pump", "crankshaft", "crank gear", "camshaft",
            "pump gear", "pump hub", "tensioner", "idler", "front cover", "pump access", "access plate")


def main():
    print(look.picture(HERE, size=(1300, 900), views=[("from the cam side, below", (0.6, -1.0, -0.55)), ("from the manifold side, above", (0.5, 1.0, 0.6))]))
    print(look.picture([HERE, TIMING], out=str(HERE / "picture pump.png"), size=(1300, 950), hide=NOT_PUMP,
                       views=[("the back of the timing gear housing: rotors, relief valve, pump inlet (cover plate off)", (-1.0, -0.15, -0.25))]))
    print(look.picture([HERE, TIMING, CRANK, BLOCK], out=str(HERE / "picture underside.png"), size=(1300, 950), ghost=("sump",), hide=("sump screw", "sump drain"),
                       views=[("from below, sump see-through (crank pulley at the top left, flywheel at the bottom right)", (0.25, 0.3, -1.0))]))
    everything = [HERE, COOLING, TIMING, HEAD, GEAR, CRANK, BLOCK]
    print(look.picture(everything, out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("front-right, below (cam side)", (0.9, -1.1, -0.35)), ("front-left, above (manifold side)", (1.0, 1.1, 0.5))]))

    el = math.radians(40.0)                             # the owner's photo of the block: from below, looking up at the manifold side
    at = (150.0, 90.0, 360.0)
    below = (at[0], at[1] + 650.0 * math.cos(el), at[2] - 650.0 * math.sin(el))
    above_at = (170.0, 60.0, 560.0)                     # the photo of the new engine: from above, the front at the bottom
    see_at = (110.0, 90.0, 330.0)
    print(look.picture(everything, out=str(HERE / "picture dipstick.png"), size=(1500, 900),
                       ghost=(),
                       views=[("manifold side from below (as the photo of the block)", below, at, (0.0, math.sin(el), math.cos(el)), 52.0),
                              ("front from above (as the photo of the new engine)", (230.0, 40.0, 1500.0), above_at, (-1.0, 0.0, 0.0), 34.0)]))
    print(look.picture(everything, out=str(HERE / "picture dipstick inside.png"), size=(1300, 1000),
                       ghost=("cylinder block", "sump", "main cap", "cylinder head", "rocker cover", "head gasket", "coolant pump housing", "timing gear housing"),
                       hide=("timing belt", "front cover", "fan", "viscous", "fan pulley", "crank pulley", "pulley", "mud flinger"),
                       views=[("square-on from the manifold side, block, sump and head see-through", (see_at[0] + 120.0, see_at[1] + 950.0, see_at[2] + 60.0), see_at, (0, 0, 1), 40.0)]))


if __name__ == "__main__":
    main()
