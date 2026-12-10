"""Pictures of the fuel parts, on their own and on the engine.

    python "engine_300tdi/08 fuel/v4/render.py"

Run fuel.py first, and the generators of the other sections (this reads their STL parts).

    picture.png             the fuel parts on their own: from the cam side, and from behind on the block's side
    picture cam side.png    the engine square-on from the cam side, and from above the front
    picture close.png       close on the pump and lift pump, from where the reference photo was taken, and from above and behind
    picture pump top.png    the boost compensator and the throttle close up: from outside and above, and from behind
    picture compensator.png see-through: the compensator's diaphragm, spring, star wheel, pin and cone, guide pin and reverse lever
    picture injector.png    see-through: one injector's nozzle, needle, disc, springs, pressure pin and filter (head v8)
    picture pipes.png       the injector pipes as the reference photos show them: from above with the front at the bottom (the
                            engine in a crate), and from the front on the pump side (the engine on a blue floor)
    picture pipes side.png  the pipes square-on from the pump side, and from behind and above
"""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
from partlib import look  # noqa: E402
import tdi300 as E  # noqa: E402

HEAD = ENGINE / "04 head" / "v8"
OTHERS = [ENGINE / "10 ancillaries" / "v3", ENGINE / "09 manifolds" / "v7", ENGINE / "07 cooling" / "v4", ENGINE / "06 oil system" / "v5", ENGINE / "05 timing case" / "v7", HEAD,
          ENGINE / "03 valve gear" / "v4", ENGINE / "02 crank and pistons" / "v6", ENGINE / "01 block" / "v13"]

CANT = math.radians(E.INJ_PUMP_CANT + 8.0)        # fuel v4 turns the pump 8 degrees further (PUMP_TURN in fuel.py)
PX, PY, PZ = E.INJ_PUMP_FACE_X - 0.5, E.PUMP_AXIS[0], E.z(E.PUMP_AXIS[1])
Y_PUMP = (0.0, math.cos(CANT), math.sin(CANT))        # the pump frame's axes in the engine
Z_PUMP = (0.0, -math.sin(CANT), math.cos(CANT))


def pump(x, y, z):
    return (PX + x, PY + y * Y_PUMP[1] + z * Z_PUMP[1], PZ + y * Y_PUMP[2] + z * Z_PUMP[2])


def away(at, direction, dist):
    n = math.sqrt(sum(d * d for d in direction))
    return tuple(a + dist * d / n for a, d in zip(at, direction))


def mix(*terms):
    return tuple(sum(w * v[i] for w, v in terms) for i in range(3))


def main():
    print(look.picture(HERE, size=(1300, 950), views=[("from the cam side, a little above", (0.25, -1.0, 0.35)), ("from the block's side, behind", (-0.8, 1.0, 0.35))]))
    everything = [HERE] + OTHERS
    print(look.picture(everything, out=str(HERE / "picture cam side.png"), size=(1300, 1000),
                       views=[("from the cam side", (0.0, -1.0, 0.25)), ("cam side, from above the front", (0.9, -1.2, 0.6))]))
    print(look.picture(everything, out=str(HERE / "picture close.png"), size=(1300, 950),
                       views=[("the pump and lift pump, as the reference photo shows them", (120.0, -900.0, 780.0), (120.0, -200.0, 500.0), (0, 0, 1), 28.0),
                              ("from above and behind", (-250.0, -750.0, 900.0), (60.0, -220.0, 520.0), (0, 0, 1), 28.0)]))

    top = pump(-80.0, 0.0, 135.0)                    # v4: the pump's top stands 20 higher
    outward = tuple(-v for v in Y_PUMP)
    print(look.picture(everything, out=str(HERE / "picture pump top.png"), size=(1300, 950),
                       views=[("compensator and throttle, from outside and above", away(top, mix((0.45, (1, 0, 0)), (0.75, outward), (0.55, Z_PUMP)), 420.0), top, Z_PUMP, 26.0),
                              ("from behind and above", away(top, mix((-0.8, (1, 0, 0)), (0.45, outward), (0.6, Z_PUMP)), 420.0), top, Z_PUMP, 26.0)]))

    lda = pump(-110.0, 0.0, 128.0)
    side = mix((0.25, (1, 0, 0)), (1.0, outward), (0.15, Z_PUMP))
    print(look.picture(HERE, out=str(HERE / "picture compensator.png"), size=(1300, 950),
                       ghost=["pump governor cover", "pump compensator cover", "injection pump", "pump compensator diaphragm"],
                       hide=["injector pipe", "spill", "pump bracket", "fuel lift pump", "lift pump", "pipe clip", "fuel feed", "pump banjo", "pump inlet", "pump return"],
                       views=[("compensator and throttle, see-through, from outside", away(lda, side, 260.0), lda, Z_PUMP, 30.0),
                              ("the same from the block's side", away(lda, mix((0.25, (1, 0, 0)), (1.0, Y_PUMP), (0.15, Z_PUMP)), 260.0), lda, Z_PUMP, 30.0)]))

    print(look.picture(everything, out=str(HERE / "picture pipes.png"), size=(1300, 1300), hide=("fan", "viscous"),
                       views=[("as the crate photo: from above, front at the bottom", (150.0, -120.0, 1500.0), (60.0, -170.0, 560.0), (-1, 0, 0), 30.0),
                              ("as the blue floor photo: front, pump side", (900.0, -850.0, 900.0), (60.0, -200.0, 540.0), (0, 0, 1), 26.0)]))
    print(look.picture(everything, out=str(HERE / "picture pipes side.png"), size=(1300, 1000), hide=("fan", "viscous"),
                       views=[("pump side, square on", (0.0, -1400.0, 760.0), (20.0, -200.0, 560.0), (0, 0, 1), 24.0),
                              ("from behind, pump side, above", (-900.0, -800.0, 1100.0), (20.0, -200.0, 560.0), (0, 0, 1), 26.0)]))

    lean = math.radians(E.INJECTOR_LEAN)
    axis = (0.0, -math.sin(lean), math.cos(lean))
    cx = E.CYL_X[0]
    mid = (cx, E.INJECTOR_Y + 85.0 * axis[1], E.z(E.HEAD_FACE_H) + 85.0 * axis[2])
    names = sorted(p.stem for p in HEAD.glob("*.stl"))
    keep = [n for n in names if n.startswith("injector") and n.endswith(" 1") and not n.startswith(("injector clamp", "injector roll pin"))]
    print(look.picture(HEAD, out=str(HERE / "picture injector.png"), size=(1300, 1000),
                       hide=[n for n in names if n not in keep], ghost=["injector body", "injector nozzle"],
                       views=[("injector 1 see-through, from the front", away(mid, (1.0, 0.0, 0.0), 330.0), mid, axis, 34.0),
                              ("from the front and outside", away(mid, (1.0, -0.6, 0.15), 330.0), mid, axis, 34.0)]))


if __name__ == "__main__":
    main()
