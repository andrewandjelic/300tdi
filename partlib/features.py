"""Project building blocks on top of build123d: the shapes this project keeps needing that
build123d does not have ready-made. Plain build123d (Box, Cylinder, fillet, chamfer, loft, ...)
is used directly in generators; only put something here when it would otherwise be re-written.

All sizes mm, Z up. Everything returns a build123d shape you can add (+) or subtract (-).
"""
import math

from build123d import Align, Box, Circle, Cylinder, Helix, Part, Plane, Pos, Rot, sweep

_UP = (Align.CENTER, Align.CENTER, Align.MIN)   # centred in X and Y, standing on its base


def box_at(x0, x1, y0, y1, z0, z1):
    """Box given by its two opposite corners, already in place."""
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def cyl_x(d, x0, x1, y=0.0, z=0.0):
    """Cylinder of diameter d lying along X from x0 to x1, its axis at (y, z)."""
    return Pos((x0 + x1) / 2, y, z) * Rot(0, 90, 0) * Cylinder(d / 2, abs(x1 - x0))


def cyl_y(d, y0, y1, x=0.0, z=0.0):
    """Cylinder of diameter d lying along Y from y0 to y1, its axis at (x, z)."""
    return Pos(x, (y0 + y1) / 2, z) * Rot(90, 0, 0) * Cylinder(d / 2, abs(y1 - y0))


def cyl_z(d, z0, z1, x=0.0, y=0.0):
    """Upright cylinder of diameter d from z0 to z1, its axis at (x, y)."""
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, abs(z1 - z0))


def post(d, h, x=0.0, y=0.0, z=0.0):
    """Upright cylinder of diameter d standing on (x, y, z). Also the usual hole cutter."""
    return Pos(x, y, z) * Cylinder(d / 2, h, align=_UP)


def bolt_circle(n, pcd, start_deg=0.0):
    """n points evenly spaced on a pitch circle of diameter pcd: [(x, y), ...]."""
    return [(pcd / 2 * math.cos(math.radians(start_deg + 360.0 * i / n)),
             pcd / 2 * math.sin(math.radians(start_deg + 360.0 * i / n))) for i in range(n)]


def holes(points_xy, d, z, h):
    """One cutter made of a cylinder of diameter d at each (x, y), from z up by h.
    Let it poke out of both faces of what it cuts (1 mm) so no skin is left."""
    cutter = Part()
    for x, y in points_xy:
        cutter += post(d, h, x, y, z)
    return cutter


def cup_plug(d, depth=10.0, wall=1.5):
    """Pressed cup-type core plug (Welch / bucket plug) of outside diameter d: a shallow cup,
    closed end at Z = 0, open end at Z = +depth, axis on Z. It goes into its bore closed end
    first, so the open side is the one you see from outside."""
    return post(d, depth) - post(d - 2 * wall, depth, z=wall)


def coil_spring(od, wire, length, turns):
    """Compression coil spring standing on Z = 0, axis on Z: outside diameter od, wire diameter
    wire, `length` tall, `turns` coils in all. Both ends are cut flat (ground ends), so it sits
    square on a seat. The coils must not touch: length / turns has to be more than the wire."""
    if (length - wire / 2) / turns <= wire:
        raise ValueError("coil_spring: the coils would run into each other; fewer turns or a longer spring")
    radius = (od - wire) / 2
    height = length - wire / 2                       # centre line runs from wire/4 to length - wire/4
    path = Pos(0, 0, wire / 4) * Helix(height / turns, height, radius)
    coil = sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(wire / 2), path, is_frenet=True)
    out = coil & (Pos(0, 0, length / 2) * Box(od + 2, od + 2, length))
    solids = out.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError("coil_spring did not come out as one valid solid")
    return solids[0]


def straight_spline_bore(n, minor_d, major_d, z, h, groove_fraction=0.5):
    """Cutter for a straight-sided internal spline: a round bore at the tooth-tip diameter
    (minor_d) plus n grooves out to major_d. Groove bottoms are flat. groove_fraction is the share
    of the mid-depth circle taken by grooves. Not an involute (DIN 5480) profile."""
    cutter = post(minor_d, h, z=z)
    width = math.pi * (minor_d + major_d) / 2 / n * groove_fraction
    depth = (major_d - minor_d) / 2 + 1          # starts 1 mm inside the bore so it overlaps
    for i in range(n):
        groove = Pos(minor_d / 2 - 1 + depth / 2, 0, z) * Box(depth, width, h, align=_UP)
        cutter += Rot(0, 0, 360.0 * i / n) * groove
    return cutter
