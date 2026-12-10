"""Pictures of the cooling parts, on their own and on the engine.

    python "engine_300tdi/07 cooling/v3/render.py"

Run cooling.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the cooling parts on their own: from the front left, and from behind
    picture front.png       the engine from the front, fan on and fan off
    picture engine.png      the engine so far
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

OTHERS = [ENGINE / "10 ancillaries" / "v1", ENGINE / "09 manifolds" / "v6", ENGINE / "08 fuel" / "v3", ENGINE / "06 oil system" / "v4", ENGINE / "05 timing case" / "v6",
          ENGINE / "04 head" / "v7", ENGINE / "03 valve gear" / "v4", ENGINE / "02 crank and pistons" / "v5", ENGINE / "01 block" / "v13"]
FAN = ("fan", "fan bolt", "viscous coupling")           # not the fan hub or the fan pulley


def main():
    print(look.picture(HERE, size=(1300, 950), views=[("from the front left", (1.0, 0.9, 0.4)), ("from behind (the faces that sit on the block and the head)", (-1.0, 0.5, 0.3))]))
    everything = [HERE] + OTHERS
    off = tuple(f"{name} {k}" for name in ("fan bolt",) for k in range(1, 5)) + ("viscous coupling", "fan.")
    print(look.picture(everything, out=str(HERE / "picture front.png"), size=(1300, 1000), views=[("from the front", (1.0, 0.0, 0.03)), ("front left, above", (1.0, 0.9, 0.45))]))
    print(look.picture(everything, out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("front-left, above (manifold side)", (1.0, 1.1, 0.5)), ("front-right, above (cam side)", (0.9, -1.2, 0.55))]))


if __name__ == "__main__":
    main()
