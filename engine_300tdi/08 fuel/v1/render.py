"""Pictures of the fuel parts, on their own and on the engine.

    python "engine_300tdi/08 fuel/v1/render.py"

Run fuel.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the fuel parts on their own: from the cam side, and from behind on the block's side
    picture cam side.png    the engine square-on from the cam side (the view of the reference photo), and from above the front
    picture engine.png      the engine so far
    picture close.png       close on the pump and lift pump, from where the reference photo was taken, and from above and behind
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

OTHERS = [ENGINE / "07 cooling" / "v1", ENGINE / "06 oil system" / "v2", ENGINE / "05 timing case" / "v5", ENGINE / "04 head" / "v5", ENGINE / "03 valve gear" / "v4",
          ENGINE / "02 crank and pistons" / "v4", ENGINE / "01 block" / "v11"]


def main():
    print(look.picture(HERE, size=(1300, 950), views=[("from the cam side, a little above", (0.25, -1.0, 0.35)), ("from the block's side, behind", (-0.8, 1.0, 0.35))]))
    everything = [HERE] + OTHERS
    print(look.picture(everything, out=str(HERE / "picture cam side.png"), size=(1300, 1000),
                       views=[("from the cam side", (0.0, -1.0, 0.25)), ("cam side, from above the front", (0.9, -1.2, 0.6))]))
    print(look.picture(everything, out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("front-right, above (cam side)", (0.9, -1.2, 0.55)), ("rear-right (cam side)", (-1.0, -1.1, 0.4))]))
    print(look.picture(everything, out=str(HERE / "picture close.png"), size=(1300, 950),
                       views=[("the pump and lift pump, as the reference photo shows them", (120.0, -900.0, 780.0), (120.0, -200.0, 500.0), (0, 0, 1), 28.0),
                              ("from above and behind", (-250.0, -750.0, 900.0), (60.0, -220.0, 520.0), (0, 0, 1), 28.0)]))


if __name__ == "__main__":
    main()
