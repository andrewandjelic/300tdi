"""Do the parts of one section fit among the parts of another? Overlap check across folders.

    from fits import between
    problems = between(crank_folder, block_folder)

partlib.export.check() only looks inside one folder. This compares every STL of the first folder
with every STL of the second and reports real overlap volumes, the same way.

The block's STL is cut to 0.05 mm, so a fit closer than that (piston in bore: 0.04 a side) shows
as a film of overlap. `film` is the thickness below which an overlap is taken to be that and not
a clash: an overlap counts as a clash when its volume is more than `film` x half its own surface
area (a sheet of thickness t has volume t x half its area). Overlaps under `floor` mm3 are ignored.
"""
import os
import warnings


def between(folder_a, folder_b, film=0.06, floor=1.0):
    import trimesh
    warnings.filterwarnings("ignore", category=RuntimeWarning, module="trimesh")

    def load(folder):
        return {f[:-4]: trimesh.load(os.path.join(folder, f), force="mesh")
                for f in sorted(os.listdir(folder)) if f.lower().endswith(".stl")}

    a, b = load(str(folder_a)), load(str(folder_b))
    problems, films, pairs = [], [], 0
    for na, ma in a.items():
        for nb, mb in b.items():
            if (ma.bounds[0] > mb.bounds[1]).any() or (mb.bounds[0] > ma.bounds[1]).any():
                continue
            pairs += 1
            try:
                common = trimesh.boolean.intersection([ma, mb], engine="manifold")
                vol = float(common.volume) if (not common.is_empty and len(common.faces)) else 0.0
            except Exception as exc:
                problems.append(f"{na} x {nb}: test failed ({exc})")
                continue
            if vol <= floor:
                continue
            if vol <= film * float(common.area) / 2:
                films.append(f"{na} x {nb}: {vol:.0f} mm3")
                continue
            problems.append(f"CLASH {na} x {nb}: {vol:.0f} mm3 overlap")
    print(f"{len(a)} parts against {len(b)}: {pairs} pairs near each other, {len(films)} close fits inside the mesh "
          f"tolerance, {len(problems)} clashes")
    for line in films:
        print("  close fit:", line)
    for line in problems:
        print("  PROBLEM:", line)
    return problems
