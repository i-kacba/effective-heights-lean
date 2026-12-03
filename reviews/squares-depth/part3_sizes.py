"""Exact LP and all-vector phase tests of the proposed zero-deficit profile."""
import csv
import gzip
from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path

PH = ((1,1,1), (-1,1,1), (1,1,-1), (-1,1,-1))
ROOT = Path(__file__).resolve().parents[2]


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def cross(x, y):
    a,b,c = x
    i,j,k = y
    return (b*k-c*j, c*i-a*k, a*j-b*i)


def bezout(a, b):
    x, y, u, v = 1, 0, 0, 1
    while b:
        k, a, b = a//b, b, a%b
        x, u = u, x-k*u
        y, v = v, y-k*v
    return a, x, y


def check(q):
    W = dot(q,q)
    C = [dot(q,s) for s in PH]
    zeros = [s for c,s in zip(C,PH) if c == 0]
    z = len(zeros)
    assert z <= 1 and all(c%2==0 for c in C)
    n = 2*W-2-z
    # h, kd and ks are multiplied by n; masses l are twice the scaled k.
    h = [n-2*(x*x-1) for x in q]
    l = [max(0,c*c-4) for c in C]
    kd, ks = 4-z, n-3*(2-z)
    # B is n times the Gram form. No numerical square roots in Hermite rows.
    B = [[(2*W if i==j else 0)-2*q[i]*q[j]-sum(s[i]*s[j] for s in zeros)
          for j in range(3)] for i in range(3)]
    assert sum(l) == 2*ks and sum(h) == 2*n+kd
    assert all(dot(row,q)==0 for row in B)
    assert sum(c*c*k for c,k in zip(C,l)) == 2*W*ks+4*sum(x*x*t for x,t in zip(q,h))
    assert 23*n <= 100*ks <= 100*n and kd >= 0
    assert all(kd <= u <= n and 3*u >= n-ks for u in h)
    for i,j in combinations(range(3),2):
        k = 3-i-j
        assert B[i][i] == h[i] and B[j][j] == h[j]
        assert 4*B[i][j] == -sum(s[i]*s[j]*m for s,m in zip(PH,l))
        assert abs(2*B[i][j]) <= h[i]+h[j]
        assert (h[i]+h[j])**2 >= 3*(q[k]*kd)**2
        for c,m in zip(C,l):
            if abs(c) <= 2:
                assert m == 0
            else:
                assert all(c*c*u >= kd+m for u in h)
                assert (c*(h[i]+h[j]))**2 >= 3*(q[k]*(kd+m))**2

    # w = q cross v bijects Z^3/Zq with q-perp in Z^3. If q.t=1, v=w cross t.
    a,b,c = q
    g, x, y = bezout(a,b)
    one, u, v = bezout(g,c)
    assert one == 1
    t = (u*x, u*y, v)
    assert dot(t,q)==1
    # Q_scaled >= (2-3/W) |w|^2. Beyond the sphere every RHS is smaller.
    cap = (kd+sum(l))*W//(2*W-3)
    r = isqrt(cap)
    # Choose the largest modulus to skip most points of the surrounding cube.
    i,j,k = sorted(range(3), key=q.__getitem__)
    d = gcd(q[j],q[k])
    step = q[k]//d
    inv = pow(q[j]//d,-1,step)
    violations = []
    equalities = []
    small = max(q) <= 10
    short_classes = set()
    for wi in range(0,r+1,d):
        limit = isqrt(cap-wi*wi)
        residue = (-q[i]*(wi//d)*inv)%step
        for wj in range(-limit+(residue+limit)%step,limit+1,step):
            if wi==0 and wj<=0:
                continue
            wk = -(wi*q[i]+wj*q[j])//q[k]
            mag = wi*wi+wj*wj+wk*wk
            if mag > cap:
                continue
            w = [0,0,0]
            w[i], w[j], w[k] = wi,wj,wk
            a,b,c = cross(w,t)
            nn = (a+b+c, -a+b+c, a+b-c, -a+b-c)
            val = 2*mag - sum(d*d for d,m in zip(nn,C) if m==0)
            if small and val <= kd+sum(l):
                short_classes.add(min(tuple(w),tuple(-a for a in w)))
            need = kd + sum(m for cc,dd,m in zip(C,nn,l) if cc and dd%cc==0)
            if val < need:
                violations.append((tuple(w),(a,b,c),val,need))
            if val == need:
                equalities.append((val,need))
    if small:
        # Direct representatives of Z^3/Zq. Subtract the nearest multiple
        # of q so the parallel component has squared length at most W/4.
        bound = 1+isqrt(W//4+(kd+sum(l))//(2*W-3)+2)
        cube = set()
        for vec in product(range(-bound,bound+1),repeat=3):
            value = sum(a*dot(row,vec) for a,row in zip(vec,B))
            if 0 < value <= kd+sum(l):
                w = cross(q,vec)
                cube.add(min(w,tuple(-a for a in w)))
                need = kd+sum(m for s,cc,m in zip(PH,C,l) if cc and dot(s,vec)%cc==0)
                assert value >= need
        assert cube == short_classes
    return violations,equalities,kd


def main():
    infile = ROOT/"squares/profiles/residual-74.csv.gz"
    counts = Counter()
    with gzip.open(infile,"rt") as source:
        for row in csv.DictReader(source):
            q = tuple(int(row[x]) for x in ("left","middle","right"))
            if not all(q):
                continue
            bad,equal,kd = check(q)
            counts["LP passes"] += 1
            counts["full lattice passes"] += not bad
            counts["lattice floor tight"] += any(v == kd for v,_ in equal)
            counts["positive-phase lattice row tight"] += any(v > kd for v,_ in equal)
            counts["words with a unit coefficient"] += 1 in q
            if q in ((2,3,5),(2,5,3)) or (bad and counts["LP passes"]-counts["full lattice passes"]<=5):
                print(q,"violations",bad[:2],"number tight",len(equal),flush=True)
    print(dict(counts))
    assert counts["LP passes"] == counts["full lattice passes"] == 14560
    assert counts["lattice floor tight"] == 188
    assert counts["positive-phase lattice row tight"] == 0
    assert counts["words with a unit coefficient"] == 832


if __name__ == "__main__":
    main()
