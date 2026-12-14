"""300Tdi engine, section 9, version 8: inlet and exhaust manifolds, the turbocharger and its pipes, the engine breather.

    python "engine_300tdi/09 manifolds/v8/manifolds.py"

What changed from v7 (his walk-round video of the engine bay, 2026-12-14: the video's COLMAP cameras lined up on the
model, points measured from three or four frames each with tools/videofit.py; frames registered in
reference/photos/registry.d/video 8201.json):
    turbo     placed where the video puts it: the shaft 35 further outboard and 41 higher (Y 195, Z 481: the middle
              of the outlet joint's four studs), the joint's face 24 further forward (X 62), its studs turned 36
              degrees (two seen). His TurboTechnics is shorter than the stock Garrett v1 to v7 drew: 132 from the
              joint's face to the compressor's inlet (the inlet hose's clip, four frames), with a smaller compressor
              housing. The turbine housing joins the bearing housing with a V-band clamp, as the video shows (v1 to
              v7: four clamp plates). The compressor's side outlet runs 43 below the shaft to its end at Y 288 (the
              intercooler hose's top clip, three frames). The boost T, the wastegate hose, the oil feed and drain and
              the boost pipe follow; the oil feed's banjo now points outboard and its pipe runs down the turbo's
              outboard side (with the turbo higher, v7's route would cross the log).
    EGR       the flange is on the turbine housing's top, its face tilted 40 degrees up from level and facing
              outboard (the blanking plate's two bolts and the probe, three to four frames; v6 and v7 had it on the
              inlet duct's side, facing straight outboard). A rounded web joins the log, the scroll and the flange's
              boss. The plate's two bolts are hex (v7: socket screws). The probe's cable is drawn back over the
              compressor to its plug, as in the video.
    wastegate the can is high on the outboard side, just under the inlet manifold's box and above the bearing
              housing (v6 and v7: low, behind the compressor), its face outboard and tilted 43 degrees up (a circle
              fitted to the cover's rim in three frames). Drawn 8 further down its face than measured, so its back
              clears the box. The zinc plate on its back reaches forward with an empty oblong hole (three frames).
              How the plate is held does not show: it is drawn with a leg bent back from its lower edge to a foot
              bolted on the compressor housing's top. The hose leaves a nipple at the bottom of the cover. The rod,
              its yoke and the lever are under the inlet manifold, out of sight: still not drawn.

What changed from v6 (the photo check of 2026-12-10: the model drawn through the fitted cameras of photos of three
engines, tools/photocheck.py; the readings below agree between at least two of them):
    inlet     the box is lower (top 675, was 692; bottom 637, was 644), shorter (X -180 to 170, was -205 to 160:
              15 shorter and 17 further forward) and narrower on its inboard side (from Y 110, was 98; the outboard
              wall stays at 220). Its front end is rounded like the rear, with no tapering neck: the hose spigot
              is a short round stub leaving the lower front of the box, blended into it, its end face at X 219,
              Y 174, Z 653 (was 236, 190, 658: measured from two views 60 degrees apart), 46 across with a 50 bead
              (was 57 and 61). The oval badge is 30 further forward (X -12, was -40) and a little smaller. The
              core plug in the rear end is smaller to suit the lower box; the heat shield is shorter at the
              back and its two screws sit under the box's new rear end. Room is left beside the inboard wall
              for the heater rail (cooling v4), which the photos show alongside the box.
    breather  the cyclone is slimmer (body 54 across, was 74; cap 65, was 82), stands 16 further inboard
              (Y -128, was -144) and 10 higher (cap top 726), with its outlet stub 37 higher (Z 689, just
              under the cap) as a separate silver barbed spigot pushed into the canister. Same port and bolt
              on the rocker cover. The drain hose follows it down.

What changed from v5 (he asked for everything seen from outside to look like the real engine; photos of whole
engines from above and from the front; his photo of his turbo from outboard with the inlet manifold off):
    inlet     recast. The box is a sand casting, not a block: rounded in plan and along its top and bottom
              edges, lower (48, was 66) and 22 mm nearer the head; thirteen round-topped fins whose ends
              follow a rounded outline and part round the oval badge; the front end narrows in a tapered
              neck to the round hose spigot, whose outboard side carries the box's wall straight on. Hollow.
    turbine   the neck from the twin-port flange to the log is one rounded casting (was two blocks). The
              outlet elbow is its own casting bolted on by four studs and nuts, as his photo shows.
    EGR       the two-bolt EGR flange is on the outboard face of the turbine's inlet duct, about 40 above the
              turbo's axis (v1 to v5 had it 95 above, on the log). Blanking plate, screws and probe move with it.
    wastegate his can lies ACROSS the engine, its closed face outboard, in front of the rear exhaust pipe and
              just above the compressor, on a bent zinc bracket (one M6 bolt into the rear of the turbine
              housing's log, an adjusting slot under it); its hose drops from a nipple under the can to the
              boost T. No rod, yoke or lever shows from outboard on his turbo and the can's back is a few
              millimetres from the exhaust pipe: where the rod runs is NOT KNOWN, so rod, locknut, end yoke,
              pin and lever are not drawn (v2 to v5 drew them on the outboard face, which his photo rules out).
    breather  new: the cyclone ERR1471 beside the rocker cover's middle on the pump side, its drain hose
              and the crankcase breather hose (v1 to v5 left the breather out). See "breather" below.
    compressor six small clamp bolts and plates round the back plate, as on his turbo.
    shield    the heat shield stops 6 mm short of the rear leg's runner.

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
    turbo     the owner's TurboTechnics replacement for the Garrett T250-04 (ERR4802), as its parts: its place
              and main lengths from his walk-round video (v8 above), its features from his photos, the sizes the
              video does not give from the stock unit. Turbine housing (the middle of the manifold, with the EGR
              flange), the outlet elbow with the down-pipe flange and its three studs, bearing housing joined to
              it by a V-band clamp, compressor housing, compressor wheel and its nut, the turbine wheel and shaft,
              the outlet elbow on four studs, the wastegate actuator on its bracket (see v8 above; the rod, end
              yoke STC4615 and lever are not drawn), the actuator's hose STC4617 and clips.
    oil       feed: adaptor ETC8820 in the block's hex-plugged hole on the skirt (block v13 leaves the
              plug out), union nut, braided pipe ERR4894, banjo ERR1125 and two washers FRC4808 on top
              of the bearing housing. Drain: pipe ERR4895 with its two-bolt flange and gasket ERR2109
              under the bearing housing, down to adaptor ERR335 in the block's boss on the ledge.
    EGR       his engine has no EGR: the blanking plate ERR4698 and its two bolts, with his exhaust
              temperature probe in it and its cable (a generic probe: his own is not known).
    inlet     inlet manifold ERR3481: finned box on two legs of two runners, held by two M8 x 85 bolts
              (upper) and two nuts on studs (lower). Intake spigot at the front; core plug and drain plug
              in the rear end; heat shield ESR2422 under the rear end; boost pipe ERR4699 from a T on
              the turbo's compressor outlet (by a short hose), back, across behind the head and forward
              along the pump side to the boost compensator on the injection pump, with its hose and clip.

    breather  (catalogue: engine breather, refs 6 to 14; refs 1 to 5 are the block's side cover.)
              Cyclone ERR1471: a black plastic canister standing beside the rocker cover between
              injector pipes 2 and 3, with a snap-on cap, an outlet stub on its front for the hose to
              the air cleaner, and a drain spigot under it. Its inlet spigot pushes into a port in the
              rocker cover's wall with an O ring; one M6 x 55 bolt beside the spigot, through a sleeve
              moulded on the canister, screws into a boss on the cover (port and boss: head v7).
              Drain hose ERR1351 and two clips: down from the canister, back round the rear of the lift
              pump's flange, onto the breather drain pipe on the block (oil system v4 moved its end there).
              Crankcase breather hose ERR3084 and two clips: from the pipe on the block's side cover
              (block v13) up to the pipe on the rocker cover's wall between cylinders 1 and 2 (head v7).
              Sizes and places are read off the owner's reference photos of whole engines, then fitted
              into the space the injector pipes leave: the canister is right to about 10 mm, the outlet
              stub is about 15 mm lower than the photos show (see CYCLONE_STUB), and the hoses' routes
              between their ends are estimates. How the real cyclone is fixed (spigot and bolt side by
              side, both square to the cover) is reasoned from its one bolt and one O ring, not seen.

Not drawn: the down pipe and its nuts, the air filter and intercooler hoses, the breather's hose to the air
cleaner ERR4926 (it leaves the engine).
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

def newest_others():
    """The newest finished version (one with a .fsass) of every other section."""
    out = []
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit() and d.name[:2] != "09"):
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            v = max(done, key=lambda v: int(v.name[1:]))
            out.append((f"{sec.name[3:]} {v.name}", v))
    return out


OTHERS = newest_others()
RAIL_V4 = ((192.0, 86.0, 662.0), (-258.0, 97.0, 662.0), 16.0)   # the heater rail cooling v4 will draw: ends, diameter (checked against here)

# ----------------------------- PARAMETERS (mm) -----------------------------
FLANGE_T = 12.0             # [E] every manifold flange
EX_PIPE = (46.0, 36.0)      # [E] the two exhaust pipes: outside, bore
SOCKET = (56.0, 46.6, 17.0) # [E] the turbine housing's sockets for them: outside, bore, how far a pipe goes in
LOG_X = 72.0                # [E] the turbine housing's manifold part runs from -LOG_X to +LOG_X
NUT_POCKET = 26.0           # [E] room for a socket round the turbine housing's three nuts

# turbo (along the shaft, X). v8: placed from his walk-round video (tools/videofit.py). The shaft is where the outlet
# joint's four studs centre: 35 further outboard and 41 higher than v7's; the joint's face is 24 further forward; his
# TurboTechnics is shorter from that face to the compressor's inlet than the stock Garrett v1 to v7 drew.
TURBO_V8 = (195.0, 481.0)   # [V] Y, Z of the shaft (v7: 160, 440, from tdi300.TURBO_AXIS)
TH_X = (8.0, 50.0, 92.0)    # [V+E] turbine housing's middle: back face, front, diameter
SCROLL = (29.0, 44.0, 32.0, 20.0)   # [E] turbine scroll: X of its plane, path radius at the inlet and at the end, section radius
ELBOW = (60.0, 48.0, 38.0, 119.0, 386.5)  # [E] outlet elbow: outside, bore, bend radius, X of the down pipe's axis, its flange's top face (moved with the turbo)
DP_FLANGE = (10.0, 40.0, 11.0, 36.0)      # [E] down pipe flange: thickness, stud circle radius, metal round each stud, middle radius
BH = (-38.0, -30.0, -8.0, -0.02, 96.0, 72.0, 94.0)   # [E] bearing housing: back plate from, to; body to; turbine flange to; back plate, body, flange diameters
CH = (-70.0, -38.02, 92.0, -56.0, 28.0, 44.0, 15.0)  # [V+E] compressor housing: back, front, middle diameter, scroll plane, path radius at its start and at the outlet, section radius (his is smaller than the Garrett)
CH_NOSE = (-100.0, 72.0, 78.0, 54.0)      # [V+E] compressor inlet: end, outside, bead, bore (the inlet hose's clip sits on it at X -81 in the video)
CH_OUTLET = (34.0, 28.0, 350.0)           # [E] compressor outlet: outside, bore (the third number was v1 to v4's bottom end; unused)
VBAND = (94.0, 102.0, -5.0, 5.0, -35.0)  # [V+E] the V-band clamp joining the turbine housing and the bearing housing behind the scroll (it has to pass under the log, 53 from the shaft): their flanges' diameter, the band's outside, X from, to; direction of its latch, degrees from +Y toward +Z
OIL_BOSS = (-19.0, 24.0, 530.0)           # [E] oil inlet boss on top: X, diameter, top (tall enough for the banjo to clear the flanges either side)
DRAIN_FLANGE = (-15.0, 12.0, 50.0, 16.0)  # [E] drain flange: X, length along X, width across, bolt spacing either side

# wastegate (v8: the walk-round video). The can is high on the outboard side, just under the inlet manifold's box, its
# closed face outboard and tilted up; a zinc plate on its back reaches forward, with an empty oblong hole. The axis is a
# circle fitted to the cover's rim in three frames (10 px); the hole, three frames.
CAN_V8 = ((-22.9, 269.4, 663.7), (0.12, 0.716, 0.688))   # [V] middle of the front face's rim, and the axis out of the face (43 degrees up from level)
CAN_DEPTH = 53.0            # [V] from the front face back to the plate it is bolted to (the plate's hole lies in that plane)
CAN_SHIFT = 8.0             # [E] drawn this far down its face (outboard and down) from where the video puts it, so its back clears the inlet manifold's box
CAN_SHAPE = (25.0, 26.0, 28.5, 4.0, 25.5, 24.5, 23.5)   # [V+E] back cup: radius, length; crimped rim: radius, width; front cover: radius at the rim, at the face, length to the face
WG_SLOT_AT = (9.9, 224.2, 627.7)            # [V] the plate's oblong hole (empty on his engine)
WG_SLOT = (7.0, 14.0)                       # [E] its width and length
WG_PLATE = (27.0, 2.5, 29.0, (-20.0, 8.0), 79.0)   # [E] the plate round the can's back: radius; thickness; its straight lower edge, this far down from the axis, where the leg bends back; the leg's width (from, to, along the plate); how far back from the plate the leg reaches
WG_FOOT = (-50.0, 187.0)                    # [E] the leg's foot on the compressor housing's top: X, Y of its M6 bolt (its height follows the leg)
# The rod, its end yoke and the lever are under the inlet manifold, out of the video's sight: not drawn.
EGR_FACE = (37.7, 231.1, 571.1)             # [V] middle of the turbine housing's EGR flange face (from the blanking plate's two bolts and the probe)
EGR_NORMAL = (0.0607, 0.7648, 0.6414)       # [V] out of the face: 40 degrees up from level, outboard
EGR_BOLT_DIR = (0.014, -0.643, 0.766)       # [V] from the lower bolt toward the upper (58.8 apart in the video: 2 x 29)
EGR_FLANGE = (22.0, 29.0, 10.0, 24.0)       # [O] its outline: radius in the middle, the two bolts' distance from the port, metal round each, the port
EGR_BOSS = 44.0                             # [E] how far the flange's boss reaches back into the casting
EGR_PLATE_T = 6.0                           # [E] the blanking plate
ELBOW_JOINT = (62.0, 8.0, 44.0, 98.0)       # [V] the outlet elbow's bolted joint: X of the joint face, each flange's thickness, the four studs' radius, flange diameter
JOINT_DEG = (-9.0, 81.0, 171.0, 261.0)      # [V] the four studs' directions, degrees from +Y toward +Z (two seen in the video)
CH_CLAMP = (6, 44.0, 0.0)                  # [O] compressor clamp bolts round the back plate: count, radius, first one's direction

# inlet manifold (v2)
RUNNER = (44.0, 20.0, 132.0, 12.0, 6.0)     # [P+E] runners: outside, bend radius, Y where they reach into the box, how far up into it, splay of a pair's runners at the top
WEB = 36.0                                  # [P] the web joining a pair's two runners, square to them: the pair reads as one two-lobed duct (seller photos)
BOLT_SEAT_Y = 149.0                         # [M+E] M8 x 85 bolt, its end 1 short of the bottom of the head's hole: its head sits in the pocket between the runners
FINS = (13, 3.4, 3.2, 12.0)                 # [P] fins along the top: count, width, height, how far short of the box's rear end they stop (13 to 14 counted in three photos)
BOX_R = (24.0, 13.0, 13.0, 6.0)             # [P+E] the box as a sand casting: corner radius in plan, round along the top edge, along the bottom edge; wall thickness
BADGE = (-12.0, 42.0, 20.0, 2.6, 5.0)       # [Ph] oval badge pad on top: X, half length, half width, height, the clear border round it
SPIGOT_BEAD = 50.0                          # [Ph] the hose bead round the spigot (photo check: about 50)
SPIGOT_ROOT = (22.0, 10.0, 14.0, 64.0, 44.0, 18.0)   # [Ph] how far the spigot starts inside the box; its blend: from this far inside the
                                            # front end to this far out, starting as a rounded rectangle this wide and tall, corner radius
EGR_PAD = (138.0, 190.0, 50.0, 8.0)         # [P] the EGR valve's pad under the front end (cast blank): X, Y, diameter, how far it stands down

# heat shield, boost pipe
SHIELD = (-192.0, -166.0, 102.0, 190.0, 624.0, 1.5)   # [E] X from, to; Y from, to; underside; thickness
BOOST_PIPE = 6.0
CH_SIDE_OUTLET = (438.0, 288.0, 24.0)      # [V+O] his compressor's outlet, down out of the housing and then outboard, flat: height of its run, Y of its end, bend radius (v8: the intercooler hose's top clip in the video)
BOOST_T = (438.0, 6.0, 20.0)               # [O+E] the brass T screwed into the back of the outlet's run outboard: height, how far its boss stands out, how far in from the outlet's end (v8: the blue hose's end, where he says it is)
BOOST_RUN = (584.0, -262.0)                # [E] the pipe's run: height under the heat shield and behind the head; X behind the head
BOOST_HOSE = (46.0, 66.0, 12.2, 18.0)      # [E] hose on the compensator's connection: X from, to, bore, outside

# engine breather (v6): the cyclone beside the rocker cover and its two hoses. Read off the owner's
# reference photos (a crated engine from above, and one on a blue floor from the front of the pump
# side); the scale is the injector pipe unions' spacing and the 17 mm union nuts.
CYCLONE = (-7.0, -128.0, 616.0, 711.0, 54.0, 726.0, 65.0)   # [P] canister: X, Y of its upright axis; body from, to; body diameter; top of the cap; cap diameter
CYCLONE_PORT = (-7.0, 668.0, -84.1, 23.6, 10.0)     # [P+E] its inlet spigot into the rocker cover (head v7's port): X, Z, Y of the port's face, spigot diameter, how far it goes in
CYCLONE_BOSS = (31.0, 668.0, -84.1)                 # [P+E] the rocker cover's tapped boss for its bolt (head v7): X, Z, Y of the face
CYCLONE_BOLT = ("M6", 55)                           # [C] the one bolt that holds it, parallel to the spigot
CYCLONE_STUB = (10.0, 689.0, 22.0, 16.0, 24.0)      # [P+E] outlet stub to the air cleaner hose: degrees from forward toward outboard, height, outside, bore, length beyond the body
#   (the photos put it about 15 mm higher; there it would meet injector pipe 2, which in the model climbs past the canister's front)
CYCLONE_DRAIN = (13.8, 9.0, 580.0)                  # [E] drain spigot under it: outside, bore, bottom end
DRAIN_HOSE = (19.0, 14.6, 558.0, 505.0, 25.0)       # [E] ERR1351: outside, bore; it runs straight down to here, slants back to reach here, bend radius
DRAIN_PIPE_END = (-50.0, -144.0, 436.0)             # the breather drain pipe's open end (oil system v4)
CRANK_HOSE = (26.0, 20.9, 15.0, 6.0)                # [E] ERR3084: outside, bore, how far it is pushed onto the cover's pipe, and onto the block's (which stands only 7 mm clear of its cover)
BLOCK_BREATHER_PIPE = (104.0, -150.8, 489.5)        # top of the block side cover's pipe (block v13)
COVER_BREATHER_PIPE = ((102.9, -95.8, 653.9), 105.0)   # the rocker cover's breather pipe (head v7): its end, and how far it leans outboard from upright (degrees): outboard and 15 down
CRANK_HOSE_RUN = (30.0, 585.0, 28.0)                # [E] how far it runs straight off the cover's pipe; height where it is over the block's pipe; bend radius

TOUCH = 0.02
INLET = (-180.0, 170.0, 110.0, 220.0, 637.0, 675.0)   # [Ph] the finned box: X from, to; Y from, to; Z from, to (photo check 2026-12-10)
SPIGOT = (219.0, 174.0, 653.0, 46.0)                  # [Ph] the hose spigot along +X: X of its end, Y, Z, outside diameter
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
TY, TZ = TURBO_V8
EXY, EXZ = E.EXHAUST_PIPE_LINE[0], ZC + E.EXHAUST_PIPE_LINE[1]
CAN_N = Vector(*CAN_V8[1]).normalized()
CAN_X = (Vector(1, 0, 0) - CAN_N * CAN_N.X).normalized()     # along the can's plate, forward
CAN_Y = CAN_N.cross(CAN_X)                                    # along the plate, down the can's face (outboard and down)
_BACK = Vector(*CAN_V8[0]) - CAN_N * CAN_DEPTH                # the plate's face, where the video puts it
CAN_PLANE = Plane(origin=tuple(_BACK + CAN_Y * CAN_SHIFT), x_dir=tuple(CAN_X), z_dir=tuple(CAN_N))
SLOT_UV = ((Vector(*WG_SLOT_AT) - _BACK).dot(CAN_X), (Vector(*WG_SLOT_AT) - _BACK).dot(CAN_Y))
EGR_N = Vector(*EGR_NORMAL).normalized()
EGR_B = (Vector(*EGR_BOLT_DIR) - EGR_N * Vector(*EGR_BOLT_DIR).dot(EGR_N)).normalized()
EGR_PLANE = Plane(origin=EGR_FACE, x_dir=tuple(EGR_B), z_dir=tuple(EGR_N))
M5, M6, M8, M10 = (hardware.metric(s) for s in ("M5", "M6", "M8", "M10"))
MIN3 = (Align.CENTER, Align.CENTER, Align.MIN)


def can_at(u, v, w):
    """A point in the can's frame: u along its plate (forward), v down its face (outboard and down), w out along its axis
    from the plate."""
    return CAN_PLANE.origin + CAN_X * u + CAN_Y * v + CAN_N * w


def egr_at(u, w=0.0):
    """A point u along the EGR flange's bolt line (toward the upper bolt), w out from the casting's face."""
    return EGR_PLANE.origin + EGR_B * u + EGR_N * w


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
    body = flange + cyl_x(SOCKET[0], -LOG_X, LOG_X, EXY, EXZ)
    # the neck from the twin-port flange out and down to the log: one rounded casting
    def y_at(y, z):
        return Plane(origin=(0, y, z), x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    try:
        neck = loft([y_at(F1 - 3, 574.0) * RectangleRounded(112, 58, 24), y_at(EXY - 2, 538.0) * RectangleRounded(124, 52, 24)])
        trial = body + neck
        if not (trial.is_valid and len(trial.solids()) == 1):
            raise ValueError("bad join")
        body = trial
    except Exception as exc:                   # noqa: BLE001
        print(f"turbine housing: rounded neck failed ({exc}), drawn as blocks")
        body += Pos(0, (F1 - 3 + EXY) / 2, 573) * Box(84, EXY - F1 + 3, 50)
        body += Pos(0, (F1 - 3 + EXY) / 2, EXZ + 6) * Box(100, EXY - F1 + 3, 40)
    # the gas's way down from the log into the scroll, and the scroll round the turbine
    sx, r0, r1, sr = SCROLL
    inlet = FilletPolyline((sx, EXY, EXZ), (sx, TY + r0, EXZ), (sx, TY + r0, TZ), radius=30.0)
    body += tube(inlet, 2 * sr)
    body += scroll(sx, r0, r1, 0.0, -270.0, sr)
    # v8: one rounded web joins the log, the scroll's inlet and the EGR flange's boss on top
    root = egr_at(0.0, -40.0)
    def web_face(shrink):
        return hull(disc(EXY, EXZ, 26.0 - shrink), disc(TY + r0, TZ + 8.0, 22.0 - shrink), disc(root.Y, root.Z, 22.0 - shrink))
    try:
        web = loft([Plane.YZ.offset(x) * web_face(s) for x, s in ((10.0, 7.0), (sx, 0.0), (58.0, 7.0))])
        trial = body + web
        if not (trial.is_valid and len(trial.solids()) == 1):
            raise ValueError("bad join")
        body = trial
    except Exception as exc:                   # noqa: BLE001
        print(f"turbine housing: lofted web failed ({exc}), drawn as a plate")
        body += yz_plate(web_face(0.0), 12.0, 54.0)
    body += cyl_x(TH_X[2], TH_X[0], TH_X[1], TY, TZ) + cyl_x(VBAND[0], 0.0, TH_X[0] + 0.5, TY, TZ)   # with the V-band's flange
    # the outlet, out to the joint face where the elbow bolts on
    od, bore, bend, dpx, dptop = ELBOW
    jx, jt, jr, jd = ELBOW_JOINT
    body += cyl_x(od, TH_X[1] - 4, jx, TY, TZ) + yz_plate(joint_outline(), jx - jt, jx)
    body += extrude(EGR_PLANE * egr_outline(), amount=EGR_BOSS, dir=tuple(-EGR_N))      # the EGR flange's boss
    # cuts
    body -= cyl_x(56, -1.0, TH_X[1] + 2, TY, TZ)                                  # turbine wheel's room
    body -= cyl_x(bore, TH_X[1] - 5, jx + 1, TY, TZ)
    for a in JOINT_DEG:
        q = turbo_point(a, jr, 0)
        body -= cyl_x(M8.d + THREAD_DRAW, jx - jt - 1, jx + 1, q[1], q[2])
    for p in (3, 4):
        body -= cyl_y(E.PORT_D["ex"], F0 - 1, F1 + 6, PORTS_X[p], PZ)
    for s in EX_FLANGES[34]:
        body -= stud_hole(s, F0 - 1, F1 + 1)
        body -= cyl_y(NUT_POCKET, F1 + TOUCH / 2, EXY + 2, *stud_xz(s))
    body -= cyl_x(SOCKET[1], LOG_X - SOCKET[2] - 3, LOG_X + 1, EXY, EXZ)
    body -= cyl_x(SOCKET[1], -LOG_X - 1, -(LOG_X - SOCKET[2] - 3), EXY, EXZ)
    fr, fb, fm, fp = EGR_FLANGE
    body -= EGR_PLANE.location * Pos(0, 0, -24.0) * Cylinder(fp / 2, 25.0, align=MIN3)
    for u in (-fb, fb):
        body -= EGR_PLANE.location * Pos(u, 0, -20.0) * Cylinder((M8.d + THREAD_DRAW) / 2, 21.0, align=MIN3)
    return one(body, "turbine housing")


def joint_outline():
    """The outlet joint's flange: round, with an ear for each of the four studs."""
    jx, jt, jr, jd = ELBOW_JOINT
    ears = [disc(*turbo_point(a, jr, 0)[1:], 10.0) for a in JOINT_DEG]
    return hull(disc(TY, TZ, jd / 2 - 6), *ears)


def egr_outline(grow=0.0):
    """The EGR flange's outline in its own plane (EGR_PLANE: X along the bolts' line)."""
    fr, fb, fm, fp = EGR_FLANGE
    return hull(disc(0, 0, fr + grow), disc(-fb, 0, fm + grow), disc(fb, 0, fm + grow))


def outlet_elbow():
    """The cast elbow bolted to the turbine's outlet: forward, then down to the down pipe's three-stud flange."""
    od, bore, bend, dpx, dptop = ELBOW
    jx, jt, jr, jd = ELBOW_JOINT
    x0 = jx + TOUCH
    path = FilletPolyline((x0, TY, TZ), (dpx, TY, TZ), (dpx, TY, dptop - 4), radius=bend)
    body = tube(path, od) + yz_plate(joint_outline(), x0, x0 + jt)
    t, rs, ms, mr = DP_FLANGE
    corners = [(dpx + rs * math.cos(math.radians(a)), TY + rs * math.sin(math.radians(a))) for a in (30, 150, 270)]
    body += xy_plate(hull(disc(dpx, TY, mr), *[disc(u, v, ms) for u, v in corners]), dptop - t, dptop)
    body -= tube(path, bore)
    body -= cyl_z(bore, dptop - t - 1, dptop + 1, dpx, TY)
    for u, v in corners:
        body -= cyl_z(M8.d + THREAD_DRAW, dptop - t - 1, dptop + 1, u, v)
    for a in JOINT_DEG:
        q = turbo_point(a, jr, 0)
        body -= cyl_x(M8.d + 0.6, x0 - 1, x0 + jt + 1, q[1], q[2])
    return one(body, "turbo outlet elbow"), corners


def bearing_housing():
    b0, b1, body_end, f1, bp_d, body_d, fl_d = BH
    body = cyl_x(bp_d, b0, b1, TY, TZ) + cyl_x(body_d, b1, body_end, TY, TZ) + cyl_x(fl_d, body_end, f1, TY, TZ)
    ox, od, otop = OIL_BOSS
    body += cyl_z(od, TZ + 20, otop, ox, TY)
    dx, dl, dw, _ = DRAIN_FLANGE
    body += Pos(dx, TY, (DRAIN_TOP + TZ - 30) / 2) * Box(dl, dw, TZ - 30 - DRAIN_TOP)
    body -= cyl_x(8.6, b0 - 1, f1 + 1, TY, TZ)                                      # the shaft
    n_c, r_c, a_c = CH_CLAMP
    for k in range(n_c):
        q = turbo_point(a_c + 360.0 / n_c * k, r_c, 0)
        body -= cyl_x(M5.d + 0.5, b0 - 1, b1 + 1, q[1], q[2])                       # the compressor's clamp bolts pass through the back plate
    body -= cyl_z(fittings.banjo("M12").d + THREAD_DRAW, otop - 15, otop + 1, ox, TY)
    for s in (-1, 1):
        body -= cyl_z(M8.d + THREAD_DRAW, DRAIN_TOP - 1, DRAIN_TOP + 14, dx, TY + s * DRAIN_FLANGE[3])
    body -= cyl_z(10, DRAIN_TOP - 1, TZ - 10, dx, TY)
    return one(body, "turbo bearing housing")


def compressor_housing():
    c0, c1, cd, sx, r0, r1, sr = CH
    end, nose_od, bead_od, bore = CH_NOSE
    body = cyl_x(cd, c0, c1, TY, TZ) + cyl_x(nose_od, end, c0 + 1, TY, TZ) + cyl_x(bead_od, end + 4, end + 8, TY, TZ)
    body += scroll(sx, r0, r1, 270.0, 0.0, sr) + Pos(*turbo_point(270.0, r0, sx)) * Sphere(sr)
    body += cyl_x(BH[4] + 8.0, c1 - 7.0, c1, TY, TZ)                                      # the rim the back plate's clamp bolts screw into
    ood, obore, _ = CH_OUTLET
    oz, oend, obend = CH_SIDE_OUTLET
    oy = TY + r1
    opath = FilletPolyline((sx, oy, TZ), (sx, oy, oz), (sx, oend, oz), radius=obend)     # down out of the scroll, then outboard
    body += sweep(section_plane(opath) * Circle(ood / 2), path=opath)
    body += cyl_y(ood + 4, oend - 10, oend - 6, sx, oz)                                    # the bead the intercooler hose's clip sits behind
    tz, tout, tin = BOOST_T
    tyy = oend - tin
    body += cyl_x(16, sx - ood / 2 - tout, sx - ood / 2 + 6, tyy, tz)                      # the boss the boost T screws into
    body -= cyl_x(M8.d + THREAD_DRAW, sx - ood / 2 - tout - 1, sx - obore / 2 + 1, tyy, tz)
    bx, by, bz0, bz1, _ = wg_foot()
    body += cyl_z(16.0, TZ + 30.0, bz0 - TOUCH, bx, by)                                    # v8: the boss the wastegate bracket's foot bolts to
    body -= cyl_z(M6.d + THREAD_DRAW, bz0 - 14.0, bz0 + 1.0, bx, by)
    body -= cyl_x(bore, end - 1, c1 - 4, TY, TZ)
    body -= cyl_x(cd - 40, c1 - 20, c1 + 1, TY, TZ)
    bpath = FilletPolyline((sx, oy, TZ + 2), (sx, oy, oz), (sx, oend + 1, oz), radius=obend)
    body -= sweep(section_plane(bpath) * Circle(obore / 2), path=bpath)
    n_c, r_c, a_c = CH_CLAMP
    for k in range(n_c):
        q = turbo_point(a_c + 360.0 / n_c * k, r_c, 0)
        body -= cyl_x(M5.d + THREAD_DRAW, c1 - 6.0, c1 + 1, q[1], q[2])       # the clamp bolts' tapped holes, cut last: one is in the outlet's root
    return one(body, "compressor housing"), (sx - ood / 2 - tout, tyy, tz)


def compressor_wheel():
    c0, c1, sx = CH[0], CH[1], CH[3]
    hub = Solid.make_cone(6, 20, 26, Plane(origin=(c0 + 2.0, TY, TZ), z_dir=(1, 0, 0)))
    body = hub + cyl_x(44, c0 + 28.0, c0 + 30.0, TY, TZ)
    for k in range(6):
        a = 360 / 6 * k
        blade = Box(22, 1.6, 18, align=MIN3)
        body += Pos(0, TY, TZ) * Rot(a, 0, 0) * Pos(sx, 0, 0) * Rot(0, 0, 18) * blade
    body -= cyl_x(8.1, c0 - 2, c1, TY, TZ)
    return one(body, "compressor wheel")


def turbine_wheel():
    x0 = TH_X[0]
    body = cyl_x(8, CH[0] - 6.0, x0 + 14.0, TY, TZ) + Solid.make_cone(26, 9, 24, Plane(origin=(x0 + 4.0, TY, TZ), z_dir=(1, 0, 0)))
    for k in range(9):
        a = 360 / 9 * k
        blade = Box(26, 1.4, 17, align=MIN3)
        body += Pos(0, TY, TZ) * Rot(a, 0, 0) * Pos(x0 + 18.0, 0, 0) * Rot(0, 0, -20) * blade
    return one(body, "turbine wheel and shaft")


def vband_clamp():
    """The V-band clamp round the turbine housing's and the bearing housing's flanges (his turbo, v8): the band with its
    latch's two blocks, the T-bolt and its nut. Returns (band, bolt, nut)."""
    fd, od, x0, x1, deg = VBAND
    band = ring_x(od, fd + 0.04, x0, x1, TY, TZ)
    u = (0.0, math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    loc = Plane(origin=(0.5 * (x0 + x1), TY, TZ), x_dir=(1, 0, 0), z_dir=u).location
    r_l = od / 2 + 5.0
    for s in (-1, 1):
        band += loc * Pos(0, s * 8.5, r_l) * Box(x1 - x0 - 2.0, 8.0, 12.0)
    band -= loc * Pos(0, 0, r_l) * Rot(90, 0, 0) * Cylinder(3.3, 30.0)
    bolt = loc * Pos(0, -12.5 - TOUCH, r_l) * Rot(90, 0, 0) * fasteners.hex_bolt("M6", 30, threaded=False)
    nut = loc * Pos(0, 12.5 + TOUCH, r_l) * Rot(-90, 0, 0) * fasteners.hex_nut("M6")
    return one(band, "V-band clamp"), bolt, nut


def wg_foot():
    """The wastegate bracket's foot on the compressor housing's top: X, Y of its bolt, its underside and top, and the end
    of the leg it is bent from."""
    pr, pt, pv, (u0, u1), ll = WG_PLATE
    end = can_at((u0 + u1) / 2, pv - pt / 2, -ll)
    top = end.Z - 0.5
    return WG_FOOT[0], WG_FOOT[1], top - pt, top, end


DRAIN_TOP = TZ - 43.18      # [E] underside of the bearing housing's drain boss


def actuator():
    """The owner's can (v8: from the walk-round video): a drawn cup at the back, the crimped rim, the front cover tapering a
    little to its face, the face rising a little to a raised ring and a low boss in its middle, and the hose nipple
    pointing down the face. Returns (solid, the hose's end on the nipple, the nipple's direction)."""
    rb, lb, rr, lr, rc0, rc1, lc = CAN_SHAPE
    body = Pos(0, 0, TOUCH) * Cylinder(rb, lb - TOUCH, align=MIN3) + Pos(0, 0, lb) * Cylinder(rr, lr, align=MIN3)
    w0 = lb + lr - 0.5
    wf = w0 + lc                                                    # the face
    body += Solid.make_cone(rc0, rc1, lc, Plane(origin=(0, 0, w0), z_dir=(0, 0, 1)))
    body += Solid.make_cone(rc1 - 2.0, 14.0, 1.5, Plane(origin=(0, 0, wf - 0.01), z_dir=(0, 0, 1)))
    body += Pos(0, 0, wf + 1.4) * Cylinder(12.0, 1.6, align=MIN3)
    body += Solid.make_cone(9.0, 5.0, 2.5, Plane(origin=(0, 0, wf + 2.99), z_dir=(0, 0, 1)))
    nw = wf - 12.0
    body += Pos(0, rc0 - 4.0, nw) * Rot(-90, 0, 0) * Cylinder(3.0, 17.0, align=MIN3)    # the nipple, down the face
    return one(CAN_PLANE.location * body, "wastegate actuator"), can_at(0, rc0 + 1.5, nw), CAN_Y


def bracket():
    """The zinc plate the can is bolted to (v8): round the can's back, a tab reaching forward with the empty oblong hole,
    and a leg bent back from its lower edge to a foot on the compressor housing's top (the leg and foot are not seen)."""
    pr, pt, pv, (u0, u1), ll = WG_PLATE
    su, sv = SLOT_UV
    sw, sl = WG_SLOT
    face = hull(disc(0, 0, pr), disc(su, sv, 11.0), disc(u0 + 3.0, pv - 3.0, 3.0), disc(u1 - 3.0, pv - 3.0, 3.0))
    slot = hull(disc(su - (sl - sw) / 2, sv, sw / 2), disc(su + (sl - sw) / 2, sv, sw / 2))
    plate = Pos(0, 0, -pt) * extrude(face, amount=pt) - Pos(0, 0, -pt - 1) * extrude(slot, amount=pt + 2)
    plate += Pos((u0 + u1) / 2, pv - pt / 2, -(ll + pt) / 2) * Box(u1 - u0, pt, ll - pt)
    body = CAN_PLANE.location * plate
    bx, by, bz0, bz1, end = wg_foot()
    body += xy_plate(hull(disc(bx, by, 9.0), disc(end.X, end.Y, 8.0)), bz0, bz1)
    body -= cyl_z(M6.d + 0.5, bz0 - 1, bz1 + 1, bx, by)
    return one(body, "wastegate actuator bracket")


# ------------------------------- engine breather -------------------------------
def breather_cyclone():
    """ERR1471, the black plastic cyclone: an upright canister with a snap-on cap, a cone and drain spigot
    under it, an outlet stub on its front, and on the side toward the engine the inlet spigot that pushes
    into the rocker cover with an O ring, the sleeve for the one bolt beside it, and the web joining them.
    Returns (solid, Y of the sleeve's outer end, where the bolt's head sits)."""
    cx, cy, z0, z1, d, ztop, dcap = CYCLONE
    px, pz, pface, pd, pin = CYCLONE_PORT
    bx, bz, bface = CYCLONE_BOSS
    deg, sz, sod, sbore, slen = CYCLONE_STUB
    dod, dbore, dz = CYCLONE_DRAIN
    body = cyl_z(d, z0, z1, cx, cy) + cyl_z(d + 4.0, z0, z0 + 6.0, cx, cy)                # the body and the rim round its bottom
    body += Pos(cx, cy, z0 - 6.0) * Solid.make_cone(22.0, d / 2, 6.0)                     # steep cone: the head's ledge is just under it
    body += Pos(cx, cy, z0 - 16.0) * Solid.make_cone(dod / 2 + 2.0, 22.0, 10.0)
    body += cyl_z(dod, dz, z0 - 15.5, cx, cy)
    cap = cyl_z(dcap, z1 - 3.0, ztop, cx, cy)
    cap = fillet(cap.edges().group_by(Axis.Z)[-1], 4.0)
    cap -= cyl_z(dcap - 20.0, ztop - 1.2, ztop + 1, cx, cy)                               # the cap's sunk middle
    body += cap
    # toward the engine: inlet arm with its spigot, bolt sleeve, web
    body += cyl_y(pd + 6.4, cy + 20.0, pface - 2.7, px, pz) + cyl_y(pd, pface - 3.0, pface + pin, px, pz)
    sleeve_y0 = bface - (CYCLONE_BOLT[1] - 12.0)
    body += cyl_y(14.0, sleeve_y0, bface - TOUCH, bx, bz)
    body += Pos((px + bx) / 2 + 2.0, (sleeve_y0 + bface) / 2 - 4.0, bz) * Box(bx - px - 12.0, bface - sleeve_y0 - 10.0, 5.0)
    # outlet stub on the front
    a = math.radians(deg)
    u = (math.cos(a), -math.sin(a))

    def at(r):
        return (cx + r * u[0], cy + r * u[1], sz)

    body += tube(Line(at(d / 2 - 8.0), at(d / 2 + 4.0)), sod + 6.0)                     # the moulded socket the outlet spigot pushes into
    body -= tube(Line(at(d / 2 - 6.0), at(d / 2 + 5.0)), sod + 0.1)
    body -= tube(Line(at(d / 2 - 12.0), at(d / 2)), sbore)
    body -= cyl_z(dbore, dz - 1, z0 - 8.0, cx, cy)                                        # drain bore
    body -= cyl_y(pd - 6.0, cy + 26.0, pface + pin + 1, px, pz)                           # inlet bore
    body -= cyl_y(hardware.metric(CYCLONE_BOLT[0]).clearance("medium"), sleeve_y0 - 1, bface + 1, bx, bz)
    body -= cyl_y(15.0, sleeve_y0 - 14.0, sleeve_y0, bx, bz)                              # scallop in the body's wall: room for the bolt's head and a socket
    stub = tube(Line(at(d / 2 - 5.9), at(d / 2 + slen)), sod, sbore) + tube(Line(at(d / 2 + slen - 7.0), at(d / 2 + slen - 3.0)), sod + 2.5, sbore)
    stub += tube(Line(at(d / 2 + 4.1), at(d / 2 + 6.0)), sod + 5.0, sbore)              # its collar against the socket
    return one(body, "breather cyclone"), sleeve_y0, one(stub, "breather cyclone outlet")


def hose_run(points, od, bore, radius):
    """A hose through the points with round bends."""
    return tube(FilletPolyline(*points, radius=radius), od, bore)


def worm_clip(p, axis, od, width=9.0):
    """A worm-drive hose clip: the band round a hose of outside diameter od at point p along axis, with its screw housing."""
    a = Vector(*axis).normalized()
    c = Vector(*p)
    band = tube(Line(tuple(c - a * (width / 2)), tuple(c + a * (width / 2))), od + 2.4, od + 0.1)
    side = a.cross(Vector(0, 0, 1))
    if side.length < 0.1:
        side = Vector(0, -1, 0)                                                            # on an upright hose the screw faces outboard
    side = side.normalized()
    plane = Plane(origin=tuple(c + side * (od / 2 + 3.6)), x_dir=tuple(a), z_dir=tuple(side))
    return band + plane * Box(width + 3.0, 7.0, 6.2)


def breather_hoses():
    """{name: shape} for the drain hose ERR1351 and the crankcase breather hose ERR3084 with their clips."""
    cx, cy, z0 = CYCLONE[0], CYCLONE[1], CYCLONE[2]
    od, bore, z_down, z_back, bend = DRAIN_HOSE
    ex, ey, ez = DRAIN_PIPE_END
    top = z0 - 18.0
    parts = {"breather drain hose": hose_run([(cx, cy, top), (cx, cy, z_down), (ex, ey, z_back), (ex, ey, ez - 18.0)], od, bore, bend),
             "breather drain hose clip 1": worm_clip((cx, cy, top - 8.0), (0, 0, 1), od),
             "breather drain hose clip 2": worm_clip((ex, ey, ez - 11.0), (0, 0, 1), od)}
    od, bore, on, on_block = CRANK_HOSE
    bxp, byp, bzp = BLOCK_BREATHER_PIPE
    (qx, qy, qz), lean = COVER_BREATHER_PIPE
    run, z_over, bend = CRANK_HOSE_RUN
    out = Vector(0, -math.sin(math.radians(lean)), math.cos(math.radians(lean)))          # the cover pipe's direction, outboard
    end = Vector(qx, qy, qz)
    pts = [tuple(end - out * on), tuple(end + out * run), (bxp, byp, z_over), (bxp, byp, bzp - on_block)]
    parts["crankcase breather hose"] = hose_run(pts, od, bore, bend)
    parts["crankcase breather hose clip 1"] = worm_clip(tuple(end - out * (on - 5.0)), tuple(out), od)
    parts["crankcase breather hose clip 2"] = worm_clip((bxp, byp, bzp - on_block + 5.5), (0, 0, 1), od)
    return parts


def runner_path(x, s, dx=0.0):
    """Centre line of one runner: square out of its port, then up and out at a slant into the box's bottom.
    s: which way the pair's two runners splay (-1, +1, or 0 for the pair's middle)."""
    od, bend, ytop, into, splay = RUNNER
    return FilletPolyline((x + dx, F0 + 2.0, PZ), (x + dx, F1 + 6.0, PZ), (x + dx + s * splay, ytop, INLET[4] + into), radius=bend)


def section_plane(path, x_dir=(1, 0, 0)):
    return Plane(origin=path @ 0, x_dir=x_dir, z_dir=path % 0)


def yz_at(x, y, z):
    """A plane square to the engine's length at X = x, its own axes (Y, Z) from the point (y, z)."""
    return Plane(origin=(x, y, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0))


def pillow(x0, x1, y0, y1, z0, z1, r_plan, r_top, r_bottom):
    """The box of a sand casting between x0 and x1: rounded corners in plan at both ends, soft edges along top and bottom."""
    body = xy_plate(Pos((x0 + x1) / 2, (y0 + y1) / 2) * RectangleRounded(x1 - x0, y1 - y0, r_plan), z0, z1)
    body = fillet(body.edges().group_by(Axis.Z)[-1], r_top)
    return fillet(body.edges().group_by(Axis.Z)[0], r_bottom)


def inlet_manifold():
    x0, x1, y0, y1, z0, z1 = INLET
    ym, zm = (y0 + y1) / 2, (z0 + z1) / 2
    sx, sy, sz, sod = SPIGOT
    r_plan, r_top, r_bot, wall = BOX_R
    # the finned box, rounded at both ends; the hose spigot a short round stub out of its lower front, blended into the front end
    # (photo check 2026-12-10: no tapering neck)
    body = pillow(x0, x1, y0, y1, z0, z1, r_plan, r_top, r_bot)
    inside, blend_in, blend_out, bw, bh, br = SPIGOT_ROOT
    blend = loft([yz_at(x1 - blend_in, sy, min(sz, z1 - 1.0 - bh / 2)) * RectangleRounded(bw, bh, br),
                  yz_at(x1 + blend_out, sy, sz) * Circle(sod / 2)])
    body = body + blend + cyl_x(sod, x1 - inside, sx, sy, sz) + cyl_x(SPIGOT_BEAD, sx - 9, sx - 5, sy, sz)
    # fins along the top: rounded on top, their ends following a rounded outline (the outer ones stop shorter), cleared round the badge pad
    nf, fw, fh, fm = FINS
    fy0, fy1 = y0 + r_top + fw / 2 - 1.0, y1 - r_top - fw / 2 + 1.0
    prof = Rectangle(fw, fh + 2.0)
    prof = fillet(prof.vertices().group_by(Axis.Y)[-1], fw * 0.36)
    fins = [yz_plate(Pos(fy0 + (fy1 - fy0) * k / (nf - 1), z1 - 2.0 + (fh + 2.0) / 2) * prof, x0 + 2.0, x1 - 1.0) for k in range(nf)]
    ya, yb = fy0 - fw / 2 - 0.5, fy1 + fw / 2 + 0.5
    field = hull(disc(x0 + fm + 20.0, ya + 20.0, 20.0), disc(x0 + fm + 20.0, yb - 20.0, 20.0),
                 disc(x1 - fm - 20.0, ya + 20.0, 20.0), disc(x1 - fm - 20.0, yb - 20.0, 20.0))
    bx, ba, bb, bh, bm = BADGE
    field -= Pos(bx, ym) * Ellipse(ba + bm, bb + bm)
    keep = xy_plate(field, z1 - 3.0, z1 + fh + 3.0)
    for fin in fins:
        body += fin & keep
    body += xy_plate(Pos(bx, ym) * Ellipse(ba, bb), z1 - 1.0, z1 + bh)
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
    # the EGR valve's pad under the front end (cast blank); heat shield screws' bosses
    ex, ey, ed, eh = EGR_PAD
    body += cyl_z(ed, z0 - eh, z0 + 3, ex, ey)
    for q in SHIELD_SCREWS:
        body += cyl_z(12, SHIELD[4] + SHIELD[5] + TOUCH, z0 + 5, *q)
    # hollow: the box's chamber, the neck's passage, the spigot's bore
    try:
        w = wall
        chamber = pillow(x0 + w, x1, y0 + w, y1 - w, z0 + w, z1 - w, r_plan - w, r_top - w, r_bot - w)
        hollow = body - (chamber + cyl_x(sod - 8.0, x1 - inside, sx + 1, sy, sz))
        if hollow.is_valid and len(hollow.solids()) == 1:
            body = hollow
        else:
            print("inlet manifold: hollowing gave a bad solid, left solid")
    except Exception as exc:                   # noqa: BLE001
        print(f"inlet manifold: hollowing failed ({exc}), left solid")
    # cuts
    for dy in (-17, 17):
        body -= cyl_z(M8.d + THREAD_DRAW, z0 - eh - 1, z0 + 5, ex, ey + dy)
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
    body -= cyl_x(CORE_PLUG[2], x0 - 1, x0 + 8, *CORE_PLUG[:2])
    body -= cyl_x(12.1, x0 - 1, x0 + 14, *DRAIN_PLUG)
    for q in SHIELD_SCREWS:
        body -= cyl_z(M5.d + THREAD_DRAW, SHIELD[4], z0 + 5, *q)
    return one(body, "inlet manifold")


CORE_PLUG = (174.0, 656.0, 26.0) # [E] Y, Z on the rear end, diameter
DRAIN_PLUG = (132.0, 650.0)       # [E] low on the rear end, inboard (seller photos)
SHIELD_SCREWS = ((-170.0, 126.0), (-172.0, 172.0))   # under the box's rear end, clear of the rear leg's runner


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

    put("turbine housing", turbine_housing())
    elbow, corners = outlet_elbow()
    put("turbo outlet elbow", elbow)
    jx, jt, jr, jd = ELBOW_JOINT
    for k, a in enumerate(JOINT_DEG, 1):
        q = turbo_point(a, jr, 0)
        put(f"turbo outlet elbow stud {k}", cyl_x(M8.d, jx - jt, jx + jt + 12.0, q[1], q[2]))
        put(f"turbo outlet elbow nut {k}", on_axis(fasteners.hex_nut("M8"), (jx + jt + 2 * TOUCH, q[1], q[2]), "+x"))
    put("turbo bearing housing", bearing_housing())
    ch, t_face = compressor_housing()
    put("compressor housing", ch)
    put("compressor wheel", compressor_wheel())
    put("compressor wheel nut", on_axis(fasteners.hex_nut("M8"), (CH[0] + 1.98, TY, TZ), "-x"))
    put("turbine wheel and shaft", turbine_wheel())
    band, bolt, nut = vband_clamp()
    put("turbo V-band clamp", band)
    put("turbo V-band clamp bolt", bolt)
    put("turbo V-band clamp nut", nut)
    for k, (u, v) in enumerate(corners, 1):
        put(f"down pipe stud {k}", cyl_z(M8.d, ELBOW[4] - DP_FLANGE[0] - 30, ELBOW[4] - 1, u, v))
    # the compressor's clamp bolts and plates round the back plate (they screw forward-facing into the housing's rim)
    n_c, r_c, a_c = CH_CLAMP
    for k in range(n_c):
        a = a_c + 360.0 / n_c * k
        q = turbo_point(a, r_c, 0)
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        tab = hull(disc(q[1] - 1 * u[0], q[2] - 1 * u[1], 4.5), disc(q[1] + 4 * u[0], q[2] + 4 * u[1], 4.5))
        plate = yz_plate(tab, BH[1] + TOUCH, BH[1] + 2.0) - cyl_x(M5.d + 0.5, BH[1], BH[1] + 3, q[1], q[2])
        put(f"turbo compressor clamp plate {k + 1}", plate)
        put(f"turbo compressor clamp bolt {k + 1}", on_axis(fasteners.hex_bolt("M5", 12, threaded=False), (BH[1] + 2.0 + TOUCH, q[1], q[2]), "+x"))

    # wastegate
    can, nipple, n_dir = actuator()
    put("wastegate actuator", can)
    put("wastegate actuator bracket", bracket())
    bx, by, bz0, bz1, _ = wg_foot()
    put("wastegate actuator bracket bolt", on_axis(fasteners.hex_bolt("M6", 16, threaded=False), (bx, by, bz1 + TOUCH), "+z"))
    # the boost T in the back of the compressor's outlet: its branch points up (the wastegate hose), its run out the back
    # (the boost line)
    t_x, ty_, tz = t_face
    tx = t_x - 12.0                                 # the branch's axis
    tee = cyl_x(12, t_x - 20, t_x - TOUCH, ty_, tz) + cyl_x(M8.d, t_x - 1, t_x + 10, ty_, tz)
    tee += cyl_z(12, tz, tz + 10, tx, ty_) + cyl_z(6, tz + 10, tz + 24, tx, ty_)
    tee += cyl_x(10, t_x - 34, t_x - 20, ty_, tz) + cyl_x(11.5, t_x - 30, t_x - 28, ty_, tz)
    put("boost T", tee)
    # v8: the hose leaves the nipple down the can's face, drops behind the compressor and onto the T's branch
    h_path = FilletPolyline(tuple(nipple), tuple(nipple + n_dir * 24.0), (-70.0, 292.0, 540.0), (tx, ty_, tz + 40.0), (tx, ty_, tz + 13.0), radius=12.0)
    put("wastegate hose", tube(h_path, 11.0, 6.2))
    put("wastegate hose clip 1", worm_clip(tuple(nipple + n_dir * 4.0), tuple(n_dir), 11.0, 6.0))
    put("wastegate hose clip 2", ring_z(14.0, 11.05, tz + 15, tz + 19, tx, ty_))

    # oil feed: block adaptor, union nut, braided pipe with its banjo eye, bolt and washers
    fx, fz = E.TURBO_OIL_FEED_AT[0], ZC + E.TURBO_OIL_FEED_AT[1]
    face = 116.0                               # face of the block's boss round the hole (block v13: SKIRT_Y + 4)
    put("turbo oil feed adaptor", cyl_y(15.9, face - 11, face + TOUCH, fx, fz) + on_axis(fittings.hex_prism(22, 8 - TOUCH), (fx, face + TOUCH, fz), "+y")
        + cyl_y(12.0, face + 7, face + 20, fx, fz))
    put("turbo oil feed union nut", on_axis(fittings.union_nut("M12", 9.0), (fx, face + 8 + TOUCH, fz), "+y"))
    bj = fittings.banjo("M12")
    ox, _, otop = OIL_BOSS
    eye_z = otop + TOUCH + bj.washer_t + TOUCH + bj.eye_w / 2
    eye = Pos(ox, TY, eye_z) * fittings.banjo_eye("M12", pipe_d=9.0, tail=10.0, tail_deg=90)       # v8: the pipe leaves outboard
    feed = FilletPolyline((ox, TY + bj.eye_od / 2 + 9, eye_z), (ox, 243.0, eye_z), (ox, 243.0, 445.0), (12.0, 236.0, 400.0),
                          (28.0, 178.0, 338.0), (fx, 156.0, fz), (fx, face + 20.5, fz), radius=8.0)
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
    path = FilletPolyline((dx, TY, fl_top - 1), (dx, TY, 395.0), (drain_x, 140.0, drain_z), (drain_x, dface + 20.5, drain_z), radius=10.0)
    drain = Pos(dx, TY, fl_top - 3.5) * Box(dl, dw, 7.0) + tube(path, 12.0)
    for s in (-1, 1):
        drain -= cyl_z(M8.d + 0.5, fl_top - 8, fl_top + 1, dx, TY + s * ds)
    put("turbo oil drain pipe", drain - cyl_z(9, fl_top - 8, fl_top + 1, dx, TY))
    for k, s in enumerate((-1, 1), 1):
        put(f"turbo oil drain bolt {k}", on_axis(fasteners.hex_bolt("M8", 20, threaded=False), (dx, TY + s * ds, fl_top - 7 - TOUCH), "-z"))
    put("turbo oil drain adaptor", cyl_y(15.9, dface - 12, dface + TOUCH, drain_x, drain_z) + on_axis(fittings.hex_prism(22, 8 - TOUCH), (drain_x, dface + TOUCH, drain_z), "+y")
        + cyl_y(14.0, dface + 7, dface + 20, drain_x, drain_z))
    put("turbo oil drain union nut", on_axis(fittings.union_nut("M14", 12.0), (drain_x, dface + 8 + TOUCH, drain_z), "+y"))

    # EGR blanking plate, its bolts, his exhaust temperature probe and its cable (v8: on the flange's tilted face)
    fr, fb, fm, fp = EGR_FLANGE
    pt = EGR_PLATE_T
    loc = EGR_PLANE.location
    plate = Pos(0, 0, TOUCH) * extrude(egr_outline(), amount=pt - TOUCH) - Pos(0, 0, -1) * Cylinder(3.2, pt + 2, align=MIN3)
    for u in (-fb, fb):
        plate -= Pos(u, 0, -1) * Cylinder((M8.d + 0.5) / 2, pt + 2, align=MIN3)
    put("EGR blanking plate", loc * plate)
    for k, u in enumerate((-fb, fb), 1):
        put(f"EGR blanking plate screw {k}", loc * Pos(u, 0, pt + TOUCH) * fasteners.hex_bolt("M8", 20, threaded=False))
    put("exhaust temperature probe", loc * (Pos(0, 0, pt + TOUCH) * fittings.hex_prism(14, 10) + Pos(0, 0, -12.0) * Cylinder(3.0, pt + 12.0 + 34.0, align=MIN3)))
    c_path = FilletPolyline(tuple(egr_at(0, pt + 34.0 + TOUCH)), tuple(egr_at(0, pt + 54.0)), (5.0, 272.0, 596.0), (-40.0, 270.0, 582.0),
                            (-85.0, 266.0, 568.0), radius=10.0)
    cable = tube(c_path, 5.0) + cyl_x(9.0, -97.0, -84.5, 266.0, 568.0)
    put("exhaust temperature probe cable", cable)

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
    cup = cyl_x(CORE_PLUG[2] - 0.1, x0, x0 + 8, *CORE_PLUG[:2]) - cyl_x(CORE_PLUG[2] - 3.1, x0 - 1, x0 + 6.5, *CORE_PLUG[:2])
    put("inlet manifold core plug", cup)
    put("inlet manifold drain plug washer", ring_x(18.0, 12.4, x0 - 1.5, x0 - TOUCH, *DRAIN_PLUG))
    put("inlet manifold drain plug", on_axis(fasteners.hex_bolt("M12", 12, threaded=False), (x0 - 1.5 - TOUCH, *DRAIN_PLUG), "-x"))
    put("inlet manifold heat shield", heat_shield())
    for k, p in enumerate(SHIELD_SCREWS, 1):
        put(f"inlet heat shield bolt {k}", on_axis(fasteners.hex_bolt("M5", 14, threaded=False), (p[0], p[1], SHIELD[4] - TOUCH), "-z"))

    # boost pipe: a short hose from the T's run to the steel pipe, which runs back, up to the height under the heat
    # shield, across behind the head and forward along the pump side into the compensator's connection (which points back)
    lda_y, lda_z = -365.7, 556.6                   # the boost compensator's connection (fuel v4: pump turned 8 degrees more, its top 20 mm taller), pointing back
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

    # engine breather: the cyclone on the rocker cover's pump side, its O ring and bolt, the two hoses and their clips
    cyclone, y_head, outlet = breather_cyclone()
    put("breather cyclone", cyclone)
    put("breather cyclone outlet", outlet)
    px, pz, pface, pd, _ = CYCLONE_PORT
    put("breather cyclone O-ring", Pos(px, pface - 1.35, pz) * Rot(90, 0, 0) * Torus(pd / 2 + 1.6, 1.25))
    put("breather cyclone bolt", on_axis(fasteners.hex_bolt(CYCLONE_BOLT[0], CYCLONE_BOLT[1], threaded=False), (CYCLONE_BOSS[0], y_head - TOUCH, CYCLONE_BOSS[1]), "-y"))
    for name, shape in breather_hoses().items():
        put(name, shape)

    for name, shape in parts.items():
        export.save(name, one(shape, name) if not isinstance(shape, Solid) else shape, folder)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"manifold gasket": "#7a6f5c", "exhaust manifold": "#5b5550", "exhaust manifold washer": "#c9ccd1", "exhaust manifold nut": "#c9a44a",
              "turbine housing": "#4a4642", "turbo bearing housing": "#8d9399", "compressor housing": "#c2c5c9", "compressor wheel": "#d8dade",
              "compressor wheel nut": "#c9a44a", "turbine wheel": "#6c7176", "turbo V-band clamp": "#c9ccd1", "down pipe stud": "#c9ccd1",
              "turbo outlet elbow": "#4a4642", "turbo outlet elbow stud": "#c9ccd1", "turbo outlet elbow nut": "#c9a44a",
              "turbo compressor clamp": "#c9ccd1",
              "wastegate": "#bfae6a", "wastegate actuator": "#c2a550", "wastegate actuator bracket": "#b4b8bc", "wastegate actuator bracket bolt": "#c9ccd1", "wastegate hose": "#1b1c1e", "wastegate hose clip": "#c9ccd1",
              "turbo oil feed pipe": "#9ea3a8", "turbo oil": "#c9a44a", "turbo oil drain pipe": "#8d9399", "turbo oil drain gasket": "#7a6f5c",
              "EGR blanking plate": "#5a4a3e", "EGR blanking plate screw": "#6a6c70", "exhaust temperature probe": "#c9ccd1", "exhaust temperature probe cable": "#1b1c1e",
              "inlet manifold": "#b9bcc0", "inlet manifold bolt": "#c9a44a", "inlet manifold washer": "#c9ccd1", "inlet manifold nut": "#c9a44a",
              "inlet manifold core plug": "#c9a44a", "inlet manifold drain plug": "#c9ccd1", "inlet manifold heat shield": "#d4d6d9",
              "inlet heat shield bolt": "#c9a44a", "boost pipe": "#c9ccd1", "boost T": "#c9a44a", "boost pipe T hose": "#1b1c1e",
              "boost pipe hose": "#1b1c1e", "boost pipe hose clip": "#c9ccd1",
              "breather cyclone": "#1b1c1e", "breather cyclone outlet": "#c9ccd1", "breather cyclone O-ring": "#3a3d40", "breather cyclone bolt": "#c9a44a",
              "breather drain hose": "#232527", "breather drain hose clip": "#c9ccd1",
              "crankcase breather hose": "#232527", "crankcase breather hose clip": "#c9ccd1"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "manifolds.fsass").write_text(json.dumps({"name": "300Tdi manifolds and turbo v8", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in OTHERS:
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
