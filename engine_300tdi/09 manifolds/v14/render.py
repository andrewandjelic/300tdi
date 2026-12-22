"""Pictures of the manifolds and turbo, on their own and on the engine.

    python "engine_300tdi/09 manifolds/v14/render.py"

Run manifolds.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the section on its own: from the manifold side, and from behind
    picture engine.png      the engine so far, from the manifold side
    picture turbo.png       the turbo close up, the inlet manifold hidden
    picture inlet.png       the inlet manifold on its own, from the head side and from above (as the seller photos)
    picture top.png         the engine from the front, manifold side, above (as the clean engine photo)
    picture boost pipe.png  the boost pipe's route: from behind, and from below on the manifold side
    picture his turbo.png   the turbo from outboard with the inlet manifold hidden, as his photo of it going on
    picture breather.png    the cyclone breather and its hoses: from the front of the pump side (as the photo of the
                            engine on the blue floor), and from above on the pump side (as the crate photo)
    picture breather side.png   the same from the pump side, level, and from behind the pump side
    picture inlet photos.png    the inlet manifold as the photo check's cameras saw it: front, manifold side, above (as the
                            blue floor photo), and from above the front (as the crate photo)
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

def newest_others():
    """The newest finished version (one with a .fsass) of every other section."""
    out = []
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit() and d.name[:2] != "09"):
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            out.append(max(done, key=lambda v: int(v.name[1:])))
    return out


OTHERS = newest_others()


def main():
    print(look.picture(HERE, size=(1300, 950), views=[("from the manifold side, front", (0.6, 1.0, 0.35)), ("from the manifold side, behind", (-0.7, 1.0, 0.25))]))
    everything = [HERE] + OTHERS
    print(look.picture(everything, out=str(HERE / "picture engine.png"), size=(1300, 950),
                       views=[("manifold side", (0.15, 1.0, 0.25)), ("front left, above", (1.0, 1.0, 0.6))]))
    print(look.picture(everything, out=str(HERE / "picture turbo.png"), size=(1300, 950), hide=("inlet manifold", "inlet heat shield", "boost pipe"),
                       views=[("turbo from the side, below", (0.1, 1.0, -0.15)), ("turbo from behind", (-1.0, 0.8, 0.1))]))
    print(look.picture(HERE, out=str(HERE / "picture boost T.png"), size=(1300, 950), hide=("inlet manifold", "inlet heat shield", "manifold gasket"),
                       views=[("compressor from behind, outboard", (-1.0, 0.9, 0.35)), ("from outboard (as his photo)", (-0.05, 1.0, 0.45))]))
    print(look.picture(everything, out=str(HERE / "picture his turbo.png"), size=(1300, 950), hide=("inlet manifold", "inlet heat shield", "boost pipe"),
                       views=[("from outboard, the inlet manifold off (as his photo of the turbo going on)", (0.05, 1.0, 0.22)), ("front, outboard, above", (0.8, 1.0, 0.5))]))
    others = ("manifold gasket", "exhaust", "turbine", "turbo", "compressor", "down pipe", "wastegate", "EGR", "inlet heat shield", "boost pipe")
    print(look.picture(HERE, out=str(HERE / "picture inlet.png"), size=(1300, 950), hide=others,
                       views=[("from the head side", (0.08, -1.0, 0.45)), ("from above", (0.0, 0.25, 1.0))]))
    print(look.picture(everything, out=str(HERE / "picture top.png"), size=(1300, 950),
                       views=[("front, manifold side, above", (0.75, 0.55, 1.1)), ("manifold side, above", (0.1, 1.0, 0.9))]))
    print(look.picture(everything, out=str(HERE / "picture breather.png"), size=(1300, 950),
                       views=[("front of the pump side, above", (1.0, -0.8, 0.45)), ("pump side, from above", (0.15, -0.45, 1.0))]))
    print(look.picture(everything, out=str(HERE / "picture breather side.png"), size=(1300, 950),
                       views=[("pump side", (0.1, -1.0, 0.2)), ("behind the pump side, above", (-0.8, -1.0, 0.5))]))
    print(look.picture(everything, out=str(HERE / "picture inlet photos.png"), size=(1300, 950),
                       views=[("front, manifold side, above (blue floor photo)", (0.42, 0.42, 0.8)), ("from above the front (crate photo)", (0.47, 0.03, 0.88))]))
    print(look.picture(everything, out=str(HERE / "picture boost pipe.png"), size=(1300, 950), ghost=("rocker cover", "cylinder head", "cylinder block"),
                       views=[("from behind, above", (-1.0, -0.2, 0.55)), ("manifold side, from below", (0.0, 1.0, -0.35))]))


if __name__ == "__main__":
    main()
