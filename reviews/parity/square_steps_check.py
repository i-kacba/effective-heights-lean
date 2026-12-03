"""Referee check of REPORT section 3: dyadic step residues by direct enumeration of actual
positive steps (independent of the author's 2-adic case analysis).

For positive integer T, sf(T) is its squarefree part; sf(T) mod 8 is computed from the
factorisation-free rule: odd squares are 1 mod 8, so sf(T) = 2^(v mod 2) * oddpart(T) mod 8.
The rule is checked against a true squarefree-part computation for T <= 20000.
"""

from collections import Counter
from math import isqrt


def sqfree_part(t):
    r, k = 1, 2
    while k * k <= t:
        while t % (k * k) == 0:
            t //= k * k
        k += 1
    return t


def res8(t):
    v = (t & -t).bit_length() - 1
    return ((t >> v) << (v % 2)) % 8


assert all(sqfree_part(t) % 8 == res8(t) for t in range(1, 20001))

tuples = set()
for S in range(16, 8193, 8):
    for D in range(8, S, 8):
        if S == 2 * D:
            continue
        tuples.add((res8(D), res8(S), res8(S - D), res8(S + D)))
sign = lambda r: "+" if r in (1, 2, 3) else "-"
signs = Counter("".join(map(sign, t)) for t in tuples)
print(f"0 < D < S <= 8192, D, S in 8Z, S != 2D: {len(tuples)} four-step residue tuples, "
      f"{len({t[:2] for t in tuples})} axis pairs, {len(signs)} sign patterns")
print(dict(sorted(signs.items())))
print("example D = 16, S = 272:", (res8(16), res8(272), res8(256), res8(288)))
print("example D = 16*65, S = 16*226: squarefree parts",
      [sqfree_part(t) for t in (16 * 65, 16 * 226, 16 * 161, 16 * 291)])
