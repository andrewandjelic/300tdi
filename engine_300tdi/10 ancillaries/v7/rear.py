"""300Tdi engine, section 10 v7, the parts at the back of the engine and on the cam side's rear opening: the flywheel
housing, the starter motor and the brake vacuum pump. Read by ancillaries.py, which saves the parts, colours them and checks them.

Shared coordinates (tdi300.py): X along the crank, + to the front; Y + to the manifold side; Z up; the crank's axis at Z = CRANK_Z.
(Y, Z above the crank) is a place seen from the front.

Marks: [Ph] measured in v7 from photos of the bare part (cameras solved together, 1 to 3 px per 1000), [C] catalogue, [E] estimate.

What changed in v7: all three units are redrawn from photos of the real bare parts (reference/photos/bare parts; the photos beside
the model are in reference/photos/checks/redraw 2026-12-21).

    flywheel housing   ERR4723. Before: a plain ring. Now the casting: front face with the D-shaped opening (210 wide, straight lower edge
                       68 below the crank), the wall lying back below it with a fan of seven ribs, the timing hole's boss, the bell with a
                       pillar at each gearbox bolt, the round rib, spokes and ejector marks inside, six counterbored bosses, the starter's
                       bore and the notch in the rim behind it, the pad with struts and two holes on top, two pairs of ears low down.
        measured       outlines, every hole, rib directions, the ears (two holes 38 apart, 55 long), the rim 76 behind the front face
                       (v6: 68). Photos: a seller's from the front, a seller's from behind, LandyZone 190217's from behind on an engine;
                       size from the crank flange (98.4). Photo 03 in the folder shows another engine's housing (seal in it): not used.
        fitted         from the bell outward the photos are 6 % smaller than drawn: bolt circle 370, rim 395, starter axis 187 from the
                       crank's. The model's ring gear (367.5 over the teeth, estimate) and starter axis (196) do not go in that, so the bell,
                       rim, pad and ears are drawn 6 % further out.
        guessed        wall thicknesses, rib heights, how far the wall lies back; which rim holes carry the nine studs (the ones that carry
                       one in either photo from behind); the wading plug's thread.
        does not fit   the six bolts from the front (tdi300.FLYWHEEL_HOUSING_FRONT_BOLTS) have no holes in the photos: kept, with small
                       bosses of their own. The round pocket in the front face (143 from the crank) is not over the model's camshaft (203).

    starter motor      NAD500210. Before: a disc with ears. Now: the closed domed nose with its opening toward the ring gear, the 92 spigot
                       [C], the three-eared flange with pockets and ribs, the lever's box, the solenoid on its seat with three screws, a wider
                       and longer body with four countersunk pole screws, a rounded end cover, two terminals, the strap and its grommet.
        measured       four photos: holes at 75.7 from the axis, three corners of a 107 square (same in the housing's photos); nose 63 behind
                       the flange; body 97 across (v6: 81), its end 225 in front of the flange (v6: 180); solenoid 58 across, 80.3 from
                       the axis (v6: 66.5), 9.6 degrees further round than v6. Same way up as v6. Axis and pinion are where they were.
        guessed        everything inside. The four pole screws mean pole shoes, so four of those replace v6's six magnets (no field coils
                       are drawn); v6's two through bolts are gone, no photo shows any.
        fitted         the flange is notched where block v15 has lugs for two of the bolts from the front (goes by itself if they move); the
                       battery terminal is 5 short, for the turbo.

    vacuum pump        ERR3539. Before: an odd-shaped flange with two pipes on the cover. Now: the 118 x 91.5 flange with thirteen pockets, six holes
                       and a tab below, the round body with the oil way under it, the larger head with its cover on six screws and two round
                       caps, the side chamber with the one-way valve's nozzle pointing to the rear, the steel guide, the plunger's round foot.
        measured       four photos, solved on the six holes (block v15's pattern, tdi300.SIDE_BOLTS_REAR_V15: agrees within 2 mm, the bottom
                       hole 2.7). The plunger's axis comes out within 1.1 of the camshaft's eccentric as modelled.
        guessed        pocket depths, the caps (+/- 4), everything inside, the harness bracket ERC9404, which holes stay empty (the catalogue
                       has five bolts; four are drawn, the breather drain hose runs in front of the two front holes).
        fitted         loose, the foot stands 32 inside the block's face; the model's eccentric only lets it stand 14 inside, so the plunger
                       is drawn pushed in and its guide 1.6 shorter.
        clashes left   the foot (33 across) with the block's wall behind the opening, and the flange's front edge with the breather drain hose, clip and
                       pipe (estimates): both need the neighbour to change.
"""
import math

from build123d import *  # noqa: F401,F403
from partlib import fasteners, hardware
from partlib.features import coil_spring, cyl_y, cyl_z
import tdi300 as E

ZC = E.CRANK_Z
M5, M8, M10 = hardware.metric("M5"), hardware.metric("M8"), hardware.metric("M10")
THREAD_DRAW = 0.1
TOUCH = 0.02

# ----------------------------- flywheel housing ERR4723 -----------------------------
# [Ph] = measured in v7 from three photos solved together (sellers' photos of ERR4723 from the front and from behind,
# LandyZone 190217's photo of an engine from behind; 1 to 3 px per 1000), scaled by the crank flange (98.4).
# In those photos the gearbox's bolt circle is 370 across, the rim 395 and the starter's axis 187 from the crank's.
# The model's ring gear (367.5 over the teeth) does not go through that, so everything from the bell outward is drawn
# 6 % further out (the bolt circle 393, the rim 418); from the crank out to the six bolts it is drawn as measured.
FH_FACE = E.BLOCK_REAR_X - TOUCH    # its front face, on the block's rear face
FH_BACK = FH_FACE - 12.0            # [E] seat of the six bolts from behind, in their counterbores
FH_FLOOR = -258.0                   # [E] the front wall's back face between the ribs
FH_TOPS = -267.0                    # [E] back faces of the ribs, the band round the opening and the bolts' bosses
FH_RIM = (-326.0, 10.0, 209.0, 193.0)   # the rim the gearbox bolts to: rear face [Ph], thickness [E], outside and inside radius [Ph, x 1.06]
FH_SHELL = ((FH_FACE, 179.0), (-262.0, 180.0), (-279.0, 196.0), (-286.0, 199.0), (-318.0, 201.0))   # [Ph+E] outside of the bell (X, radius)
FH_INSIDE = ((FH_FLOOR, 170.0), (-263.0, 176.0), (-276.0, 187.0), (-290.0, 191.5), (-330.0, 193.0))   # [Ph+E] inside of the bell (3 clear of the ring gear's teeth)
FH_OPENING = (105.0, -68.0, 10.5)   # [Ph] the D-shaped opening: radius of its top, height of its straight lower edge, width of the raised band round it
FH_SKIRT = (-85.0, -255.0, -264.0, 7.5)   # [Ph+E] below this height the front wall lies back: X at its top and at the bell's bottom, thickness
FH_RING_RIB = (143.5, 5.0)          # [Ph] the round rib between the six bolts: radius, width
FH_FAN = (229.5, 243.5, 257.0, 270.3, 283.7, 297.5, 311.5)    # [Ph] ribs inside, below the opening: directions (0 = manifold side, 90 = up)
FH_FAN_OUT = (221.5, 243.0, 257.0, 271.5, 286.0, 299.0, 313.0)  # [Ph] ribs outside, on the front below the opening
FH_SPOKES = ((72.5, 118, 178), (89.6, 112, 178), (107.8, 112, 178), (125.8, 112, 178), (143.5, 112, 143), (3.5, 110, 178), (-6.0, 110, 145), (22.0, 145, 178),
             (162.0, 145, 178), (184.0, 112, 178), (194.0, 112, 143), (199.0, 150, 178))   # [Ph, the last seven by eye] the other ribs inside: direction, from, to (radius)
FH_DISCS = ((143.5, (89.6, 68.6, 3.5, 126.0, 152.4, 211.8, 243.3, 270.3, 297.4, 324.4)), (115.0, (89.7, 51.4, 22.2, 125.8, 167.0, 188.4)))   # [Ph] the round ejector marks on the ribs
FH_PAD = (20.0, 14.3)               # [Ph] the six bolts' bosses: radius, radius of the counterbore
FH_HOLES = ((90.9, 126.0, 162.0, 182.0, 216.2, 324.8, 352.2, 19.1, 54.6), (144.2, 235.7, 257.3, 284.6, 306.4, 339.0), 196.5, 11.0)   # [Ph] round the rim: directions of the nine studs TE110061L, of the six plain holes, their radius (185 in the photos), their bosses' radius
FH_SMALL_HOLE = (271.1, 8.0)        # [Ph] a smaller hole at the bottom of the rim: direction, diameter
FH_STUD = (30.0, 7.0)               # [C+E] M10 x 30: length, how far into the rim
FH_WADING = (-294.0, -25.0, 13.0, "M12", 16)   # wading plug UYP500090 at the bell's bottom: X, Y [Ph], its boss's radius, thread, length [E]
FH_CAM = ((-67.6, 126.0), 24.0, 5.0)    # [Ph] the round pocket in the front face: centre, radius, depth [E]. It is 143 from the crank's axis; the model's camshaft (203 from it) is somewhere else
FH_TIMING = ((0.0, -164.0), 15.0, 8.0)  # [Ph] the boss with a hole on the front, below the opening: centre, radius, hole
FH_EARS = (170.0, (-153.5, -191.5), 15.5, 14.0, -305.0)   # [Ph] the two ears low down: Y, heights of their two holes (38 apart), hole, boss radius, rear end
FH_BRACKET_HOLES = ((84.0, 218.0), (-41.0, 219.0))        # [Ph] the two holes of the pad on top
FH_BRACKET = ((-81.0, 164.0), (-82.0, 186.0), (-60.0, 215.0), (-45.0, 231.0), (-14.0, 232.0), (7.0, 228.0), (60.0, 232.0), (88.0, 231.0), (100.0, 215.0), (113.0, 192.0), (111.0, 150.0))   # [Ph] outline of that pad
FH_BRACKET_POCKETS = (((-56.0, 207.5), (-43.0, 199.0), (-42.0, 186.0), (-70.0, 177.0), (-73.0, 185.5)), ((-35.0, 200.0), (-24.0, 208.0), (-10.5, 189.0), (-37.0, 187.5)),
                      ((-15.0, 219.0), (44.0, 217.0), (1.5, 193.5)), ((22.0, 195.0), (58.0, 214.5), (59.0, 186.0)), ((67.0, 204.0), (81.0, 201.0), (87.0, 172.0), (68.0, 183.0)))   # [Ph] the pockets between its struts
FH_PLATE = (-264.0, 11.0)           # [E] back face of the pad and of the starter's flange, depth of the pad's pockets
FH_FRONT_BOSS = 8.5                 # [E] the model's own: small bosses inside round the ends of the six bolts from the front (no photo shows such bolts)
FH_FRONT_SEAT = E.BLOCK_REAR_X + 14.0   # the block's flange's front face (block REAR_FLANGE_T): seat of the bolts from the front
FH_BRACKETS = (0, 3)                # [E] the two harness brackets ERC9404 (with a washer each) go under these two of the bolts from the front, reaching outward past the flange's edge (where is not known)

# ----------------------------- starter motor NAD500210 -----------------------------
SA_R, SA_DEG = E.STARTER_AXIS
SA = (SA_R * math.cos(math.radians(SA_DEG)), SA_R * math.sin(math.radians(SA_DEG)))   # its axis, (Y, Z above the crank)
ST_SEAT = FH_FACE                   # [Ph] the flange's back face, on the housing's front face (the pinion then rests 1.8 in front of the ring gear)
ST_FLANGE = (10.0, 57.0, 13.0)      # [Ph] the flange: thickness, radius of its middle, radius of the ear round each hole
ST_HOLES = ((129.0, "bolt"), (-51.0, "bolt"), (39.0, "stud"))   # [Ph] the three fixings round the axis, three corners of a square (0 = manifold side, 90 = up); which of them is the housing's stud [E]
ST_HOLE_R = 75.7                    # [Ph] their radius (the square's side is 107), the same in the housing's and the starter's photos
ST_BOSS = (72.0, 53.0, 44.0, -286.0, 44.0, (3.5, 5.0, 18.5))   # [Ph+E] the housing round the starter: its flange's radius, the tunnel's outside radius in front and at the rim, how deep the 92 mm bore goes, the rougher bore behind it, the notch in the rim (centre from the axis, radius)
ST_SOL = (84.6, 80.3)               # [Ph] the solenoid: direction round the motor (0 = manifold side, 90 = up; v4 to v6 had 75), distance between the axes
ST_NOSE = (-313.0, -260.0, 11.0, 46.0)   # [Ph] the nose's end, the spigot's back end, the nose's radius at its end, the spigot's (92 across [C]; 95 +/- 2 in the photos)
ST_DOME = ((-306.0, 17.0), (-299.5, 25.0), (-286.0, 35.3), (-272.0, 40.3), (-260.0, 42.0))   # [Ph] the nose's outline (X, radius)
ST_WINDOW = (131.4, 8.0, ((-298.0, 14.0), (-290.0, 31.0), (-278.0, 37.5), (-264.0, 37.5)))   # [Ph+E] the opening in the nose toward the ring gear: direction from the solenoid's, how far from the axis it starts, its half width along X
ST_PINION = (-277.5, 14.0)          # [E] pinion at rest: its back face, width (the ring gear's 14)
ST_X = (-240.0, -226.0, -218.0, -200.0, -167.3, -87.0, -25.0)   # along the starter: flange front [Ph], the wall (back, front) [E], start of the wide ring, housing / yoke, yoke / end cover, end [Ph]
ST_R = (44.0, 48.5)                 # [Ph] radius of the drive end housing behind its flange, of the ring, yoke and end cover
ST_END = ((-62.0, 48.3), (-50.0, 46.8), (-41.0, 43.0), (-34.0, 37.0), (-29.0, 28.5), (-26.0, 18.0))   # [Ph] the end cover's outline (X, radius)
ST_SOLENOID = (-189.4, -136.6, -118.0, 29.0)   # [Ph] solenoid: its face on the housing, end of its steel can, end of its black cap, radius
ST_SCREWS = (57.0, 147.0, 237.0, 327.0)   # [Ph] the four pole screws in the yoke: directions from the solenoid's (two are seen, 93 apart; the other two are taken opposite)
ST_LUG = 14.7                       # the block's lugs round the flywheel housing's bolts (block v15: 14) and a little air: the flange is notched where one is in its way
ST_POLE_X = -125.7                  # [Ph] their place along X
ST_LUGS = ((2.0, 21.5), (122.0, 22.0), (-122.0, 22.0))   # [Ph, the last by symmetry] the solenoid's three screws: direction and distance from its axis

# ----------------------------- vacuum pump ERR3539 -----------------------------
# [Ph] = measured in v7 from four sellers' photos solved together on the six holes (1 to 2 px per 1000)
VP_WINDOW = (E.SIDE_OPENING_X_V15[1], E.SIDE_OPENING_Z_V15, -132.0)     # the block's rear side opening (block v15): X, height above the crank, its machined face's Y
VP_COVER_BOLTS = E.SIDE_BOLTS_REAR_V15  # its six M8 holes, from its middle. The pump's own flange has the same pattern within 2 mm (the bottom hole 2.7)
VP_USED = (0, 2, 4, 5)                  # [C+E] the holes that get a bolt; the bracket goes under the top one (4). The catalogue lists five bolts (FS108207L); the model's breather drain hose and pipe (both estimates) run down in front of the two front holes, so only four are drawn
VP_AXIS = (E.VACUUM_LOBE_X, E.CAMSHAFT_Z)   # the plunger's axis: over the camshaft's eccentric. In the photos it is 1.8 in front of and 1.7 below the middle of the six holes: within 1.1 of this
VP_GASKET = 0.6                         # [E] ERR2027
VP_FLANGE = (10.0, 118.0, 91.5, 16.0, (0.4, -0.5))   # [Ph] the flange: thickness, length, height, corner radius, its middle from the opening's
VP_TAB = (-14.6, 17.8, -55.5, 17.0)     # [Ph] the tab at its bottom edge: from, to (X from the axis), its lower edge (from the axis), depth [E]
VP_POCKETS = (((47.5, 38.0), (39.5, 43.7), (20.0, 43.7), (20.0, 35.5), (37.5, 33.0)), ((15.5, 43.7), (-2.8, 43.7), (-2.8, 36.0), (15.5, 36.5)), ((-23.5, 41.5), (-45.0, 41.5), (-51.0, 38.0), (-42.0, 32.0), (-23.5, 34.0)),
              ((54.0, 18.5), (43.7, 17.0), (43.7, 10.5), (54.0, 11.5)), ((54.0, 8.5), (43.7, 6.5), (43.7, -4.5), (54.0, -3.0)), ((54.0, -6.0), (43.7, -7.8), (43.7, -14.0), (54.0, -14.0)),
              ((-47.0, 17.5), (-57.0, 17.0), (-57.0, 9.0), (-47.0, 10.5)), ((-47.0, 7.0), (-57.0, 5.5), (-57.0, -4.5), (-47.0, -3.5)), ((-47.0, -7.0), (-57.0, -8.5), (-57.0, -14.5), (-47.0, -13.0)),
              ((47.5, -35.0), (36.5, -31.0), (24.5, -31.4), (24.5, -40.0), (42.0, -40.0)), ((20.5, -33.0), (8.7, -31.4), (8.7, -40.0), (20.5, -40.0)), ((-9.0, -31.4), (-17.0, -31.4), (-17.0, -40.0), (-9.0, -40.0)),
              ((-21.0, -31.4), (-34.0, -31.0), (-46.0, -35.0), (-40.0, -40.0), (-21.0, -40.0)))   # [Ph; the last two by symmetry] pockets round the flange's face, from the axis
VP_RECESS = (((40.0, -25.0), (40.0, 26.0), (32.0, 32.0), (-36.0, 31.5), (-43.0, 25.0), (-43.0, -24.0), (-34.0, -29.0), (32.0, -28.0)), 7.0, 27.0)   # [Ph] the big pocket in its middle (from the axis), its depth [E], radius of the boss left round the plunger's guide
VP_GUIDE = ((-132.0, 21.7), (-128.5, 21.7), (-128.5, 17.2), (-125.0, 17.2), (-125.0, 14.2), (-122.7, 14.2))   # [Ph] the steel guide's steps (Y, radius). The photos show it 1.6 longer; shortened so the plunger's foot can sit where the model's eccentric is
VP_TUBE = 20.6                          # [Ph] radius of the long round body
VP_HEAD = ((-226.0, 38.0), (-232.0, 43.0), (-246.0, 43.0), (-246.0, 45.5), (-251.0, 45.5))   # [Ph+E] the pump head (Y, radius)
VP_SCREWS = (48.7, -3.0, 6.5, -246.0)   # [Ph] the six screws of its cover: radius, direction of the first (60 apart), radius of their lugs, the lugs' face toward the engine
VP_COVER = (-251.0, -258.0, -264.0, 38.0)   # [Ph+E] the cover: its joint, its outer face, the raised middle's face and radius
VP_CAPS = (((5.0, 40.0), 14.5, -269.0), ((33.0, -30.0), 13.5, -273.0))   # [Ph, +/- 4] the two round caps on the cover: middle from the axis, radius, end
VP_VALVE = (-207.0, 42.7, 14.7, 9.0, -30.0, -54.3)   # [Ph] the side chamber with the one-way valve: Y, height above the axis, radius, from, to (X from the axis), the nozzle's end
VP_PLUNGER = (-118.0, 16.4, 4.5, 8.6)   # the plunger: its foot's face [E: the eccentric reaches -116.9; loose, in the photos, it stands at -100], radius and thickness of the foot [Ph], radius of the rod [Ph]
VP_BRACKET = (2.0, 20.0, 28.5, 22.0)    # [E] ERC9404 under the top bolt: thickness, width, how far it rises above the bolt, the tab bent out at its top


# ----------------------------- helpers -----------------------------
def zr(v):
    return ZC + v


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def poly(*pts):
    """A polygon whose points always run anticlockwise (clockwise ones extrude inside out, and a join then cuts)."""
    turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    return Polygon(*(pts if turn > 0 else pts[::-1]), align=None)


def push(sketch, x0, x1):
    """A sketch drawn as (Y, Z above the crank), pushed along the engine from x0 to x1 (x0 < x1)."""
    return extrude(Plane(origin=(x0, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def push_y(sketch, y0, y1):
    """A sketch drawn as (X, Z above the crank), pushed across the engine from y0 out to y1 (y1 < y0, toward the cam side)."""
    return extrude(Plane(origin=(0, y0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=y0 - y1, dir=(0, -1, 0))


def at(p, d, x0, x1):
    """Cylinder along the engine on the axis through p = (Y, Z above the crank)."""
    return Pos((x0 + x1) / 2, p[0], zr(p[1])) * Rot(0, 90, 0) * Cylinder(d / 2, abs(x1 - x0))


def turned(points, centre):
    """Solid of revolution about the axis along the engine through centre: points are (X, radius)."""
    plane = Plane(origin=(0, centre[0], zr(centre[1])), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return revolve(plane * Polygon(*points, align=None), Axis((0, centre[0], zr(centre[1])), (1, 0, 0)))


def polar(p, r, deg):
    return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))


# the starter's own frame: X along the engine, local +Y toward the solenoid
LOC = Pos(0, SA[0], zr(SA[1])) * Rot(ST_SOL[0], 0, 0)


def rev(points):
    """In the starter's frame: solid of revolution about its axis, points (X, radius)."""
    return revolve(Plane.XY * Polygon(*points, align=None), Axis.X)


def push_l(sketch, x0, x1):
    """In the starter's frame: a sketch (local Y, local Z) pushed along the axis from x0 to x1."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def lp(deg, r):
    """A point (local Y, local Z) at local direction deg (0 = toward the solenoid), radius r."""
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def sector(r0, r1, a0, a1, n=10):
    outer = [lp(a0 + (a1 - a0) * i / n, r1) for i in range(n + 1)]
    inner = [lp(a1 - (a1 - a0) * i / n, r0) for i in range(n + 1)]
    return Polygon(*(outer + inner), align=None)


def starter_holes_global():
    return [(polar(SA, ST_HOLE_R, g), kind) for g, kind in ST_HOLES]


def flange_sketch_global(grow=0.0):
    _, body_r, ear_r = ST_FLANGE
    return hull(Pos(*SA) * Circle(body_r + grow), *[Pos(*p) * Circle(ear_r + grow) for p, _ in starter_holes_global()])


# ----------------------------- flywheel housing -----------------------------
def d_shape(r, bottom):
    """The opening's shape: round on top, straight sides from the crank's height down to a straight lower edge."""
    return Circle(r) + Pos(0, bottom / 2) * Rectangle(2 * r, -bottom) - Pos(0, bottom - r) * Rectangle(4 * r, 2 * r)


def spoke(deg, r0, r1, w):
    return Pos(*polar((0, 0), (r0 + r1) / 2, deg)) * Rot(0, 0, deg) * Rectangle(r1 - r0, w)


def grew(body, more, what):
    """Join, and check that the volume grew and it is still one solid."""
    v = body.volume
    body = body + more
    if len(body.solids()) != 1 or body.volume <= v or not body.is_valid:
        raise RuntimeError(f"{what}: {len(body.solids())} solids, volume {v:.0f} -> {body.volume:.0f}, valid {body.is_valid}")
    return body


def skirt_x(v, back=0.0):
    """X of the front wall below the opening at height v (it lies back toward the bell's bottom)."""
    top, x0, x1, _ = FH_SKIRT
    return x0 + (x1 - x0) * (top - v) / (top + 180.0) - back


def housing_casting():
    x0, rim_t, rim_r, rim_in = FH_RIM
    rim_x1 = x0 + rim_t
    top, sx0, sx1, st = FH_SKIRT
    studs, plain, hole_r, boss_r = FH_HOLES
    d_r, d_bottom, band = FH_OPENING
    starter = starter_holes_global()
    plate_x, pocket_d = FH_PLATE

    # outside: the bell, the rim, the gearbox bolts' bosses (they show outside as bulges)
    body = turned([(x0, 0), (x0, rim_r), (rim_x1, rim_r), (rim_x1, FH_SHELL[-1][1])] + [q for q in FH_SHELL[::-1]] + [(FH_FACE, 0)], (0, 0))
    bosses = Sketch() + [Pos(*polar((0, 0), hole_r - 1, a)) * Circle(boss_r) for a in studs + plain + (FH_SMALL_HOLE[0],)]
    body = grew(body, push(bosses, x0, rim_x1 + 16.0), "rim bosses")
    # the front below the opening lies back; the ribs of the fan stand on it
    wedge = poly((FH_FACE + 5, top), (sx0, top), (sx1, -180.0), (sx1 - 8, -192.0), (FH_FACE + 5, -230.0))
    side = Plane(origin=(0, -178.0, ZC), x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    body -= extrude(Plane(origin=(0, 178.0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * wedge, amount=356.0, dir=(0, -1, 0))
    fan = push(Sketch() + [spoke(a, 84.0 / abs(math.sin(math.radians(a))) - 2, 192.0, 5.0) for a in FH_FAN_OUT], -285.0, FH_FACE)
    lift = poly((sx0 + 3.0, top + 5), (sx0 + 3.0, top), (sx1 + 4.0, -178.0), (sx1 - 4.0, -190.0), (-290.0, -199.0), (-290.0, top + 5))
    fan &= extrude(Plane(origin=(0, 200.0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * lift, amount=400.0, dir=(0, -1, 0))
    body = grew(body, fan, "the fan of ribs")
    (ty, tv), tr, _ = FH_TIMING
    body = grew(body, at((ty, tv), 2 * tr, -268.0, skirt_x(tv) + 5.0), "timing boss")

    # the pad on top, the starter's flange and its tunnel to the rim
    pad = poly(*FH_BRACKET)
    pad = grew(push(pad, plate_x, FH_FACE), push(Sketch() + [Pos(*q) * Circle(13.0) for q in FH_BRACKET_HOLES], plate_x, FH_FACE), "pad on top")
    flange = hull(Pos(*SA) * Circle(ST_BOSS[0]), Pos(111.0, 150.0) * Circle(20.0), Pos(168.0, 30.0) * Circle(12.0)) + [hull(Pos(*q) * Circle(13.0), Pos(*polar(SA, 58.0, g)) * Circle(17.0))
                                                                                       for (q, _), (g, _) in zip(starter, ST_HOLES)]
    body = grew(body, [pad, push(flange, plate_x, FH_FACE)], "pad and starter flange")
    body = grew(body, turned([(plate_x + 1, 0), (plate_x + 1, ST_BOSS[1]), (x0, ST_BOSS[2]), (x0, 0)], SA), "starter tunnel")

    # the two ears: a wall down the side, a web along the bottom, a back wall, the four long bosses
    ey, evs, ehole, er, erear = FH_EARS
    for s in (1.0, -1.0):
        mid = sum(evs) / 2
        corner = poly((s * 150.0, top), (s * 150.0, -52.0), (s * 176.0, -62.0), (s * 188.0, -76.0), (s * 188.0, top))
        wall = poly((s * 176.0, -76.0), (s * 188.0, -76.0), (s * 184.0, -152.0), (s * 175.0, -152.0))
        web = poly((s * 168.0, -205.4), (s * 168.0, -196.5), (s * 118.0, -188.0), (s * 84.0, -178.0), (s * 74.0, -192.0), (s * 100.0, -196.0))
        back = poly((s * 180.0, -80.0), (s * 182.0, -192.0), (s * 168.0, -203.0), (s * 90.0, -186.0), (s * 130.0, -140.0))
        slope = poly((-301.0, s * 60.0), (-289.0, s * 74.0), (-253.0, s * 158.0), (-251.0, s * 175.0), (-301.0, s * 175.0))
        slope = extrude(Plane(origin=(0, 0, zr(-210.0)), x_dir=(1, 0, 0), z_dir=(0, 0, 1)) * slope, amount=60.0, dir=(0, 0, 1))
        kidney = hull(*[Pos(s * ey, v) * Circle(er) for v in evs]) - Pos(s * (ey - 22.0), mid) * Circle(13.0)
        for what, piece in (("corner", push(corner, -262.0, FH_FACE)), ("side wall", push(wall, -300.0, FH_FACE)), ("back wall", push(back, -300.0, -293.0)), ("bottom web", push(web, -300.0, -252.0) & slope),
                            ("ears", push(kidney, -270.0, FH_FACE)), ("ear", at((s * ey, evs[0]), 2 * er - 0.8, erear, -255.0)), ("ear", at((s * ey, evs[1]), 2 * er - 0.8, erear, -255.0)),
                            ("ears' web", push(Pos(s * (ey + 5.0), mid) * Rectangle(12.0, 40.0), erear + 10.0, -262.0))):
            body = grew(body, piece, what)
    wx, wy, wr, _, _ = FH_WADING
    body = grew(body, cyl_z(2 * wr, zr(-rim_r + 1.0), zr(-192.0), wx, wy), "wading plug boss")

    # inside: the bell's hollow, then everything that stands in it
    hollow = turned([(x0 - 5, 0), (x0 - 5, FH_INSIDE[-1][1])] + [q for q in FH_INSIDE[::-1][1:]] + [(FH_FLOOR, 0)], (0, 0))
    slab = poly((sx0 + 2, top), (sx0 - st, top + 6.0), (sx1 - st, -180.0), (sx1 - st, -215.0), (sx0 + 2, -215.0))
    hollow -= extrude(Plane(origin=(0, 200.0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * slab, amount=400.0, dir=(0, -1, 0))
    body -= hollow
    if len(body.solids()) != 1 or not body.is_valid:
        raise RuntimeError("the bell is not one valid solid")
    ring_r, ring_w = FH_RING_RIB
    floor_in = FH_FLOOR + 2.0                                                                  # everything starts 2 inside the wall
    band_s = d_shape(d_r + band, d_bottom - band - 1.0) - d_shape(d_r - 3.0, d_bottom + 3.0)
    body = grew(body, push(band_s, FH_TOPS, floor_in), "band round the opening")
    pads = Sketch() + [Pos(*q) * Circle(FH_PAD[0]) for q in E.FLYWHEEL_HOUSING_BOLTS]
    body = grew(body, push(pads, FH_TOPS - 0.6, floor_in), "bolt bosses")
    body = grew(body, [at(SA, 2 * ST_BOSS[1], FH_TOPS - 0.3, floor_in)], "lip round the starter's bore")
    above = push(Pos(0, 100.0 + top + 5.0) * Rectangle(600, 200.0), -300.0, FH_FACE)
    ring = push(Circle(ring_r + ring_w / 2) - Circle(ring_r - ring_w / 2), FH_TOPS + 0.4, floor_in) & above
    body = grew(body, ring, "round rib")
    b1, b3 = E.FLYWHEEL_HOUSING_BOLTS[0], E.FLYWHEEL_HOUSING_BOLTS[2]
    spokes = [push(spoke(a, r0, r1, 4.5), FH_TOPS + 0.8, floor_in) for a, r0, r1 in FH_SPOKES]
    spokes.append(push(Pos((b1[0] + b3[0]) / 2, (b1[1] + b3[1]) / 2) * Rot(0, 0, math.degrees(math.atan2(b3[1] - b1[1], b3[0] - b1[0]))) * Rectangle(math.dist(b1, b3), 5.0), FH_TOPS + 0.8, floor_in))
    body = grew(body, spokes, "spokes")
    low = poly((FH_TOPS + 0.4, top + 20), (FH_TOPS + 0.4, top), (sx1 - st - 3.6, -170.0), (sx1 - st - 3.6, -200.0), (sx1 - 3.0, -200.0), (sx1 - 3.0, -180.0),
                  (sx0 - 3.0, top), (floor_in, top + 6), (floor_in, top + 20))
    low = extrude(Plane(origin=(0, 200.0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * low, amount=400.0, dir=(0, -1, 0))
    fan_in = push(Sketch() + [spoke(a, d_r + 5, 181.0, 4.5) for a in FH_FAN], -285.0, FH_FACE) & low
    body = grew(body, fan_in, "the fan inside")
    ring = push(Circle(ring_r + ring_w / 2 + 0.05) - Circle(ring_r - ring_w / 2 - 0.05), -285.0, FH_FACE) & low
    body = grew(body, ring, "round rib below")
    marks = []
    for r, angles in FH_DISCS:
        for a in angles:
            y, v = polar((0, 0), r, a)
            low_down = v < top - 8
            marks.append(at((y, v), 12.0, skirt_x(v, st + 6.0) if low_down else FH_TOPS - 0.9, skirt_x(v, 3.0) if low_down else floor_in - 3.0))
    body = grew(body, marks, "ejector marks")
    body = grew(body, [at(q, 2 * FH_FRONT_BOSS, FH_TOPS - 1.4, floor_in) for q in E.FLYWHEEL_HOUSING_FRONT_BOLTS], "bosses of the front bolts")
    body = grew(body, at(FH_CAM[0], 2 * FH_CAM[1] + 8, FH_FLOOR - 4.5, floor_in), "the front pocket's bulge")
    py, pv = polar((0, 0), 161.0, 99.5)
    body = grew(body, Pos(FH_FLOOR - 0.5, py, zr(pv)) * Rot(9.5, 0, 0) * Box(5.0, 30.0, 11.0), "marking plate")
    body = grew(body, [at((py + d * math.cos(math.radians(9.5)), pv + d * math.sin(math.radians(9.5))), 6.0, FH_FLOOR - 4.4, FH_FLOOR) for d in (-9.0, 0.0, 9.0)], "its marks")
    keep_out = at(SA, 2 * (ST_NOSE[3] + 0.6), x0 - 1, FH_FACE)                                 # nothing of the pillars in the starter's way
    for a in studs + plain + (FH_SMALL_HOLE[0],):
        q = hull(Pos(*polar((0, 0), hole_r, a)) * Circle(boss_r - 0.1), Pos(*polar((0, 0), hole_r + 6.5, a)) * Rot(0, 0, a) * Rectangle(2, 26))
        body = grew(body, push(q, x0 + 0.05, -299.0) - keep_out, f"pillar at {a}")
        q = push(Pos(*polar((0, 0), hole_r - 1.5, a)) * Circle(9.5) & Circle(195.5), -300.0, -279.5)
        body = grew(body, q - keep_out, f"inner end of the pillar at {a}")

    walls = [push(spoke(a, 186.0, 198.0, 3.5), -318.0, -285.0) - keep_out for a, _, r1 in FH_SPOKES if r1 > 170 and abs(a - 22.0) > 1]
    body = grew(body, walls + [push(spoke(a, 186.0, 198.0, 3.5), -318.0, -285.0) for a in FH_FAN[1:-1]], "ribs up the bell's wall")

    cuts = [push(d_shape(d_r, d_bottom), -300.0, FH_FACE + 1)]
    step_x, back_r = ST_BOSS[3], ST_BOSS[4]
    cuts.append(turned([(FH_FACE + 1, 0), (FH_FACE + 1, ST_NOSE[3] + 0.6), (step_x, ST_NOSE[3] + 0.6), (step_x, back_r), (rim_x1, back_r - 6.0), (rim_x1, 0)], SA))   # the starter's bore, open to the bell
    ly, lv, lr = ST_BOSS[5]
    cuts.append(at((SA[0] + ly, SA[1] + lv), 2 * lr, x0 - 1, rim_x1 + 1))                    # the round notch in the rim behind the starter's nose
    cuts += [at(p, M10.d + THREAD_DRAW, plate_x - 1, ST_SEAT + 1) for p, _ in starter]
    cuts += [at(p, M10.clearance("medium"), FH_TOPS - 2, FH_FACE + 1) for p in E.FLYWHEEL_HOUSING_BOLTS]
    cuts += [at(p, 2 * FH_PAD[1], FH_TOPS - 2, FH_BACK) for p in E.FLYWHEEL_HOUSING_BOLTS]
    cuts += [at(p, M10.d + THREAD_DRAW, FH_TOPS - 3, FH_FACE + 1) for p in E.FLYWHEEL_HOUSING_FRONT_BOLTS]
    dowel_od, dowel_id, dowel_l = E.FLYWHEEL_HOUSING_DOWEL
    cuts += [at(E.FLYWHEEL_HOUSING_BOLTS[k], dowel_od + 0.2, FH_FACE - dowel_l / 2 - 0.5, FH_FACE + 1) for k in E.FLYWHEEL_HOUSING_DOWELS]
    cuts += [at(polar((0, 0), hole_r, a), M10.d + THREAD_DRAW, x0 - 1, x0 + FH_STUD[1] + 0.5) for a in studs]
    cuts += [at(polar((0, 0), hole_r, a), 10.6, x0 - 1, x0 + 26.0) for a in plain]
    cuts.append(at(polar((0, 0), hole_r, FH_SMALL_HOLE[0]), FH_SMALL_HOLE[1], x0 - 1, x0 + 18.0))
    cuts.append(cyl_z(12.0 + THREAD_DRAW, zr(-rim_r - 5), zr(-186.0), wx, wy))
    cuts.append(at(FH_CAM[0], 2 * FH_CAM[1], FH_FACE - FH_CAM[2], FH_FACE + 1))
    cuts.append(at((ty, tv), FH_TIMING[2], -290.0, FH_FACE + 1))
    cuts += [push(poly(*q), FH_FACE - pocket_d, FH_FACE + 1) for q in FH_BRACKET_POCKETS]
    cuts += [at(q, M10.clearance("medium"), plate_x - 1, FH_FACE + 1) for q in FH_BRACKET_HOLES]
    cuts += [at((s * ey, v), ehole, erear - 1, FH_FACE + 1) for s in (1.0, -1.0) for v in evs]
    for c in cuts:
        body -= c
    solids = sorted(body.solids(), key=lambda q: -q.volume)
    if len(solids) > 1 and solids[1].volume > 60.0:
        raise RuntimeError(f"flywheel housing fell apart: {[round(q.volume) for q in solids]}")
    return one(Part() + solids[0], "flywheel housing")


def housing_parts(parts):
    x0 = FH_RIM[0]
    dowel_od, dowel_id, dowel_l = E.FLYWHEEL_HOUSING_DOWEL
    angles, _, stud_r, _ = FH_HOLES
    wx, wy, _, wthread, wlen = FH_WADING
    parts["flywheel housing"] = housing_casting()

    # six bolts from behind (heads inside the bell, on the front wall's back face): M10 x 30 [C: FS110306, six]
    for i, (y, v) in enumerate(E.FLYWHEEL_HOUSING_BOLTS, 1):
        parts[f"flywheel housing bolt {i}"] = Pos(FH_BACK, y, zr(v)) * Rot(0, -90, 0) * fasteners.hex_flange_bolt("M10", 30, threaded=False)
    # six from the front, through the block's flange into the front wall: M10 x 35 [C: FB110071L, six]
    bt, bw, _, _ = VP_BRACKET
    washer_t = 2.2
    for i, (y, v) in enumerate(E.FLYWHEEL_HOUSING_FRONT_BOLTS):
        seat = FH_FRONT_SEAT
        if i in FH_BRACKETS:
            n = FH_BRACKETS.index(i) + 1
            s = 1.0 if y > 0 else -1.0                                                                 # outward, past the flange's edge
            strip = hull(Pos(y, v) * Circle(11.0), Pos(y + s * 36, v) * Rectangle(12, bw)) - Pos(y, v) * Circle(M10.clearance("medium") / 2)
            bracket = push(strip, seat + TOUCH, seat + bt)
            bracket += Pos(seat + 11 + TOUCH, y + s * (42 - bt / 2), zr(v)) * Box(22, bt, bw)          # the tab bent forward at its end
            bracket -= Pos(seat + 14, y + s * (42 - bt / 2), zr(v)) * Box(8, bt + 2, 5)                 # slot for a cable tie
            parts[f"flywheel housing harness bracket {n}"] = one(bracket, "harness bracket")
            parts[f"flywheel housing bracket washer {n}"] = Pos(seat + bt + TOUCH, y, zr(v)) * Rot(0, 90, 0) * fasteners.plain_washer("M10")
            seat += bt + washer_t + 2 * TOUCH
        parts[f"flywheel housing front bolt {i + 1}"] = Pos(seat, y, zr(v)) * Rot(0, 90, 0) * fasteners.hex_flange_bolt("M10", 35, threaded=False)
    # ring dowels FRC2482 (the block's catalogue, two), half in the block, half in the housing
    for n, k in enumerate(E.FLYWHEEL_HOUSING_DOWELS, 1):
        parts[f"flywheel housing dowel {n}"] = turned([(FH_FACE - dowel_l / 2, dowel_id / 2), (FH_FACE - dowel_l / 2, dowel_od / 2),
                                                       (FH_FACE + dowel_l / 2, dowel_od / 2), (FH_FACE + dowel_l / 2, dowel_id / 2)], E.FLYWHEEL_HOUSING_BOLTS[k])
    # the gearbox studs, chamfered at both ends
    length, into = FH_STUD
    for n, a in enumerate(angles, 1):
        p = polar((0, 0), stud_r, a)
        a0, a1 = x0 + into, x0 + into - length
        parts[f"flywheel housing stud {n}"] = turned([(a1, 0), (a1, 4.2), (a1 + 0.8, 5.0), (a0 - 0.8, 5.0), (a0, 4.2), (a0, 0)], p)
    # wading plug, its head under the boss
    parts["flywheel housing wading plug"] = Pos(wx, wy, zr(-FH_RIM[2] + 1.0)) * Rot(180, 0, 0) * fasteners.hex_bolt(wthread, wlen, threaded=False)


# ----------------------------- starter motor -----------------------------
def starter_housing():
    """The drive end housing, in the starter's frame: nose with its window, spigot, flange, ribs, the lever's box, the solenoid's seat."""
    fl_t, body_r, ear_r = ST_FLANGE
    tip, spigot_x0, nose_r, spigot_r = ST_NOSE
    fl_front, wall0, wall1, ring0, yoke0, _, _ = ST_X
    core_r, big_r = ST_R
    sol_dir, sol_off = ST_SOL
    seat = ST_SEAT + TOUCH
    holes_l = [lp(g - sol_dir, ST_HOLE_R) for g, _ in ST_HOLES]
    h = rev([(tip, 0), (tip, nose_r)] + list(ST_DOME) + [(spigot_x0, spigot_r), (seat, spigot_r), (fl_front - 1, core_r + 3), (ring0 - 4, core_r), (ring0, big_r - 1.0), (ring0 + 3, big_r), (yoke0, big_r), (yoke0, 0)])
    outline = hull(Circle(body_r), *[Pos(*q) * Circle(ear_r) for q in holes_l])
    h = grew(h, push_l(outline, seat, fl_front), "flange")
    # ribs from the ears to the ring, and along the body
    ribs = []
    for (g, _), q in zip(ST_HOLES, holes_l):
        a = g - sol_dir
        for off in (-14.0, 14.0):
            web = poly((fl_front - 1, 36.0), (fl_front - 1, 66.0), (fl_front + 6, 60.0), (ring0 + 1, big_r - 3), (ring0 + 1, 36.0))
            ribs.append(Rot(a, 0, 0) * Pos(0, 0, off - 2.0) * extrude(Plane.XY * web, amount=4.0, dir=(0, 0, 1)))
    ribs += [Rot(a, 0, 0) * Pos((fl_front + ring0) / 2, core_r, 0) * Box(ring0 - fl_front + 3, 8.4, 4.0) for a in (108.0, 155.0, 215.0, 270.0)]
    h = grew(h, ribs, "ribs")
    h = grew(h, Rot(131.0, 0, 0) * Pos(-214.0, core_r + 1.5, 0) * Rot(0, 90, 0) * Cylinder(5.5, 26.0), "drain nipple")
    # the lever's box, and the round seat of the solenoid with its three lugs
    s_face, _, _, s_r = ST_SOLENOID
    box = hull(Circle(core_r - 3), Pos(sol_off - 3.0, 0) * RectangleRounded(32.0, 28.0, 5.0))
    h = grew(h, push_l(box, fl_front - 3.0, -204.0), "lever box")
    h = grew(h, push_l(hull(Circle(30.0), Pos(sol_off, 0) * Circle(24.0)), -212.0, -196.0), "neck of the solenoid's seat")
    h = grew(h, push_l(Pos(sol_off, 0) * Circle(s_r), -197.5, s_face), "solenoid's seat")
    lugs = [(sol_off + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a, r in ST_LUGS]
    h = grew(h, [push_l(Pos(*q) * Circle(6.3), -222.0, s_face - 0.5) for q in lugs], "solenoid's lugs")
    # hollows
    h -= rev([(spigot_x0 + 1, 0), (spigot_x0 + 1, 38.0), (wall0, 38.0), (wall0, 0)])                       # the lever's chamber
    h -= rev([(-303.0, 0), (-303.0, 11.5), (-297.0, 20.0), (-285.0, 30.5), (-272.0, 35.8), (spigot_x0 + 2, 37.5), (spigot_x0 + 2, 0)])   # inside of the nose
    h -= push_l(hull(Circle(35.0), Pos(sol_off - 6.0, 0) * RectangleRounded(32.0, 22.0, 3.0)), fl_front + 1.5, wall0)
    h -= rev([(tip - 1, 0), (tip - 1, 8.95), (-302.0, 8.95), (-302.0, 0)])                                 # front bush
    h -= rev([(wall0 - 1, 0), (wall0 - 1, 10.0), (wall1 + 1, 10.0), (wall1 + 1, 0)])                       # bush seat in the wall
    h -= rev([(wall1, 0), (wall1, 37.0), (ring0, 37.0), (ring0 + 5, 45.0), (yoke0 + 1, 45.0), (yoke0 + 1, 0)])   # the gear chamber
    h -= push_l(Pos(sol_off, 0) * Circle(12.0), wall0 - 1, s_face + 1)                                    # the plunger's way through to the lever
    w_dir, w0, w = ST_WINDOW
    pts = [(x, t) for x, t in w] + [(x, -t) for x, t in w[::-1]]
    h -= Rot(w_dir, 0, 0) * extrude(Plane(origin=(0, w0, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * poly(*pts), amount=60.0, dir=(0, 1, 0))
    crank = LOC.inverse() * (Pos(-287.5, 0, ZC) * Rot(0, 90, 0) * Cylinder(186.5, 21.0))                    # clear of the ring gear's teeth
    h -= crank
    h -= LOC.inverse() * (Pos(-306.0, 0, ZC) * Rot(0, 90, 0) * Cylinder(173.0, 18.0))                       # and of the flywheel behind them
    for y, v in E.FLYWHEEL_HOUSING_FRONT_BOLTS:                                                            # the model's own: a notch where the block has a lug for a bolt under the flange (no photo shows such a bolt)
        if math.dist((y, v), SA) < body_r + ST_LUG:
            root = (min(y - 6.0, 100.0), v if v < 100.0 else v - 16.0)                                     # the lug's shape is block v15's
            h -= LOC.inverse() * push(hull(Pos(y, v) * Circle(ST_LUG), Pos(*root) * Circle(ST_LUG + 5.0)), seat - 0.01, -224.0)
    # pockets in the flange's back face, between its ribs
    pocket = offset(outline, -5.0, kind=Kind.ARC) - Circle(spigot_r + 4.5) - [Pos(*q) * Circle(ear_r - 0.5) for q in holes_l]
    pocket -= [Pos(*lp(a, 60.0)) * Rot(0, 0, a) * Rectangle(50.0, 5.0) for a in [math.degrees(math.atan2(q[1], q[0])) for q in holes_l] + [0.0, 268.0]]
    for face in pocket.faces():
        if face.area > 40.0:
            h -= push_l(Sketch() + face, seat - 1, seat + 5.0)
    h -= [push_l(Pos(*q) * Circle(M10.clearance("medium") / 2), seat - 1, fl_front + 1) for q in holes_l]
    h -= [push_l(Pos(*q) * Circle(M5.clearance("medium") / 2), -223.0, s_face + 1) for q in lugs]
    h -= [push_l(Pos(*q) * Circle(4.7), -223.0, -217.5) for q in lugs]
    h -= Rot(131.0, 0, 0) * Pos(-220.0, core_r + 1.5, 0) * Rot(0, 90, 0) * Cylinder(3.0, 16.0)
    solids = sorted(h.solids(), key=lambda q: -q.volume)
    if len(solids) > 1 and solids[1].volume > 30.0:
        raise RuntimeError(f"drive end housing fell apart: {[round(q.volume) for q in solids]}")
    return one(Part() + solids[0], "drive end housing")


def pole_screw_cut(a, grow=0.0):
    """Room for a pole screw's head and shank, in the starter's frame."""
    r = ST_R[1]
    return Rot(a, 0, 0) * Pos(ST_POLE_X, 0, 0) * revolve(Plane.XY * Polygon((0, r + 2), (11.3 + grow, r + 2), (11.3 + grow, r - 0.6), (5.2 + grow, r - 6.8), (5.2 + grow, 30.0), (0, 30.0), align=None), Axis.Y)


def starter_parts(parts):
    fl_front, wall0, wall1, ring0, yoke0, yoke1, end = ST_X
    _, big_r = ST_R
    sol_off = ST_SOL[1]
    sol = (sol_off, 0.0)                                   # the solenoid's axis in the starter's frame
    p = {"starter motor drive end housing": starter_housing()}

    # drive STC1244: pinion, sleeve, roller clutch, the collar the lever's fork sits behind
    pin_x0, pin_w = ST_PINION
    drive = Pos(pin_x0 + pin_w / 2, 0, 0) * Rot(0, 90, 0) * fasteners.spur_gear(3.5, 9, pin_w, bore=14.6)
    drive += rev([(pin_x0 + pin_w - 0.1, 7.3), (pin_x0 + pin_w - 0.1, 9.5), (-252.0, 9.5), (-252.0, 30.0), (-236.0, 30.0), (-236.0, 22.0),
                  (-230.0, 22.0), (-230.0, 7.3)])
    p["starter motor drive"] = one(drive, "drive")
    p["starter motor front bush"] = rev([(-312.0, 7.05), (-312.0, 8.9), (-302.5, 8.9), (-302.5, 7.05)])       # v7: at the end of the closed nose
    # output shaft with the planet carrier and its three pins
    shaft = rev([(-312.5, 0), (-312.5, 7.0), (wall1 + 0.1, 7.0), (wall1 + 0.1, 28.0), (wall1 + 4.0, 28.0), (wall1 + 4.0, 0)])
    shaft += [push_l(Pos(*lp(a, 17.0)) * Circle(3.5), wall1 + 3.9, wall1 + 16.0) for a in (30.0, 150.0, 270.0)]
    p["starter motor output shaft"] = one(shaft, "output shaft")
    p["starter motor bush 1"] = rev([(wall0 + 0.5, 7.05), (wall0 + 0.5, 9.95), (wall1 - 0.5, 9.95), (wall1 - 0.5, 7.05)])
    for n, a in enumerate((30.0, 150.0, 270.0), 1):
        q = lp(a, 17.0)
        p[f"starter motor planet {n}"] = Pos(wall1 + 4.2 + 5.5, *q) * Rot(0, 90, 0) * fasteners.spur_gear(1.0, 19, 11.0, bore=7.2)
    p["starter motor gear ring"] = rev([(wall1 + 4.05, 28.0), (wall1 + 4.05, 34.0), (wall1 + 21.0, 34.0), (wall1 + 21.0, 9.05),
                                         (wall1 + 16.5, 9.05), (wall1 + 16.5, 28.0)])
    p["starter motor bush 2"] = rev([(wall1 + 16.7, 6.05), (wall1 + 16.7, 9.0), (wall1 + 20.8, 9.0), (wall1 + 20.8, 6.05)])

    # yoke, its four pole shoes held by countersunk screws from outside (v7: the photos show the screws, so not magnets), armature, commutator
    yoke = rev([(yoke0 + TOUCH, 45.0), (yoke0 + TOUCH, big_r), (yoke1, big_r), (yoke1, 45.0)])
    for n, a in enumerate(ST_SCREWS, 1):
        cut = pole_screw_cut(a)
        yoke -= cut
        shoe = push_l(sector(35.0, 44.9, a - 33.0, a + 33.0), -158.0, -94.0) - cut
        p[f"starter motor pole shoe {n}"] = one(shoe, "pole shoe")
        p[f"starter motor pole screw {n}"] = Rot(a, 0, 0) * Pos(ST_POLE_X, big_r - 0.8, 0) * Rot(-90, 0, 0) * fasteners.countersunk_screw("M10", 12)
    p["starter motor yoke"] = one(yoke, "yoke")
    p["starter motor armature"] = rev([(wall1 + 4.2, 0), (wall1 + 4.2, 6.0), (-160.0, 6.0), (-160.0, 34.0), (-92.0, 34.0), (-92.0, 6.0), (-28.0, 6.0), (-28.0, 0)])
    p["starter motor commutator"] = rev([(-75.0, 6.05), (-75.0, 17.0), (-52.0, 17.0), (-52.0, 6.05)])

    # brush box STC1246 (a plate round the commutator's end), its four guides STC1247, brushes and springs STC1254
    p["starter motor brush box"] = rev([(-54.0, 20.0), (-54.0, 41.0), (-51.0, 41.0), (-51.0, 20.0)])
    for n, a in enumerate((45.0, 135.0, 225.0, 315.0), 1):
        turn = Rot(a, 0, 0)
        guide = Pos(-62.5 - TOUCH / 2, 24.75, 0) * Box(16.98, 12.5, 11.0) - Pos(-63.0, 24.25, 0) * Box(14.0, 11.6, 9.0)
        p[f"starter motor brush guide {n}"] = one(turn * guide, "brush guide")
        p[f"starter motor brush {n}"] = turn * (Pos(-63.0, 21.55, 0) * Box(12.0, 8.9, 8.0))
        p[f"starter motor brush spring {n}"] = turn * (Pos(-63.0, 26.35, 0) * Rot(-90, 0, 0) * coil_spring(7.0, 0.9, 3.4, 3))

    # end cover and its bush STC1251
    cover = rev([(yoke1 + TOUCH, 0), (yoke1 + TOUCH, big_r)] + list(ST_END) + [(end, 5.5), (end + 7.0, 5.5), (end + 8.0, 4.0), (end + 8.0, 0)])
    cover -= rev([(yoke1 - 1, 0), (yoke1 - 1, 45.0), (-62.0, 45.0), (-51.0, 43.4), (-43.0, 39.5), (-37.0, 33.5), (-35.0, 26.0), (-35.0, 9.0), (-27.0, 9.0), (-27.0, 0)])
    p["starter motor end cover"] = one(cover, "end cover")
    p["starter motor rear bush"] = rev([(-34.5, 6.05), (-34.5, 8.95), (-27.5, 8.95), (-27.5, 6.05)])

    # solenoid STC3715 with its plunger, the engagement lever, its black cap, the terminals, the screws
    s0, s1, s2, s_r = ST_SOLENOID
    p["starter motor solenoid"] = Pos(0, *sol) * rev([(s0 + TOUCH, 8.3), (s0 + TOUCH, s_r), (s1, s_r), (s1, 0), (-165.0, 0), (-165.0, 8.3)])
    p["starter motor solenoid cap"] = Pos(0, *sol) * rev([(s1 + TOUCH, 0), (s1 + TOUCH, s_r - 1.5), (s1 + 4, s_r - 1.5), (s1 + 4, s_r - 4), (s2, s_r - 7), (s2, 0)])
    p["starter motor solenoid plunger"] = Pos(0, *sol) * rev([(wall0 - 0.3, 0), (wall0 - 0.3, 8.0), (-166.0, 8.0), (-166.0, 0)])
    lever = push_l(hull(Circle(26.0), Pos(*sol) * Circle(8.5)) - Circle(10.0), wall0 - 3.5, wall0 - 0.5)
    p["starter motor engagement lever"] = one(lever, "lever")
    solenoid_screws = [(sol_off + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a, r in ST_LUGS]
    for n, q in enumerate(solenoid_screws, 1):
        p[f"starter motor solenoid screw {n}"] = Pos(-217.5, *q) * Rot(0, -90, 0) * fasteners.socket_head_screw("M5", 27)
        p["starter motor solenoid"] = p["starter motor solenoid"] - push_l(Pos(*q) * Circle(2.55), s0 - 1, -189.0)
    bat, mot = (sol_off + 11.5, 0.0), (sol_off - 11.5, 0.0)
    stud = [(s2 + TOUCH, 0), (s2 + TOUCH, 6.5), (s2 + 4.0, 6.5), (s2 + 4.0, 4.0), (-97.0, 4.0), (-97.0, 0)]
    short = [(min(x, -101.0), r) for x, r in stud]                                                            # 5 shorter than in the photos: the model's turbo is there
    p["starter motor battery terminal"] = one(Pos(0, *bat) * rev(short), "battery terminal")
    p["starter motor battery terminal nut"] = Pos(s2 + 6.0, *bat) * Rot(0, 90, 0) * fasteners.hex_nut("M8")
    p["starter motor motor terminal"] = one(Pos(0, *mot) * rev(stud), "motor terminal")
    p["starter motor motor terminal nut"] = Pos(s2 + 6.05, *mot) * Rot(0, 90, 0) * fasteners.hex_nut("M8")
    link = push_l(hull(Pos(*mot) * Circle(7.0), Pos(59.0, 0) * Rectangle(3, 12)) - Pos(*mot) * Circle(4.2), s2 + 4.0 + TOUCH, s2 + 6.0)
    link += Pos((s2 + 4.0 - 84.0) / 2, 58.5, 0) * Box(-84.0 - s2 - 4.0 - 2 * TOUCH, 2.0, 12.0)
    p["starter motor link"] = one(link, "link")
    grommet = Pos(-73.0, 54.4, 0) * Box(22.0 - TOUCH, 11.0, 18.0) - rev([(-90, 0), (-90, big_r + TOUCH), (-55, big_r + TOUCH), (-55, 0)])
    p["starter motor cable grommet"] = one(grommet, "cable grommet")

    for name, shape in p.items():
        parts[name] = LOC * shape

    # fixings, in the engine's frame: two M10 x 30 (FS110306), the housing's M10 x 25 stud (TE110051L) and its nut (FN110046)
    n = 0
    for q, kind in starter_holes_global():
        if kind == "bolt":
            n += 1
            parts[f"starter motor bolt {n}"] = Pos(fl_front, q[0], zr(q[1])) * Rot(0, 90, 0) * fasteners.hex_flange_bolt("M10", 30, threaded=False)
        else:
            parts["flywheel housing starter stud"] = turned([(ST_SEAT - 8, 0), (ST_SEAT - 8, 4.2), (ST_SEAT - 7.2, 5.0), (ST_SEAT + 16.2, 5.0),
                                                  (ST_SEAT + 17, 4.2), (ST_SEAT + 17, 0)], q)
            parts["starter motor nut"] = Pos(fl_front + TOUCH, q[0], zr(q[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M10")


# ----------------------------- vacuum pump -----------------------------
def vacuum_body():
    wx, wz, face = VP_WINDOW
    ax, az = VP_AXIS
    y_g = face - VP_GASKET                          # gasket's outer face: the flange's face
    fl_t, fl_w, fl_h, fl_r, (mx, mz) = VP_FLANGE
    y_f = y_g - fl_t                                # the flange's outer face
    outline = Pos(wx + mx, wz + mz) * RectangleRounded(fl_w, fl_h, fl_r)
    t0, t1, t_low, t_deep = VP_TAB
    pump = push_y(outline, y_g, y_f)
    pump = grew(pump, push_y(Pos(ax + (t0 + t1) / 2, az + t_low / 2) * RectangleRounded(t1 - t0, -t_low, 3.0), y_g, y_g - t_deep) - push_y(Pos(ax, az) * Circle(43.0), y_f, y_g - t_deep - 1), "tab")
    pump = grew(pump, turn_y([(y_f + 2, 0), (y_f + 2, VP_TUBE + 7), (y_f, VP_TUBE + 6), (y_f - 6, VP_TUBE)] + [(VP_HEAD[0][0] + 6, VP_TUBE), (VP_HEAD[0][0] + 1, VP_TUBE + 4)] + list(VP_HEAD) + [(VP_HEAD[-1][0], 0)]), "tube and head")
    # the oil way under the tube, the block at the head's foot with the drain nipple, the boss on top of the tube
    pump = grew(pump, push_y(hull(Pos(ax + 14.0, az - 25.0) * Circle(9.5), Pos(ax + 8.0, az - 10.0) * Circle(9.5)), y_f + 1, -230.0), "oil way")
    pump = grew(pump, push_y(hull(Pos(ax + 16.0, az - 28.0) * RectangleRounded(26.0, 24.0, 5.0), Pos(ax - 11.0, az - 30.0) * RectangleRounded(20.0, 24.0, 5.0)), -210.0, -246.0), "foot of the head")
    pump = grew(pump, Pos(ax + 32.0, -220.0, zr(az - 29.4)) * Rot(0, 90, 0) * Cylinder(8.0, 38.0), "drain nipple")
    pump = grew(pump, push_y(hull(Pos(ax + 14.0, az + 21.0) * Circle(9.0), Pos(ax - 6.0, az + 21.0) * Circle(9.0)), -190.0, -230.0), "boss on the tube")
    # the side chamber with its neck, and the box from it to the head's top
    vy, vz, vr, v0, v1, _ = VP_VALVE
    pump = grew(pump, Pos(ax - 3.0, vy, zr(az + vz - 16.0)) * Box(22.0, 20.0, 34.0), "neck of the side chamber")
    pump = grew(pump, Pos(ax + (v0 + v1) / 2, vy, zr(az + vz)) * Rot(0, 90, 0) * Cylinder(vr, v0 - v1), "side chamber")
    (cx, cz), cr, _ = VP_CAPS[0]
    pump = grew(pump, push_y(Pos(ax + cx - 4.0, az + vz + 1.0) * RectangleRounded(20.0, 26.0, 4.0), vy, -248.0), "box to the head")
    pump = grew(pump, push_y(Pos(ax + cx, az + cz) * Circle(cr + 1.0), -240.0, -251.0), "seat of the top cap")
    pump = grew(pump, push_y(Pos(ax + VP_CAPS[1][0][0], az + VP_CAPS[1][0][1]) * Circle(VP_CAPS[1][1] + 1.0), -240.0, -251.0), "seat of the lower cap")
    screws = vacuum_screws()
    pump = grew(pump, push_y(Sketch() + [hull(Pos(*q) * Circle(VP_SCREWS[2]), Pos(ax + 0.8 * (q[0] - ax), az + 0.8 * (q[1] - az)) * Circle(VP_SCREWS[2] + 2)) for q in screws], VP_SCREWS[3], VP_COVER[0]), "lugs")

    cut = [push_y(hull_free(VP_RECESS[0], ax, az) - Pos(ax, az) * Circle(VP_RECESS[2]) - [Pos(ax + s * 34.0, az) * Rectangle(16.0, 13.0) for s in (1, -1)], y_g + 1, y_g - VP_RECESS[1])]
    cut += [push_y(hull_free(q, ax, az) - [Pos(wx + bx, wz + bz) * Circle(7.5) for bx, bz in VP_COVER_BOLTS], y_g + 1, y_g - 6.0) for q in VP_POCKETS]
    cut.append(push_y(hull(Pos(ax + 16.0, az - 21.0) * Circle(5.5), Pos(ax + 14.0, az - 25.0) * Circle(5.5)), y_g + 1, -180.0))    # the oil way's mouth
    cut.append(cyl_y(2 * VP_GUIDE[0][1], y_g + 1, y_g - 10.0, ax, zr(az)))                                    # the steel guide's seat
    cut.append(cyl_y(26.0, y_g - 9.0, -160.0, ax, zr(az)))
    cut.append(cyl_y(36.0, -159.9, VP_COVER[0] - 1, ax, zr(az)))                                               # the spring's chamber
    cut += [cyl_y(M8.clearance("medium"), y_g + 1, y_f - 8, wx + bx, zr(wz + bz)) for bx, bz in VP_COVER_BOLTS]
    cut += [cyl_y(19.0, y_f, y_f - 22.0, wx + bx, zr(wz + bz)) for bx, bz in VP_COVER_BOLTS]                    # room for the bolts' heads
    cut += [cyl_y(9.4, VP_SCREWS[3], VP_SCREWS[3] + 9.0, q[0], zr(q[1])) for q in screws]
    cut += [cyl_y(M5.clearance("medium"), VP_SCREWS[3] + 1, VP_COVER[0] - 1, q[0], zr(q[1])) for q in screws]
    cut.append(Pos(ax + 45.0, -220.0, zr(az - 29.4)) * Rot(0, 90, 0) * Cylinder(4.0, 16.0))
    cut.append(Pos(ax + v1 + 9.0, vy, zr(az + vz)) * Rot(0, 90, 0) * Cylinder(8.05, 20.0))                       # the valve's thread
    for c in cut:
        pump -= c
    solids = sorted(pump.solids(), key=lambda q: -q.volume)
    if len(solids) > 1 and solids[1].volume > 20.0:
        raise RuntimeError(f"vacuum pump fell apart: {[round(q.volume) for q in solids]}")
    return one(Part() + solids[0], "vacuum pump")


def hull_free(points, ax, az):
    """A pocket's outline given from the pump's axis."""
    return poly(*[(ax + x, az + z) for x, z in points])


def turn_y(points):
    """Solid of revolution about the pump's axis: points are (Y, radius)."""
    ax, az = VP_AXIS
    turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1]))
    plane = Plane(origin=(ax, 0, zr(az)), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return revolve(plane * Polygon(*(points if turn > 0 else points[::-1]), align=None), Axis((ax, 0, zr(az)), (0, 1, 0)))


def turn_y_at(centre, points):
    """The same about an axis through (X, height above the crank)."""
    ax, az = VP_AXIS
    return Pos(centre[0] - ax, 0, centre[1] - az) * turn_y(points)


def vacuum_screws():
    ax, az = VP_AXIS
    r, first, _, _ = VP_SCREWS
    return [polar((ax, az), r, first + 60 * k) for k in range(6)]


def vacuum_parts(parts):
    wx, wz, face = VP_WINDOW
    ax, az = VP_AXIS
    holes = [(wx + bx, wz + bz) for bx, bz in VP_COVER_BOLTS]
    used = [holes[k] for k in VP_USED]
    y_g = face - VP_GASKET
    fl_t, fl_w, fl_h, fl_r, (mx, mz) = VP_FLANGE
    y_f = y_g - fl_t
    outline = Pos(wx + mx, wz + mz) * RectangleRounded(fl_w, fl_h, fl_r)
    gasket = push_y(outline - Pos(wx, wz) * RectangleRounded(E.SIDE_OPENING_FACE_V15[2], E.SIDE_OPENING_FACE_V15[3], 10.0) - [Pos(*q) * Circle(M8.clearance("coarse") / 2) for q in holes],
                    face - TOUCH, y_g + TOUCH)
    parts["vacuum pump gasket"] = one(gasket, "vacuum pump gasket")
    parts["vacuum pump"] = vacuum_body()

    # the cover: a plate over the screws, a raised middle, two round caps
    joint, y_face, y_mid, mid_r = VP_COVER
    screws = vacuum_screws()
    lug = VP_SCREWS[2]
    cover = push_y(Pos(ax, az) * Circle(VP_HEAD[-1][1]) + hull(*[Pos(*q) * Circle(lug) for q in screws[3:]]) + [hull(Pos(*q) * Circle(lug), Pos(ax + 0.8 * (q[0] - ax), az + 0.8 * (q[1] - az)) * Circle(lug + 2)) for q in screws[:3]],
                   joint - TOUCH, y_face)                                                            # round in front and on top, straight between the three screws behind and below
    cover = grew(cover, turn_y([(y_face + 2, 0), (y_face + 2, mid_r + 1.5), (y_face, mid_r + 1.0), (y_mid, mid_r - 3.0), (y_mid, 0)]), "raised middle")
    for (cx, cz), cr, y_end in VP_CAPS:
        cover = grew(cover, turn_y_at((ax + cx, az + cz), [(joint - TOUCH, 0), (joint - TOUCH, cr), (y_end + 2.0, cr), (y_end, cr - 2.0), (y_end, 0)]), "cap")
    cover -= [cyl_y(M5.d + THREAD_DRAW, joint + 1, y_face - 1, q[0], zr(q[1])) for q in screws]
    parts["vacuum pump cover"] = one(cover, "vacuum pump cover")
    for n, q in enumerate(screws, 1):                                                                            # their heads face the engine
        parts[f"vacuum pump cover screw {n}"] = Pos(q[0], VP_SCREWS[3], zr(q[1])) * Rot(-90, 0, 0) * fasteners.socket_head_screw("M5", 12)

    # the one-way valve with its hose nozzle
    vy, vz, _, _, v1, v2 = VP_VALVE
    hexagon = extrude(Plane(origin=(ax + v1 - TOUCH, vy, zr(az + vz)), x_dir=(0, 1, 0), z_dir=(-1, 0, 0)) * RegularPolygon(11.5, 6), amount=6.0, dir=(-1, 0, 0))
    axis = Axis((0, vy, zr(az + vz)), (1, 0, 0))
    plane = Plane(origin=(0, vy, zr(az + vz)), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    x0, x1 = ax + v1, ax + v2
    nozzle = revolve(plane * poly((x0 + 14.0, 0), (x0 + 14.0, 8.0), (x0 - 1, 8.0), (x0 - 1, 5.6), (x1 + 8.0, 5.6), (x1 + 6.5, 6.9), (x1, 5.2), (x1, 0)), axis)
    nozzle = grew(nozzle, hexagon, "valve's hexagon")
    nozzle -= Pos((x1 + x0 + 5) / 2 - 1, vy, zr(az + vz)) * Rot(0, 90, 0) * Cylinder(3.6, x0 + 5 - x1 + 2)
    parts["vacuum pump valve nozzle"] = one(nozzle, "valve nozzle")

    # the steel guide, the plunger with its round foot, its spring
    tip, foot_r, foot_t, rod_r = VP_PLUNGER
    guide = turn_y([(y_g - 9.98, 0), (y_g - 9.98, VP_GUIDE[0][1] - 0.02), (VP_GUIDE[0][0], VP_GUIDE[0][1] - 0.02)] + list(VP_GUIDE[1:]) + [(VP_GUIDE[-1][0], 0)])
    guide -= cyl_y(2 * rod_r + 0.1, VP_GUIDE[-1][0] + 1, y_g - 11, ax, zr(az))
    parts["vacuum pump guide"] = one(guide, "vacuum pump guide")
    plunger = turn_y([(tip, 0), (tip, foot_r - 0.8), (tip - 0.8, foot_r), (tip - foot_t, foot_r), (tip - foot_t, rod_r), (-162.0, rod_r), (-162.0, 16.0), (-164.0, 16.0), (-164.0, 0)])
    parts["vacuum pump plunger"] = one(plunger, "vacuum pump plunger")
    spring_l = -164.05 - (joint - TOUCH + 0.06)
    parts["vacuum pump spring"] = Pos(ax, -164.05, zr(az)) * Rot(90, 0, 0) * coil_spring(30.0, 2.5, spring_l, 7)

    bt, bw, rise, tab = VP_BRACKET
    for n, (k, q) in enumerate(zip(VP_USED, used), 1):
        seat = y_f
        if k == 4:
            strip = hull(Pos(*q) * Circle(10.0), Pos(q[0], q[1] + rise) * Rectangle(bw, 3)) - Pos(*q) * Circle(M8.clearance("medium") / 2)
            bracket = push_y(strip, y_f - TOUCH, y_f - bt)
            bracket += Pos(q[0], y_f - bt / 2 - tab / 2 + bt / 2, zr(q[1] + rise + 1.5 - bt / 2)) * Box(bw, tab, bt)
            bracket -= Pos(q[0], y_f - tab + 6, zr(q[1] + rise)) * Box(8, 5, 10)
            parts["vacuum pump harness bracket"] = one(bracket, "vacuum pump harness bracket")
            seat = y_f - bt - TOUCH
        parts[f"vacuum pump bolt {n}"] = Pos(q[0], seat, zr(q[1])) * Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 20, threaded=False)
