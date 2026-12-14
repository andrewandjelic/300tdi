"""Pictures of the ancillary belt drive on the engine's front, from where the reference photos were taken,
and (v4) of the back of the engine: the flywheel housing, the starter motor and the vacuum pump.

    python "engine_300tdi/10 ancillaries/v5/render.py"            every picture
    python "engine_300tdi/10 ancillaries/v5/render.py" rear starter  only those

Run ancillaries.py first (this reads its STL parts and the other sections').

    picture front.png        square on from the front, the fan and its coupling left out so the belt shows; then with them
    picture as photos.png    from where the owner's photo of his engine's front and the two photos of the bare engine on the blue floor were taken
    picture belt.png         the belt on its pulleys from the manifold side, from above and from below
    picture alternator.png   the alternator from the front, from the manifold side (as the owner's photo of it) and from behind
    picture tensioner.png    the tensioner (from low in front, as the owner's photo with the belt off, and close), the steering pump and crank pulleys
    picture rear.png         (v4) the back of the engine: square on from behind, from behind on the manifold side and on the cam side
    picture starter.png      (v4) the starter from the manifold side, low, and from behind; then with the turbo left out
    picture vacuum pump.png  (v4) the vacuum pump from the cam side, from behind it, and close
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
from partlib import look  # noqa: E402

OTHERS = [ENGINE / "02 crank and pistons" / "v6", ENGINE / "07 cooling" / "v5", ENGINE / "05 timing case" / "v8", ENGINE / "01 block" / "v14",
          ENGINE / "04 head" / "v10", ENGINE / "06 oil system" / "v5", ENGINE / "09 manifolds" / "v7", ENGINE / "08 fuel" / "v5", ENGINE / "03 valve gear" / "v4"]
INSIDE = ("piston", "con rod", "big-end", "gudgeon", "main shell", "flywheel bolt", "flywheel dowel", "thrust", "top ring", "second ring", "oil ring", "circlip",
          "small-end", "clutch", "spigot", "engine top cover",   # the crank train's inside parts: not seen, slow to draw; the optional plastic cover
          "starter motor armature", "starter motor commutator", "starter motor magnet", "starter motor brush", "starter motor bush",
          "starter motor output shaft", "starter motor planet", "starter motor gear ring", "starter motor engagement lever", "starter motor solenoid plunger",
          "starter motor front bush", "starter motor rear bush", "vacuum pump plunger", "vacuum pump spring",
          "cam", "valve", "tappet", "follower", "rocker", "push rod", "collet", "spring")   # (v4) inside the starter, the pump and the block
TURBO = ("compressor", "turbine", "turbo", "wastegate", "boost", "exhaust", "inlet", "EGR", "down pipe", "manifold gasket")                               # (v4) left out in one of the starter's pictures
FAN = {"fan", "viscous coupling", "fan bolt 1", "fan bolt 2", "fan bolt 3", "fan bolt 4"}      # exact names: "fan pulley" and "fan hub" stay
UP = (0, 0, 1)
Z = 250.0                                                        # the crank's axis (tdi300.CRANK_Z)

_load = look._load
no_fan = False
no_turbo = False


def _load_some(folder):
    return [(n, m) for n, m in _load(folder) if not (no_fan and n in FAN) and not (no_turbo and n.startswith(TURBO))]


look._load = _load_some

PICTURES = {
    "front": (True, (1300, 1150), [("front, square on (fan left out)", (1500.0, 60.0, Z + 150.0), (370.0, 60.0, Z + 150.0), UP, 27.0)]),
    "front with fan": (False, (1300, 1150), [("front, square on", (1700.0, 40.0, Z + 150.0), (370.0, 40.0, Z + 150.0), UP, 24.0)]),
    "as photos": (True, (1150, 900), [("as the owner's photo of the front, from above", (1100.0, 40.0, Z + 1050.0), (365.0, 50.0, Z + 160.0), UP, 25.0),
                                      ("as the photo from the manifold side", (1100.0, 560.0, Z + 800.0), (370.0, 100.0, Z + 160.0), UP, 25.0),
                                      ("as the photo from the pump side", (1150.0, -480.0, Z + 510.0), (370.0, 80.0, Z + 160.0), UP, 25.0)]),
    "belt": (True, (1150, 900), [("from the manifold side", (270.0, 1500.0, Z + 150.0), (270.0, 150.0, Z + 150.0), UP, 23.0),
                                 ("from above", (280.0, 60.0, Z + 1500.0), (280.0, 60.0, Z + 200.0), (-1, 0, 0), 19.0),
                                 ("from below", (290.0, 60.0, Z - 1200.0), (290.0, 60.0, Z + 100.0), (1, 0, 0), 19.0)]),
    "alternator": (True, (1150, 900), [("alternator, front", (760.0, 520.0, Z + 380.0), (310.0, 228.0, Z + 236.0), UP, 20.0),
                                       ("from the manifold side (as the owner's photo)", (280.0, 900.0, Z + 300.0), (270.0, 230.0, Z + 250.0), UP, 20.0),
                                       ("from behind", (-150.0, 640.0, Z + 380.0), (270.0, 228.0, Z + 236.0), UP, 20.0)]),
    "tensioner": (True, (1150, 900), [("tensioner (as the owner's photo, from low in front)", (950.0, 60.0, Z + 60.0), (360.0, 60.0, Z + 230.0), UP, 26.0),
                                      ("tensioner, close", (800.0, -40.0, Z + 480.0), (350.0, 25.0, Z + 288.0), UP, 17.0),
                                      ("steering pump and crank pulleys", (900.0, 420.0, Z + 40.0), (350.0, 60.0, Z + 80.0), UP, 28.0)]),
    # v4: the back of the engine
    "rear": (False, (1150, 900), [("from behind, square on", (-1900.0, 0.0, Z + 60.0), (-280.0, 0.0, Z + 60.0), UP, 22.0),
                                  ("from behind, manifold side", (-1300.0, 1000.0, Z + 300.0), (-250.0, 120.0, Z + 60.0), UP, 25.0),
                                  ("from behind, cam side", (-1300.0, -1000.0, Z + 300.0), (-200.0, -100.0, Z + 80.0), UP, 25.0)]),
    "starter": (False, (1150, 900), [("starter, from the manifold side, low", (-150.0, 900.0, Z + 40.0), (-170.0, 160.0, Z + 115.0), UP, 24.0),
                                     ("starter, from behind and below", (-900.0, 650.0, Z - 300.0), (-200.0, 160.0, Z + 115.0), UP, 26.0)]),
    "starter no turbo": (False, (1150, 900), [("starter, from the manifold side (turbo and manifolds left out)", (-150.0, 900.0, Z + 250.0), (-170.0, 160.0, Z + 115.0), UP, 24.0)]),
    "vacuum pump": (False, (1150, 900), [("vacuum pump, from the cam side", (-110.0, -1000.0, Z + 300.0), (-110.0, -170.0, Z + 180.0), UP, 20.0),
                                         ("from behind, cam side", (-800.0, -700.0, Z + 400.0), (-110.0, -170.0, Z + 180.0), UP, 20.0)]),
}


def main(which):
    global no_fan, no_turbo
    for name in which or PICTURES:
        no_fan, size, views = PICTURES[name]
        no_turbo = name == "starter no turbo"
        print(look.picture([HERE] + OTHERS, out=str(HERE / f"picture {name}.png"), size=size, hide=INSIDE, views=views))


if __name__ == "__main__":
    main(sys.argv[1:])
