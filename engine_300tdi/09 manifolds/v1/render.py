"""Pictures of the manifolds and turbo, on their own and on the engine.

    python "engine_300tdi/09 manifolds/v1/render.py"

Run manifolds.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the section on its own: from the manifold side, and from behind
    picture engine.png      the engine so far, from the manifold side
    picture turbo.png       the turbo close up, the inlet manifold hidden
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

OTHERS = [ENGINE / "01 block" / "v13", ENGINE / "02 crank and pistons" / "v5", ENGINE / "03 valve gear" / "v4", ENGINE / "04 head" / "v6",
          ENGINE / "05 timing case" / "v5", ENGINE / "06 oil system" / "v3", ENGINE / "07 cooling" / "v2", ENGINE / "08 fuel" / "v2",
          ENGINE / "10 ancillaries" / "v1"]


def main():
    print(look.picture(HERE, size=(1300, 950), views=[("from the manifold side, front", (0.6, 1.0, 0.35)), ("from the manifold side, behind", (-0.7, 1.0, 0.25))]))
    everything = [HERE] + OTHERS
    print(look.picture(everything, out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("manifold side", (0.15, 1.0, 0.25)), ("front left, above", (1.0, 1.0, 0.6))]))
    print(look.picture(everything, out=str(HERE / "picture turbo.png"), size=(1300, 950), hide=("inlet manifold", "inlet heat shield", "boost pipe"),
                       views=[("turbo from the side, below", (0.1, 1.0, -0.15)), ("turbo from behind", (-1.0, 0.8, 0.1))]))


if __name__ == "__main__":
    main()
