"""Referee estimate of the size of the remaining search (coupled-packets, section 6).

For each Delta, count sets of NINE pairwise distinct unoriented labels in Z^2
(= nine marks with no equal or opposite pair, the generic case once Delta >= 4)
such that: all pairwise |det| <= Delta, some pair has |det| = Delta, and the
nine labels generate Z^2.  Counting is done in the GL2(Z) normal frames
v1 = (g,0), v2 = (beta, Delta/g), 0 <= beta < Delta/g, with the frame pair
required in the set; a GL2(Z)-orbit is therefore counted between 1 and 72
times (once per oriented maximal pair, divided by stabilisers), so the printed
numbers are within a factor 72 of the number of orbits.

No word bound is imposed: by the lattice estimate of section 6 every local word
has sup-norm <= Delta anyway, so in the sector h/mu < 97 the words give no
further pruning. Each nine-label set carries 9! * 2^9 / (72 * 2) = 1,290,240
labelled boards up to grid symmetry and the global sign, before any geometric
screen.

Usage: python3 -B count_growth.py MAX_DELTA
"""
import sys
from math import gcd


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def unoriented(v):
    return v if (v[0] > 0 or (v[0] == 0 and v[1] > 0)) else (-v[0], -v[1])


def frames(delta):
    for g in range(1, delta + 1):
        if delta % g == 0:
            gamma = delta // g
            for beta in range(gamma):
                yield (g, 0), (beta, gamma)


def count_frame(v1, v2, delta, k=9):
    g, gamma, beta = v1[0], v2[1], v2[0]
    vecs = set()
    for y in range(-gamma, gamma + 1):
        lo = -(-(beta * y - delta) // gamma)
        hi = (beta * y + delta) // gamma
        for x in range(lo, hi + 1):
            v = (x, y)
            if v != (0, 0):
                vecs.add(unoriented(v))
    vecs.discard(unoriented(v1))
    vecs.discard(unoriented(v2))
    vecs = sorted(vecs)
    n = len(vecs)
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and abs(det(vecs[i], vecs[j])) <= delta:
                adj[i] |= 1 << j
    base_g = delta  # gcd of minors of the frame pair alone
    total = 0
    need = k - 2

    def rec(start_mask, chosen, gcur):
        nonlocal total
        if len(chosen) == need:
            if gcur == 1:
                total += 1
            return
        m = start_mask
        while m:
            if bin(m).count("1") < need - len(chosen):
                return
            i = (m & -m).bit_length() - 1
            m &= m - 1
            v = vecs[i]
            g2 = gcur
            g2 = gcd(g2, det(v1, v), det(v2, v))
            for c in chosen:
                if g2 == 1:
                    break
                g2 = gcd(g2, det(vecs[c], v))
            rec(m & adj[i], chosen + [i], g2)

    rec((1 << n) - 1, [], base_g)
    return n, total


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for delta in range(1, top + 1):
        tot = 0
        sizes = []
        for v1, v2 in frames(delta):
            n, c = count_frame(v1, v2, delta)
            sizes.append(n)
            tot += c
        print(f"Delta={delta:3d} frames={len(sizes):3d} candidates/frame<= {max(sizes)+2:3d} "
              f"nine-label sets (frame-counted) = {tot}", flush=True)


if __name__ == "__main__":
    main()
