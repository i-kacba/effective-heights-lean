"""Count the committed LP rows and check SDP candidates in complete binary ellipses.

Run from the repository root. The SDP option needs the solver dependencies of
the original model and reuses its constraint builder and candidate generator.
"""
import argparse
import csv
import gzip
from math import ceil, floor, sqrt
from multiprocessing import Pool
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "squares/depth"))
TOL = 1e-6


def rows(name):
    with gzip.open(ROOT / "squares" / name, "rt") as source:
        yield from csv.DictReader(source)


def profile(row):
    return tuple(int(row[x]) for x in ("left", "middle", "right"))


SIGNS = ((1, 1), (-1, 1), (1, -1), (-1, -1))


def phases(q):
    return [q[1] + i*q[0] + j*q[2] for i, j in SIGNS]


def short_vectors(q, sol, u, v):
    import numpy as np
    gram, k, kd = sol[:3]
    c = np.array(q, dtype=float)
    # Pin the zero eigenvector to c before comparing numerical representatives.
    J = np.eye(3) - np.outer(c, c) / (c @ c)
    G = J @ gram @ J
    basis = np.array([u, v], dtype=int)
    raw = basis @ gram @ basis.T
    bound = kd + 2*sum(k) + TOL
    ev = np.linalg.eigvalsh(raw)[0]
    radius = ceil(sqrt(bound/ev)) + 1 if ev > 0 else float("inf")
    # Binary Gauss reduction uses only integral changes of basis.
    for _ in range(100):
        B = basis @ G @ basis.T
        if B[1, 1] < B[0, 0]:
            basis = basis[::-1].copy()
            continue
        if B[0, 0] <= 0:
            raise ArithmeticError("nonpositive quotient")
        t = round(B[0, 1]/B[0, 0])
        if not t:
            break
        basis[1] -= t*basis[0]
    else:
        raise ArithmeticError("reduction")
    d, b, f = B[0, 0], B[0, 1], B[1, 1]
    h = f - b*b/d
    if h <= 0:
        raise ArithmeticError("singular quotient")
    C = phases(q)
    bad = []
    # d (x + by/d)^2 + h y^2, with one extra integer at each endpoint.
    for y in range(ceil(sqrt(bound/h))+1):
        half = sqrt(max(0, (bound - h*y*y)/d))
        centre = -b*y/d
        for x in range(floor(centre-half)-1, ceil(centre+half)+2):
            if y == 0 and x <= 0:
                continue
            value = d*(x + b*y/d)**2 + h*y*y
            if value > bound:
                continue
            a = tuple(map(int, x*basis[0] + y*basis[1]))
            rhs = kd
            for t, n, mass in zip(phases(a), C, k):
                if (t % n == 0) if n else (t == 0):
                    rhs += 2*mass
            if value < rhs - TOL:
                bad.append((value-rhs, a))
    bad.sort()
    return [a for _, a in bad], radius


def check(q):
    import numpy as np
    import phase_sdp as model
    model.violated = short_vectors
    _, verdict, info = model.decide(q)
    if info is None:
        return q, verdict, 0
    signs, sol, _, radius = info
    G, k, kd, r, sg = sol
    C = phases(q)
    checks = [
        max(abs(G @ q)), max(-np.linalg.eigvalsh(G)), -min(k), -kd,
        1.5-sg, sg-2, sum(k)-sg/2, .23-sum(k), 2+kd-np.trace(G),
        max(np.diag(G))-1, kd-min(np.diag(G)), (sg-2*sum(k))/6-min(np.diag(G)),
        -min(r), max(r)-(2-sg)/2,
    ]
    orientation = [(i, 1, j) for i, j in SIGNS]
    for index, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
        moment = sum(a[i]*a[j]*m for a, m in zip(orientation, k))
        checks.append(abs(2*G[i, j]+moment-signs[index]*r[index]))
    checks += [abs(m) for m, n in zip(k, C) if abs(n) <= 2]
    if max(checks) > TOL:
        return q, "residual", radius
    return q, verdict, radius


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lp", action="store_true")
    parser.add_argument("--sdp", choices=("sample", "reported"))
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    base = [profile(row) for row in rows("effective/single-axis-74.csv.gz") if not row["first_prime"]]
    residual = {profile(row) for row in rows("profiles/residual-74.csv.gz")}
    saved = list(rows("depth/phase-lp-74.csv.gz"))
    assert [profile(row) for row in saved] == base and len(set(base)) == len(base)
    assert residual.issubset(base)
    for row in saved:
        assert all(row[field] == "1" for field in ("old", "empty_phases", "height", "hermite"))
        assert sorted(map(abs, phases(profile(row)))) == [int(row[f"C{i}"]) for i in range(1, 5)]
    small = {q for q in base if min(map(abs, phases(q))) <= 2}
    tenth = set(base[::10])
    chosen = small | tenth
    print("LP, residual, SDP small, tenth, intersection, union:",
          len(saved), len(residual), len(small), len(tenth), len(small & tenth), len(chosen), flush=True)
    if args.lp:
        import phase_lp
        feasible = {q for q in base if phase_lp.feasible(q, 3) is not None}
        print("Re-solved strongest LP, baseline and residual:", len(feasible), len(feasible & residual), flush=True)
    if not args.sdp:
        return
    if args.sdp == "sample":
        chosen = {(0,5,1), (2,3,5), (2,5,3), (1,4,5), (69,71,70)}
    from collections import Counter
    tallies = Counter()
    count_cap = 0
    worst = (0, ())
    with Pool(args.workers) as pool:
        for q, verdict, rad in pool.imap_unordered(check, sorted(chosen), chunksize=4):
            tallies[verdict] += 1
            if verdict != "feasible":
                print(q, verdict, flush=True)
            count_cap += rad > 400
            worst = max(worst, (rad, q))
    print("SDP:", dict(tallies), "uncapped radii > 400:", count_cap, "maximum:", worst)


if __name__ == "__main__":
    main()
