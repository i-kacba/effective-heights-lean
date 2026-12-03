"""Independent check of the intersection formula (1) of classical/explicit-habegger by counting points.

For K a set of 4-i frozen coordinates and Psi an i x 9 matrix over Z[omega], formula (1) and
multilinearity give, for the fibre Y_K of V over a general point of E_0^K,

    deg(Psi restricted to Y_K : Y_K -> E_0^i) = 3^5 * sum_{|J|=i, J disjoint from K, J u K cotree} |det Psi_{.,J}|^2 .

Indeed L_Psi^i . prod_{k in K} D_k . [V] = i! * deg(Psi|Y_K) and M^(4-i) = (4-i)! sum_K prod_K D_k.
Here deg(Psi|Y_K) is computed directly: the number of points of Y_K with Psi(P) = Q for a random
Q in E_0^i(F_p), as the vector-space dimension of a zero-dimensional ideal over F_p, p = 1000003.

Model (geometry report, section 2): cells k = 3a+b of the mark array, Cayley values r = (y+4)/(y-4) on
E_0: y^2 = x^3 + 16, row and column products of r equal to 1, and V = the full cube-root (Kummer) cover
x^3 = 64 r/(r-1)^2 of that 4-dimensional torus.  The torus is parametrised by p1..p4 = r_0, r_1, r_3, r_4.
No differential forms or deck characters are used.

Run: python fibre_degrees.py   (needs Singular on PATH or SINGULAR=/path/to/Singular)
"""
import os
import random
import subprocess
from itertools import combinations

P = 1000003
SING = os.environ.get("SINGULAR", "Singular")
random.seed(20261203)

# r_k as monomial ratio (numerator, denominator) in p1..p4
MONO = {
    0: ("p1", "1"), 1: ("p2", "1"), 2: ("1", "p1*p2"),
    3: ("p3", "1"), 4: ("p4", "1"), 5: ("1", "p3*p4"),
    6: ("1", "p1*p3"), 7: ("1", "p2*p4"), 8: ("p1*p2*p3*p4", "1"),
}
EDGES = [(a, 3 + b) for a in range(3) for b in range(3)]


def spanning_tree(edges):
    parent = list(range(6))

    def find(u):
        while parent[u] != u:
            u = parent[u]
        return u
    for k in edges:
        u, v = map(find, EDGES[k])
        if u == v:
            return False
        parent[u] = v
    return len(edges) == 5


COTREES = [set(B) for B in combinations(range(9), 4) if spanning_tree(set(range(9)) - set(B))]
assert len(COTREES) == 81

# Eisenstein integers as pairs (a,b) = a + b*omega
def emul(z, w):
    a, b = z; c, d = w
    return (a*c - b*d, a*d + b*c - b*d)

def enorm(z):
    a, b = z
    return a*a - a*b + b*b

def edet(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    tot = (0, 0)
    for j in range(n):
        sub = [row[:j] + row[j+1:] for row in m[1:]]
        t = emul(m[0][j], edet(sub))
        tot = (tot[0] + (t[0] if j % 2 == 0 else -t[0]), tot[1] + (t[1] if j % 2 == 0 else -t[1]))
    return tot

def predicted(psi, K):
    i = len(psi)
    tot = 0
    for J in combinations([k for k in range(9) if k not in K], i):
        if set(J) | set(K) in COTREES:
            tot += enorm(edet([[row[j] for j in J] for row in psi]))
    return 3**5 * tot

# cube root of unity in F_p
g = 2
while pow(g, (P - 1)//3, P) == 1:
    g += 1
ZETA = pow(g, (P - 1)//3, P)

def random_point():
    while True:
        x = random.randrange(1, P)
        t = (x**3 + 16) % P
        if pow(t, (P - 1)//2, P) == 1:
            # Tonelli-Shanks is unnecessary: p = 3 mod 4?  1000003 = 3 mod 4
            y = pow(t, (P + 1)//4, P)
            assert y*y % P == t
            return x, y

assert P % 4 == 3

# multiplication by a unit or by 2*unit or (1-omega)*unit, as coordinate maps / extra equations
UNITS = {(1, 0): (0, 1), (-1, 0): (0, -1), (0, 1): (1, 1), (0, -1): (1, -1), (-1, -1): (2, 1), (1, 1): (2, -1)}
# unit u -> (power of zeta on x, sign on y):  omega -> (zeta x, y); omega^2 = -1-omega -> (zeta^2 x, y)

def build(psi, K, Q):
    """Singular script computing vdim of {P in Y_K : Psi(P) = Q}."""
    support = sorted({k for row in psi for k, z in enumerate(row) if z != (0, 0)})
    assert not set(support) & set(K)
    vars_ = ["p1", "p2", "p3", "p4"]
    eqs, sats = [], ["p1*p2*p3*p4"]
    # frozen coordinates: r_k = c_k
    for k in K:
        c = random.randrange(2, P - 1)
        n, d = MONO[k]
        eqs.append(f"({n}) - {c}*({d})")
    for k in support:
        vars_ += [f"x{k}", f"y{k}"]
        n, d = MONO[k]
        eqs.append(f"y{k}*(({n})-({d})) - 4*(({n})+({d}))")
        eqs.append(f"x{k}^3 - y{k}^2 + 16")
        sats.append(f"(({n})-({d}))")
    counter = [0]

    def newpoint():
        counter[0] += 1
        j = counter[0]
        vars_.extend([f"u{j}", f"v{j}", f"l{j}"])
        return f"u{j}", f"v{j}", f"l{j}"

    def scaled(k, z):
        """Return coordinates (as strings) of [z]P_k, adding equations if z is not a unit."""
        x, y = f"x{k}", f"y{k}"
        unitpart = None
        if z in [(1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1)]:
            unitpart, base = z, (x, y)
        elif z in [(2, 0), (-2, 0), (0, 2), (0, -2), (-2, -2), (2, 2)]:
            unitpart = (z[0]//2, z[1]//2)
            X, Y, l = newpoint()             # doubling
            eqs.append(f"2*{y}*{l} - 3*{x}^2")
            eqs.append(f"{X} - {l}^2 + 2*{x}")
            eqs.append(f"{Y} - {l}*({x}-{X}) + {y}")
            sats.append(y)
            base = (X, Y)
        else:
            raise ValueError(z)
        e, s = UNITS[unitpart]
        return (f"{pow(ZETA, e, P)}*{base[0]}", f"{s}*{base[1]}")

    def addto(A, B, final=None):
        """C = A + B (chord), A, B with distinct abscissae; if final=(xq,yq) impose C = Q."""
        if final is None:
            X, Y, l = newpoint()
        else:
            X, Y = str(final[0]), str(final[1])
            vars_.append(f"m{counter[0]}_{len(eqs)}")
            l = vars_[-1]
        eqs.append(f"{l}*(({B[0]})-({A[0]})) - (({B[1]})-({A[1]}))")
        eqs.append(f"({X}) - {l}^2 + ({A[0]}) + ({B[0]})")
        eqs.append(f"({Y}) - {l}*(({A[0]})-({X})) + ({A[1]})")
        sats.append(f"(({B[0]})-({A[0]}))")
        return (X, Y)

    for row, q in zip(psi, Q):
        terms = [scaled(k, z) for k, z in enumerate(row) if z != (0, 0)]
        if len(terms) == 1:
            eqs.append(f"({terms[0][0]}) - {q[0]}")
            eqs.append(f"({terms[0][1]}) - {q[1]}")
            continue
        acc = terms[0]
        for t in terms[1:-1]:
            acc = addto(acc, t)
        addto(acc, terms[-1], final=q)
    lines = [f"ring R = {P},({','.join(vars_)}),dp;", "option(redSB);",
             "ideal I = " + ",\n  ".join(eqs) + ";"]
    for s in sats:
        lines.append(f"I = sat(I, {s});")
    lines += ["I = std(I);", 'print("DIM " + string(dim(I)) + " VDIM " + string(vdim(I)));', "quit;"]
    return 'LIB "elim.lib";\n' + "\n".join(lines) + "\n", len(support)


def run(psi, K):
    Q = [random_point() for _ in psi]
    script, ninc = build(psi, K, Q)
    out = subprocess.run([SING, "-q"], input=script, capture_output=True, text=True, timeout=1800).stdout
    line = [l for l in out.splitlines() if l.startswith("DIM")]
    if not line:
        raise RuntimeError(out[-2000:])
    dim, vdim = int(line[0].split()[1]), int(line[0].split()[3])
    if dim == -1:          # empty fibre over a general point: non-dominant
        return 0
    assert dim == 0, out
    return 3**(9 - len(K) - ninc) * vdim


one, om, om2, m1 = (1, 0), (0, 1), (-1, -1), (-1, 0)
Z = (0, 0)
def row(**kw):
    r = [Z]*9
    for k, z in kw.items():
        r[int(k[1:])] = z
    return r

cases = [
    # i = 1: three frozen coordinates, one mixed row (no cross terms between cotree completions)
    ("i=1 coordinate", [row(c8=one)], [0, 1, 3]),
    ("i=1 two units", [row(c8=one, c5=one)], [0, 1, 3]),
    ("i=1 1 and omega", [row(c8=one, c5=om)], [0, 1, 3]),
    ("i=1 1 and -1", [row(c8=one, c5=m1)], [0, 1, 3]),
    ("i=1 three terms", [row(c8=one, c5=om, c2=om2)], [0, 1, 3]),
    ("i=1 with a factor 2", [row(c8=(2, 0), c5=one)], [0, 1, 3]),
    ("i=1 non-cotree partner", [row(c8=one, c6=one)], [0, 1, 3]),
    # i = 2: two frozen coordinates, two mixed rows
    ("i=2 coordinates", [row(c5=one), row(c8=one)], [0, 4]),
    ("i=2 mixed", [row(c5=one, c7=om), row(c8=one, c2=m1)], [0, 4]),
    ("i=2 mixed b", [row(c2=one, c6=one), row(c5=om, c7=one)], [1, 3]),
    # i = 3: one frozen coordinate
    ("i=3 mixed", [row(c1=one, c5=om), row(c3=one), row(c8=one, c6=m1)], [0]),
    # i = 4: no frozen coordinate, four rows
    ("i=4 mixed", [row(c0=one, c4=om), row(c1=one), row(c3=one, c8=m1), row(c2=one)], []),
    ("i=4 mixed b", [row(c0=one, c8=one), row(c4=om, c2=one), row(c6=one), row(c5=one)], []),
]

def main():
    ok = True
    for name, psi, K in cases:
        pred = predicted(psi, K)
        got = run(psi, K)
        flag = "ok" if pred == got else "MISMATCH"
        ok &= pred == got
        print(f"{name:26s} K={K}  degree by point count = {got:6d}   formula (1) = {pred:6d}   {flag}", flush=True)
    # degree 472392: M^4 = 4! * sum over all 126 coordinate 4-sets of the projection degree,
    # each projection degree computed by the same point count (generic fibre size)
    total, dominant = 0, 0
    for B in combinations(range(9), 4):
        psi = [[one if j == k else Z for j in range(9)] for k in B]
        d = run(psi, [])
        assert d == (3**5 if set(B) in COTREES else 0), (B, d)
        dominant += d > 0
        total += 24 * d
    print(f"coordinate 4-projections: {dominant} dominant, each of degree 243 by point count; "
          f"M^4 . [V] = 24 * sum = {total}")
    assert total == 472392
    print("ALL OK" if ok else "SOME MISMATCH")

if __name__ == "__main__":
    main()
