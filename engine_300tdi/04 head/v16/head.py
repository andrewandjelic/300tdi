"""300Tdi engine, section 4, version 16: cylinder head, rocker cover, injectors, glow plugs and what is bolted to them.

    python "engine_300tdi/04 head/v16/head.py"                    everything, then the checks
    python "engine_300tdi/04 head/v16/head.py" cover lift         only those groups, no checks (groups: casting, cover, glow, lift, adaptor)
    python "engine_300tdi/04 head/v16/head.py" check              only the checks

What changed from v13: the place where the injectors sit.
    wells          each injector stands in a deep straight-walled well. The machined pad at its bottom is 16 lower along the injector than before,
                   six-sided and 25 wide (v13: a round pad almost level with the rim, which filled the well).
    clamp, stud, pin   from photos of the parts: a flat six-sided plate with a fork (ERR3780), a stud with a collar (ERR1019), and a thick pin on a
                   lower shelf of its own, 39 from the injector (v13: a thin roll pin at 27).
    webs, bays     they start 10 lower on the chamber's wall.

What changed in v13 (still in), from v12: the cylinder head is sculpted (skin.py, partlib.casting) from photos of bare heads: columns, webs, bays, ribs, tabs, the
proud rim round the rocker chamber, the noses under the injectors and both ends run into each other with cast radii. Machined faces, ports,
bores and holes are cut here, exactly, as before. No STEP file for it: it is a mesh.
    bottom edge    the real wavy outline, from a photo of the bottom face laid flat by its 18 bolt holes; the head gasket follows it.
    rear end       the cast face stands at X -233 (v12: -245). The core plug sits low on the pump side of the middle (v12 had guessed its place),
                   between the two square bosses for the rear lifting bracket.
    rear lifting bracket   one flat kite-shaped plate on those two bosses (v12: a bent strap on a pad that is not there).

What changed in v12 (still in), from v11: the cylinder head's injection pump side below the rocker cover's joint, from three photos of bare heads solved
together on the bolt pattern and the valve stems (1 to 3 px per 1000; reference/photos/bare parts/head).
    bolt columns   round, 33 across, straight down to the head's face, their seats 9 higher (v11: four wide feet). A broad sloping web runs
                   from each up to its injector's tower.
    bays           between them the wall slopes in under the chamber, with one rib in the middle of each bay and a square tab at
                   the bottom edge (X -124 to -94 and 94 to 128, out to Y -133).
    middle         a flat-topped step between the two inner glow plugs, with the core plug in a boss, 4 higher and 6 further out.
    front face     a raised machined pad with the water outlet as a big sloping four-sided opening, the thermostat housing's four holes in a
                   trapezoid round it (v11: a small square port in a rectangle of holes), and the lifting bracket's two holes beside it.
    front lifting bracket   its foot is a strap round those two bolts.
    rear           the cast pad under the rear lifting bracket's foot.
    Seen but left: the injectors' sloping faces look about 15 lower along the injector's line than drawn; the injectors, clamps and studs hang on them.

What changed in v11 (still in), from v10, from the geometry audit of 2026-12-21 (his walk-round video's point cloud, the crate
photo and the blue-floor photos; reference/photos/checks/geometry audit 2026-12-21):
    rocker cover   its two manifold-side corners are cut off at an angle, front and rear (54 along, 34 across: the
                   end head bolts stand in the space this leaves), with the sloping band running round
                   them; the joint reaches X 244 at the front and -245 at the rear (v10: 236, -240.5). The filler
                   neck has its two bayonet notches.
    cylinder head  the cam side. v10 had a slope and a flat ledge with the bolts on low lugs. The rocker chamber's lobes
                   run down as upright columns; below them the casting steps out to a low base; each lower head
                   bolt stands on its own round pillar, with a glow plug's boss beside it; a web runs down
                   from the front column. The rocker chamber follows the cover's cut corners.
    fittings       the coolant pipe adaptor 624091 (the heater hose's tail; not drawn before, nothing showed where
                   it goes) stands in the bolt shelf near its rear end, and the temperature sender's hole is in the
                   shelf beside the middle head bolt (v10: a guess in the head's front end).
    front lifting bracket   upright, 50 wide with a round 30 mm eye, its top 14 higher (v10: leaning back, 44 wide).
    glow plug cable         a thin yellow lead that hangs in a loop from plug to plug (v10: a straight black bar).
Everything else is v10's; its files are copied. What versions 4 to 10 changed is in v10's notes.
[V] = measured in his video, [P] = from photos, [C] = catalogue, [E] = estimate, [G] = from the head gasket.
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from partlib import casting, export, fasteners, features, fittings, hardware, hoses  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import skin  # noqa: E402  (this folder)
import fits  # noqa: E402

def _newest_finished():
    """(label, folder) of the newest version of every other section that has its assembly file (v8: found when run,
    since other sections change alongside this one)."""
    out = []
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit() and not d.name.startswith("04")):
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            v = max(done, key=lambda v: int(v.name[1:]))
            out.append((f"{sec.name[3:]} {v.name}", v))
    return tuple(out)


OTHERS = _newest_finished()

# ----------------------------- PARAMETERS (mm) -----------------------------
# outside of the casting
FACE_TOP = 84.0             # [P] top of the manifold face
CAM_WALL_Y = -92.0          # [P] cam-side edge of the bottom face between the bolt lugs, +/- 4
CAM_WALL_H = 24.0           # [P] the base's side is upright to here, then steps in to the columns
CAM_SLOPE_TOP = 50.0        # [P] where the step meets the columns (6.7 of metal outside the pushrod holes there)
PILLAR = (33.0, 10.0, 42.0)       # [P] the round pillar each of those bolts stands on: diameter; the web behind it: half width, height
GLOW_BOSS = 24.0                  # [P] the boss round each glow plug's bore
# rocker chamber, as (Y of the manifold-side wall, Y of the cam-side wall, half width of each scallop, Y of its apex, radius round the manifold-side bolts)
CHAMBER_X = (-232.5, 231.5)  # [P] inside length of the rocker chamber
RAIL_X = (-245.0, 244.0)    # [V] length of the cover's joint face (v10: -240.5, 236)
CUTS = (((-194.0, 39.5), (-245.0, 5.0)), ((190.0, 39.5), (244.0, 5.0)))    # [V+P] its two manifold-side corners, cut off along these lines (X, Y)
CUT_BAND = 5.5              # [V] the sloping band is this much narrower along the cuts
CUT_R = (25.0, 20.0)        # [V] rounds where a cut meets the long side, the end
CAVITY = (26.6, -66.9, 19.0, -26.9, 22.0)     # [P] the chamber itself (the inside edge of the joint face): manifold-side wall (v6: 33.5; the valve spring seats reach 25.8), cam-side wall, scallop half width, scallop apex, bite round each head bolt
RAIL = (39.5, -74.3, 15.0, -40.0)             # [Ph] v14: the scallops' shape is SCALLOP. v10 (video): manifold-side edge 39.5 (v9: 34.5), scallop apex -40 (v9: -43.8; the rocker shaft springs stop it at -40). The outside edge of the joint face: manifold-side edge between the head bolts, cam-side edge, scallop half width, scallop apex
#   v7, from the crate photo: the manifold-side edge runs about 12 mm inboard of the M12 head bolts' centres, nearly straight (v6: 42.7 with a
#   30 mm bite at each bolt), and the scallops stop just outboard of the fourth rib (v6: apex at -39.8)
SCALLOP = (9.25, 11.95, 15.0)                 # [Ph] v14: a scallop's end: half the width between its corners, their round (they meet), and how far each side flares open, in degrees
#   (the joint face of three bare heads laid flat: the scallops are 34 to 35 deep, 23 to 25 across 10 below the apex, 28 to 30 across 20 below it)
FLUTE = (7.0, 15.5)         # [P] v10: the notch in that edge at each head bolt: depth, radius (v9: a 2.5 mm flute, radius 150)
WAVE_R = 4.0                # [P] v10: round where each notch meets the straight edge (v9: 50)
SHOULDER = (24.0, (25.0, -7.0), (35.5, -15.0), 3.0, 6.0)   # [P video] v10, manifold side of the rocker cover: where its ribbed top ends (Y), two points on the
#   band that slopes out below it (Y, height below the top), round at the band's inner edge, round where it meets the wall
LOBE_R = 11.0               # [P] corners of the lobes between the injector scallops (v10: 11)
END_R = 18.0                # [V] cam-side corners at the two ends
CAST_R = 10.0               # [E] round on the cam-side corners of the casting, and at the foot and tip of each bolt lug (8)
PAD = (26.0, -8.0)          # [P] pedestal pads: width along the engine, and where they start (they run out to the cam-side wall)
JOINT_T = 2.0               # [E] rocker cover gasket, as fitted
# ports and valves
THROAT_UNDER = 2.9          # [E] port throat radius, less than the valve head by this much
THROAT_TOP = 8.0            # [E] the throat reaches this far above the port centre
POCKET = (5.0, 8.0)         # [E] seat insert: how much bigger than the valve head, and its depth
GUIDE = (14.0, 42.0, 6.0)   # [E] valve guide: diameter, height of its bottom end, how far it stands above the spring face
SLOT = (-76.2, 10.0, 15.0, 12.0)   # [P] slots in the face between each pair of pushrod holes: Y, along, across, depth [E]
PUSHROD_HOLE = 13.5         # [P] pushrod holes through the head
# water jacket [E]
JACKET_H = (14.0, 58.0)     # floor and roof
JACKET_Y = (-36.0, 66.0)    # cam side and manifold side
JACKET_X = (-224.0, 222.0)
JACKET_WALL = 4.5           # wall left round ports, bores and bolts inside the jacket
WATER_SLOTS = ((188.0, 59.0), (30.0, 59.0), (-30.0, 59.0), (-188.0, 59.0))   # [G] slots in the face, manifold side: 17 x 10
WATER_HOLES = ((112.0, -27.0), (0.0, -27.0), (-112.0, -27.0))                # [G] holes between the bores, cam side
CORE_FACE_Y = -98.5        # [Ph] face of the core plug's boss
CORNER_CUT_H = 78.0         # [Ph] the pump-side corners are cut back below this height
REAR_STUB = (E.HEAD_REAR_X, -212.0, -82.0, -62.0, 30.0, 54.0)     # [Ph] the cast pad on the rear end that the rear lifting bracket's foot stands on: X from, to; Y from, to; height from, to
CAM_SIDE_PLUG = (0.0, 32.0, 25.0)   # [Ph] core plug low in the middle of the cam side: X, height, diameter
# injectors
INJ_SEAT = 22.5             # [E] where the sealing washer sits, up the injector line from the head face: the nozzle (26.5 long) stands 2.5 out of the head face, less the washer
INJ_FACE = 99.0             # [Ph] v14 (tdi300.INJECTOR_CLAMP_FACE, 118, is what v5 to v13 had) the sloping face the bore comes out of and the clamp stands on, up that line (v1 to v4: 88)
INJ_BORE = E.INJECTOR_BORE  # [E] injector bore (v1 to v4: 21.4)
INJ_BODY = E.INJECTOR_D     # [P] injector body (v1 to v4: 21)
NOZZLE = (7.0, 2.5)         # [C] nozzle diameter (the washer is 16 x 7); how far it stands out of the head face [E]
WASHER = (16.0, 7.1, 1.5)   # [C] sealing washer ERR4621: outside, inside; thickness [E]
NOZZLE_NUT_AF = 14.5        # [P] hexagon at the bottom of the nozzle nut, across the flats (its corners just inside the body's 17 mm)
# inside the injector (v6): Bosch two-spring nozzle holder, as Bosch 0 432 193 835 [C: listed against ERR3339 as a dual-spring holder,
# opening 201 to 211 bar]. The layout is Bosch's / VW's sectional drawing of that holder; every size inside is an estimate [E],
# set so the parts fit the 17 mm body. Distances are from the nozzle tip, radii from the injector's axis.
HOLDER = {
    "lip": 36.0,                # top of the nozzle nut's solid lip (the nozzle's shoulder sits on it)
    "disc": (50.0, 55.0),       # intermediate disc between nozzle and holder body
    "collar r": 6.8,            # nozzle shoulder and intermediate disc (the nut's bore is 0.05 over)
    "spigot r": 7.0,            # holder body's end inside the nut (its thread drawn plain; the nut's is 0.05 over)
    "nut thread r": 7.05,
    "needle": (2.0, 3.0, (38.0, 41.0)),   # needle: stem radius, guide radius; the pressure chamber round it (from, to)
    "lower chamber": 4.6,       # bore for the stop sleeve, the strong spring and the guide piece
    "upper chamber": 4.1,       # bore for the pressure pin's collar, the weak spring and the shim
    "step": 84.0,               # where the lower chamber ends: the guide piece is pushed up against this step
    "chamber top": 113.0,       # end of the upper chamber; above it a 2 mm leak-off bore up to the banjo hole
    "stop sleeve": 58.5,        # top of the stop sleeve standing on the disc
    "guide": (78.0, 83.96),     # guide piece
    "pin": (86.0, 3.6),         # pressure pin: where its collar starts, the collar's radius
    "springs": ((1.6, 6), (1.2, 8)),   # wire and turns: the strong lower spring, the weak upper one
    "passage": (5.85, 0.65),    # offset fuel drilling: radius from the axis (at 45 degrees, clear of flats and banjo hole), its own radius
    "inlet": (162.0, 158.0),    # inlet bore with the edge filter from the top down to here; where the cross drilling meets the offset one
    "filter bore": 2.3,         # radius of the inlet bore (the edge filter is 0.05 under)
}
CLAMP = (26.5, 8.0, 22.0, 44.0)         # [Ph] injector clamp ERR3780: width, thickness, stud distance from the injector's axis, distance of its nose
INJ_FLAT = (113.0, 145.0, 13.0)         # [Ph] the two flats of the injector the fork sits on: from, to (from the nozzle tip), width across them
PIN_AT = 39.0                 # [E] the roll pin under the clamp's heel, from the injector
CLAMP_STUD = hardware.metric("M8")       # [E] clamp stud and nut (manual: 25 Nm)
# glow plugs [C] Beru GV783, shape of the body [E]
GLOW_ENTRY = (24.0, -100.0, 48.0)   # [P] where each glow plug bore comes out: along the engine from the bore centre, Y, height
GLOW_TUBE = 5.0             # [E] heater tube diameter
GLOW_BODY = 9.0             # [E] body diameter above the thread
GLOW_STANDOUT = 4.0         # [E] how far the tip stands out of the head face
GLOW_HEX_AT = 100.0         # [E] where the hexagon starts, up the plug from the head face
GLOW_BORE = 10.6            # [E] bore the plug's body goes down (the thread is drawn plain)
# rocker cover (v7: drawn again from the crate photo and the Defender photo)
COVER_H = 25.0              # [Ph] v14: a shallow lid (v7 to v13: 45); its top is where it was, the head's joint face is 20 higher
COVER_FLANGE = (2.2, 4.0)   # [P] joint flange: how far it stands out of the walls, thickness
COVER_FILLET = 6.5          # [P] round between the walls and the top
RIB = (10.4, 4.8, 2.2, 20.0, -20.5)   # [P] ribs along the top: pitch, width at the foot, height, draft of their sides in degrees, Y of the middle one of the nine
#   crate photo, brightness across the top: nine ribs at an even pitch, rib a little narrower than the gap; the fixings sit 2 mm to the cam side of the middle rib
BOLT_PAD = (34.0, 2.2)      # [P] round land under each cover screw, level with the rib tops (the ribs run into it): diameter, height
LOGO = (-59.8, 28.0, 6.0)   # [P] the cast "TDi": X of the T's front end, letter height, thickness of the T's bar (which lies on the sixth rib's line and runs on over the D)
LOGO_GAP = (1.8, 4.5)       # [P] plain panel beyond the lettering: at the front, at the rear
COVER_WALL = 3.0            # [E] no thicker: pushrods 2 and 7 pass 1 mm inside the wall of a scallop
COVER_TOP = 4.0             # [E]
FILLER = (168.0, 2.0, 54.0, 43.0, 7.5)     # [P] oil filler: X, Y (v6: 11; in both photos the cap reaches from the scallop to over the manifold-side edge), neck diameter, bore, neck height
CAP = (85.0, 8, 4.5, 22.0, 12.5)           # [Ph] (v14: 12.5 thick, not 20) oil filler cap: across the lobes, lobes, depth of the hollows between them, their radius, height of the grip
WASHER_COVER = (24.0, 2.4)                 # [P] sealing washer under each cover screw: diameter, thickness
COVER_BOLT = hardware.metric("M8")       # [P] the three cover screws (ERR4834), over pedestals 1, 3 and 5: a 13 mm hexagon in the photos (v6: M6)
BREATHER = (-5.0, -62.0, 18.0, 13.0, 35.0, 95.0, 10.5)   # [Ph] v14: out of the top edge, nearly level (v7: 24 below the top, 15 degrees down) [P] breather pipe on the lobe between cylinders 1 and 2: X from the lobe's middle, Y where its axis starts (inside the cover),
#   outside diameter (the hose takes 25 mm clips), bore, length along the axis, lean from straight up, how far below the cover's top the axis starts.
#   v7: it points outward and 15 degrees down, out of the middle of the wall (v6: up at 40 degrees from the top edge, 14 mm). In the crate photo the hose
#   leaves the cover sideways and the leak-off line passes over it; pointing a little down, pipe and hose pass under section 8's spill return pipe
#   (Y -96 to -104, Z 669 to 676.5) with 4 mm to spare. Pointing up they would meet it, or the pipe would have to come out through the cover's top.
HOOD = {"x": (-15.0, 27.0), "y": (-80.0, -50.0),      # [Ph] v14, photos of bare covers: the domed hood on the centre lobe that the cyclone breather plugs into: along the engine; its flat face and its inner end
        "h": (134.0, 166.0),                         # bottom and top, above the head's bottom face
        "port": (1.0, 150.0, 24.2),                  # the hole for the breather's spigot: X, height, diameter
        "bolt": (20.0, 150.0, 14.0)}                 # the tapped M6 hole beside it: X, height, depth
SCREW_RECESS = (28.5, 3.0, 8.0)                      # [Ph] v14: each cover screw's washer sits in a round recess in its land: diameter, depth below the top, how far the metal under it reaches below the top
# front lifting bracket ETC8031 (v7) [P crate photo, E]: a bent plate on the front face, manifold side of the thermostat housing
LIFT = {"y": 62.0, "w": 50.0, "t": 5.0,      # middle of the plate across the engine, its width, its thickness
        "foot": 42.0, "bend": 98.0,           # bottom of the foot and the bend, above the head's bottom face
        "lean": 88.0, "to hole": 31.0,        # the upper part rises toward the rear at this angle from level; bend to the lifting hole's middle
        #   (v8 [P photo check, crate photo]: 74 and 22; v7: 38 and 28, which faced the eye too far upward and put it 8 to 18 mm too far back)
        "hole": (30.0, 30.4), "bend r": 8.0,  # v8: the eye is an oval slot, across and along the plate (v7: a round hole 26)
        "bolts": (61.5, 81.5), "hole depth": 16.0}   # its two M8 x 20 flange bolts [C]: heights; depth of their tapped holes
# rear lifting bracket ETC8036 (v8) [P photo check 2026-12-10, E]: a zinc plate on the rear face, cam side. Its foot stands upright on the
#   face; above the bend it leans back; the eye stands beside the rocker cover's rear cam-side corner, outboard of the foot.
FRONT_BACK = 5.0            # [Ph+E] how far the cast front end stands back round the machined pad
REAR_LIFT = {"t": 5.0,                          # plate thickness [E]
             "eye": (-97.0, 647.0),            # Y and Z of the eye's middle [P: two blue-floor photos 46 degrees apart put it at Z 655 +/- 8 on one engine, the crate photo about 12 lower]
             "eye w": 52.0, "hole": (28.0, 36.0),   # width of the eye end; the oval slot, across and along the plate [P]
             "foot r": 14.0,                   # [Ph] metal round each bolt
             "hole depth": 22.0}               # its two M8 x 25 flange bolts FS108256 [C]: tapped depth; they go in the head's two rear bosses (skin.REAR_BOSSES)
# the bolt shelf (v7) [P both photos]: its cast surface stands a little above the machined seats of the head bolts, so each bolt sits in a round spot face
SHELF_SKIN = 1.0            # [E] how far the cast surface stands above the bolt seats
SPOT_FACE = 5.4             # [P] how much wider than the bolt's flange each spot face is
# cast marks on the bolt shelf (v7) [P both photos]: the part number between head bolts, the oval beside the next bolt
CAST_NO = ("HRC2666", 58.0, 42.2, 8.2, (52.0, 9.4, 1.0), 0.7)   # text, X and Y of its middle, letter size, its raised pad (length, width, height), how far the letters stand up
CAST_OVAL = (92.0, 64.6, 32.0, 16.0, 0.8)     # X, Y of the oval's middle, length, width, how far it stands up
# head bolts
THERMOSTAT_HOLE = 17.0          # [E] depth of the thermostat housing's four M8 holes (M8 x 25 bolts [C])
SENDER_HOLE = 12.1              # [E] tapped hole for the temperature sender (drawn M12)
ADAPTOR = (14.0, 13.0, 17.0, 46.0, 11.0)   # [P+E] coolant pipe adaptor 624091: thread, how deep it screws in, its pipe, how far that stands above the shelf, bore
SPOT = {"M12": 28.0, "M10": 24.0}        # [E] spot face for each bolt head
# small parts added in v2
MANIFOLD_BOSS = {"M10": 19.0, "M8": 17.0}   # [E] metal left in the water jacket round each manifold stud hole
REAR_PLUG = (skin.REAR_PLUG[0], skin.REAR_PLUG[1], 35.2, 9.0)      # core plug 524765 low in the rear end: Y, height [Ph], diameter [S], cup depth [E]
REAR_PLUG_X = skin.X_REAR - 3.0          # [Ph] the face of its ring
ROLL_PIN = (7.0, 12.0)                   # [Ph] pin ERR3468 under the nose of each injector clamp: diameter, length in the head. It reaches up to the clamp
STUD = (16.0, 13.0, 4.0, 5.5, 6.4, 9.0, 36.0)   # [Ph] clamp stud ERR1019: length in the head; collar's diameter and height; taper above it; neck's diameter; where the upper thread starts; how far it stands out
GLOW_NUT = "M4"                          # [C] terminal nut NH104041, washers WA104002 and WE104001
EYELET = (9.0, 4.3, 0.8)                 # [E] ring terminal of the glow plug cable: outside, hole, thickness
CABLE = (4.0, 9.0, 34.0)                # [E] glow plug cable AMR2425: (v10's run), how far its tabs reach from the terminals, how far it runs on past plug 1 toward the front
LEAD_BEHIND = -106.0        # v16: Y of the middle loop, between the head and the breather's drain hose
LEAD = (3.2, 18.0, 13.0)                  # [P] the lead: diameter, how far each loop hangs below the terminals, how far it stands out
# drawing allowances
RUN = 0.06                  # diametral clearance drawn on running fits
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed in
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

HF = E.z(E.HEAD_FACE_H)
DECK = E.z(E.DECK_H)
X0, X1 = E.HEAD_REAR_X, E.HEAD_FRONT_X
LEAN = math.radians(E.FOLLOWER_LEAN)
INJ = math.radians(E.INJECTOR_LEAN_V14)
FLOOR, SEAT_H = E.SPRING_FLOOR_H, E.HEAD_BOLT_SEAT_H
RAIL_H = 130.0              # [Ph] v14: the rocker cover's joint face. The wells' depth in five photos of bare heads puts it at 129 to 135, the joint line on two engines at 130 +/- 2
#   (tdi300.ROCKER_RAIL_H, 110, is what v2 to v13 had)
ROW_47 = [(x, y) for x, y, *_ in E.HEAD_BOLTS if abs(y - 47.0) < 1]
AL = 2.70


PIN_FOOT = (skin.SHELF[2] + PIN_AT * math.sin(INJ)) / math.cos(INJ)   # where the clamp's pin leaves its shelf, up the injector's line


def zh(h):
    return HF + h


def _valid(body, what):
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"step '{what}' left the part invalid ({len(body.solids())} solids)")


def join(body, pieces, what):
    before = body.volume
    for p in pieces if isinstance(pieces, (list, tuple)) else [pieces]:
        body = body + p
    print(f"   add {what:28s} +{(body.volume - before) / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def cut(body, tools, what):
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:28s} -{removed / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def t3(v):
    return (v.X, v.Y, v.Z)


def rod(p0, p1, d):
    """Cylinder of diameter d from point p0 to point p1 (tuples or Vectors)."""
    a, b = Vector(*t3(p0)) if isinstance(p0, Vector) else Vector(*p0), Vector(*t3(p1)) if isinstance(p1, Vector) else Vector(*p1)
    v = b - a
    return Solid.make_cylinder(d / 2, v.length, Plane(origin=t3(a), z_dir=t3(v.normalized())))


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=length, dir=(1, 0, 0))


def slab(sketch, h0, h1):
    """Push a sketch drawn as (engine X, engine Y) up from height h0 to h1 above the head face."""
    return extrude(Pos(0, 0, zh(h0)) * sketch, amount=h1 - h0, dir=(0, 0, 1))      # dir given: a clockwise outline would otherwise go down


def plan(xs, spec):
    """The rocker chamber's outline seen from above: a rectangle with a scallop taken out at each
    injector and a bite out round each head bolt of the manifold-side row."""
    y_man, y_cam, half, apex, bolt_r = spec
    sk = Pos((xs[0] + xs[1]) / 2, (y_man + y_cam) / 2) * Rectangle(xs[1] - xs[0], y_man - y_cam)
    yc = apex - half
    for cx in E.CYL_X:
        sk -= Pos(cx, yc) * Circle(half) + Pos(cx, (yc + y_cam - 6) / 2) * Rectangle(2 * half, yc - y_cam + 6)
    for bx, by in ROW_47:
        sk -= Pos(bx, by) * Circle(bolt_r)
    return sk


def smooth(sk, r):
    """Round every corner of a sketch, inside and outside, to radius r (true arcs)."""
    return offset(offset(offset(sk, -r, kind=Kind.ARC), 2 * r, kind=Kind.ARC), -r, kind=Kind.ARC)


def fillet_where(sk, test, r, count):
    """Round the corners of a sketch that pass test(vertex); there must be count of them."""
    vs = [v for v in sk.vertices() if test(v)]
    if len(vs) != count:
        raise RuntimeError(f"{len(vs)} corners found for a {r} mm round, {count} expected")
    out = fillet(vs, r)
    if len(out.faces()) != 1:
        raise RuntimeError(f"a {r} mm round broke the outline")
    return out


_OUTLINES = {}
FLANGE = {t_: fasteners.hex_flange_bolt(t_, 100, threaded=False).bounding_box().size.X for t_ in sorted({b[2] for b in E.HEAD_BOLTS})}   # flange diameter of each size of head bolt


def scallop(cx, y_out):
    """The four corners of one injector's scallop, open at y_out: the two at its end first."""
    a, apex, flare = SCALLOP[0], RAIL[3], math.tan(math.radians(SCALLOP[2]))
    b = a + (apex - y_out) * flare
    return [(cx - a, apex), (cx + a, apex), (cx + b, y_out), (cx - b, y_out)]


def rail_outline():
    """Outside edge of the rocker cover joint, as the cover's flange and the head's joint face have it.
    v7: a nearly straight manifold-side edge with a shallow flute beside each head bolt, a scallop
    at each injector with round-ended lobes between, and full rounds at the four end corners."""
    if "rail" not in _OUTLINES:
        y_man, y_cam, half, apex = RAIL
        depth, fr = FLUTE
        x0, x1 = RAIL_X
        sk = Pos((x0 + x1) / 2, (y_man + y_cam) / 2) * Rectangle(x1 - x0, y_man - y_cam)
        for cx in E.CYL_X:
            sk -= fillet_where(Polygon(*scallop(cx, y_cam - 6), align=None), lambda v: abs(v.Y - apex) < 0.01, SCALLOP[1], 2)
        notched = [bx for bx, _ in ROW_47 if abs(bx) < 200]                    # v10: the three middle bolts (the end ones sit in the corners' rounds)
        for bx in notched:
            sk -= Pos(bx, y_man - depth + fr) * Circle(fr)
        inside = lambda v: x0 + 0.5 < v.X < x1 - 0.5
        for (ax, ay), (bx, by) in CUTS:                                       # v11: the two cut corners
            far = 60.0 if bx > 0 else -60.0
            sk -= Polygon(*(((ax, ay), (bx, by), (bx + far, by), (bx + far, ay + 60), (ax, ay + 60)) if bx > 0 else ((ax, ay), (ax, ay + 60), (bx + far, ay + 60), (bx + far, by), (bx, by))), align=None)
            sk = fillet_where(sk, lambda v: math.hypot(v.X - ax, v.Y - ay) < 0.1, CUT_R[0], 1)
            sk = fillet_where(sk, lambda v: math.hypot(v.X - bx, v.Y - by) < 0.1, CUT_R[1], 1)
        flat = lambda v: abs(v.Y - y_man) < 0.01 and any(abs(v.X - bx) < 2 * fr for bx in notched)
        sk = fillet_where(sk, flat, WAVE_R, 2 * len(notched))
        sk = fillet_where(sk, lambda v: inside(v) and abs(v.Y - y_cam) < 0.01, LOBE_R, 2 * len(E.CYL_X))
        _OUTLINES["rail"] = fillet_where(sk, lambda v: not inside(v) and abs(v.Y - y_cam) < 0.01, END_R, 2)
    return _OUTLINES["rail"]


def cavity_outline():
    if "cavity" not in _OUTLINES:
        _OUTLINES["cavity"] = smooth(plan(CHAMBER_X, CAVITY), 4.0) & offset(rail_outline(), -6.5, kind=Kind.ARC)
    return _OUTLINES["cavity"]


def cavity_top_outline(inboard=0.0):
    """The inside edge of the joint face: the chamber where its walls beside the wells stand clear of the rocker shaft (v14; above
    skin.CAVITY_STEP). inboard: how much nearer the shaft those walls are, for the step below."""
    key = f"cavity top {inboard}"
    if key not in _OUTLINES:
        y0, y1, half, _, bite = CAVITY
        _OUTLINES[key] = smooth(plan(CHAMBER_X, (y0, y1, half, RAIL[3] + 6.0 + inboard, bite)), 4.0) & offset(rail_outline(), -6.0, kind=Kind.ARC)
    return _OUTLINES[key]


def hull3(points):
    """The solid that just wraps a set of points (X, Y, height above the head face): for cast webs with sloping sides."""
    import numpy as np
    from scipy.spatial import ConvexHull
    P = np.array([(x, y, zh(h)) for x, y, h in points], float)
    H = ConvexHull(P)
    planes = {}
    for tri, eq in zip(H.simplices, H.equations):
        planes.setdefault(tuple(np.round(eq, 5)), set()).update(int(i) for i in tri)
    faces = []
    for eq, ids in planes.items():                                                # triangles of one plane become one face
        n = np.array(eq[:3])
        Q = P[sorted(ids)]
        c = Q.mean(0)
        u = Q[0] - c
        u /= np.linalg.norm(u)
        v = np.cross(n, u)
        order = np.argsort(np.arctan2((Q - c) @ v, (Q - c) @ u))
        faces.append(Face(Wire.make_polygon([Vector(*Q[k]) for k in order], close=True)))
    solid = Solid(Shell(faces))
    return solid if solid.volume > 0 else Solid(Shell([-f for f in faces]))


def round_top(body, r):
    """Round the edges round the top face of an upright body; the body as it was if that fails."""
    try:
        out = fillet(body.edges().group_by(Axis.Z)[-1], r)
        if out.is_valid and len(out.solids()) == 1 and out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (the fillet is a finish, not a fit)
        pass
    print(f"   (a {r} mm round on a top edge was left off)")
    return body


def inj_frame(cx):
    """Frame of the injector of the cylinder at X = cx: origin at its nozzle hole in the head face,
    Z up the injector, -Y outward (toward the cam side) and down the face it sits on."""
    return Pos(cx, E.INJECTOR_Y, HF) * Rot(E.INJECTOR_LEAN_V14, 0, 0)


def glow_line(i):
    """(tip hole, unit direction up the glow plug) for cylinder i (0 = front)."""
    dx, dy = E.GLOW_PLUG_HOLE[i]
    cx = E.CYL_X[i]
    side = 1 if dx > 0 else -1
    tip = Vector(cx + dx, dy, HF)
    out = Vector(cx + side * GLOW_ENTRY[0], GLOW_ENTRY[1], zh(GLOW_ENTRY[2]))
    return tip, (out - tip).normalized()


def pushrod_line(h):
    """Y of the pushrod line at height h above the head face."""
    return E.FOLLOWER_Y + (h + E.HEAD_GASKET_T) * math.tan(LEAN)


def port(i, grow=0.0):
    """The passage for valve i (0 = front): an upright throat over the valve and a straight duct out
    to the manifold face. grow makes it bigger all round (used to leave a wall inside the water jacket)."""
    vx, kind = E.VALVES[i]
    r_throat = E.VALVE_HEAD_D[kind] / 2 - THROAT_UNDER + grow
    r_duct = E.PORT_D[kind] / 2 + grow
    throat = cyl_z(2 * r_throat, zh(1.0 - grow), zh(E.PORT_H + THROAT_TOP + grow), vx, E.VALVE_Y)
    out, low = Vector(E.PORTS_X[i], E.HEAD_MANIFOLD_Y + 1, zh(E.PORT_H)), Vector(vx, E.VALVE_Y - 4.0 - grow, zh(E.PORT_H - 3.0))
    out += (out - low).normalized() * 25.0                                      # v15: the slanting duct runs well past the face (before, a thin skin was left across part of four ports)
    duct = rod(t3(out), t3(low), 2 * r_duct)
    return [throat, duct]


# ----------------------------------------------------------------------------- the casting
def points_of(sketch):
    """The outline of a flat sketch as points [(X, Y)], arcs cut into short steps."""
    out = []
    for e in sketch.faces()[0].outer_wire().order_edges():
        n = 1 if e.geom_type == GeomType.LINE else max(4, int(e.length / 1.5))
        out += [(e.position_at(k / n).X, e.position_at(k / n).Y) for k in range(n)]
    return out


def cylinder_head():
    my = E.HEAD_MANIFOLD_Y
    frames = [inj_frame(cx) for cx in E.CYL_X]
    glow_at = []
    for i in range(4):
        tip, g = glow_line(i)
        glow_at.append((t3(tip + g * 58.0), t3(tip + g * (GLOW_HEX_AT + 1.0))))
    body = skin.rough_casting(1.4 if os.environ.get("HEAD_COARSE") else 1.0, points_of(rail_outline()), points_of(cavity_outline()), [points_of(cavity_top_outline(2.5)), points_of(cavity_top_outline())], [[(*q, SCALLOP[1] - 0.05) if k < 2 else q for k, q in enumerate(scallop(cx, -140.0))] for cx in E.CYL_X], RAIL[2],
                              lambda i, across, out, up: t3((frames[i] * Pos(across, out, up)).position), INJ_BORE, INJ_FACE, glow_at,
                              [(px, PAD[0] / 2, PAD[1]) for px in E.PEDESTAL_X], FLOOR, SEAT_H, RAIL_H, SEAT_H + SHELF_SKIN)
    print(f"   rough casting {body.volume / 1000:.0f} cm3")
    # ---- the machined faces, planed off the rough casting
    big = 400.0
    face = [box(-big, big, -big, big, zh(-30), zh(0)), box(-big, big, my, my + 30, zh(-30), zh(FACE_TOP + 12)), box(-big, big, -big, big, zh(RAIL_H), zh(RAIL_H + 30)),
            box(X1, X1 + 30, -big, big, zh(-30), zh(FACE_TOP + 5)), cyl_y(48.0, CORE_FACE_Y - 12, CORE_FACE_Y, CAM_SIDE_PLUG[0], zh(CAM_SIDE_PLUG[1]))]
    face += [cyl_z(37.0, zh(E.HEAD_BOLT_SEAT_LOW_H), zh(E.HEAD_BOLT_SEAT_LOW_H + 9), x, y) for x, y, *_ in E.HEAD_BOLTS if y < -90]
    face += [cyl_z(FLANGE[thread] + SPOT_FACE, zh(SEAT_H), zh(SEAT_H + 4), x, y) for x, y, thread, _ in E.HEAD_BOLTS if y > 20]
    face += [box(px - PAD[0] / 2 - 1, px + PAD[0] / 2 + 1, CAVITY[1] + 1.0, PAD[1] + 1, zh(SEAT_H), zh(SEAT_H + 6)) for px in E.PEDESTAL_X]
    face += [cyl_z(35.0, zh(FLOOR), zh(FLOOR + 12), vx, E.VALVE_Y) for vx, _ in E.VALVES]                                          # the springs' seats
    face += [f * extrude(Pos(0, 0, INJ_FACE) * Polygon((-12.9, -34), (12.9, -34), (12.9, -5), (9.5, 3), (-9.5, 3), (-12.9, -5), align=None), amount=9.0, dir=(0, 0, 1)) for f in frames]                                            # the injectors' pads
    face += [box(skin.REAR_BOSS_X - 20, skin.REAR_BOSS_X, y - w - 3, y + w + 3, zh(h - w - 3), zh(h + w + 3)) for y, h, w in skin.REAR_BOSSES]
    body = cut(body, face, "machined faces")

    # ---- water jacket: a box, less a wall round everything that passes through it ----------
    jx, jy, jh = JACKET_X, JACKET_Y, JACKET_H
    jacket = box(jx[0], jx[1], jy[0], jy[1], zh(jh[0]), zh(jh[1]))
    keep = []
    for i in range(8):
        keep += port(i, JACKET_WALL)
        keep.append(cyl_z(GUIDE[0] + 10, zh(jh[0] - 1), zh(jh[1] + 1), E.VALVES[i][0], E.VALVE_Y))
    for x, y, thread, _ in E.HEAD_BOLTS:
        if jy[0] - 15 < y < jy[1] + 15:
            keep.append(cyl_z(hardware.metric(thread).d + 13, zh(jh[0] - 1), zh(jh[1] + 1), x, y))
    for i, cx in enumerate(E.CYL_X):
        keep.append(inj_frame(cx) * cyl_z(INJ_BORE + 2 * JACKET_WALL, -5, 120))
        tip, g = glow_line(i)
        keep.append(rod(tip - g * 5, tip + g * 110, GLOW_BORE + 2 * JACKET_WALL))
    keep += [cyl_y(MANIFOLD_BOSS[kind.split()[0]], my - 24, my + 1, x, zh(h)) for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND)]
    keep += [cyl_x(17.0, X1 - 26, X1 + 1, y, zh(h)) for y, h in E.THERMOSTAT_BOLTS_V12]                # bosses for the thermostat housing's bolts
    keep += [cyl_x(17.0, X1 - 26, X1 + 1, y, zh(h)) for y, h in E.FRONT_LIFT_BOLTS_V12]               # and for the front lifting bracket's (v7)
    for k in keep:
        jacket -= k
    solids = sorted(jacket.solids(), key=lambda s: -s.volume)
    jacket = [s for s in solids if s.volume > 2000]           # drop crumbs between the walls
    body = cut(body, jacket, "water jacket")

    body = cut(body, [cyl_z(30, zh(SEAT_H), zh(RAIL_H + 3), bx, by) for bx, by in ROW_47], "room for the upper bolt heads")

    # ---- ports, valve seats and guides ---------------------------------------------------------
    body = cut(body, [p for i in range(8) for p in port(i)], "ports")
    body = cut(body, [cyl_z(E.VALVE_HEAD_D[k] + POCKET[0], zh(-1), zh(POCKET[1]), vx, E.VALVE_Y) for vx, k in E.VALVES], "seat insert pockets")
    body = cut(body, [cyl_z(GUIDE[0], zh(GUIDE[1] - 12), zh(FLOOR + 1), vx, E.VALVE_Y) for vx, _ in E.VALVES], "valve guide bores")

    # ---- pushrod holes and the slots between them ----------------------------------------------
    holes = [rod((fx, pushrod_line(-3), zh(-3)), (fx, pushrod_line(FLOOR + 3), zh(FLOOR + 3)), PUSHROD_HOLE) for fx in E.FOLLOWER_X]
    body = cut(body, holes, "pushrod holes")
    sy, sa, sb, sd = SLOT
    body = cut(body, [box(bx - sa / 2, bx + sa / 2, sy - sb / 2, sy + sb / 2, zh(-1), zh(sd)) for bx, by, *_ in E.HEAD_BOLTS if by < -90], "slots in the face")

    # ---- injectors and glow plugs --------------------------------------------------------------
    inj = []
    for cx in E.CYL_X:
        f = inj_frame(cx)
        inj += [f * cyl_z(INJ_BORE, INJ_SEAT, INJ_FACE + 30), f * cyl_z(NOZZLE[0] + 0.6, -3, INJ_SEAT + 1),
                f * Pos(0, -CLAMP[2], 0) * cyl_z(CLAMP_STUD.d + THREAD_DRAW, INJ_FACE - STUD[0] - 2, INJ_FACE + 1),
                f * Pos(0, -PIN_AT, 0) * cyl_z(ROLL_PIN[0] + 0.04, PIN_FOOT - ROLL_PIN[1] - 0.3, PIN_FOOT + 14)]
    cw, ct, _, _ = CLAMP                                                        # room in the well's back wall for the tips of the clamp's fork
    z0 = INJ_FLAT[0] - E.INJECTOR_OUT
    inj += [f * extrude(Pos(0, 0, z0 - 1.0) * Polygon(*skin.FORK_ROOM, align=None), amount=ct + 2.0, dir=(0, 0, 1)) for f in map(inj_frame, E.CYL_X)]
    body = cut(body, inj, "injector bores")
    glow = []
    seat = E.GLOW_PLUG["seat to tip"] - GLOW_STANDOUT
    for i in range(4):
        tip, g = glow_line(i)
        glow += [rod(tip - g * 8, tip + g * (seat + 0.5), GLOW_TUBE + 0.6),         # started well below the face: the plug leans 60 degrees
                 rod(tip + g * seat, tip + g * 130, GLOW_BORE),
                 rod(tip + g * (GLOW_HEX_AT - 3), tip + g * 135, 16.0)]                     # pocket round the hexagon
    body = cut(body, glow, "glow plug bores")

    # ---- head bolts ------------------------------------------------------------------------------
    bolts = []
    for x, y, thread, _ in E.HEAD_BOLTS:
        seat_h = E.head_bolt_seat(y)
        bolts += [cyl_z(hardware.metric(thread).clearance("medium"), zh(-1), zh(seat_h + 1), x, y),
                  cyl_z(SPOT[thread], zh(seat_h), zh(seat_h + 26), x, y)]
    hd, _, hl = E.HEAD_DOWEL
    bolts += [cyl_z(hd + 0.04, zh(-1), zh(hl / 2 - E.HEAD_GASKET_T + 0.3), E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS]   # ring dowel seats
    body = cut(body, bolts, "head bolt holes")

    # ---- water holes in the face, studs, pedestal studs, core plug --------------------------------
    half = (17.0 - 10.0) / 2
    water = [cyl_z(12.0, zh(-1), zh(jh[0] + 2), x, y) for x, y in WATER_HOLES]
    for x, y in WATER_SLOTS:
        water += [box(x - half, x + half, y - 5, y + 5, zh(-1), zh(jh[0] + 2)), cyl_z(10, zh(-1), zh(jh[0] + 2), x - half, y), cyl_z(10, zh(-1), zh(jh[0] + 2), x + half, y)]
    body = cut(body, water, "water holes in the face")
    m8 = hardware.metric("M8").d + THREAD_DRAW
    small = []
    for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND):
        d = hardware.metric(kind.split()[0]).d
        small.append(cyl_y(d + THREAD_DRAW, my - E.MANIFOLD_STUD_IN * d - 3.0, my + 1, x, zh(h)))
    ry, rh, rd, _ = REAR_PLUG
    small.append(cyl_x(rd, REAR_PLUG_X - 2, REAR_PLUG_X + 14, ry, zh(rh)))
    small += [cyl_z(m8, zh(SEAT_H - 16), zh(SEAT_H + 1), px, E.ROCKER_SHAFT_Y) for px in E.PEDESTAL_X]
    px, ph, pd = CAM_SIDE_PLUG
    small.append(cyl_y(pd, CORE_FACE_Y - 1, CORE_FACE_Y + 12, px, zh(ph)))
    body = cut(body, small, "stud holes and core plug bore")
    # ---- front end: the thermostat housing's face ---------------------------------------------------
    def front_sketch(points, rad):                                                # an outline in (Y, height) with rounded corners
        sk = Polygon(*[(y, zh(h)) for y, h in points], align=None)
        return offset(offset(offset(sk, -rad, kind=Kind.ARC), 2 * rad, kind=Kind.ARC), -rad, kind=Kind.ARC)

    def along_front(sk, xa, xb):
        return extrude(Plane(origin=(xa, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sk, amount=xb - xa, dir=(1, 0, 0))
    outlet = along_front(front_sketch(E.THERMOSTAT_OUTLET_V12, 4.0), jx[1] - 4.0, X1 + 1.0)
    outlet = [outlet & box(CHAMBER_X[1] + 5.0, X1 + 2, -200, 200, zh(-50), zh(200)), outlet & box(jx[1] - 10, CHAMBER_X[1] + 6.0, -200, 200, zh(-50), zh(FLOOR - 5.0))]      # v14: behind the chamber's front wall it stays under the floor
    body = cut(body, outlet + [cyl_x(m8, X1 - THERMOSTAT_HOLE, X1 + 1, y, zh(h)) for y, h in E.THERMOSTAT_BOLTS_V12],
               "thermostat face: outlet, bolt holes")
    sx, sy = E.HEAD_SENDER_TOP
    ax, ay = E.COOLANT_ADAPTOR
    base = SEAT_H + SHELF_SKIN
    body = cut(body, [cyl_z(26.0, zh(base - 0.6), zh(base + 5), sx, sy), cyl_z(SENDER_HOLE, zh(base - 16.0), zh(base + 1), sx, sy), cyl_z(9.0, zh(JACKET_H[1] - 3.0), zh(base), sx, sy),
                      cyl_z(27.0, zh(base - 0.6), zh(base + 5), ax, ay), cyl_z(ADAPTOR[0] + THREAD_DRAW, zh(base - ADAPTOR[1] - 1.0), zh(base + 1), ax, ay), cyl_z(ADAPTOR[4], zh(JACKET_H[1] - 3.0), zh(base), ax, ay)],
               "shelf: holes for the temperature sender and the coolant pipe adaptor")
    body = cut(body, [cyl_x(m8, X1 - LIFT["hole depth"], X1 + 1, y, zh(h)) for y, h in E.FRONT_LIFT_BOLTS_V12], "lifting bracket bolt holes")
    body = cut(body, [cyl_x(m8, skin.REAR_BOSS_X - 1, skin.REAR_BOSS_X + REAR_LIFT["hole depth"], y, zh(h)) for y, h, _ in skin.REAR_BOSSES], "rear lifting bracket bolt holes")
    # ---- cast marks on the bolt shelf (v7): they read from the front to the rear, like the cover's lettering
    word, cx, cy, size, (pl, pw, ph), up = CAST_NO
    base = SEAT_H + SHELF_SKIN
    marks = [slab(Pos(cx, cy) * RectangleRounded(pl, pw, pw / 2 - 0.2), base - 0.4, base + ph),
             casting.raised(Pos(cx, cy) * Rot(0, 0, 180) * Text(word, font_size=size, font_style=FontStyle.BOLD), zh(base + ph - 0.3), zh(base + ph) + up)]
    ox, oy, ol, ow, up = CAST_OVAL
    oval = Ellipse(ol / 2, ow / 2) - Ellipse(ol / 2 - 1.1, ow / 2 - 1.1)
    oval += Pos(0, -3.0) * Rot(0, 0, 180) * Text("LAND", font_size=4.6, font_style=FontStyle.BOLD) + Pos(0, 3.0) * Rot(0, 0, 180) * Text("ROVER", font_size=4.6, font_style=FontStyle.BOLD)
    marks.append(casting.raised(Pos(ox, oy) * oval, zh(base - 0.4), zh(base) + up))
    body = join(body, marks, "cast part number and oval")
    return body


# ----------------------------------------------------------------------------- small parts
def gasket():
    # v13: it follows the head's bottom edge (skin.PLATE), with a lobe at each pump-side bolt and the two tabs over the block's towers
    sk = Polygon(*[(px, py if py < 0 else E.HEAD_MANIFOLD_Y) for px, py, *_ in skin.PLATE], align=None)
    sk = sk + [Pos(bx, by) * Circle(15.0) for bx, by, *_ in E.HEAD_BOLTS if by < -90] + [Pos((a + b) / 2, -105.0) * RectangleRounded(b - a - 1.0, 48.0, 7.0) for a, b in skin.TABS]
    sk = offset(offset(sk, 5.0, kind=Kind.ARC), -5.0, kind=Kind.ARC)
    body = extrude(Pos(0, 0, DECK + TOUCH) * sk, amount=HF - DECK - 2 * TOUCH, dir=(0, 0, 1))
    z0, z1 = DECK - 1, HF + 1
    holes = [cyl_z(E.BORE + 1.5, z0, z1, cx, 0) for cx in E.CYL_X]
    holes += [cyl_z(hardware.metric(t).d + 2.0, z0, z1, x, y) for x, y, t, _ in E.HEAD_BOLTS]
    holes += [cyl_z(E.HEAD_DOWEL[0] + 0.5, z0, z1, E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS]
    holes += [cyl_z(E.FOLLOWER_BORE + 1.5, z0, z1, fx, E.FOLLOWER_Y) for fx in E.FOLLOWER_X]
    holes += [cyl_z(12.5, z0, z1, x, y) for x, y in WATER_HOLES]
    half = 3.5
    for x, y in WATER_SLOTS:
        holes += [box(x - half, x + half, y - 5, y + 5, z0, z1), cyl_z(10, z0, z1, x - half, y), cyl_z(10, z0, z1, x + half, y)]
    body -= holes
    _valid(body, "gasket")
    return body


def seat_insert(kind):
    """Valve seat insert with its bottom at Z = 0 (the head face), axis on Z."""
    r, sd = E.VALVE_HEAD_D[kind] / 2, E.VALVE_STANDDOWN[kind]
    seat_h = 3.0 * math.tan(math.radians(E.VALVE_SEAT_ANGLE[kind]))       # the valve's seat face is 3 mm wide (valve gear SEAT_W)
    z_edge = sd + 1.6                                                      # top of the valve's rim (valve gear MARGIN)
    body = cyl_z(2 * r + POCKET[0] - PRESS, TOUCH, POCKET[1])
    body -= [cyl_z(2 * r + 1.2, -1, z_edge + 0.01), Pos(0, 0, z_edge + seat_h / 2) * Cone(r + 0.05, r - 3.0 + 0.05, seat_h),
             cyl_z(2 * (r - THROAT_UNDER), z_edge + seat_h - 0.01, POCKET[1] + 1)]
    _valid(body, "seat insert")
    return body


def injector():
    """Injector in its own frame (origin at the nozzle hole in the head face, Z up the injector):
    {name: shape}. The Bosch two-spring nozzle holder, part by part. Outside it is the plain
    cylinder of v5: nozzle, nozzle nut with a short hexagon, the body with two flats for the clamp's
    fork, the tapped hole for the spill pipe's banjo bolt facing outward (-Y), two spanner flats
    and the pipe thread. Inside, from the bottom: nozzle body and needle, intermediate disc, stop
    sleeve, the strong lower spring, the guide piece it pushes up against, the pressure pin that
    carries the weak upper spring's load down through all of them to the needle, the shim over that
    spring, and the edge filter in the inlet. Fuel runs from the inlet down an offset drilling
    through body, disc and nozzle to the pressure chamber round the needle; leak-off from both
    spring chambers runs up a small bore to the banjo hole. The clamp reaches outward (-Y) to its
    stud and on to its heel, which stands on the roll pin's boss."""
    nd, out = NOZZLE
    wo, wi, wt = WASHER
    s1 = INJ_SEAT + wt
    r = INJ_BODY / 2

    def up(from_tip):                                                           # a distance from the nozzle tip, as a height up the injector line
        return from_tip - E.INJECTOR_OUT

    def turned(points, what):
        """A part turned about the injector's axis: points are (radius, distance from the tip)."""
        shape = revolve(Plane.XZ * Polygon(*[(a, up(b)) for a, b in points], align=None), Axis.Z)
        _valid(shape, what)
        return shape

    def bore(rad, t0, t1):
        return cyl_z(2 * rad, up(t0), up(t1))

    if abs(up(E.INJECTOR_NOZZLE_L) - s1) > 0.01 or abs(out - E.INJECTOR_OUT) > 0.01:
        raise RuntimeError("the washer's seat no longer puts the nozzle nut's end where the injector has it")
    hex_top, nut_top, collar_top = E.INJECTOR_NUT                               # these three as distances from the tip
    thread0, td = E.INJECTOR_THREAD_V14
    top = E.INJECTOR_L_V14
    lip, disc0, disc1 = HOLDER["lip"], HOLDER["disc"][0], HOLDER["disc"][1]
    rc, rs, rt = HOLDER["collar r"], HOLDER["spigot r"], HOLDER["nut thread r"]
    ch1, ch2, step, ch_top = HOLDER["lower chamber"], HOLDER["upper chamber"], HOLDER["step"], HOLDER["chamber top"]
    pr, pa = HOLDER["passage"]                                                   # the offset fuel drilling: radius from the axis, its own radius
    px, py = pr * math.cos(math.radians(45)), pr * math.sin(math.radians(45))   # between the clamp flats (+/-X) and the banjo hole (-Y)

    # ---- holder body ------------------------------------------------------------------------------
    body = turned([(0, disc1 + TOUCH), (rs, disc1 + TOUCH), (rs, nut_top + TOUCH), (r - 0.7, nut_top + TOUCH), (r - 0.7, collar_top), (r, collar_top),
                   (r, thread0 - 1.0), (r - 1.0, thread0), (td / 2, thread0), (td / 2, top - 1.0), (td / 2 - 1.0, top), (0, top)], "injector body")
    f0, f1, across = INJ_FLAT
    for side in (1, -1):                                                        # the flats the fork sits on, and two spanner flats under the thread
        body -= Pos(side * (across / 2 + 5.0), 0, (up(f0) + up(f1)) / 2) * Box(10.0, 30.0, f1 - f0)
        body -= Pos(side * (across / 2 + 5.5), 0, up(thread0) - 6.0) * Box(10.0, 30.0, 8.0)
    zb = up(E.INJECTOR_BANJO_V14[0])
    body -= Pos(0, -(r - 0.8 + 5.0), zb) * Box(11.0, 10.0, 11.0)                 # spot face for the banjo's washer
    body -= cyl_y(hardware.metric(E.INJECTOR_BANJO_V14[1]).d + THREAD_DRAW, -r - 1, -r + 9.0, 0, zb)
    zc, dc = up(E.INJECTOR_HOLES[0]), E.INJECTOR_HOLES[1]
    body -= [cyl_x(dc, r - 3.0, r + 1.0, 0, zc), cyl_y(dc, r - 3.0, r + 1.0, 0, zc)]   # the two small cross holes
    fin, fout = HOLDER["inlet"]
    body -= [bore(ch1, disc1 - 1, step), bore(ch2, step - 0.1, ch_top), bore(1.0, ch_top - 0.1, E.INJECTOR_BANJO_V14[0]),   # spring chambers, leak-off bore
             bore(HOLDER["filter bore"], fin, top + 1),                                                                     # inlet with the edge filter
             rod((0, 0, up(fin + 0.5)), (px, py, up(fout)), 1.5),                                                           # inlet to the offset drilling
             Pos(px, py, 0) * cyl_z(2 * pa, up(disc1 - 1), up(fout + 0.6))]                                                 # the offset drilling, down to the disc
    _valid(body, "injector body")

    # ---- nozzle nut, nozzle, needle, intermediate disc -------------------------------------------
    s1_tip = E.INJECTOR_NOZZLE_L + TOUCH
    nut = turned([(nd / 2 + 0.1, s1_tip), (r - 2.5, s1_tip), (r - 1.5, s1_tip + 1.0), (r - 1.5, hex_top), (r, hex_top + 1.5),
                  (r, nut_top), (rt, nut_top), (rt, disc1), (rc + 0.05, disc1), (rc + 0.05, lip), (nd / 2 + 0.1, lip)], "nozzle nut")
    hexagon = Pos(0, 0, up(s1_tip)) * fittings.hex_prism(NOZZLE_NUT_AF, hex_top - s1_tip)   # its corners have to pass down the bore
    nut += hexagon - cyl_z(nd + 0.2, up(s1_tip) - 1, up(hex_top) + 1)
    _valid(nut, "nozzle nut")
    sac, guide_r, chamber = HOLDER["needle"]
    nozzle = turned([(0, 0), (1.2, 0), (nd / 2, 2.0), (nd / 2, lip + TOUCH), (rc - 0.5, lip + TOUCH), (rc, lip + 0.5), (rc, disc0 - 0.3), (rc - 0.2, disc0 - TOUCH),
                     (0, disc0 - TOUCH)], "nozzle body")
    c0, c1 = chamber
    nozzle -= [bore(sac + 0.05, 1.0, c0 + 0.5), bore(guide_r + 1.3, c0, c1), bore(guide_r + 0.05, c1 - 0.1, disc0 + 1),
               rod((px, py, up(disc0 + 0.5)), (2.2, 2.2, up(c0 + 1.5)), 1.2)]  # fuel drilling down to the pressure chamber
    _valid(nozzle, "nozzle body")
    needle = turned([(0, 1.05), (0.4, 1.05), (sac, 2.2), (sac, c0 + 0.6), (guide_r, c0 + 2.2), (guide_r, disc0 - 0.5), (1.5, disc0 - 0.05),
                     (1.5, disc0 + 2.98), (0, disc0 + 2.98)], "nozzle needle")   # its point blunted: a cone's apex on the outside leaves the mesh open
    disc = turned([(0, disc0 + TOUCH), (rc - 0.15, disc0 + TOUCH), (rc, disc0 + 0.15), (rc, disc1 - 0.15), (rc - 0.15, disc1 - TOUCH), (0, disc1 - TOUCH)],
                  "intermediate disc")                                         # small chamfers: the fuel hole's edge must not touch them
    disc -= [bore(2.3, disc0 - 1, disc1 + 1), Pos(px, py, 0) * cyl_z(2 * pa, up(disc0 - 1), up(disc1 + 1))]

    # ---- stop sleeve, springs, guide piece, pressure pin, shim, edge filter ----------------------
    s0, s_top = disc1 + TOUCH, HOLDER["stop sleeve"]
    g0, g1 = HOLDER["guide"]
    pin_top, collar = HOLDER["pin"]
    w1, w2 = HOLDER["springs"]
    parts = {"injector body": body, "injector nozzle nut": nut, "injector nozzle": nozzle, "injector needle": needle, "injector intermediate disc": disc}
    parts["injector stop sleeve"] = bore(ch1 - 0.05, s0, s_top) - bore(2.2, s0 - 1, s_top + 1)
    parts["injector lower spring"] = Pos(0, 0, up(s_top + TOUCH)) * features.coil_spring(2 * ch1 - 0.4, w1[0], g0 - s_top - 2 * TOUCH, w1[1])
    parts["injector guide piece"] = bore(ch1 - 0.05, g0, g1) - bore(2.15, g0 - 1, g1 + 1)
    parts["injector pressure pin"] = bore(2.0, disc0 + 3.02, pin_top) + bore(collar, pin_top - 0.01, pin_top + 2.5)
    parts["injector upper spring"] = Pos(0, 0, up(pin_top + 2.5 + TOUCH)) * features.coil_spring(2 * ch2 - 0.4, w2[0], ch_top - 1.0 - pin_top - 2.5 - 2 * TOUCH, w2[1])
    parts["injector shim"] = bore(ch2 - 0.1, ch_top - 1.0, ch_top - TOUCH)
    filt = bore(HOLDER["filter bore"] - 0.05, fin + 1.0, top - 1.0)
    for k in range(4):                                                          # the edge filter's four flats
        a = math.radians(45 + 90 * k)
        filt -= Pos(2.6 * math.cos(a), 2.6 * math.sin(a), up((fin + top) / 2)) * Rot(0, 0, 45 + 90 * k) * Box(1.6, 8.0, top - fin)
    parts["injector edge filter"] = filt
    for name, shape in parts.items():
        _valid(shape, name)
    parts["injector washer"] = cyl_z(wo, INJ_SEAT + TOUCH, s1) - cyl_z(wi, INJ_SEAT - 1, s1 + 1)
    cw, ct, cs, cl = CLAMP
    z0 = up(INJ_FLAT[0]) + TOUCH                                          # the fork presses on the bottom ends of the flats
    plate = Polygon((-cw / 2, -8.0), (-9.6, 4.5), (-8.8, 5.5), (8.8, 5.5), (9.6, 4.5), (cw / 2, -8.0), (cw / 2, -cs - 3.0), (6.5, -cl), (-6.5, -cl), (-cw / 2, -cs - 3.0), align=None)      # flat, six-sided, tapering to a fork at the injector
    plate = fillet([v for v in plate.vertices() if v.Y < 0], 2.0)
    slot = INJ_FLAT[2] + 0.4
    plate -= Pos(0, -1.5) * SlotOverall(20.0, slot, rotation=90) + Pos(0, 12) * Rectangle(slot, 24)          # the gap's bottom is round, clear of the injector's body
    clamp = extrude(Pos(0, 0, z0) * plate, amount=ct - 3 * TOUCH, dir=(0, 0, 1))
    clamp -= Pos(0, -cs, 0) * cyl_z(9.4, z0 - 1, z0 + ct + 1)
    _valid(clamp, "injector clamp")
    parts["injector clamp"] = clamp
    pd, p_in = ROLL_PIN
    parts["injector roll pin"] = Pos(0, -PIN_AT, 0) * (cyl_z(pd, PIN_FOOT - p_in, z0 - 2 * TOUCH - 1.0) + Pos(0, 0, z0 - 2 * TOUCH - 0.5) * Cone(pd / 2, pd / 2 - 1.0, 1.0))
    s_in, scd, sch, stp, snd, sth, sout = STUD
    a = INJ_FACE + TOUCH
    prof = [(0, INJ_FACE - s_in), (3.0, INJ_FACE - s_in), (CLAMP_STUD.d / 2, INJ_FACE - s_in + 1.0), (CLAMP_STUD.d / 2, a), (scd / 2, a), (scd / 2, a + sch), (snd / 2, a + sch + stp), (snd / 2, a + sch + stp + 1.0),
            (CLAMP_STUD.d / 2, a + sch + stp + 2.0), (CLAMP_STUD.d / 2, a + sout - 1.0), (3.0, a + sout), (0, a + sout)]
    parts["injector clamp stud"] = Pos(0, -cs, 0) * revolve(Plane.XZ * Polygon(*prof, align=None), Axis.Z)
    parts["injector clamp nut"] = Pos(0, -cs, z0 + ct) * fasteners.hex_nut(CLAMP_STUD.name)
    return parts


def glow_plug():
    """Glow plug along Z, the head face at Z = 0 where its tube comes out (the tip is below)."""
    total, to_seat, hexsize = E.GLOW_PLUG["length"], E.GLOW_PLUG["seat to tip"], E.GLOW_PLUG["hex"]
    seat = to_seat - GLOW_STANDOUT
    top = total - GLOW_STANDOUT
    body = cyl_z(GLOW_TUBE, -GLOW_STANDOUT + 0.6, seat + 1) + Pos(0, 0, -GLOW_STANDOUT + 0.3) * Cone(1.6, GLOW_TUBE / 2, 0.6)
    body += Pos(0, 0, seat + 1.0) * Cone(GLOW_TUBE / 2, GLOW_BODY / 2, 2.0) + cyl_z(GLOW_BODY, seat + 2, GLOW_HEX_AT + 1)
    body += cyl_z(10.0, seat + 2, seat + 17)                                   # the M10 x 1 thread, drawn plain
    nut = fasteners.hex_nut("M6")                                              # a 10 mm hexagon, as on the plug
    if abs(hardware.metric("M6").hex_af - hexsize) > 0.01:
        raise RuntimeError("the glow plug's hexagon is no longer the M6 nut's size")
    body += Pos(0, 0, GLOW_HEX_AT) * nut + cyl_z(GLOW_BODY - 1.5, GLOW_HEX_AT - 1, top - 9) + cyl_z(4.0, top - 10, top)
    _valid(body, "glow plug")
    return body


def glow_plug_wiring():
    """The cable that links the four glow plugs, and each terminal's nut and two washers: {name: shape}.
    Each plug's terminal pin carries, from its shoulder outward: the cable's ring terminal, a plain
    washer, a shakeproof washer (drawn plain) and the nut. The cable itself runs along the engine
    a little above the row of terminals."""
    parts = {}
    cd, off, tail = CABLE
    eo, ei, et = EYELET
    s0 = E.GLOW_PLUG["length"] - GLOW_STANDOUT - 9.0 + TOUCH          # the shoulder under the terminal pin, up the plug from the head face
    washer, nut = fasteners.plain_washer(GLOW_NUT), fasteners.hex_nut(GLOW_NUT)
    wt = washer.bounding_box().max.Z
    ring = cyl_z(eo, 0, et) - cyl_z(ei, -1, et + 1) + box(ei / 2 + 0.4, off + 0.8, -2.5, 2.5, 0, et)
    cable, ends = None, []
    for i in range(4):
        tip, g = glow_line(i)
        out = Vector(0, 0, 1)
        u = (out - g * g.dot(out)).normalized() * -1.0        # v11: hanging down (the pillars leave room)                       # square to the plug, pointing up (outward and down would run into the head bolt lugs)
        frame = Plane(origin=t3(tip + g * s0), x_dir=t3(u), z_dir=t3(g)).location
        piece = frame * ring
        cable = piece if cable is None else cable + piece
        ends.append(tip + g * (s0 + et / 2) + u * off)
        s1 = s0 + et + TOUCH
        up = Plane(origin=t3(tip), z_dir=t3(g)).location
        parts[f"glow plug washer {i + 1}"] = up * Pos(0, 0, s1) * washer
        parts[f"glow plug lock washer {i + 1}"] = up * Pos(0, 0, s1 + wt + TOUCH) * washer
        parts[f"glow plug nut {i + 1}"] = up * Pos(0, 0, s1 + 2 * (wt + TOUCH)) * nut
    lead, sag, out_y = LEAD
    leads = []
    for e, f in list(zip(ends[1:], ends[:-1])) + [(ends[0] + Vector(tail, 8, -6), ends[0])]:       # v11: a thin lead hanging in a loop from plug to plug, and on to the harness at the front
        e, f = Vector(e), Vector(f)
        middle = abs(e.X + f.X) < 40.0                                              # the breather's drain hose hangs in front of the middle loop: it tucks in behind (v16)
        mid = Vector((e.X + f.X) / 2, LEAD_BEHIND if middle else min(e.Y, f.Y) - out_y, min(e.Z, f.Z) - sag)
        path = Spline(t3(f), t3(mid), t3(e))
        leads.append(hoses.hose([t3(path @ (k / 60)) for k in range(61)], lead, sides=18))
    cable = leads[0] + leads[1:] + [cable]
    if len(cable.solids()) != 1:
        raise RuntimeError("the glow plug cable is not one piece")
    parts["glow plug cable"] = cable
    return parts


MESH = {"cylinder head": (0.04, 0.2), "rocker cover": (0.03, 0.2), "engine top cover": (0.05, 0.2), "oil filler cap": (0.02, 0.2),     # mesh fineness, by the beginning of a part's name: (tolerance in mm, angle in radians)
        "injector upper spring": (0.01, 0.25), "injector lower spring": (0.01, 0.25)}                 # v7: the springs were 115,000 to 164,000 triangles each


def mesh_of(name):
    return next((v for k, v in MESH.items() if name.startswith(k)), (0.01, 0.1))


COVER_BOLTS_AT = (0, 2, 4)      # the three cover bolts are over these pedestals


def logo_strokes():
    """The cast "TDi" as flat outlines in its own frame: u along the reading direction, v up the
    letters, the origin at the bottom left. As the casting has it: the T's bar is as thin as a rib
    and runs on over the D; the D is a rounded block with a small counter under that bar and a
    notch at its foot beside the T; the i has a square dot. Returns (list of sketches, length)."""
    _, h, bar = LOGO
    under = h - bar

    def block(u0, u1, v0, v1, r=1.0):
        return Pos((u0 + u1) / 2, (v0 + v1) / 2) * RectangleRounded(u1 - u0, v1 - v0, r)

    d0, d1 = 23.1, 68.0                                                         # the D's front and rear
    tee = block(0, d1, under, h) + block(8.6, 21.9, 0, under + 1.0)
    dee = Pos((d0 + d1) / 2, (under + 1.0) / 2) * Rectangle(d1 - d0, under + 1.0)
    dee = fillet_where(dee, lambda v: v.X > d1 - 0.1 and v.Y < 0.1, 7.0, 1)   # the round of the D, at its foot
    dee -= Pos(d0 + 4.0, 2.0) * Rectangle(8.4, 6.0)                              # the notch beside the T
    counter = Pos((38.2 + 57.6) / 2, (5.7 + under) / 2) * RectangleRounded(57.6 - 38.2, under - 5.7, 3.0)
    letters = tee + dee - counter
    eye = [block(72.7, 87.0, 0, 17.0), block(75.0, 89.0, 22.7, h)]
    return [letters] + eye, 89.0


def oil_can():
    """The oil can cast on the filler cap, as a flat outline 24 units long, its middle at the origin."""
    can = Polygon((-7, -5), (7, -5), (8, 1), (2, 3), (-6, 3), align=None)                 # the body
    can += Polygon((7, -1), (13, 4), (12, 5.2), (6.5, 1.5), align=None)                   # the spout
    can += Pos(-8.5, -0.5) * (RectangleRounded(6.0, 6.5, 1.5) - RectangleRounded(3.2, 3.7, 0.8))   # the handle
    can += Pos(13.2, 0.6) * Ellipse(0.9, 1.5)                                              # the drop
    return can


def shoulder_cutter(ztop, y_wall):
    """v10: f(grow) -> a prism along the whole cover that takes the manifold side's top corner off down to the
    sloping band (SHOULDER), grown by `grow` toward the inside (the hollow keeps the wall's thickness under it)."""
    ys, (ya, za), (yb, zb), r_in, r_out = SHOULDER
    k = (zb - za) / (yb - ya)
    z_at = lambda y: ztop + za + k * (y - ya)
    yw = y_wall + 0.4                                                           # the band runs out just beyond the wall
    zl = ztop - COVER_H + COVER_FLANGE[1]                                       # the joint flange stays whole
    pts = [(ys, ztop + 25), (ys, z_at(ys)), (yw, z_at(yw)), (yw, zl), (yw + 30, zl), (yw + 30, ztop + 25)]
    x0, x1 = RAIL_X[0] - 8, RAIL_X[1] + 8

    def make(grow):
        face = Face(Wire.make_polygon([Vector(0, y, z) for y, z in pts], close=True))
        inner = face.vertices().sort_by_distance(Vector(0, ys, z_at(ys)))[0]
        face = fillet([inner], r_in)
        outer = face.vertices().sort_by_distance(Vector(0, yw, z_at(yw)))[0]
        face = fillet([outer], r_out)
        if grow:
            face = offset(face, grow, kind=Kind.ARC)
        return Pos(x0, 0, 0) * extrude(face, amount=x1 - x0, dir=(1, 0, 0))
    return make


def rocker_cover():
    """Rocker cover standing on its gasket: a rounded shell with a joint flange, nine ribs along the
    top that run into a round land under each of the three fixings, the cast "TDi" in its plain
    panel, the oil filler neck, and on the cam side the breather pipe and the port and bolt boss
    for the cyclone breather. Returns (cover, gasket)."""
    h0, top = RAIL_H + JOINT_T, RAIL_H + JOINT_T + COVER_H
    fl, ft = COVER_FLANGE
    rail = rail_outline()
    walls = offset(rail, -fl, kind=Kind.ARC)
    body = fillet(slab(walls, h0, top).edges().group_by(Axis.Z)[-1], COVER_FILLET)
    body += slab(rail, h0, h0 + ft)
    _valid(body, "rocker cover shell")
    shoulder = shoulder_cutter(zh(top), RAIL[0] - fl)
    body = cut(body, [shoulder(0.0)], "rocker cover shoulder, manifold side")
    corner = []                                                                  # v11: the same band runs round the two cut corners: the cutter turned to each cut's line
    for (ax, ay), (cx_, cy_) in CUTS:
        nx, ny = (abs(cy_ - ay), abs(cx_ - ax)) if cx_ > 0 else (-abs(cy_ - ay), abs(cx_ - ax))
        ln = math.hypot(nx, ny)
        corner.append(Pos((ax + cx_) / 2 - fl * nx / ln, (ay + cy_) / 2 - fl * ny / ln, 0) * Rot(0, 0, math.degrees(math.atan2(-nx, ny))) * Pos(0, CUT_BAND - (RAIL[0] - fl), 0))
    for loc in corner:
        body = cut(body, [loc * shoulder(0.0)], "rocker cover shoulder, cut corner")
    try:                                                                        # round the top's edge above the drop
        edge = body.edges().filter_by(Axis.X).filter_by(lambda e: abs(e.center().Y - SHOULDER[0]) < 0.3 and abs(e.center().Z - zh(top)) < 0.3)
        rounded = fillet(edge, 1.5)
        if rounded.is_valid and len(rounded.solids()) == 1:
            body = rounded
    except Exception:           # noqa: BLE001  (a finish)
        print("   (the 1.5 mm round along the top's edge was left off)")

    fx, fy, fd, fbore, fh = FILLER
    bolts = [(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y) for k in COVER_BOLTS_AT]
    pitch, rw, rh, draft, mid = RIB
    pad_d, pad_h = BOLT_PAD
    sink = 0.6                                                                  # how far the ribs and letters go into the top, so they join it

    def raised(face, taper=draft):
        """A rib or a letter: the outline pushed up from just under the top, its sides drafted."""
        try:
            out = extrude(Pos(0, 0, zh(top - sink)) * face, amount=rh + sink, dir=(0, 0, 1), taper=taper)
            if out.is_valid and out.volume > 0:
                return out
        except Exception:       # noqa: BLE001  (the draft is a finish)
            pass
        return extrude(Pos(0, 0, zh(top - sink)) * face, amount=rh + sink, dir=(0, 0, 1))

    rib_y = [mid + (k - 4) * pitch for k in range(9)]
    # the lettering reads from the front to the rear, tops toward the cam side; the T's bar lies on the sixth rib's line
    lx, lh, bar = LOGO
    strokes, length = logo_strokes()
    base_y = rib_y[5] - bar / 2 + lh                                            # the foot of the letters, toward the manifold side
    place = Pos(lx, base_y) * Rot(0, 0, 180)
    px0, px1 = lx - length - LOGO_GAP[1], lx + LOGO_GAP[0]
    py0, py1 = rib_y[5] - rw / 2 - 0.6, rib_y[8] - rw / 2 - 0.4                 # from beside the fifth rib to beside the ninth
    if base_y > py1 - 2.0:
        raise RuntimeError("the lettering no longer fits between the fifth and the ninth rib")
    panel = Pos((px0 + px1) / 2, (py0 + py1) / 2) * Rectangle(px1 - px0, py1 - py0)

    flat = offset(walls, -(COVER_FILLET + 0.5), kind=Kind.ARC)                  # the flat of the top
    field = flat - panel - Pos(fx, fy) * Circle(fd / 2 + 4.0)
    for loc in corner:                                                          # the ribs stop short of the band at the cut corners
        field -= loc * Pos(0, RAIL[0] - fl - 14.6) * Rectangle(500, 120, align=(Align.CENTER, Align.MIN))
    bars = Sketch() + [Pos((RAIL_X[0] + RAIL_X[1]) / 2, y) * Rectangle(RAIL_X[1] - RAIL_X[0], rw) for y in rib_y]
    ribs = []
    for face in (bars & field).faces():
        if face.area < 30.0:
            continue
        for r in (1.0, 0.5):
            try:
                rounded = fillet(face.vertices(), r)
                if len(rounded.faces()) == 1 and rounded.area > 0.8 * face.area:
                    face = rounded.faces()[0]
                    break
            except Exception:   # noqa: BLE001  (a stub too short for the round keeps its square ends)
                pass
        ribs.append(raised(face))
    print(f"   {len(ribs)} lengths of rib on the rocker cover, in nine rows")
    letters = [raised(place * s, 12.0) for s in strokes]
    lands = [slab((Pos(x, y) * Circle(pad_d / 2)) & offset(walls, -1.0, kind=Kind.ARC), top - COVER_FILLET - 1, top + pad_h) for x, y in bolts]
    before = body.volume
    body = body + ribs + letters + lands
    body += cyl_z(fd, zh(top - 16.0), zh(top + fh), fx, fy) + Pos(fx, fy, zh(top - 0.5)) * Cone(fd / 2 + 3.5, fd / 2, 4.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    print(f"   add {'ribs, letters, lands, neck':28s} +{(body.volume - before) / 1000:8.1f} cm3")
    _valid(body, "ribs, letters, lands, neck")

    bx, by, bd, bbore, bl, lean, below = BREATHER
    lobe = (E.CYL_X[0] + E.CYL_X[1]) / 2
    axis = Vector(0, -math.sin(math.radians(lean)), math.cos(math.radians(lean)))
    start = Vector(lobe + bx, by, zh(top - below))
    pipe = Plane(origin=t3(start), x_dir=(1, 0, 0), z_dir=t3(axis)).location
    body = join(body, pipe * (cyl_z(bd, -10, bl) + cyl_z(bd + 1.8, bl - 7.0, bl - 4.0)), "breather pipe")
    end = start + axis * bl
    print(f"   breather pipe: end centre X {end.X:.1f}, Y {end.Y:.1f}, Z {end.Z:.1f}; axis (0, {axis.Y:.3f}, {axis.Z:.3f}); outside diameter {bd:.0f}, bore {bbore:.0f}")
    (qx, qh, qbore), (kx, kh, kdeep), face_y = HOOD["port"], HOOD["bolt"], HOOD["y"][0]
    print(f"   hood on the centre lobe: face Y {face_y:.1f}; port X {qx:.1f}, Z {zh(qh):.1f}, bore {qbore:.1f}; tapped M6 X {kx:.1f}, Z {zh(kh):.1f}, {kdeep:.0f} deep")
    rd_, rdeep, under = SCREW_RECESS
    seats = [slab((Pos(x, y) * Circle(rd_ / 2 + 2.5)) & offset(walls, -1.0, kind=Kind.ARC), top - under, top - 1.0) for x, y in bolts]

    hollow = slab(offset(walls, -COVER_WALL, kind=Kind.ARC), h0 - 1, top - COVER_TOP) - shoulder(COVER_WALL)
    for loc in corner:
        hollow -= loc * shoulder(COVER_WALL)
    body = cut(body, [hollow, cyl_z(fbore, zh(top - COVER_TOP - 1), zh(top + fh + 1), fx, fy), Pos(fx, fy, zh(top + fh / 2)) * Rot(0, 0, 20.0) * Box(fbore + 5.0, 11.0, 2 * fh + 12.0),          # and the cap's two bayonet notches
                      pipe * cyl_z(bbore, -30, bl + 1),
                      ]
               , "inside of the rocker cover")
    body = join(body, seats, "metal under the screws")
    body = cut(body, [cyl_z(COVER_BOLT.clearance("medium"), zh(top - under - 1), zh(top + pad_h + 1), x, y) for x, y in bolts]
               + [cyl_z(rd_, zh(top - rdeep), zh(top + pad_h + 1), x, y) for x, y in bolts]
               , "screw recesses")
    # the hood, sculpted (v14), hollow over the port; then the port's bore and the tapped hole beside it
    boss = cyl_y(12.0, face_y + 3.0, face_y + kdeep + 3.0, kx, zh(kh))
    dome = hood() - [box(-100, 100, face_y - 50, face_y, zh(100), zh(200)), hollow, hood_hollow()]
    body = dome + [body, boss]
    body = body - [cyl_y(qbore, face_y - 1, face_y + 14.0, qx, zh(qh)), cyl_y(hardware.metric("M6").d + THREAD_DRAW, face_y - 1, face_y + kdeep, kx, zh(kh))]
    band = slab(rail - cavity_top_outline(), RAIL_H + TOUCH, h0 - TOUCH)
    _valid(band, "rocker cover gasket")
    return body, band


def hood():
    """The hood over the cyclone breather's port, as cast: a D in plan with a flat outboard face (planed off afterwards), its top
    level outboard and rounding down into the ribs inboard."""
    (x0, x1), (y0, y1), (hb, ht) = HOOD["x"], HOOD["y"], HOOD["h"]
    s = casting.Casting((x0 - 10, y0 - 10, zh(hb - 8)), (x1 + 10, y1 + 10, zh(ht + 6)), 0.6)
    side = casting.prism("X", [(y0 - 4, zh(hb)), (y0 - 4, zh(ht)), (y0 + 13, zh(ht), 8), (y0 + 23, zh(ht - 5), 8), (y1 + 2, zh(ht - 15)), (y1 + 2, zh(hb))], x0 - 5, x1 + 5)
    s.add(casting.both(side, casting.prism("Z", [(x0, y0 - 15), (x0, y1, 15), (x1, y1, 15), (x1, y0 - 15)], zh(hb - 10), zh(ht + 10)), round=4.0))
    s.soften(concave=1.0, convex=1.5, smooth=0.8)
    return s.solid(simplify=0.03)


def hood_hollow():
    (x0, x1), (y0, y1), (_, ht) = HOOD["x"], HOOD["y"], HOOD["h"]
    w = COVER_WALL
    inner = [(y0 + 8, 150.0), (y0 + 8, ht - w), (y0 + 13, ht - w), (y0 + 22, ht - w - 4.5), (y1 - w, ht - w - 13.0), (y1 - w, 150.0)]
    across = Face(Wire.make_polygon([Vector(x0, y, zh(h)) for y, h in inner], close=True))
    plan_ = fillet_where(Pos((x0 + x1) / 2, (y0 + y1) / 2) * Rectangle(x1 - x0 - 2 * w, y1 - y0 - 2 * w), lambda v: v.Y > y1 - w - 0.1, 12.0, 2)
    return extrude(across, amount=x1 - x0, dir=(1, 0, 0)) & slab(plan_, 140, 175)


def filler_cap(z):
    """Oil filler cap on the neck's top at height z: eight lobes with wide hollows between them, a
    flat top with a shallow dished centre and the oil can cast in it, a skirt round the neck and a
    plug in its bore."""
    fx, fy, fd, fbore, fh = FILLER
    d, n, dip, rc, h = CAP
    rim = Circle(d / 2) - [Rot(0, 0, 360.0 / n * (k + 0.5)) * Pos(d / 2 + rc - dip, 0) * Circle(rc) for k in range(n)]
    rim = offset(offset(rim, -5.0, kind=Kind.ARC), 5.0, kind=Kind.ARC)          # round the lobes' tips
    if len(rim.faces()) != 1:
        raise RuntimeError("the filler cap's outline came apart")
    grip = round_top(extrude(Pos(fx, fy, z + TOUCH) * rim, amount=h, dir=(0, 0, 1)), 3.0)
    dish = d - 2 * dip - 20.0
    grip -= cyl_z(dish, z + TOUCH + h - 1.5, z + h + 1, fx, fy)                                      # the dished centre
    grip += extrude(Pos(fx, fy, z + h - 1.6) * Rot(0, 0, 150) * scale(oil_can(), by=1.4), amount=0.9, dir=(0, 0, 1))
    cap = grip + (cyl_z(d - 2 * dip - 6.0, z - 3.5, z + TOUCH + 1, fx, fy) - cyl_z(fd + 1.0, z - 4.5, z + TOUCH, fx, fy))
    cap += cyl_z(fbore - 1.0, z - 9.0, z + TOUCH + 1, fx, fy)
    _valid(cap, "oil filler cap")
    return cap


def cover_washer():
    """Dished sealing washer of a cover screw, its underside at Z = 0."""
    d, t_ = WASHER_COVER
    hole = COVER_BOLT.clearance("close")
    prof = Polygon((hole / 2, 0), (d / 2, 0), (d / 2, t_ * 0.45), (d / 2 - 3.0, t_), (hole / 2, t_), align=None)
    return revolve(Plane.XZ * prof, Axis.Z)


def lifting_bracket():
    """Front lifting bracket ETC8031 in place, and its two bolts: {name: shape}. A flat plate on the
    head's front face that bends back over the corner of the head; the lifting hole is in its round end."""
    y, w, t_ = LIFT["y"], LIFT["w"], LIFT["t"]
    a = math.radians(LIFT["lean"])
    px = X1 + TOUCH + t_ / 2
    zb = zh(LIFT["bend"])
    d = Vector(-math.cos(a), 0, math.sin(a))                                   # up the bent part, toward the rear
    n = Vector(math.sin(a), 0, math.cos(a))                                    # square to it
    hole_c = Vector(px, y, zb) + d * LIFT["to hole"]
    tip = hole_c + d * (w / 2)
    path = FilletPolyline((px, y, zh(LIFT["foot"])), (px, y, zb), t3(tip), radius=LIFT["bend r"])
    plate = sweep(Plane(origin=(px, y, zh(LIFT["foot"])), x_dir=(0, 1, 0), z_dir=(0, 0, 1)) * Rectangle(w, t_), path=path)
    frame = Plane(origin=t3(hole_c), x_dir=t3(d), z_dir=t3(n)).location
    corners = Pos(w / 4 + 1, 0, 0) * Box(w / 2 + 2, w + 2, 4 * t_) - Cylinder(w / 2, 4 * t_)
    plate -= frame * corners
    hw, hl = LIFT["hole"]
    plate -= frame * extrude(SlotCenterToCenter(hl - hw, hw), amount=2 * t_, both=True)        # v8: the eye is an oval slot along the plate
    plate -= [cyl_x(hardware.metric("M8").clearance("medium"), px - t_, px + t_, by, zh(h)) for by, h in E.FRONT_LIFT_BOLTS_V12]
    # v12: the foot narrows to a strap round the two bolts, clear of the thermostat housing's flange
    strap = make_hull((Sketch() + [Pos(by, zh(h)) * Circle(11.5) for by, h in E.FRONT_LIFT_BOLTS_V12] + [Pos(y + 1.0, zh(LIFT["bend"] + 1.0)) * Rectangle(w - 4.0, 1.0)]).edges())
    foot = box(px - 20, px + 20, y - w, y + w, zh(0), zh(LIFT["bend"] - 1.0))
    keep_ = extrude(Plane(origin=(px - 25.0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * strap, amount=50.0, dir=(1, 0, 0))
    plate -= (foot - keep_)
    _valid(plate, "front lifting bracket")
    parts = {"front lifting bracket": plate}
    bolt = Rot(0, 90, 0) * fasteners.hex_flange_bolt("M8", 20, threaded=False)
    for k, (by, h) in enumerate(E.FRONT_LIFT_BOLTS_V12, 1):
        parts[f"front lifting bracket bolt {k}"] = Pos(px + t_ / 2 + TOUCH, by, zh(h)) * bolt
    return parts


def rear_lifting_bracket():
    """Rear lifting bracket ETC8036 in place, and its two bolts: {name: shape}. One flat plate across the head's rear end: it bolts to the two square
    bosses and runs up to the eye beside the rocker cover's rear pump-side corner (v13, from photo block/15; v8 to v12 drew a bent strap)."""
    R = REAR_LIFT
    x1 = skin.REAR_BOSS_X - TOUCH                                          # the side against the bosses
    ey, ez = R["eye"]
    feet = [(y, zh(h)) for y, h, _ in skin.REAR_BOSSES]
    sk = make_hull((Sketch() + [Pos(y, zz) * Circle(R["foot r"]) for y, zz in feet] + [Pos(ey, ez) * Circle(R["eye w"] / 2)]).edges())
    hw, hl = R["hole"]
    away = math.degrees(math.atan2(ez - sum(p[1] for p in feet) / 2, ey - sum(p[0] for p in feet) / 2))
    sk -= Pos(ey, ez) * Rot(0, 0, away) * SlotOverall(hl, hw)
    sk -= [Pos(y, zz) * Circle(hardware.metric("M8").clearance("medium") / 2) for y, zz in feet]
    plate = extrude(Plane(origin=(x1 - R["t"], 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sk, amount=R["t"], dir=(1, 0, 0))
    _valid(plate, "rear lifting bracket")
    parts = {"rear lifting bracket": plate}
    bolt = Rot(0, -90, 0) * fasteners.hex_flange_bolt("M8", 25, threaded=False)          # head to the rear, shank forward into the head
    for k, (y, zz) in enumerate(feet, 1):
        parts[f"rear lifting bracket bolt {k}"] = Pos(x1 - R["t"] - TOUCH, y, zz) * bolt
    return parts


# ----------------------------------------------------------------------------- engine top cover (v9)
# ERR4632, the black plastic cover over the rocker cover and the inlet manifold (on the owner's engine; not on
# every 300Tdi). Shaped from his photos 7 and 11 and the two photos of the bare part on the Rovers North listing
# PLX339 (it replaces ERR4632); sized from the parts it must clear. Heights are absolute Z.
TOP_COVER_X = -246.0                        # [P] its rear end (outer face)
TOP_COVER_Y = (-97.0, 20.0, 85.0, 228.0)    # [P] pump-side edge; TDi panel | recessed band; band | manifold panel; manifold-side skirt (outer faces)
TOP_COVER_TOPS = (704.0, 698.0, 701.0)      # [P+E] tops of the TDi panel, the band and the manifold panel (the band lies lowest in photo 7)
TOP_COVER_FRONTS = (234.0, 214.0, 200.0)    # [P] their front ends (photo 11: the manifold panel stops behind the filler cap's collar)
TOP_COVER_ARM = (-19.0, 31.0, 698.0)        # [E] v14: the notch in the pump-side skirt over the cyclone breather's arm: X from, to; top
TOP_COVER_BOTTOMS = (688.0, 688.0, 668.0)   # [E] bottom edges of their skirts: the manifold panel's hangs over the inlet manifold's top
TOP_COVER_INBOARD_CUT = 115.0               # [E] inboard of this the cover stops at the higher bottom edge (the heater rail runs under it)
TOP_COVER_FRONT_SKIRT = 682.0               # [E] the manifold panel's front skirt stops here, over the inlet manifold's spigot
TOP_COVER_NOSE = (25.0, 690.5)              # [E] over its front this far, inboard of the heater rail, the cover's edges stop here: the rocker cover's
                                            #   front screw land and the filler neck's foot are just below
TOP_COVER_WALL = 3.0                        # [E] plastic wall
TOP_COVER_ROUND = (8.0, 12.0)               # [P] rounds: along the top edges, at the corners in plan
TOP_COVER_NOTCH = (36.0, -56.0, 6.0)        # v10: in to -56 (v9: -72), the pipes rise further inboard        # [P] the four notches the injector pipes come up through (photo 11, the bare part's underside): width, how far in, corner round
TOP_COVER_COLLAR = (89.0, 105.0, 3.5, 2.0)  # [P] the filler hole, and the collar round it: outside diameter, height above the panel, lip below the panel's
                                            #   underside (short: the front cover screw's head and the rocker cover's ribs are just below)
TOP_COVER_RIB = (8.5, 3.0, 1.8)             # [P] ribs along the panels: pitch, width, height
TOP_COVER_TDI = (-80.0, -40.0, 34.0)        # [P] the raised "Tdi" (plain bold letters, not the rocker cover's logo): middle X, middle Y, letter height
TOP_COVER_FRAME = (7.0, 6.0, 2.2)           # [P] the raised frame round each block of lettering: margin along, margin across, width
TOP_COVER_WORDS = (-70.0, 150.0, 11.0, 5.0, 200.0)   # [P] "TURBOCHARGED / DIRECT INJECTION": middle X, middle Y, letter height, gap between the lines, length of the longer line
TOP_COVER_BADGE = (-20.0, 52.0, 76.0, 40.0, 2.0, 1.0)   # [P] green Land Rover oval on the band: X, Y, length, width, thickness, depth of its seat in the band
TOP_COVER_SOCKET = (27.0, 33.0, 698.2)      # [E] round socket under the cover over each rocker cover screw: inside, outside, bottom; how the cover is held is reasoned (no photo shows it)


def _zbox(x0, x1, y0, y1, z0, z1, r_plan=0.0, r_top=0.0):
    """A box with absolute corners, its corners in plan rounded and its top edges rounded."""
    sk = Pos((x0 + x1) / 2, (y0 + y1) / 2) * (RectangleRounded(x1 - x0, y1 - y0, r_plan) if r_plan > 0 else Rectangle(x1 - x0, y1 - y0))
    b = extrude(Pos(0, 0, z0) * sk, amount=z1 - z0)
    if r_top > 0:
        try:
            b2 = fillet(b.edges().group_by(Axis.Z)[-1], r_top)
            if b2.is_valid:
                b = b2
        except Exception:       # noqa: BLE001  (a panel too narrow for the round keeps square edges)
            pass
    return b


def top_cover():
    """The engine top cover as three panels side by side: the ribbed "TDi" panel over the rocker cover, a
    recessed plain band with the badge, and the ribbed "TURBOCHARGED DIRECT INJECTION" panel over the inlet
    manifold. Each panel reaches a top round's width into its neighbour, so the steps between them are rounded.
    Returns {name: shape}."""
    w = TOP_COVER_WALL
    rt, rp = TOP_COVER_ROUND
    y0, ya, yb, y1 = TOP_COVER_Y
    xr = TOP_COVER_X
    spans = [(y0, ya + rt), (ya - rt, yb + rt), (yb - rt, y1)]
    outer, inner = [], []
    for (p0, p1), top, front, bot in zip(spans, TOP_COVER_TOPS, TOP_COVER_FRONTS, TOP_COVER_BOTTOMS):
        outer.append(_zbox(xr, front, p0, p1, bot, top, rp, rt))
        inner.append(_zbox(xr + w, front - w, p0 + w, p1 - w, bot - 1.0, top - w, rp - w, rt - w))
    body = outer[0] + outer[1] + outer[2]
    body -= inner[0] + inner[1] + inner[2]
    _valid(body, "top cover shell")
    # the skirts stop higher inboard (heater rail) and at the manifold panel's front (inlet spigot)
    body -= _zbox(xr - 5, 300, y0 - 5, TOP_COVER_INBOARD_CUT, 600, TOP_COVER_BOTTOMS[0] - 0.01)
    body -= _zbox(TOP_COVER_FRONTS[2] - 15, 300, y0 - 5, y1 + 5, 600, TOP_COVER_FRONT_SKIRT)
    body -= _zbox(TOP_COVER_FRONTS[0] - TOP_COVER_NOSE[0], 300, y0 - 5, TOP_COVER_INBOARD_CUT, 600, TOP_COVER_NOSE[1])
    nx0, nx1, nz = TOP_COVER_ARM
    body -= box(nx0, nx1, y0 - 5, y0 + 6, 600, nz)
    _valid(body, "top cover skirts")

    # ribs along the two outer panels, broken round the lettering and the filler collar
    pitch, rw, rh = TOP_COVER_RIB
    fx, fy = FILLER[0], FILLER[1]
    hole, collar, ch, clip = TOP_COVER_COLLAR
    tx, ty, th = TOP_COVER_TDI
    wx, wy, wh, wgap, wlen = TOP_COVER_WORDS
    fm_a, fm_c, fw = TOP_COVER_FRAME

    def _word(text, height, length=None):
        """Bold capitals scaled to a letter height (and a length, if given), centred on the origin, reading
        from the front to the rear with their tops toward the pump side (photo 11)."""
        tx_ = Text(text, font_size=height * 1.35, font_style=FontStyle.BOLD)
        bb_ = tx_.bounding_box()
        tx_ = scale(tx_, by=((length / bb_.size.X) if length else height / bb_.size.Y, height / bb_.size.Y, 1))
        bb_ = tx_.bounding_box()
        return Rot(0, 0, 180) * (Pos(-(bb_.min.X + bb_.max.X) / 2, -(bb_.min.Y + bb_.max.Y) / 2) * tx_), bb_.size.X

    tdi_sk, tdi_len = _word("Tdi", th)
    frames = [(tx, ty, tdi_len + 2 * fm_a, th + 2 * fm_c, TOP_COVER_TOPS[0]),
              (wx, wy, wlen + 2 * fm_a, 2 * wh + wgap + 2 * fm_c, TOP_COVER_TOPS[2])]
    keep_out = [Pos(fx, fy) * Circle(collar / 2 + 4.0)] + [Pos(cx_, cy_) * Rectangle(l_ + 2.0, w_ + 2.0) for cx_, cy_, l_, w_, _z in frames]
    ribs = []
    for (r0, r1), top, front in (((y0 + rt + 3.0, ya - 2.0), TOP_COVER_TOPS[0], TOP_COVER_FRONTS[0]),
                                 ((yb + 3.0, y1 - rt - 3.0), TOP_COVER_TOPS[2], TOP_COVER_FRONTS[2])):
        n = int((r1 - r0) // pitch) + 1
        field = Pos((xr + front) / 2, (r0 + r1) / 2) * Rectangle(front - xr - 2 * (rt + 6.0), r1 - r0 + rw)
        for k in keep_out:
            field -= k
        bars = Sketch() + [Pos((xr + front) / 2, r0 + i * pitch) * Rectangle(front - xr, rw) for i in range(n)]
        for face in (bars & field).faces():
            if face.area < 25.0:
                continue
            ribs.append(extrude(Pos(0, 0, top - 0.4) * face, amount=rh + 0.4))
    print(f"   {len(ribs)} lengths of rib on the engine top cover")
    # the raised lettering, each block in a raised frame on a plain patch (photo 11): both read from the front to
    # the rear, their tops toward the pump side, so "TURBOCHARGED" is the line nearer the pump side
    letters = [extrude(Pos(tx, ty, TOP_COVER_TOPS[0] - 0.4) * tdi_sk, amount=rh + 0.6)]
    for word, dy in (("TURBOCHARGED", -(wh + wgap) / 2), ("DIRECT INJECTION", (wh + wgap) / 2)):
        sk, _l = _word(word, wh, wlen)
        letters.append(extrude(Pos(wx, wy + dy, TOP_COVER_TOPS[2] - 0.4) * sk, amount=rh + 0.6))
    lines = [extrude(Pos(cx_, cy_, z_ - 0.4) * (Rectangle(l_, w_) - Rectangle(l_ - 2 * fw, w_ - 2 * fw)), amount=rh + 0.4)
             for cx_, cy_, l_, w_, z_ in frames]
    # the filler collar and the sockets over the rocker cover's screws
    c0 = TOP_COVER_TOPS[0] - w - clip
    collar_ring = Pos(fx, fy, c0) * Cylinder(collar / 2, TOP_COVER_TOPS[0] + ch - c0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    sin, sout, sbot = TOP_COVER_SOCKET
    sockets = [Pos(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y, sbot) * Cylinder(sout / 2, TOP_COVER_TOPS[0] - w + 0.5 - sbot, align=(Align.CENTER, Align.CENTER, Align.MIN))
               for k in COVER_BOLTS_AT]
    body = body + ribs + letters + lines + [collar_ring] + sockets
    _valid(body, "top cover ribs, lettering, collar, sockets")
    holes = [Pos(fx, fy, 600) * Cylinder(hole / 2, 200, align=(Align.CENTER, Align.CENTER, Align.MIN))]
    holes += [Pos(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y, sbot - 1) * Cylinder(sin / 2, TOP_COVER_TOPS[0] - w - sbot + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
              for k in COVER_BOLTS_AT]
    bx, by_, bl, bw, bt, bseat = TOP_COVER_BADGE
    holes.append(Pos(bx, by_, TOP_COVER_TOPS[1] - bseat) * extrude(Ellipse(bl / 2 + 0.5, bw / 2 + 0.5), amount=bseat + 1.0))   # the badge's seat
    nw, nin, nr = TOP_COVER_NOTCH
    for cx in E.CYL_X:
        holes.append(extrude(Pos(0, 0, 600) * (Pos(cx, (y0 - 20.0 + nin) / 2) * RectangleRounded(nw, nin - (y0 - 20.0), nr)), amount=200))
    body = cut(body, holes, "filler hole, socket bores, injector pipe notches")

    # the badge: a green oval with its rim and LAND ROVER raised in cream
    z0 = TOP_COVER_TOPS[1] - bseat + 0.05                                      # the badge stands in its seat
    oval = Pos(bx, by_, z0) * extrude(Ellipse(bl / 2, bw / 2), amount=bt)
    rim = Ellipse(bl / 2, bw / 2) - Ellipse(bl / 2 - 1.6, bw / 2 - 1.6)
    words = Pos(0, -bw * 0.13) * Rot(0, 0, 180) * Text("LAND", font_size=bw * 0.28, font_style=FontStyle.BOLD) \
        + Pos(0, bw * 0.17) * Rot(0, 0, 180) * Text("ROVER", font_size=bw * 0.28, font_style=FontStyle.BOLD)
    script = Pos(bx, by_, z0 + 0.1) * extrude(rim + words, amount=bt + 0.5)      # the letters reach down through the oval
    script += Pos(bx, by_, z0) * extrude(Ellipse(bl / 2 - 0.8, bw / 2 - 0.8), amount=0.2)     # to a thin plate under it, so the lettering is one piece
    gap = Pos(bx, by_, z0 + 0.2) * extrude(offset(rim + words, 0.15), amount=bt)                 # the oval stands 0.15 clear of them all round
    green = sorted((oval - gap - Pos(bx, by_, z0 - 0.1) * extrude(Ellipse(bl / 2, bw / 2), amount=0.3)).solids(), key=lambda s_: -s_.volume)
    for island in green[1:]:                                                    # the oval left inside the letters' counters goes with the lettering,
        script += Pos(0, 0, -0.15) * island                                     # down onto its plate
    return {"engine top cover": body, "engine top cover badge": green[0], "engine top cover badge lettering": script}


# ----------------------------------------------------------------------------- assembly
def coolant_adaptor():
    """The coolant pipe adaptor 624091: a hexagon on the bolt shelf with a hose tail standing up from it."""
    th, deep, pipe, tall, bore = ADAPTOR
    ax, ay = E.COOLANT_ADAPTOR
    z0 = zh(SEAT_H + SHELF_SKIN - 0.6) + TOUCH
    body = Pos(ax, ay, z0) * fasteners.hex_bolt("M14", deep, threaded=False)
    body += cyl_z(pipe, z0 + 2.0, z0 + tall, ax, ay) + cyl_z(pipe + 2.2, z0 + tall - 8.0, z0 + tall - 4.5, ax, ay)
    body -= cyl_z(bore, z0 - deep - 1, z0 + tall + 1, ax, ay)
    _valid(body, "coolant pipe adaptor")
    return {"coolant pipe adaptor": body}


def cover_group():
    cover, band = rocker_cover()
    return {"rocker cover": cover, "rocker cover gasket": band}


def injector_group():
    inj = injector()
    return {f"{name} {i + 1}": inj_frame(cx) * shape for i, cx in enumerate(E.CYL_X) for name, shape in inj.items()}


GROUPS = {"injectors": injector_group, "casting": lambda: {"cylinder head": cylinder_head()}, "cover": cover_group, "glow": lambda: {k: v for k, v in glow_plug_wiring().items() if k == "glow plug cable"},
          "lift": lifting_bracket, "adaptor": coolant_adaptor}


def everything():
    parts = {}
    print("cylinder head:")
    parts["cylinder head"] = cylinder_head()
    parts["head gasket"] = gasket()
    n = 0
    for x, y, thread, length in E.HEAD_BOLTS:
        n += 1
        parts[f"head bolt {n}"] = Pos(x, y, zh(E.head_bolt_seat(y))) * fasteners.hex_flange_bolt(thread, length, threaded=False)
    for i, (vx, kind) in enumerate(E.VALVES, 1):
        guide = cyl_z(GUIDE[0] - PRESS, zh(GUIDE[1]), zh(FLOOR + GUIDE[2] - TOUCH), vx, E.VALVE_Y) - cyl_z(E.VALVE_STEM_D[kind] + RUN, zh(GUIDE[1] - 1), zh(FLOOR + GUIDE[2] + 1), vx, E.VALVE_Y)
        parts[f"valve guide {i}"] = guide
        parts[f"{'inlet' if kind == 'in' else 'exhaust'} seat insert {i}"] = Pos(vx, E.VALVE_Y, HF) * seat_insert(kind)
    inj = injector()
    plug = glow_plug()
    for i, cx in enumerate(E.CYL_X):
        for name, shape in inj.items():
            parts[f"{name} {i + 1}"] = inj_frame(cx) * shape
        tip, g = glow_line(i)
        parts[f"glow plug {i + 1}"] = Plane(origin=t3(tip), z_dir=t3(g)).location * plug
    px, ph, pd = CAM_SIDE_PLUG
    parts["head core plug"] = Pos(px, CORE_FACE_Y + 10, zh(ph)) * Rot(90, 0, 0) * features.cup_plug(pd - 0.1, 9.0)
    ry, rh, rd, rdepth = REAR_PLUG
    parts["head rear core plug"] = Pos(REAR_PLUG_X + rdepth + 0.5, ry, zh(rh)) * Rot(0, -90, 0) * features.cup_plug(rd - 0.1, rdepth)       # open side to the rear
    n = 0
    for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND):
        if kind.endswith("stud"):
            n += 1
            d = hardware.metric(kind.split()[0]).d
            parts[f"manifold stud {n}"] = cyl_y(d, E.HEAD_MANIFOLD_Y - E.MANIFOLD_STUD_IN * d, E.HEAD_MANIFOLD_Y + E.MANIFOLD_STUD_OUT[kind], x, zh(h))
    parts.update(glow_plug_wiring())
    cover, band = rocker_cover()
    parts["rocker cover"] = cover
    parts["rocker cover gasket"] = band
    top = zh(RAIL_H + JOINT_T + COVER_H - SCREW_RECESS[1])
    parts["oil filler cap"] = filler_cap(zh(RAIL_H + JOINT_T + COVER_H + FILLER[4]))
    cbolt = fasteners.hex_bolt(COVER_BOLT.name, 8, threaded=False)
    washer = cover_washer()
    for k, pxk in enumerate((E.PEDESTAL_X[k] for k in COVER_BOLTS_AT), 1):
        parts[f"rocker cover bolt {k}"] = Pos(pxk, E.ROCKER_SHAFT_Y, top + WASHER_COVER[1] + 2 * TOUCH) * cbolt
        parts[f"rocker cover bolt washer {k}"] = Pos(pxk, E.ROCKER_SHAFT_Y, top + TOUCH) * washer
    parts.update(lifting_bracket())
    parts.update(rear_lifting_bracket())
    parts.update(coolant_adaptor())
    print("engine top cover:")
    parts.update(top_cover())

    return parts


def save_all(parts, folder):
    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=mesh_of(name)[0], angular_tolerance=mesh_of(name)[1])


def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder head": "#b9bcc0", "head gasket": "#3d4246", "head bolt": "#2f3134", "valve guide": "#c8a24a", "inlet seat insert": "#8d9399",
              "exhaust seat insert": "#8d9399", "injector": "#6f757c", "injector washer": "#c8743c", "injector clamp": "#a4a8ac",
              "injector nozzle nut": "#8d9399", "injector nozzle": "#c9a44a", "injector needle": "#d5d8dc", "injector intermediate disc": "#b9bcc0",
              "injector stop sleeve": "#b9bcc0", "injector lower spring": "#3d4246", "injector upper spring": "#55595e", "injector guide piece": "#b9bcc0",
              "injector pressure pin": "#d5d8dc", "injector shim": "#c9a44a", "injector edge filter": "#c9ccd1",
              "injector clamp stud": "#c9ccd1", "injector clamp nut": "#c9ccd1", "glow plug": "#c9a44a", "head core plug": "#c9a44a",
              "head rear core plug": "#c9a44a", "manifold stud": "#55595e", "injector roll pin": "#2f3134", "glow plug nut": "#c9ccd1",
              "glow plug washer": "#d5d8dc", "glow plug lock washer": "#8d9399", "glow plug cable": "#d9b13b", "coolant pipe adaptor": "#c9a44a",
              "rocker cover": "#a9adb2", "rocker cover gasket": "#1f2123", "oil filler cap": "#f2c11a", "rocker cover bolt": "#c9ccd1",
              "rocker cover bolt washer": "#d5d8dc", "front lifting bracket": "#c3c7cc", "front lifting bracket bolt": "#c9ccd1",
              "rear lifting bracket": "#c9c08a", "rear lifting bracket bolt": "#c9ccd1",
              "engine top cover": "#26282b", "engine top cover badge": "#1f5c3a", "engine top cover badge lettering": "#e3d7a8"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "head.fsass").write_text(json.dumps({"name": "300Tdi cylinder head v16", "parts": rows}, indent=1))



def main(folder, args):
    groups = [a for a in args if a in GROUPS]
    if groups:
        for g in groups:
            save_all(GROUPS[g](), folder)
        return 0
    if "check" not in args:
        save_all(everything(), folder)
    assembly(folder)
    _, problems = export.check(folder)
    for label, other in OTHERS:
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
