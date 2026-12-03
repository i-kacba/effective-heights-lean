"""Referee arithmetic: what the excluded box gives for the largest root Z, and the section-5 threshold.

Inputs (see REVIEW.md section 6):
* certified lower endpoints for hhat(A) (author's lattice_data.py interval certificate);
* Gauss reduction: Q(a, b) >= hhat(A) (a^2 - |ab| + b^2) >= (3/4) hhat(A) max(|a|, |b|)^2;
* a board in the class has a mark with max(|a|, |b|) >= 1729 (the box exclusion);
* refereed mark height bound hhat <= log H_L + 0.635 with H_L <= Z^2 (packet parameters
  are products of two roots).
Hence 2 log Z + 0.635 >= (3/4) hhat(A) 1729^2.
"""
from fractions import Fraction as F

from mpmath import mp, mpf, log

mp.dps = 40
LOWER = {68: F(278138313765277, 1228800000000000),
         181: F(5740883274014669, 6144000000000000),
         199: F(5797562459737153, 2048000000000000)}
PRIOR_Z_EXP = {68: 413, 181: 2453, 199: 4850}      # prior table, weakest case per class

for d, h in LOWER.items():
    floor = F(3, 4) * h * 1729**2
    logZ = (mpf(floor.numerator) / floor.denominator - mpf('0.635')) / 2
    q_threshold = h * 1729**2 / 200                 # 100 q <= hhat(A) 1729^2 / 2
    print(f"d={d}: hhat(A) >= {float(h):.8f}; outside mark height >= {float(floor):,.1f}; "
          f"log Z >= {mp.nstr(logZ, 10)}, Z > 10^{int(logZ / log(10)):,} "
          f"(prior table: 10^{PRIOR_Z_EXP[d]}); section-5 threshold q <= {float(q_threshold):,.1f}")
    # the half-sum version used in the report's section 5, for comparison
    assert F(1, 2) * h * 1729**2 < floor
