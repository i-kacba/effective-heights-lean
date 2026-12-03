"""Referee checks of exotic/parity/cube-class-table-3000.csv that need no PARI.

1. Independent enumeration of signed sixth-power-free classes 0 < |d| <= 3000.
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
rows = list(csv.DictReader(open(ROOT / "exotic/parity/cube-class-table-3000.csv")))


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


expected = sorted(s * m for m in range(1, 3001) if all(v < 6 for v in factor(m).values()) for s in (1, -1))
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
    expected = {0: {"excluded_rank_zero_torsion"},
                1: {"excluded_rank_one_index74", "excluded_rank_one_classification_Prior"}}.get(
        rk, {"bounded", "bounded_Part3_replay", "bounded_Part2_refereed"})
    if st not in expected:
        status_bad.append((r["d"], rk, st))
    if st.startswith("bounded"):
        h0 = Q(int(r["h0"]))
        N = (h0 - Q(3, 5)) // Q(460518, 100000)
        if str(N) != r["Z_gt_10_pow"]:
            status_bad.append((r["d"], "N", N, r["Z_gt_10_pow"]))
        # the bound itself: Z <= 10^N implies 2 log Z + log(36)/6 <= h0
        assert 2 * int(N) * math.log(10) + math.log(36) / 6 < int(r["h0"])
print(f"3. status/rank and N(d) consistency failures: {status_bad}")
b = [r for r in rows if r["h0"]]
from collections import Counter
print("   ranks of bounded rows:", Counter(r["rank"] for r in b), "; rank<=1 rows:", sum(int(r["rank"]) <= 1 for r in rows))
print("   statuses:", Counter(r["status"] for r in rows))
hb = [r for r in b if int(r["rank"]) >= 2]
hmin2 = min(int(r["h0"]) for r in hb)
print(f"   rank >= 2: minimum h0 = {hmin2} in {sum(int(r['h0']) == hmin2 for r in hb)} rows; "
      f"Z > exp((h0 - log(36)/6)/2) = {math.exp((hmin2 - math.log(36) / 6) / 2):.4e}; "
      f"2 log(5e13) + log(36)/6 = {2 * math.log(5e13) + math.log(36) / 6:.4f}")
r1 = [r for r in rows if r["status"] == "excluded_rank_one_index74"]
print("   rank-one index74 rows: minimum finite h0 =", min(int(r["h0"]) for r in r1),
      "; all with index bound < 53:", all(int(r["index_bound"]) < 53 for r in r1),
      "; max index bound:", max(int(r["index_bound"]) for r in r1))
print("   3001 is prime:", all(3001 % q for q in range(2, 55)))
small = sorted((int(r["d"]) for r in rows if abs(int(r["d"])) < 23), key=lambda d: (abs(d), d))
print("   |d| < 23:", [(d, t[str(d)]["rank"], t[str(d)]["status"]) for d in small] if False else "")
for d in small:
    rr = next(r for r in rows if int(r["d"]) == d)
    print(f"     d={d:4d} rank={rr['rank']} torsion={rr['torsion_order']} status={rr['status']} input={rr['all_height_input']}")
print("   smallest |d| of rank >= 2:", sorted((int(r["d"]) for r in rows if int(r["rank"]) >= 2), key=abs)[:3])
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
