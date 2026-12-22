"""Every fit check of the named new sections: inside each, and against the newest version of every other section, six at a time."""
import sys, io, contextlib, pathlib, time
from concurrent.futures import ProcessPoolExecutor, as_completed
E = pathlib.Path.cwd(); sys.path[:0] = [str(E / "tools"), str(E.parent)]
def job(a, b):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        if b is None:
            from partlib import export; _, p = export.check(E / a)
        else:
            import fits; p = fits.between(E / a, E / b)
    return a, b, [str(x) for x in p], buf.getvalue()
if __name__ == "__main__":
    import photocheck as pc; new = sys.argv[1:]; secs = {n.split("/")[0] for n in new}; t = time.time()
    rest = [f"{f.parent.name}/{f.name}" for f in pc.newest_folders([]) if f.parent.name not in secs]
    jobs = [(n, None) for n in new] + [(n, r) for n in new for r in rest] + [(new[i], new[j]) for i in range(len(new)) for j in range(i)]
    bad = 0
    with ProcessPoolExecutor(6) as ex:
        for f in as_completed([ex.submit(job, *j) for j in jobs]):
            a, b, p, out = f.result(); bad += len(p); print(f"{a:20s} {'inside itself' if b is None else 'x ' + b:28s} {len(p)} problems"); [print("     ", x[:170]) for x in p]
    print(len(jobs), "checks,", bad, "problems,", round(time.time() - t), "s")
