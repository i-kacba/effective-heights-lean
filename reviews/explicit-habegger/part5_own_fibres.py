"""Referee's own elimination for identity-target Delta = 4 fibres (PART5 section 4), in point coordinates.

For a board of nine integer labels v_i, a point of the rank-two chart gives points U, V on y^2 = x^3 + 1 (scaled model)
with marks P_i = [v_i](U, V) affine and not flexes.  Unknowns: one affine point (x_k, y_k) per label class up to sign
(the mark with label -v is (x, -y)).  Necessary equations:
  * the curve equation for every class;
  * the six packet equations y_a y_b + y_a y_c + y_b y_c + 1 = 0 (scaled geometry dictionary);
  * for every relation u + v + w = 0 among signed labels: collinearity det[x y 1] = 0 of the three points, or, for
    u = v, the tangent at P_u passing through P_w;
  * open conditions x_k != 0 (no flex) by a Rabinowitsch variable.
On the rank-two chart P_u != +-P_v for distinct classes (a coincidence would be a nonzero integer relation between U
and V), so the ideal is saturated by every coincidence ideal (x_u - x_v, y_u -+ y_v).  These saturations are exact
standard-basis operations; an empty result over Q proves that the chart fibre is empty over the algebraic closure.
No torus chart, symmetric-function relation or code of torus_fibres.py / fibre_plane.py is used.
Run: python part5_own_fibres.py LOCAL4 ROW [ROW ...] [--prime p]   (SINGULAR env var; prime 0 = characteristic zero)
"""
import argparse
import os
import subprocess
from ast import literal_eval
from itertools import combinations, combinations_with_replacement

SING = os.environ.get("SINGULAR", "Singular")
PACKETS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8))


def boards(path):
    out = []
    for line in open(path):
        if line.startswith("("):
            out.append(literal_eval(line))
        if line.startswith("delta 4 "):
            break
    assert len(out) == 283, len(out)
    return out


def system(board, packets=True):
    reps = []
    for v in board:
        if v not in reps and (-v[0], -v[1]) not in reps:
            reps.append(v)
    signed = {}
    for k, v in enumerate(reps):
        signed[v] = (k, 1)
        signed[(-v[0], -v[1])] = (k, -1)
    def pt(v):
        k, s = signed[v]
        return f"x{k}", (f"y{k}" if s > 0 else f"(-y{k})")
    eqs = [f"y{k}^2-x{k}^3-1" for k in range(len(reps))]
    for a, b, c in PACKETS if packets else ():
        ya, yb, yc = (pt(board[i])[1] for i in (a, b, c))
        eqs.append(f"{ya}*{yb}+{ya}*{yc}+{yb}*{yc}+1")
    rels = 0
    for u, v in combinations_with_replacement(sorted(signed), 2):
        w = (-u[0] - v[0], -u[1] - v[1])
        if w not in signed or w < v:          # each unordered triple once (u <= v <= w)
            continue
        (xu, yu), (xv, yv), (xw, yw) = pt(u), pt(v), pt(w)
        if u == v == w:
            continue
        if u == v:
            eqs.append(f"2*{yu}*({yw}-{yu})-3*{xu}^2*({xw}-{xu})")
        elif v == w:
            eqs.append(f"2*{yv}*({yu}-{yv})-3*{xv}^2*({xu}-{xv})")
        else:
            eqs.append(f"{xu}*({yv}-{yw})+{xv}*({yw}-{yu})+{xw}*({yu}-{yv})")
        rels += 1
    sats = []
    for i, j in combinations(range(len(reps)), 2):
        sats.append(f"x{i}-x{j},y{i}-y{j}")
        sats.append(f"x{i}-x{j},y{i}+y{j}")
    return reps, eqs, sats, rels


def run(board, prime, packets=True, modular=False):
    reps, eqs, sats, rels = system(board, packets)
    n = len(reps)
    names = [f"x{k}" for k in range(n)] + [f"y{k}" for k in range(n)] + ["RINV"]
    variables = ",".join(names)
    flex = "*".join(f"x{k}" for k in range(n))
    sat_lines = "\n".join(f"I = sat(I, ideal({s}))[1];" for s in sats)
    if modular:
        # exact for homogeneous input (modstd.lib: exactness 1 verifies the result; homogeneous => standard basis of I)
        first = f"""LIB "modstd.lib";
LIB "resources.lib";
setcores(2);
ring H = 0,({variables},HOM),dp;
ideal IH = homog(ideal({",".join(eqs)}, RINV*{flex}-1), HOM);
IH = modStd(IH, 1);
ring R = 0,({variables}),dp;
option(redSB);
map dehom = H,{variables},1;
ideal I = std(dehom(IH));"""
    else:
        first = f"""ring R = {prime},({variables}),dp;
option(redSB);
ideal I = {",".join(eqs)}, RINV*{flex}-1;
I = std(I);"""
    script = f"""LIB "elim.lib";
{first}
print("BEFORE " + string(dim(I)));
{sat_lines}
I = std(I);
print("DIM " + string(dim(I)));
quit;
"""
    out = subprocess.run([SING, "-q"], input=script, capture_output=True, text=True).stdout
    dims = [l for l in out.splitlines() if l.startswith(("BEFORE", "DIM"))]
    return n, rels, dims, out


def control(board, p=1000003, trials=20):
    """Evaluate the curve and chord equations at genuine points [v](U, V) for random U, V on y^2 = x^3 + 1 mod p.
    All must vanish if the sign and tangent conventions are right; the packet equations must not."""
    import random
    rng = random.Random(7)
    def add(P, Q):
        if P is None: return Q
        if Q is None: return P
        if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
        l = (3*P[0]*P[0]*pow(2*P[1], -1, p) if P == Q else (Q[1] - P[1])*pow(Q[0] - P[0], -1, p)) % p
        x = (l*l - P[0] - Q[0]) % p
        return x, (l*(P[0] - x) - P[1]) % p
    def mul(n, P):
        R, Q = None, (P if n >= 0 else (P[0], -P[1] % p))
        for _ in range(abs(n)):
            R = add(R, Q)
        return R
    def rand_point():
        while True:
            x = rng.randrange(p)
            t = (x**3 + 1) % p
            if pow(t, (p - 1)//2, p) == 1:
                y = pow(t, (p + 1)//4, p) if p % 4 == 3 else next(y for y in range(p) if y*y % p == t)
                return x, y
    reps, eqs, sats, rels = system(board)
    n = len(reps)
    chord = eqs[n + 6:]
    packet = eqs[n:n + 6]
    bad, packets_vanish = 0, 0
    for _ in range(trials):
        U, V = rand_point(), rand_point()
        env = {}
        for k, (a, b) in enumerate(reps):
            P = add(mul(a, U), mul(b, V))
            env[f"x{k}"], env[f"y{k}"] = P
        ev = lambda e: eval(e.replace("^", "**"), {}, env) % p
        bad += sum(ev(e) != 0 for e in eqs[:n] + chord)
        packets_vanish += all(ev(e) == 0 for e in packet)
    return n, len(chord), bad, packets_vanish, trials


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("local4")
    ap.add_argument("rows", nargs="+", type=int)
    ap.add_argument("--prime", type=int, default=0)
    ap.add_argument("--control", action="store_true",
                    help="evaluate the equations at genuine group-law points mod p instead of eliminating")
    ap.add_argument("--modstd", action="store_true",
                    help="characteristic zero via homogenisation and modStd(., 1), exact for homogeneous input")
    args = ap.parse_args()
    bs = boards(args.local4)
    for r in args.rows:
        if args.control:
            n, nc, bad, pv, tr = control(bs[r])
            print(f"row {r}: control at {tr} random (U, V) mod 1000003: curve and {nc} chord equations fail {bad} "
                  f"times (expect 0); all six packets vanish in {pv} trials (expect 0)", flush=True)
            continue
        n, rels, dims, out = run(bs[r], args.prime, modular=args.modstd)
        how = "0 (homogenised modStd, exact)" if args.modstd else args.prime
        print(f"row {r} {bs[r]}: {n} classes, {rels} chord relations, char {how}:",
              " ".join(dims) if dims else "no result: " + out[-300:], "(DIM -1 = empty rank-two chart)", flush=True)


if __name__ == "__main__":
    main()
