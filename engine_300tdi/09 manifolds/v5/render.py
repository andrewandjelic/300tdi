"""Pictures of the manifolds and turbo, on their own and on the engine.

    python "engine_300tdi/09 manifolds/v5/render.py"

Run manifolds.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the section on its own: from the manifold side, and from behind
    picture engine.png      the engine so far, from the manifold side
    picture turbo.png       the turbo close up, the inlet manifold hidden
    picture inlet.png       the inlet manifold on its own, from the head side and from above (as the seller photos)
    picture top.png         the engine from the front, manifold side, above (as the clean engine photo)
    picture boost pipe.png  the boost pipe's route: from behind, and from below on the manifold side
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
    print(look.picture(HERE, out=str(HERE / "picture boost T.png"), size=(1300, 950), hide=("inlet manifold", "inlet heat shield", "manifold gasket"),
                       views=[("compressor from behind, outboard", (-1.0, 0.9, 0.35)), ("from outboard (as his photo)", (-0.05, 1.0, 0.45))]))
    others = ("manifold gasket", "exhaust", "turbine", "turbo", "compressor", "down pipe", "wastegate", "EGR", "inlet heat shield", "boost pipe")
    print(look.picture(HERE, out=str(HERE / "picture inlet.png"), size=(1300, 950), hide=others,
                       views=[("from the head side", (0.08, -1.0, 0.45)), ("from above", (0.0, 0.25, 1.0))]))
    print(look.picture(everything, out=str(HERE / "picture top.png"), size=(1300, 950),
                       views=[("front, manifold side, above", (0.75, 0.55, 1.1)), ("manifold side, above", (0.1, 1.0, 0.9))]))
    print(look.picture(everything, out=str(HERE / "picture boost pipe.png"), size=(1300, 950), ghost=("rocker cover", "cylinder head", "cylinder block"),
                       views=[("from behind, above", (-1.0, -0.2, 0.55)), ("manifold side, from below", (0.0, 1.0, -0.35))]))


if __name__ == "__main__":
    main()
