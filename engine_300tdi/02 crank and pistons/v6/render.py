"""Pictures of the crank train, on its own and in the block, and of the crank pulley from the front.

    python "engine_300tdi/02 crank and pistons/v6/render.py"

Run crank_train.py first (this reads its STL parts and block v13's).

    picture.png             the crank train on its own
    picture in block.png    the same inside block v13, the block drawn see-through
    picture pulley.png      the crank pulley, its bolt and washer, close up
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

BLOCK = ENGINE / "01 block" / "v13"


def main():
    print(look.picture(HERE, views=[("front-left, above", (1.0, 1.3, 0.6)), ("left side", (0.0, 1.0, 0.05)),
                                    ("rear-right, below", (-1.0, -1.2, -0.5))]))
    print(look.picture([HERE, BLOCK], out=str(HERE / "picture in block.png"), ghost=("cylinder block",),
                       views=[("left side, block see-through", (0.05, 1.0, 0.1)), ("front-left, above", (1.0, 1.2, 0.7)),
                              ("from below", (0.3, -0.5, -1.0))]))
    z = 250.0                                                 # the crank's axis (tdi300.CRANK_Z)
    print(look.picture(HERE, out=str(HERE / "picture pulley.png"), size=(900, 800),
                       views=[("crank pulley, front and side", (1000.0, 420.0, z + 260.0), (350.0, 0.0, z), (0, 0, 1), 15.0),
                              ("from the front", (1300.0, 0.0, z + 30.0), (350.0, 0.0, z), (0, 0, 1), 12.0),
                              ("from the side", (350.0, 900.0, z + 40.0), (350.0, 0.0, z), (0, 0, 1), 14.0)]))


if __name__ == "__main__":
    main()
