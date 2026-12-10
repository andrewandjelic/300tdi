"""300Tdi engine, section 9, version 5: inlet and exhaust manifolds, the turbocharger and its pipes.

    python "engine_300tdi/09 manifolds/v5/manifolds.py"

What changed from v4 (his photo of his new turbo going on):
    outlet    the compressor's outlet comes out of the bottom of the housing and points outboard, flat,
              not down to the intercooler hose as v1 to v4 drew it.
    boost T   a brass T screwed into the back of the outlet takes the place of the banjo: the wastegate
              hose goes up from its branch to the actuator, and the boost line leaves its back end: a
              short hose to the steel pipe, which runs back, across behind the head and forward along the
              pump side to the boost compensator as in v4. No banjo bolt or washers on his engine. The
              wastegate hose's nipple on the outlet is gone too.

What changed from v3 (he says the boost pipe's banjo is on the turbo's compressor housing):
    boost pipe its banjo bolts to a boss on the back of the compressor's outlet neck, above the wastegate
              hose's nipple; the pipe rises from it, runs back under the inlet manifold's heat shield, across
              behind the head and forward along the pump side to the boost compensator as in v3. The boss
              v3 put under the inlet manifold is gone.

What changed from v2 (he said there is nothing on top of the manifold: the pipe comes from the turbo's side
and runs all the way behind the engine):
    boost pipe its banjo is under the inlet manifold, on a boss just outboard of the front leg, above the
              turbo (the catalogue drawing has the banjo bolt pointing up; seller photos of the underside
              show tapped bosses on the legs). The pipe runs back under the box and under the heat shield,
              across behind the head, and forward along the pump side into the boost compensator's
              connection, which points backwards. The route is an estimate: no photo shows all of it.

What changed from v1 (his photos of his engine and of a clean one; four seller photos of the inlet manifold):
    inlet     redrawn. v1 had a narrow box against the head with the badge and ribs on its side, on four
              thin runners. The real one is a wide box (about 410 x 114 on top) standing outboard of the
              head over the exhaust, with fourteen lengthwise fins and the oval badge on TOP, on two legs:
              each leg is two runners rising at a slant from a twin-port flange, with a hole at the top
              for the M8 x 85 bolt (its head in the pocket between the runners) and an open slot at the
              bottom for the stud. The intake spigot points forward out of the front end; the EGR valve's
              pad is cast under the front end (blank: no EGR); the boost banjo was on top at the front.
    wastegate the can sits above the compressor (his photo of the turbo), its rod running down and
              forward to the lever; its bracket bolts to a boss on the bearing housing.

What is drawn (catalogue: manifolds and turbocharger; numbers in tdi300.py, "manifolds and turbo"):
    gasket    one manifold gasket ERR3785 for all eight ports.
    exhaust   the two cast pipes (front ERR4001, rear ERR4000) on ports 1 and 8, pushed into the
              turbo's turbine housing, which bolts straight onto ports 4 and 5 (the manual: seven M10
              fixings, the manifold comes off complete with the turbo). Nuts and washers on the
              head's studs.
    turbo     Garrett T250-04 (ERR4802) as its parts: turbine housing (the middle of the manifold,
              with the down-pipe flange and its three studs, the EGR flange), bearing housing clamped
              to it by four bolts and plates, compressor housing, compressor wheel and its nut, the
              turbine wheel and shaft, the wastegate actuator STC3084 on its bracket with the rod,
              end yoke STC4615 and clamp, the wastegate lever, the actuator's hose STC4617 and clips.
    oil       feed: adaptor ETC8820 in the block's hex-plugged hole on the skirt (block v13 leaves the
              plug out), union nut, braided pipe ERR4894, banjo ERR1125 and two washers FRC4808 on top
              of the bearing housing. Drain: pipe ERR4895 with its two-bolt flange and gasket ERR2109
              under the bearing housing, down to adaptor ERR335 in the block's boss on the ledge.
    EGR       his engine has no EGR: the blanking plate ERR4698 and its two socket screws, with his
              exhaust temperature probe in it (a generic probe: his own is not known).
    inlet     inlet manifold ERR3481: finned box on two legs of two runners, held by two M8 x 85 bolts
              (upper) and two nuts on studs (lower). Intake spigot at the front; core plug and drain plug
              in the rear end; heat shield ESR2422 under the rear end; boost pipe ERR4699 from a T on
              the turbo's compressor outlet (by a short hose), back, across behind the head and forward
              along the pump side to the boost compensator on the injection pump, with its hose and clip.

Not drawn: the down pipe and its nuts, the air filter and intercooler hoses, the engine breather.
Every position is an estimate fitted to the drawings, the photos and the space the other sections
leave; see tdi300.py for which numbers came from where.
"""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from partlib import export, fasteners, fittings, hardware  # noqa: E402
from partlib.features import cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

OTHERS = [("block v13", ENGINE / "01 block" / "v13"), ("crank train v5", ENGINE / "02 crank and pistons" / "v5"),
          ("valve gear v4", ENGINE / "03 valve gear" / "v4"), ("head v6", ENGINE / "04 head" / "v6"),
          ("timing case v5", ENGINE / "05 timing case" / "v5"), ("oil system v3", ENGINE / "06 oil system" / "v3"),
          ("cooling v2", ENGINE / "07 cooling" / "v2"), ("fuel v2", ENGINE / "08 fuel" / "v2"),
          ("ancillaries v1", ENGINE / "10 ancillaries" / "v1")]

# ----------------------------- PARAMETERS (mm) -----------------------------
FLANGE_T = 12.0             # [E] every manifold flange
EX_PIPE = (46.0, 36.0)      # [E] the two exhaust pipes: outside, bore
SOCKET = (56.0, 46.6, 17.0) # [E] the turbine housing's sockets for them: outside, bore, how far a pipe goes in
LOG_X = 72.0                # [E] the turbine housing's manifold part runs from -LOG_X to +LOG_X
NUT_POCKET = 26.0           # [E] room for a socket round the turbine housing's three nuts

# turbo (along the shaft, X; the shaft is at TURBO_AXIS)
TH_X = (-14.0, 30.0, 92.0)  # [E] turbine housing's middle: back face, front, diameter
SCROLL = (8.0, 44.0, 32.0, 20.0)   # [E] turbine scroll: X of its plane, path radius at the inlet and at the end, section radius
ELBOW = (60.0, 48.0, 38.0, 95.0, 345.5)   # [E] outlet elbow: outside, bore, bend radius, X of the down pipe's axis, its flange's top face
DP_FLANGE = (10.0, 40.0, 11.0, 36.0)      # [E] down pipe flange: thickness, stud circle radius, metal round each stud, middle radius
BH = (-80.0, -72.0, -22.0, -14.02, 124.0, 72.0, 110.0)   # [E] bearing housing: back plate from, to; body to; turbine flange to; back plate, body, flange diameters
CH = (-128.0, -80.02, 112.0, -102.0, 32.0, 54.0, 20.0)   # [E] compressor housing: back, front, middle diameter, scroll plane, path radius at its start and at the outlet, section radius
CH_NOSE = (-160.0, 72.0, 78.0, 54.0)      # [E] compressor inlet: end, outside, bead, bore
CH_OUTLET = (44.0, 36.0, 350.0)           # [E] compressor outlet pointing down: outside, bore, bottom end
CLAMP_R = 60.0              # [E] the four clamp bolts' radius
CLAMP_DISC = 66.0           # [E] radius of the turbine housing's flange that they screw into
CLAMP_DEG = (22.5, 112.5, 202.5, 292.5)   # [E] their directions, degrees from +Y toward +Z
OIL_BOSS = (-47.0, 24.0, 480.0)           # [E] oil inlet boss on top: X, diameter, top
DRAIN_FLANGE = (-47.0, 22.0, 50.0, 16.0)  # [E] drain flange: X, length along X, width across, bolt spacing either side

# wastegate (v2: the can above the compressor, as his photo shows; the rod runs down and forward to the lever)
CD, CL = 64.0, 31.0                         # [E] actuator can STC3084: diameter, length
CY = 234.0                                  # [E] Y of the can's axis, the rod and the lever: outboard of the turbine housing's inlet
CAN_C = (-70.0, 515.0)                      # [P+E] the can's middle: X, Z (above the compressor, below the exhaust pipes' height)
ROD_D = 6.0
LEVER_PIVOT = (58.0, 428.0)                 # [E] the wastegate shaft (along Y): X, Z
YOKE_PIN = (40.0, 408.0)                    # [E] end yoke pin: X, Z (the lever about square to the rod)
WG_BOSS = (-40.0, 470.0)                    # [E] the can bracket's boss on the bearing housing: X, Z

# inlet manifold (v2)
RUNNER = (44.0, 24.0, 150.0, 20.0, 6.0)     # [P+E] runners: outside, bend radius, Y where they reach into the box, how far up into it, splay of a pair's runners at the top
WEB = 36.0                                  # [P] the web joining a pair's two runners, square to them: the pair reads as one two-lobed duct (seller photos)
BOLT_SEAT_Y = 149.0                         # [M+E] M8 x 85 bolt, its end 1 short of the bottom of the head's hole: its head sits in the pocket between the runners
FINS = (14, 3.0, 3.5, 10.0)                 # [P] fins along the top: count, width, height, how far short of the box's ends they stop
BADGE = (-15.0, 48.0, 22.0, 2.5, 6.0)       # [P] oval badge pad on top: X, half length, half width, height, the clear border round it
SPIGOT_BEAD = 55.0
EGR_PAD = (165.0, 196.0, 50.0, 8.0)         # [P] the EGR valve's pad under the front end (cast blank): X, Y, diameter, how far it stands down

# heat shield, boost pipe
SHIELD = (-214.0, -167.0, 118.0, 200.0, 606.0, 1.5)   # [E] X from, to; Y from, to; underside; thickness
BOOST_PIPE = 6.0
CH_OUTLET_V5 = (360.0, 268.0, 28.0)        # [O+P] his turbo's compressor outlet, out of the bottom of the housing and pointing outboard: height of its run, Y of its end, bend radius
BOOST_T = (405.0, 6.0)                     # [O+E] the brass T screwed into the back of the outlet: height, how far its boss stands out
BOOST_RUN = (584.0, -262.0)                # [E] the pipe's run: height under the heat shield and behind the head; X behind the head
BOOST_HOSE = (46.0, 66.0, 12.2, 18.0)      # [E] hose on the compensator's connection: X from, to, bore, outside

TOUCH = 0.02
THREAD_DRAW = 0.1
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
HF = E.z(E.HEAD_FACE_H)
FACE = E.HEAD_MANIFOLD_Y
PZ = HF + E.PORT_H                          # port centres
G0, G1 = FACE + TOUCH, FACE + E.MANIFOLD_GASKET_T   # gasket
F0, F1 = G1 + TOUCH, G1 + TOUCH + FLANGE_T          # flanges
PORTS_X = [E.PORT_PITCH * (3.5 - k) for k in range(8)]
KIND = ["ex", "in", "in", "ex", "ex", "in", "in", "ex"]
STUDS = [(x, HF + h) for x, h in E.MANIFOLD_STUDS_V2]
STUD_KIND = list(E.MANIFOLD_FIXING_KIND)
TY, TZ = E.TURBO_AXIS[0], ZC + E.TURBO_AXIS[1]
EXY, EXZ = E.EXHAUST_PIPE_LINE[0], ZC + E.EXHAUST_PIPE_LINE[1]
M5, M6, M8, M10 = (hardware.metric(s) for s in ("M5", "M6", "M8", "M10"))


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def xz_plate(face, y0, y1):
    """A sketch drawn as (X, Z), pushed along Y from y0 to y1."""
    plane = Plane(origin=(0, y0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return extrude(plane * face, amount=y1 - y0, dir=(0, 1, 0))


def yz_plate(face, x0, x1):
    """A sketch drawn as (Y, Z), pushed along X from x0 to x1."""
    plane = Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return extrude(plane * face, amount=x1 - x0, dir=(1, 0, 0))


def xy_plate(face, z0, z1):
    return extrude(Plane(origin=(0, 0, z0)) * face, amount=z1 - z0)


def disc(u, v, r):
    return Pos(u, v) * Circle(r)


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def tube(path, od, bore=0.0):
    """Sweep a round section (hollow if bore) along a path (an Edge or Wire)."""
    plane = Plane(origin=path @ 0, z_dir=path % 0)
    body = sweep(plane * Circle(od / 2), path=path)
    if bore:
        body = body - sweep(plane * Circle(bore / 2), path=path)
    return body


def spline(points, t0, t1):
    return Spline(*points, tangents=(Vector(*t0).normalized(), Vector(*t1).normalized()))


def ring_x(od, bore, x0, x1, y, z):
    return cyl_x(od, x0, x1, y, z) - cyl_x(bore, x0 - 1, x1 + 1, y, z)


def ring_y(od, bore, y0, y1, x, z):
    return cyl_y(od, y0, y1, x, z) - cyl_y(bore, y0 - 1, y1 + 1, x, z)


def ring_z(od, bore, z0, z1, x, y):
    return cyl_z(od, z0, z1, x, y) - cyl_z(bore, z0 - 1, z1 + 1, x, y)


def on_axis(shape, p, axis):
    """Put a part drawn along +Z (head up, as partlib draws fasteners) at point p pointing along axis ('+x', '-y', ...)."""
    rot = {"+z": Rot(0, 0, 0), "-z": Rot(180, 0, 0), "+y": Rot(-90, 0, 0), "-y": Rot(90, 0, 0), "+x": Rot(0, 90, 0), "-x": Rot(0, -90, 0)}[axis]
    return Pos(*p) * rot * shape


def turbo_point(deg, r, x):
    """Point at radius r from the turbo's shaft, deg from +Y toward +Z, at X = x."""
    return (x, TY + r * math.cos(math.radians(deg)), TZ + r * math.sin(math.radians(deg)))


def scroll(x, r0, r1, deg0, deg1, r, steps=9):
    """Snail scroll round the turbo's shaft in the plane X = x: a round section of radius r whose
    distance from the shaft goes from r0 at deg0 to r1 at deg1, built from short ring segments
    (a swept spline would be smoother, but its booleans fail)."""
    axis = Axis((x, TY, TZ), (1, 0, 0))
    body = None
    for k in range(steps):
        a = deg0 + (deg1 - deg0) * k / steps
        b = deg0 + (deg1 - deg0) * (k + 1) / steps
        lo, hi = min(a, b) - 1.0, max(a, b) + 1.0
        rr = r0 + (r1 - r0) * (k + 0.5) / steps
        u = math.radians(lo)
        plane = Plane(origin=turbo_point(lo, rr, x), x_dir=(1, 0, 0), z_dir=(0, -math.sin(u), math.cos(u)))
        seg = revolve(plane * Circle(r), axis, hi - lo)
        body = seg if body is None else body + seg
    body += Pos(*turbo_point(deg1, r1, x)) * Sphere(r)
    return body


def scroll_path(x, r0, r1, deg0, deg1, steps=12):
    """Spiral round the turbo's shaft in the plane X = x, from deg0 (radius r0) to deg1 (radius r1)."""
    def at(t):
        return Vector(*turbo_point(deg0 + (deg1 - deg0) * t, r0 + (r1 - r0) * t, x))
    pts = [at(i / steps) for i in range(steps + 1)]
    return spline(pts, tuple(at(0.001) - at(0)), tuple(at(1) - at(0.999)))


# ------------------------------- flange outlines -------------------------------
def stud_xz(i):
    return STUDS[i]


EX_FLANGES = {   # port index: the studs that hold its flange
    0: (0, 6), 7: (1, 7), 34: (4, 5, 10),
}
IN_FLANGES = {   # the two port pairs: their bolt and stud
    (1, 2): (2, 8), (5, 6): (3, 9),
}


def ex_outline(key, grow=0.0):
    ports = (3, 4) if key == 34 else (key,)
    shapes = [disc(PORTS_X[p], PZ, 25.0 + grow) for p in ports] + [disc(*stud_xz(s), 11.5 + grow) for s in EX_FLANGES[key]]
    return hull(*shapes)


def in_outline(pair, grow=0.0):
    b, s = IN_FLANGES[pair]
    shapes = [disc(PORTS_X[p], PZ, 25.0 + grow) for p in pair] + [disc(*stud_xz(b), 11.0 + grow), disc(*stud_xz(s), 10.0 + grow)]
    return hull(*shapes)


def stud_hole(i, y0, y1):
    d = (M10.d if STUD_KIND[i] == "M10 stud" else M8.d) + 1.0
    return cyl_y(d, y0, y1, *stud_xz(i))


# ------------------------------- parts -------------------------------
def gasket():
    outline = [ex_outline(k, 2.6) for k in EX_FLANGES] + [in_outline(p, 2.6) for p in IN_FLANGES]
    body = xz_plate(Sketch() + outline, G0, G1)
    for x, kind in zip(PORTS_X, KIND):
        body -= cyl_y(E.PORT_D[kind] + 2.0, G0 - 1, G1 + 1, x, PZ)
    for i in range(len(STUDS)):
        body -= stud_hole(i, G0 - 1, G1 + 1)
    return one(body, "manifold gasket")


def exhaust_pipe(side):
    """side +1: front pipe on port 1; -1: rear pipe on port 8."""
    port = 0 if side > 0 else 7
    px = PORTS_X[port]
    flange = xz_plate(ex_outline(port), F0, F1)
    end_x = side * (LOG_X - SOCKET[2])
    path = FilletPolyline((px, F0 + 6, PZ), (px, 118.0, PZ), (side * 150.0, EXY, EXZ), (end_x, EXY, EXZ), radius=28.0)
    body = flange + tube(path, EX_PIPE[0], EX_PIPE[1])
    body -= cyl_y(E.PORT_D["ex"], F0 - 1, F0 + 10, px, PZ)
    for s in EX_FLANGES[port]:
        body -= stud_hole(s, F0 - 1, F1 + 1)
    return one(body, "exhaust pipe")


def turbine_housing():
    flange = xz_plate(ex_outline(34), F0, F1)
    log = cyl_x(SOCKET[0], -LOG_X, LOG_X, EXY, EXZ)
    body = flange + cyl_x(SOCKET[0], -LOG_X, LOG_X, EXY, EXZ)
    body += Pos(0, (F1 - 3 + EXY) / 2, 573) * Box(84, EXY - F1 + 3, 50)          # web from the flange out to the log
    body += Pos(0, (F1 - 3 + EXY) / 2, EXZ + 6) * Box(100, EXY - F1 + 3, 40)
    # the gas's way down from the log into the scroll, and the scroll round the turbine
    sx, r0, r1, sr = SCROLL
    inlet = FilletPolyline((sx, EXY, EXZ), (sx, TY + r0, EXZ), (sx, TY + r0, TZ), radius=30.0)
    body += tube(inlet, 2 * sr)
    body += scroll(sx, r0, r1, 0.0, -270.0, sr)
    body += cyl_x(TH_X[2], TH_X[0], TH_X[1], TY, TZ) + cyl_x(2 * CLAMP_DISC, TH_X[0], TH_X[0] + 8, TY, TZ)
    # outlet elbow and the down pipe flange
    od, bore, bend, dpx, dptop = ELBOW
    elbow = FilletPolyline((TH_X[1] - 4, TY, TZ), (dpx, TY, TZ), (dpx, TY, dptop - 4), radius=bend)
    body += tube(elbow, od)
    t, rs, ms, mr = DP_FLANGE
    corners = [(dpx + rs * math.cos(math.radians(a)), TY + rs * math.sin(math.radians(a))) for a in (30, 150, 270)]
    body += xy_plate(hull(disc(dpx, TY, mr), *[disc(u, v, ms) for u, v in corners]), dptop - t, dptop)
    # bosses: the clamp bolts', the wastegate shaft's, the EGR flange
    for a in CLAMP_DEG:
        p = turbo_point(a, CLAMP_R, 0)
        body += cyl_x(14, TH_X[0], 0, p[1], p[2])
    body += cyl_y(18, 180, CY - 4 - TOUCH, *LEVER_PIVOT)
    egr_x, egr_z = -30.0, 535.0
    pad = hull(disc(egr_x, egr_z, 18), disc(egr_x, egr_z - 22, 9), disc(egr_x, egr_z + 22, 9))
    body += xz_plate(pad, EXY + 6, 160.0)
    # cuts
    body -= cyl_x(56, TH_X[0] - 0.5, TH_X[1] + 2, TY, TZ)                         # turbine wheel's room
    body -= tube(elbow, bore)
    body -= cyl_z(bore, dptop - t - 1, dptop + 1, dpx, TY)
    for u, v in corners:
        body -= cyl_z(M8.d + THREAD_DRAW, dptop - t - 1, dptop + 1, u, v)
    for p in (3, 4):
        body -= cyl_y(E.PORT_D["ex"], F0 - 1, F1 + 6, PORTS_X[p], PZ)
    for s in EX_FLANGES[34]:
        body -= stud_hole(s, F0 - 1, F1 + 1)
        body -= cyl_y(NUT_POCKET, F1 + TOUCH / 2, EXY + 2, *stud_xz(s))
    body -= cyl_x(SOCKET[1], LOG_X - SOCKET[2] - 3, LOG_X + 1, EXY, EXZ)
    body -= cyl_x(SOCKET[1], -LOG_X - 1, -(LOG_X - SOCKET[2] - 3), EXY, EXZ)
    for a in CLAMP_DEG:
        p = turbo_point(a, CLAMP_R, 0)
        body -= cyl_x(M8.d + THREAD_DRAW, TH_X[0] - 1, 0.5, p[1], p[2])
    body -= cyl_y(8.2, 190, CY - 4, *LEVER_PIVOT)
    body -= cyl_y(30, 130, 161, egr_x, egr_z)
    for dz in (-22, 22):
        body -= cyl_y(M8.d + THREAD_DRAW, 139, 161, egr_x, egr_z + dz)
    return one(body, "turbine housing"), corners, (egr_x, egr_z)


def bearing_housing():
    b0, b1, body_end, f1, bp_d, body_d, fl_d = BH
    body = cyl_x(bp_d, b0, b1, TY, TZ) + cyl_x(body_d, b1, body_end, TY, TZ) + cyl_x(fl_d, body_end, f1, TY, TZ)
    ox, od, otop = OIL_BOSS
    body += cyl_z(od, TZ + 20, otop, ox, TY)
    dx, dl, dw, _ = DRAIN_FLANGE
    body += Pos(dx, TY, (DRAIN_TOP + TZ - 30) / 2) * Box(dl, dw, TZ - 30 - DRAIN_TOP)
    body -= cyl_x(8.6, b0 - 1, f1 + 1, TY, TZ)                                      # the shaft
    body -= cyl_z(fittings.banjo("M12").d + THREAD_DRAW, otop - 15, otop + 1, ox, TY)
    for s in (-1, 1):
        body -= cyl_z(M8.d + THREAD_DRAW, DRAIN_TOP - 1, DRAIN_TOP + 14, dx, TY + s * DRAIN_FLANGE[3])
    body -= cyl_z(10, DRAIN_TOP - 1, TZ - 10, dx, TY)
    body += cyl_y(16, TY + 15, BR_Y0 - TOUCH, *WG_BOSS)                         # the wastegate can bracket's boss
    body -= cyl_y(M6.d + THREAD_DRAW, BR_Y0 - 18, BR_Y0, *WG_BOSS)
    return one(body, "turbo bearing housing")


def compressor_housing():
    c0, c1, cd, sx, r0, r1, sr = CH
    end, nose_od, bead_od, bore = CH_NOSE
    body = cyl_x(cd, c0, c1, TY, TZ) + cyl_x(nose_od, end, c0 + 1, TY, TZ) + cyl_x(bead_od, end + 4, end + 8, TY, TZ)
    body += scroll(sx, r0, r1, 270.0, 0.0, sr) + Pos(*turbo_point(270.0, r0, sx)) * Sphere(sr)
    ood, obore, _ = CH_OUTLET
    oz, oend, obend = CH_OUTLET_V5
    oy = TY + r1
    opath = FilletPolyline((sx, oy, TZ), (sx, oy, oz), (sx, oend, oz), radius=obend)     # down out of the scroll, then outboard
    body += sweep(section_plane(opath) * Circle(ood / 2), path=opath)
    body += cyl_y(ood + 4, oend - 10, oend - 6, sx, oz)                                    # the bead the intercooler hose's clip sits behind
    tz, tout = BOOST_T
    body += cyl_x(16, sx - ood / 2 - tout, sx - ood / 2 + 6, oy, tz)                       # the boss the boost T screws into
    body -= cyl_x(M8.d + THREAD_DRAW, sx - ood / 2 - tout - 1, sx - obore / 2 + 1, oy, tz)
    body -= cyl_x(bore, end - 1, c1 - 4, TY, TZ)
    body -= cyl_x(cd - 40, c1 - 20, c1 + 1, TY, TZ)
    bpath = FilletPolyline((sx, oy, TZ - 20), (sx, oy, oz), (sx, oend + 1, oz), radius=obend)
    body -= sweep(section_plane(bpath) * Circle(obore / 2), path=bpath)
    return one(body, "compressor housing"), (sx - ood / 2 - tout, oy, tz)


def compressor_wheel():
    hub = Solid.make_cone(7, 23, 30, Plane(origin=(-118, TY, TZ), z_dir=(1, 0, 0)))
    body = hub + cyl_x(48, -88, -86, TY, TZ)
    for k in range(6):
        a = 360 / 6 * k
        blade = Box(30, 1.6, 21, align=(Align.CENTER, Align.CENTER, Align.MIN))
        blade = Pos(0, TY, TZ) * Rot(a, 0, 0) * Pos(-102, 0, 0) * Rot(0, 0, 18) * blade
        body += blade
    body -= cyl_x(8.1, -130, -80, TY, TZ)
    return one(body, "compressor wheel")


def turbine_wheel():
    body = cyl_x(8, -126, 0, TY, TZ) + Solid.make_cone(26, 9, 24, Plane(origin=(-10, TY, TZ), z_dir=(1, 0, 0)))
    for k in range(9):
        a = 360 / 9 * k
        blade = Box(26, 1.4, 17, align=(Align.CENTER, Align.CENTER, Align.MIN))
        body += Pos(0, TY, TZ) * Rot(a, 0, 0) * Pos(4, 0, 0) * Rot(0, 0, -20) * blade
    return one(body, "turbine wheel and shaft")


def clamp_plate(a):
    c = turbo_point(a, 55.0, 0)
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    face = hull(disc(c[1] - 4 * u[0], c[2] - 4 * u[1], 7.0), disc(c[1] + 4 * u[0], c[2] + 4 * u[1], 7.0))
    body = yz_plate(face, BH[2] - 5, BH[2] - TOUCH)
    p = turbo_point(a, CLAMP_R, 0)
    body -= cyl_x(M8.d + 0.6, BH[2] - 6, BH[2] + 1, p[1], p[2])
    return one(body, "clamp plate")


# wastegate pieces: drawn along +X from the can's front face (local), then turned onto the rod's line
_dx, _dz = CAN_C[0] - YOKE_PIN[0], CAN_C[1] - YOKE_PIN[1]
_dl = math.hypot(_dx, _dz)
ROD_LEN = _dl - CL / 2                      # the can's front face to the yoke pin
WG_DEG = math.degrees(math.atan2(_dz / _dl, -_dx / _dl))
WG_FRONT = (YOKE_PIN[0] + ROD_LEN * _dx / _dl, YOKE_PIN[1] + ROD_LEN * _dz / _dl)
BR_Y0, BR_Y1 = CY - CD / 2 - 4.0, CY - CD / 2 - TOUCH     # the bracket plate, just inboard of the can
DRAIN_TOP = 396.82          # [E] underside of the bearing housing's drain boss


def wg(shape):
    """Put a piece drawn along local +X (the can's front face at the origin, the pin at ROD_LEN) on the rod's line."""
    return Pos(WG_FRONT[0], CY, WG_FRONT[1]) * Rot(0, WG_DEG, 0) * shape


def actuator():
    body = cyl_x(CD, -CL, -6, 0, 0) + Solid.make_cone(CD / 2, CD / 2 - 8, 6, Plane(origin=(-6, 0, 0), z_dir=(1, 0, 0)))
    body += cyl_x(16, -1, 4, 0, 0)
    body += cyl_y(6, CD / 2 - 4, CD / 2 + 8, -CL / 2, 0)
    return one(wg(body), "wastegate actuator")


def bracket():
    face = hull(disc(*CAN_C, 22.0), disc(*WG_BOSS, 9.0))
    body = xz_plate(face, BR_Y0, BR_Y1)
    body -= cyl_y(M6.d + 0.4, BR_Y0 - 1, BR_Y1 + 1, *WG_BOSS)
    body -= cyl_x(BH[4] + 3, BH[0] - 1, BH[1] + 1, TY, TZ)          # shaped to clear the bearing housing's back plate
    return one(body, "wastegate actuator bracket")


def lever():
    px, pz = LEVER_PIVOT
    yx, yz = YOKE_PIN
    face = hull(disc(px, pz, 8.0), disc(yx, yz, 7.0))
    body = xz_plate(face, CY - 4, CY + 4) + cyl_y(8, 196, CY + 4, px, pz)
    body -= cyl_y(6.2, CY - 5, CY + 5, yx, yz)
    return one(body, "wastegate lever")


def end_yoke():
    body = Pos(ROD_LEN - 13, 0, 0) * Box(10, 18, 14)
    for s in (-1, 1):
        body += Pos(ROD_LEN, s * 7, 0) * Box(16, 4, 14)
    body -= cyl_y(6.2, -10, 10, ROD_LEN, 0)
    body -= cyl_x(ROD_D + 0.1, ROD_LEN - 19, ROD_LEN - 11.5, 0, 0)
    return one(wg(body), "wastegate end yoke")


def runner_path(x, s, dx=0.0):
    """Centre line of one runner: square out of its port, then up and out at a slant into the box's bottom.
    s: which way the pair's two runners splay (-1, +1, or 0 for the pair's middle)."""
    od, bend, ytop, into, splay = RUNNER
    return FilletPolyline((x + dx, F0 + 2.0, PZ), (x + dx, F1 + 6.0, PZ), (x + dx + s * splay, ytop, INLET[4] + into), radius=bend)


def section_plane(path, x_dir=(1, 0, 0)):
    return Plane(origin=path @ 0, x_dir=x_dir, z_dir=path % 0)


def inlet_manifold():
    x0, x1, y0, y1, z0, z1 = INLET
    ym = (y0 + y1) / 2
    body = yz_plate(Pos(ym, (z0 + z1) / 2) * RectangleRounded(y1 - y0, z1 - z0, 10.0), x0, x1)
    for r in (8.0, 4.0):                       # round the ends' edges (smaller if the bigger round fails)
        try:
            ends = body.edges().group_by(Axis.X)
            rounded = fillet(list(ends[0]) + list(ends[-1]), r)
            if rounded.is_valid and len(rounded.solids()) == 1:
                body = rounded
                break
        except Exception:                      # noqa: BLE001
            pass
    # fins along the top, cleared round the oval badge pad
    nf, fw, fh, fm = FINS
    fy0, fy1 = y0 + 10 + fw / 2 + 1, y1 - 10 - fw / 2 - 1
    for k in range(nf):
        y = fy0 + (fy1 - fy0) * k / (nf - 1)
        body += Pos((x0 + x1) / 2, y, z1 + (fh - 1) / 2) * Box(x1 - x0 - 2 * fm, fw, fh + 1)
    bx, ba, bb, bh, bm = BADGE
    body -= xy_plate(Pos(bx, ym) * Ellipse(ba + bm, bb + bm), z1, z1 + fh + 1)
    body += xy_plate(Pos(bx, ym) * Ellipse(ba, bb), z1 - 1, z1 + bh)
    # the two legs: flange, two runners and the web between them, the bolt's boss
    od, bend, ytop, into, splay = RUNNER
    for pair in IN_FLANGES:
        body += xz_plate(in_outline(pair), F0, F1)
        xa, xb = (PORTS_X[p] for p in pair)
        xm = (xa + xb) / 2
        for x in (xa, xb):
            body += tube(runner_path(x, 1 if x > xm else -1), od)
        mid = runner_path(xm, 0)
        body += sweep(section_plane(mid) * Rectangle(abs(xa - xb), WEB), path=mid)
        b, s = IN_FLANGES[pair]
        body += cyl_y(20, F1 - 1, BOLT_SEAT_Y, *stud_xz(b))
    # intake spigot at the front; the EGR valve's pad under the front end; heat shield screws' bosses
    sx, sy, sz, sod = SPIGOT
    body += cyl_x(sod, x1 - 8, sx, sy, sz) + cyl_x(SPIGOT_BEAD, sx - 9, sx - 5, sy, sz)
    ex, ey, ed, eh = EGR_PAD
    body += cyl_z(ed, z0 - eh, z0 + 3, ex, ey)
    for q in SHIELD_SCREWS:
        body += cyl_z(12, SHIELD[4] + SHIELD[5] + TOUCH, z0 + 1, *q)
    # cuts
    body -= cyl_x(sod - 7, x1 - 30, sx + 1, sy, sz)
    for dy in (-17, 17):
        body -= cyl_z(M8.d + THREAD_DRAW, z0 - eh - 1, z0 + 6, ex, ey + dy)
    for pair in IN_FLANGES:
        for p in pair:
            xm = sum(PORTS_X[q] for q in pair) / 2
            path = runner_path(PORTS_X[p], 1 if PORTS_X[p] > xm else -1)
            body -= sweep(section_plane(path) * Circle(E.PORT_D["in"] / 2), path=path)
            body -= cyl_y(E.PORT_D["in"], F0 - 1, F0 + 3, PORTS_X[p], PZ)
        b, s = IN_FLANGES[pair]
        bx_, bz_ = stud_xz(b)
        body -= cyl_y(M8.d + 1.0, F0 - 1, BOLT_SEAT_Y + 1, bx_, bz_)
        body -= cyl_y(20, BOLT_SEAT_Y, BOLT_SEAT_Y + 80, bx_, bz_)        # the pocket the bolt's head sits in
        sx_, sz_ = stud_xz(s)
        body -= cyl_y(M8.d + 1.0, F0 - 1, F1 + 1, sx_, sz_)
        body -= Pos(sx_, (F0 + F1) / 2, sz_ - 15) * Box(M8.d + 1.0, F1 - F0 + 2, 30)   # open slot: the flange drops onto the stud
        body -= cyl_y(22, F1, F1 + 14, sx_, sz_)                         # room for the nut and its washer
    body -= cyl_x(34, x0 - 1, x0 + 8, *CORE_PLUG)
    body -= cyl_x(12.1, x0 - 1, x0 + 14, *DRAIN_PLUG)
    for q in SHIELD_SCREWS:
        body -= cyl_z(M5.d + THREAD_DRAW, SHIELD[4], z0 + 12, *q)
    return one(body, "inlet manifold")


INLET = (E.INLET_BOX_V2[0], E.INLET_BOX_V2[1], E.INLET_BOX_V2[2], E.INLET_BOX_V2[3], ZC + E.INLET_BOX_V2[4], ZC + E.INLET_BOX_V2[5])
SPIGOT = (E.INLET_SPIGOT_V2[0], E.INLET_SPIGOT_V2[1], ZC + E.INLET_SPIGOT_V2[2], E.INLET_SPIGOT_V2[3])
CORE_PLUG = (192.0, 662.0)        # [E] Y, Z on the rear end
DRAIN_PLUG = (142.0, 642.0)       # [E] low on the rear end, inboard (seller photos)
SHIELD_SCREWS = ((-204.0, 140.0), (-180.0, 184.0))


def heat_shield():
    x0, x1, y0, y1, zb, t = SHIELD
    body = Pos((x0 + x1) / 2, (y0 + y1) / 2, zb + t / 2) * Box(x1 - x0, y1 - y0, t)
    body += Pos((x0 + x1) / 2, y1 - t / 2, zb - 7) * Box(x1 - x0, t, 14)
    for p in SHIELD_SCREWS:
        body -= cyl_z(M5.d + 0.5, zb - 1, zb + t + 1, *p)
    return one(body, "heat shield")


def main(folder):
    parts = {}
    put = parts.__setitem__

    put("manifold gasket", gasket())
    put("exhaust manifold front", exhaust_pipe(1))
    put("exhaust manifold rear", exhaust_pipe(-1))
    n = 0
    for i, kind in enumerate(STUD_KIND):
        if kind != "M10 stud":
            continue
        n += 1
        x, z = stud_xz(i)
        w = fasteners.plain_washer("M10")
        put(f"exhaust manifold washer {n}", on_axis(w, (x, F1 + TOUCH, z), "+y"))
        put(f"exhaust manifold nut {n}", on_axis(fasteners.hex_nut("M10"), (x, F1 + TOUCH + w.bounding_box().max.Z + TOUCH, z), "+y"))

    th, corners, (egr_x, egr_z) = turbine_housing()
    put("turbine housing", th)
    put("turbo bearing housing", bearing_housing())
    ch, t_face = compressor_housing()
    put("compressor housing", ch)
    put("compressor wheel", compressor_wheel())
    put("compressor wheel nut", on_axis(fasteners.hex_nut("M8"), (-118.02, TY, TZ), "-x"))
    put("turbine wheel and shaft", turbine_wheel())
    for k, a in enumerate(CLAMP_DEG, 1):
        p = turbo_point(a, CLAMP_R, 0)
        put(f"turbo clamp plate {k}", clamp_plate(a))
        put(f"turbo clamp bolt {k}", on_axis(fasteners.hex_bolt("M8", 25, threaded=False), (BH[2] - 5 - TOUCH, p[1], p[2]), "-x"))
    for k, (u, v) in enumerate(corners, 1):
        put(f"down pipe stud {k}", cyl_z(M8.d, ELBOW[4] - DP_FLANGE[0] - 30, ELBOW[4] - 1, u, v))

    # wastegate
    put("wastegate actuator", actuator())
    put("wastegate actuator bracket", bracket())
    put("wastegate actuator bracket bolt", on_axis(fasteners.hex_bolt("M6", 16, threaded=False), (WG_BOSS[0], BR_Y1 + TOUCH, WG_BOSS[1]), "+y"))
    put("wastegate actuator rod", wg(cyl_x(ROD_D, 4 + TOUCH, ROD_LEN - 12, 0, 0)))
    put("wastegate rod locknut", wg(on_axis(fasteners.hex_nut("M6"), (ROD_LEN - 18 - TOUCH, 0, 0), "-x")))
    put("wastegate end yoke", end_yoke())
    put("wastegate end yoke pin", cyl_y(6.0, CY - 10, CY + 10, *YOKE_PIN))
    put("wastegate lever", lever())
    # the boost T in the back of the compressor's outlet: its branch points up (the wastegate hose), its run out the back
    # (the boost line)
    t_x, ty_, tz = t_face
    tx = t_x - 12.0                                 # the branch's axis
    tee = cyl_x(12, t_x - 20, t_x - TOUCH, ty_, tz) + cyl_x(M8.d, t_x - 1, t_x + 10, ty_, tz)
    tee += cyl_z(12, tz, tz + 10, tx, ty_) + cyl_z(6, tz + 10, tz + 24, tx, ty_)
    tee += cyl_x(10, t_x - 34, t_x - 20, ty_, tz) + cyl_x(11.5, t_x - 30, t_x - 28, ty_, tz)
    put("boost T", tee)
    nx, nz = CAN_C
    hose_path = FilletPolyline((tx, ty_, tz + 13), (tx, ty_, 470.0), (tx, 290.0, 470.0), (nx, 290.0, nz),
                               (nx, CY + CD / 2 + 1, nz), radius=10.0)
    put("wastegate hose", tube(hose_path, 10.0, 6.2))
    put("wastegate hose clip 1", ring_y(13.0, 10.05, CY + CD / 2 + 2.5, CY + CD / 2 + 7, nx, nz))
    put("wastegate hose clip 2", ring_z(13.0, 10.05, tz + 15, tz + 19, tx, ty_))

    # oil feed: block adaptor, union nut, braided pipe with its banjo eye, bolt and washers
    fx, fz = E.TURBO_OIL_FEED_AT[0], ZC + E.TURBO_OIL_FEED_AT[1]
    face = 116.0                               # face of the block's boss round the hole (block v13: SKIRT_Y + 4)
    put("turbo oil feed adaptor", cyl_y(15.9, face - 11, face + TOUCH, fx, fz) + on_axis(fittings.hex_prism(22, 8 - TOUCH), (fx, face + TOUCH, fz), "+y")
        + cyl_y(12.0, face + 7, face + 20, fx, fz))
    put("turbo oil feed union nut", on_axis(fittings.union_nut("M12", 9.0), (fx, face + 8 + TOUCH, fz), "+y"))
    bj = fittings.banjo("M12")
    ox, _, otop = OIL_BOSS
    eye_z = otop + TOUCH + bj.washer_t + TOUCH + bj.eye_w / 2
    eye = Pos(ox, TY, eye_z) * fittings.banjo_eye("M12", pipe_d=9.0, tail=10.0, tail_deg=-90)
    feed = FilletPolyline((ox, TY - bj.eye_od / 2 - 9, eye_z), (ox, 108.0, eye_z), (-62.0, 108.0, 470.0), (-62.0, 110.0, 330.0),
                          (-30.0, 124.0, 296.0), (fx, 156.0, fz), (fx, face + 20.5, fz), radius=8.0)
    put("turbo oil feed pipe", eye + tube(feed, 9.0))
    put("turbo oil feed washer 1", Pos(ox, TY, otop + TOUCH) * fittings.seal_washer("M12"))
    put("turbo oil feed washer 2", Pos(ox, TY, eye_z + bj.eye_w / 2 + TOUCH) * fittings.seal_washer("M12"))
    put("turbo oil feed banjo bolt", Pos(ox, TY, eye_z + bj.eye_w / 2 + TOUCH + bj.washer_t + TOUCH) * fittings.banjo_bolt("M12"))

    # oil drain: flange and gasket under the bearing housing, pipe down to the block's adaptor
    dx, dl, dw, ds = DRAIN_FLANGE
    gt = 0.8
    put("turbo oil drain gasket", Pos(dx, TY, DRAIN_TOP - TOUCH - gt / 2) * Box(dl, dw, gt)
        - cyl_z(10, 0, 1000, dx, TY) - cyl_z(M8.d + 0.5, 0, 1000, dx, TY - ds) - cyl_z(M8.d + 0.5, 0, 1000, dx, TY + ds))
    fl_top = DRAIN_TOP - 2 * TOUCH - gt
    drain_x, drain_z = E.TURBO_OIL_DRAIN_AT[0], ZC + E.TURBO_OIL_DRAIN_AT[1]
    dface = 98.0                               # face of the block's boss on the ledge
    path = FilletPolyline((dx, TY, fl_top - 1), (dx, TY, 365.0), (drain_x, 130.0, drain_z), (drain_x, dface + 20.5, drain_z), radius=10.0)
    drain = Pos(dx, TY, fl_top - 3.5) * Box(dl, dw, 7.0) + tube(path, 12.0)
    for s in (-1, 1):
        drain -= cyl_z(M8.d + 0.5, fl_top - 8, fl_top + 1, dx, TY + s * ds)
    put("turbo oil drain pipe", drain - cyl_z(9, fl_top - 8, fl_top + 1, dx, TY))
    for k, s in enumerate((-1, 1), 1):
        put(f"turbo oil drain bolt {k}", on_axis(fasteners.hex_bolt("M8", 20, threaded=False), (dx, TY + s * ds, fl_top - 7 - TOUCH), "-z"))
    put("turbo oil drain adaptor", cyl_y(15.9, dface - 12, dface + TOUCH, drain_x, drain_z) + on_axis(fittings.hex_prism(22, 8 - TOUCH), (drain_x, dface + TOUCH, drain_z), "+y")
        + cyl_y(14.0, dface + 7, dface + 20, drain_x, drain_z))
    put("turbo oil drain union nut", on_axis(fittings.union_nut("M14", 12.0), (drain_x, dface + 8 + TOUCH, drain_z), "+y"))

    # EGR blanking plate, its screws, his exhaust temperature probe
    plate = hull(disc(egr_x, egr_z, 18), disc(egr_x, egr_z - 22, 9), disc(egr_x, egr_z + 22, 9))
    py0, py1 = 160.0 + TOUCH, 166.0
    put("EGR blanking plate", xz_plate(plate, py0, py1) - cyl_y(6.4, py0 - 1, py1 + 1, egr_x, egr_z)
        - cyl_y(M8.d + 0.5, py0 - 1, py1 + 1, egr_x, egr_z - 22) - cyl_y(M8.d + 0.5, py0 - 1, py1 + 1, egr_x, egr_z + 22))
    for k, dz in enumerate((-22, 22), 1):
        put(f"EGR blanking plate screw {k}", on_axis(fasteners.socket_head_screw("M8", 20), (egr_x, py1 + TOUCH, egr_z + dz), "+y"))
    probe = on_axis(fittings.hex_prism(14, 10), (egr_x, py1 + TOUCH, egr_z), "+y") + cyl_y(6.0, 148.0, 200.0, egr_x, egr_z)
    probe += tube(FilletPolyline((egr_x, 199.0, egr_z), (egr_x, 215.0, egr_z), (egr_x - 12, 222.0, egr_z + 30), radius=6.0), 4.0)
    put("exhaust temperature probe", probe)

    # inlet manifold and its pieces
    put("inlet manifold", inlet_manifold())
    for k, pair in enumerate(IN_FLANGES, 1):
        b, s = IN_FLANGES[pair]
        bx, bz = stud_xz(b)
        put(f"inlet manifold bolt {k}", on_axis(fasteners.hex_bolt("M8", 85, threaded=False), (bx, BOLT_SEAT_Y + TOUCH, bz), "+y"))
        sx_, sz_ = stud_xz(s)
        w8 = fasteners.plain_washer("M8")
        put(f"inlet manifold washer {k}", on_axis(w8, (sx_, F1 + TOUCH, sz_), "+y"))
        put(f"inlet manifold nut {k}", on_axis(fasteners.hex_nut("M8"), (sx_, F1 + 2 * TOUCH + w8.bounding_box().max.Z, sz_), "+y"))
    x0 = INLET[0]
    cup = cyl_x(33.9, x0, x0 + 8, *CORE_PLUG) - cyl_x(30.9, x0 - 1, x0 + 6.5, *CORE_PLUG)
    put("inlet manifold core plug", cup)
    put("inlet manifold drain plug washer", ring_x(18.0, 12.4, x0 - 1.5, x0 - TOUCH, *DRAIN_PLUG))
    put("inlet manifold drain plug", on_axis(fasteners.hex_bolt("M12", 12, threaded=False), (x0 - 1.5 - TOUCH, *DRAIN_PLUG), "-x"))
    put("inlet manifold heat shield", heat_shield())
    for k, p in enumerate(SHIELD_SCREWS, 1):
        put(f"inlet heat shield bolt {k}", on_axis(fasteners.hex_bolt("M5", 14, threaded=False), (p[0], p[1], SHIELD[4] - TOUCH), "-z"))

    # boost pipe: a short hose from the T's run to the steel pipe, which runs back, up to the height under the heat
    # shield, across behind the head and forward along the pump side into the compensator's connection (which points back)
    lda_y, lda_z = -336.9, 553.4                   # the boost compensator's connection (fuel v2), pointing back
    under, back_x = BOOST_RUN
    p0 = t_x - 36.0                                 # the steel pipe's end, inside the short hose
    path = FilletPolyline((p0, ty_, tz), (-200.0, ty_, tz), (-200.0, ty_, under), (back_x, ty_, under),
                          (back_x, lda_y, under), (-20.0, lda_y, under), (20.0, lda_y, lda_z), (BOOST_HOSE[0] + 8, lda_y, lda_z), radius=12.0)
    pipe = tube(path, BOOST_PIPE) + cyl_x(12.0, p0 - 8, p0, ty_, tz)
    pipe += cyl_x(12.0, BOOST_HOSE[0] - 2, BOOST_HOSE[0] + 8, lda_y, lda_z)
    put("boost pipe", pipe)
    put("boost pipe T hose", ring_x(BOOST_HOSE[3], BOOST_HOSE[2], t_x - 46, t_x - 24, ty_, tz))
    put("boost pipe hose", ring_x(BOOST_HOSE[3], BOOST_HOSE[2], BOOST_HOSE[0], BOOST_HOSE[1], lda_y, lda_z))
    put("boost pipe hose clip", ring_x(BOOST_HOSE[3] + 4, BOOST_HOSE[3] + 0.05, 61.0, 65.0, lda_y, lda_z))

    for name, shape in parts.items():
        export.save(name, one(shape, name) if not isinstance(shape, Solid) else shape, folder)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"manifold gasket": "#7a6f5c", "exhaust manifold": "#5b5550", "exhaust manifold washer": "#c9ccd1", "exhaust manifold nut": "#c9a44a",
              "turbine housing": "#4a4642", "turbo bearing housing": "#8d9399", "compressor housing": "#c2c5c9", "compressor wheel": "#d8dade",
              "compressor wheel nut": "#c9a44a", "turbine wheel": "#6c7176", "turbo clamp": "#c9a44a", "down pipe stud": "#c9ccd1",
              "wastegate": "#9ea3a8", "wastegate actuator": "#3a3c40", "wastegate hose": "#1b1c1e", "wastegate hose clip": "#c9ccd1",
              "turbo oil feed pipe": "#9ea3a8", "turbo oil": "#c9a44a", "turbo oil drain pipe": "#8d9399", "turbo oil drain gasket": "#7a6f5c",
              "EGR blanking plate": "#3a3c40", "EGR blanking plate screw": "#2f3134", "exhaust temperature probe": "#c9ccd1",
              "inlet manifold": "#b9bcc0", "inlet manifold bolt": "#c9a44a", "inlet manifold washer": "#c9ccd1", "inlet manifold nut": "#c9a44a",
              "inlet manifold core plug": "#c9a44a", "inlet manifold drain plug": "#c9ccd1", "inlet manifold heat shield": "#d4d6d9",
              "inlet heat shield bolt": "#c9a44a", "boost pipe": "#c9ccd1", "boost T": "#c9a44a", "boost pipe T hose": "#1b1c1e",
              "boost pipe hose": "#1b1c1e", "boost pipe hose clip": "#c9ccd1"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "manifolds.fsass").write_text(json.dumps({"name": "300Tdi manifolds and turbo v5", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in OTHERS:
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
