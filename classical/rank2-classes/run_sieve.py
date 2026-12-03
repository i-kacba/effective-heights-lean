"""Replay the class sieve and compare its modular output to a direct implementation."""
from collections import defaultdict
from pathlib import Path
import argparse
import subprocess

HERE = Path(__file__).resolve().parent
SEEDS = {
    68: ((-8, 1, 24, 1), (16, 1, 72, 1)),
    181: ((12, 1, 68, 1), (220, 9, 3572, 27)),
    199: ((249, 4, 3955, 8), (2041, 225, 211589, 3375)),
}


def prime64(n):
    """Deterministic Miller–Rabin for the seven bases below and n < 2**64."""
    assert n < 2**64
    if n < 2 or n % 2 == 0:
        return n == 2
    odd, twos = n - 1, 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, odd, n)
        if x == 1:
            continue
        for _ in range(twos):
            if x == n - 1:
                break
            x = x * x % n
        else:
            return False
    return True


def split_prime(d, start):
    for p in range(start | 3, start + 50000, 4):
        if prime64(p):
            root = pow(16*d, (p+1)//4, p)
            if root*root % p == 16*d:
                return p, root
    raise RuntimeError("no split prime")


def add(P, Q, p):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    u, v = Q
    if u == x and (y+v) % p == 0:
        return None
    if u == x:
        slope = 3*x*x * pow(2*y % p, -1, p) % p
    else:
        slope = (v-y) * pow((u-x) % p, -1, p) % p
    z = (slope*slope - x-u) % p
    return z, (slope*(x-z)-y) % p


def axis(seed, r, p):
    x, xd, y, yd = seed
    B = x*pow(xd, -1, p) % p, y*pow(yd, -1, p) % p
    out = {0: None}
    for i in range(1, r+1):
        P = add(out[i-1], B, p)
        out[i] = P
        out[-i] = None if P is None else (P[0], -P[1] % p)
    return out


def negate(label):
    return -label[0], -label[1]


def canonical(labels):
    t = tuple(sorted(labels))
    return min(t, tuple(sorted(map(negate, t))))


def direct(d, r, p, root):
    """Join the zero slot to each arm and test the opposite coset from scratch."""
    A, B = (axis(seed, r, p) for seed in SEEDS[d])
    groups = defaultdict(list)
    for i in range(-r, r+1):
        for j in range(-r, r+1):
            if i == j == 0:
                continue
            P = add(A[i], B[j], p)
            if P is None:
                value = 1
            else:
                y = P[1]
                if (y-root) % p == 0 or (y+root) % p == 0:
                    raise ValueError("flex in direct check")
                value = (y+root) * pow((y-root) % p, -1, p) % p
            groups[i % 72, j % 72].append(((i,j), value))
    result = set()
    for a, b in groups:
        admissible = (a % 3, b % 3) == (1, 2) if d == 68 else (a-b) % 3 == 1
        if not admissible:
            continue
        targets = defaultdict(list)
        for label, w in groups[-a % 72, -b % 72]:
            targets[w].append(label)
        for c, s in groups[0, 0]:
            for e, v in groups[a, b]:
                for f in targets.get(pow(s*v % p, -1, p), ()):
                    if e != negate(f):
                        result.add(canonical((c,e,f)))
    if d == 68:
        target = defaultdict(list)
        for label, w in groups[71,71]:
            target[w].append(label)
        for c, s in groups[0,70]:
            for e, v in groups[70,0]:
                for f in target.get(pow(s*v % p, -1, p), ()):
                    result.add(canonical((c,e,f)))
    return result


def sieve(d, r, p, root, q=0):
    proc = subprocess.run(
        [str(HERE/"sieve"), str(d), str(r), str(p), str(root), str(q)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    if proc.returncode:
        raise ValueError(proc.stderr.strip())
    triples = [tuple(zip(row[::2], row[1::2]))
               for row in (list(map(int, line.split())) for line in proc.stdout.splitlines())]
    print(proc.stderr.strip(), flush=True)
    return triples


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("d", type=int, choices=SEEDS)
    parser.add_argument("radius", type=int)
    parser.add_argument("--cross-check", action="store_true")
    args = parser.parse_args()
    d, r = args.d, args.radius
    if args.cross_check:
        for i in range(20):
            p, root = split_prime(d, 1_000_000 + i*2000)
            try:
                want = direct(d, r, p, root)
            except ValueError:
                continue
            if want:
                got = {canonical(t) for t in sieve(d, r, p, root)}
                assert got == want, (got - want, want - got)
                print(f"{len(want)} modular triples agree with direct implementation")
                break
        else:
            raise RuntimeError("no valid nonempty direct comparison")
    else:
        p, root = split_prime(d, 2**60+1000)
        q, _ = split_prime(d, 2**61+1000)
        for triple in sieve(d, r, p, root, q):
            print(triple)
