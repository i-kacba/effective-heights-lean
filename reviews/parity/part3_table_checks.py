"""Referee checks of exotic/parity/cube-class-table.csv that need no PARI.

1. Independent enumeration of signed sixth-power-free classes 0 < |d| <= 1000.
2. Torsion order from the classical description of y^2 = x^3 + k (k = 16d):
   order 6 if k is a sixth power, 3 if k is a square or k = -432 u^6, 2 if k is a cube, else 1.
3. Internal consistency: status vs rank, N(d) = floor((h0 - 3/5) / 4.60518), minimum h0 and Z.
4. The rank-zero classes with a positive-abscissa torsion point (only d = 4 and d = -27).
"""

import csv
import math
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
rows = list(csv.DictReader(open(ROOT / "exotic/parity/cube-class-table.csv")))


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_power(k, e):
    """k (nonzero integer) is an e-th power of an integer (sign allowed for odd e)."""
    if k < 0 and e % 2 == 0:
        return False
    r = round(abs(k) ** (1 / e))
    return any((s * c) ** e == k for c in (r - 1, r, r + 1) for s in (1, -1))


expected = sorted(s * m for m in range(1, 1001) if all(v < 6 for v in factor(m).values()) for s in (1, -1))
table_d = sorted(int(r["d"]) for r in rows)
print(f"1. independent enumeration: {len(expected)} classes; table rows {len(rows)}; identical sets: {expected == table_d}")

bad = []
for r in rows:
    k = 16 * int(r["d"])
    if is_power(k, 6):
        t = 6
    elif is_power(k, 2) or (k % 432 == 0 and k < 0 and is_power(-k // 432, 6)):
        t = 3
    elif is_power(k, 3):
        t = 2
    else:
        t = 1
    if str(t) != r["torsion_order"]:
        bad.append((r["d"], t, r["torsion_order"]))
print(f"2. torsion order vs classical formula: {len(bad)} disagreements {bad[:5]}")

status_bad = []
for r in rows:
    rk = int(r["rank"])
    st = r["status"]
    if (rk <= 1) != (st == "excluded_by_rank_floor_Prior"):
        status_bad.append(r["d"])
    if st.startswith("bounded"):
        h0 = Q(int(r["h0"]))
        N = (h0 - Q(3, 5)) // Q(460518, 100000)
        if str(N) != r["Z_gt_10_pow"]:
            status_bad.append((r["d"], "N", N, r["Z_gt_10_pow"]))
        # the bound itself: Z <= 10^N implies 2 log Z + log(36)/6 <= h0
        assert 2 * int(N) * math.log(10) + math.log(36) / 6 < int(r["h0"])
print(f"3. status/rank and N(d) consistency failures: {status_bad}")
b = [r for r in rows if r["status"].startswith("bounded")]
from collections import Counter
print("   ranks of bounded rows:", Counter(r["rank"] for r in b), "; rank<=1 rows:", sum(int(r["rank"]) <= 1 for r in rows))
print("   rank counts:", Counter(r["rank"] for r in rows))
hmin = min(int(r["h0"]) for r in b)
print(f"   minimum h0 = {hmin} in classes {[r['d'] for r in b if int(r['h0']) == hmin]}; "
      f"Z > exp((h0 - log(36)/6)/2) = {math.exp((hmin - math.log(36) / 6) / 2):.4e}; "
      f"2 log(6.5e6) + log(36)/6 = {2 * math.log(6.5e6) + math.log(36) / 6:.4f}")
print("   index bounds (max):", max(int(r["index_bound"]) for r in b if r["index_bound"]),
      "; h0 distribution:", sorted(Counter(int(r["h0"]) for r in b).items()))
print("   rows with survivors != 0:", [r["d"] for r in rows if r["survivors"] not in ("0", "")])

pos_tors = [r for r in rows if int(r["d"]) in (4, -27)]
print("4. classes with positive-abscissa torsion:", [(r["d"], r["rank"], r["torsion_order"]) for r in pos_tors])
