"""Is a sculpted casting sound? Closed, in one piece, and nowhere too thin or holed.

    python tools/castcheck.py "05 timing case/v11/front cover.stl" ... [--thin 2.5]

From 200,000 spots on the surface it looks straight into the metal and measures how far the opposite face of that wall is. It lists the
thin places (grouped, with their position), thinnest first.
"""
import argparse
import pathlib

import numpy as np
import trimesh
import warp as wp


@wp.kernel
def _look(mesh: wp.uint64, p: wp.array(dtype=wp.vec3), n: wp.array(dtype=wp.vec3), out: wp.array(dtype=wp.float32)):
    i = wp.tid()
    q = wp.mesh_query_ray(mesh, p[i] - n[i] * 0.02, -n[i], 60.0)
    if q.result and wp.dot(wp.normalize(q.normal), n[i]) < -0.8:        # the other side of a wall, not the face round a corner
        out[i] = q.t + 0.02
    else:
        out[i] = 60.0


def check(path, thin=2.5, spots=200_000):
    m = trimesh.load(path)
    pieces = m.body_count
    print(f"{pathlib.Path(path).stem}: {'closed' if m.is_volume else 'OPEN'}, {pieces} piece{'s' if pieces > 1 else ''}, {len(m.faces)} triangles, {m.volume / 1000:.0f} cm3")
    p, f = trimesh.sample.sample_surface(m, spots, seed=1)
    wp.config.quiet = True
    mesh = wp.Mesh(points=wp.array(m.vertices.astype(np.float32), dtype=wp.vec3, device="cuda:0"), indices=wp.array(m.faces.astype(np.int32).ravel(), dtype=wp.int32, device="cuda:0"))
    out = wp.zeros(len(p), dtype=wp.float32, device="cuda:0")
    wp.launch(_look, dim=len(p), inputs=[mesh.id, wp.array(p.astype(np.float32), dtype=wp.vec3, device="cuda:0"), wp.array(m.face_normals[f].astype(np.float32), dtype=wp.vec3, device="cuda:0"), out], device="cuda:0")
    t = out.numpy()
    t_ = t[t < 59]
    print(f"   walls: 5 % of it thinner than {np.percentile(t_, 5):.1f}, 25 % {np.percentile(t_, 25):.1f}, half {np.percentile(t_, 50):.1f} mm")
    bad = np.nonzero(t < thin)[0]
    left, groups = set(bad.tolist()), []
    for i in bad[np.argsort(t[bad])]:
        if i in left:
            near = [j for j in left if np.linalg.norm(p[j] - p[i]) < 12.0]
            left -= set(near)
            groups.append((t[i], len(near), p[i]))
    for g in [g for g in groups if g[1] >= 4][:12]:
        print(f"   {g[0]:.1f} mm at X {g[2][0]:.0f}, Y {g[2][1]:.0f}, Z {g[2][2]:.0f}  ({g[1]} spots)")
    return m.is_volume and pieces == 1


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("stl", nargs="+")
    a.add_argument("--thin", type=float, default=2.5)
    a = a.parse_args()
    raise SystemExit(0 if all([check(s, a.thin) for s in a.stl]) else 1)
