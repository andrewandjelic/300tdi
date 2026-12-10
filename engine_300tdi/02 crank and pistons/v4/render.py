"""Pictures of the crank train, on its own and in the block.

    python "engine_300tdi/02 crank and pistons/v4/render.py"

Run crank_train.py first, and the block's block.py and photo_trace.py (this reads their STL parts
and the block's cameras.json).

    picture.png             the crank train on its own
    picture in block.png    the same inside block v4, the block drawn see-through
    as photo underside.png  block and crank train from where the underside photo of a rebuilt engine
                            was taken (LandyZone thread 285234, "Crank in block"), to set beside it
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

BLOCK = ENGINE / "01 block" / "v9"
NOT_IN_PHOTO = ("flywheel", "starter ring gear", "clutch dowel", "spigot bush", "crank pulley", "pulley", "crank key",
                "piston", "gudgeon pin", "circlip", "top ring", "second ring", "oil ring", "rear oil seal", "seal housing bolt")


def main():
    print(look.picture(HERE, views=[("front-left, above", (1.0, 1.3, 0.6)), ("left side", (0.0, 1.0, 0.05)),
                                    ("rear-right, below", (-1.0, -1.2, -0.5))]))
    print(look.picture([HERE, BLOCK], out=str(HERE / "picture in block.png"), ghost=("cylinder block",),
                       views=[("left side, block see-through", (0.05, 1.0, 0.1)), ("front-left, above", (1.0, 1.2, 0.7)),
                              ("from below", (0.3, -0.5, -1.0))]))
    c = json.loads((BLOCK / "cameras.json").read_text())["underside U1"]
    print(look.picture([HERE, BLOCK], out=str(HERE / "as photo underside.png"), size=(800, 1200), hide=NOT_IN_PHOTO,
                       views=[("model, from where the underside photo was taken", c["position"], c["target"], c["up"], c["angle"])]))


if __name__ == "__main__":
    main()
