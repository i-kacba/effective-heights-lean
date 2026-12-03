# Referee report: the 29 two-support profiles and a sharper cusp census

Under review: [`squares/profiles/PART6.md`](../../squares/profiles/PART6.md) as committed on `main` at `ee157c8`, with its CSV
and `.out` files. This is a **bounded pass**, as the orchestrator asked when the work was wound down: proofs read in full,
recomputation where it fit, and everything not replayed listed in §4.

**State of the checks.** All runs finished or were stopped by their own time limits. Nothing is left running.

## Verdict

**No clear defect in what I checked.** One claim is reproduced only in part: three of the four new census exclusions rest on
the author's computation alone.

| Claim | Check | Verdict |
|---|---|---|
| 14,634 profiles at `2^11, 3^6` | the author's removed set equals the 29 removals of my own implementation (review 1) | ✓ exact, reproduced |
| 14,630 at `2^12, 3^7`; four further exclusions `(32,19,41)`, `(16,23,47)`, `(35,22,51)`, `(55,47,62)`, all of full support | my implementation at `2^12, 3^6` removes `(35,22,51)` and the same 29. The other three need the 3-adic test at `3^7`; my pattern computation there did not finish within 20 minutes | `(35,22,51)` reproduced; the other three **not replayed** |
| Are these all-height exclusions with complete proofs? | every census predicate is a necessary condition at every precision and height (review 1, safe statement 1, refereed). A removal is therefore an all-height exclusion once its finite computation is right | yes for `(35,22,51)` (refereed); for the other three, conditional on the author's computation (two internal implementations, not reproduced by me) |
| The two-support input stays at 103 | counted in all three author lists | ✓ |
| The table of the 29 (five rows spot-checked) | `(0,5,7)`, `(0,7,17)`, `(0,49,41)`, `(1,0,41)`, `(17,0,73)`: boundary expressions and type, `c`, the degree multiset (sum `(a²+b²−2)/4`; CM degrees `e, pe` for endpoints) and the smallest genus | ✓ all five |
| The norm-13 reciprocal quotient has rank exactly 2 over `Q(i)` | `P`, `Q` on the curve; `[2]P = (0, π)` and `[2]Q = (π, 2−10i)`; none of `P, Q, P+Q` is divisible by 2 (`ellisdivisible`) and `E(K)[2] = 0`, so rank ≥ 2. My full 2-Selmer computation gives dimension 2 ([`part5_selmer13.out`](part5_selmer13.out)), so rank ≤ 2 | ✓ **rank exactly 2, unconditional** |

Scripts:
- [`part6_census_compare.py`](part6_census_compare.py), output in [`part6_census_compare.out`](part6_census_compare.out), which
  uses [`precision_probe.py`](precision_probe.py) outputs `part6_precision_12_6.out` and `part6_precision_12_7.out`. The latter
  is the timed-out run.
- [`part6_rows.py`](part6_rows.py), output in [`part6_rows.out`](part6_rows.out).
- [`part67_checks.gp`](part67_checks.gp), output in [`part67_checks.out`](part67_checks.out).

## Findings

- **(a) Clear defects:** none.
- **(b) Fixable gap.** The README row calls all four new removals "exclusions at every height" with one evidence level. For
  `(32,19,41)`, `(16,23,47)` and `(55,47,62)` the finite computation is the author's alone. The author's two implementations
  agree, and my word and sign tests were applied to their patterns, but the referee has not replayed them. The row should say
  so: "`(35,22,51)` reproduced by the referee; the other three by the author's computation only".
- **(c) Weak concern.** §2 says the norm-17 reciprocal subgroup `⟨G, H, τ⟩` is 2-saturated, and runs a 2-primary sieve that
  keeps the boundary classes. I did not check either. Nothing is excluded on their strength.
- **(d) Optional.** The rank-2 certificate does not need the reduction check at 17: `ellisdivisible`, together with the
  Selmer bound, settles it.

## 4. What I did not replay

- The census at `3^7`: the three removals named above, and the retained side at `2^12, 3^7`. My run, which completed the
  2-adic patterns at `2^12` in 537 s, stopped at its 30-minute limit inside the 3-adic patterns. The "faster replay is
  exhaustive" argument of §3 concerns the author's implementation. I read it and found no error, but did not test it beyond
  the 30 agreeing removals.
- The reversed-witness files through 5000 (`reversed-witness-5000.csv`) and their recheck.
- The norm-17 reciprocal Mordell–Weil sieve (`reciprocal17_sieve.py`).
- The table columns beyond the five spot-checked rows: rational quotient genera, costs and next steps.

## Reproduction

From this folder; Python 3 standard library and PARI/GP 2.17. The first command needs about 10 minutes uncached.

```sh
nice -n 19 python3 -B precision_probe.py --k2 12 --k3 6 --cache "$(mktemp -d)" > part6_precision_12_6.out
nice -n 19 python3 -B part6_census_compare.py
nice -n 19 python3 -B part6_rows.py
nice -n 19 gp -q -s 2G part67_checks.gp < /dev/null
```

## Statements safe to put in the README

Paste-ready status-table row (replaces the current `squares/profiles/PART6.md` row):

| II | Magic squares of squares, the 29 remaining two-support profiles and a sharper cusp census. (i) The one-axis list through norm 74 has 14,634 entries at logarithm precisions `2^11`, `3^6` and 14,630 at `2^12`, `3^7`. The four additional exclusions at every height, `(32,19,41)`, `(16,23,47)`, `(35,22,51)`, `(55,47,62)`, all have full support. "Residual" always means residual at a stated precision. (ii) The two-support input is unchanged at 103, so the 29 profiles left by the descents are unchanged. A table gives each one's boundary type, factor pattern, blocking curve and next step. (iii) The norm-13 reciprocal elliptic quotient has rank exactly two over `Q(i)`, so rank-one Chabauty does not apply to it. The norm-17 reciprocal Mordell–Weil sieve keeps the boundary classes. No new two-support exclusion | (i) exact computation. The 14,634 list is reproduced by the referee's independent implementation; of the four new removals, `(35,22,51)` is reproduced by the referee (already at `2^12, 3^6`), and the other three rest on the author's two implementations. Every census test is a refereed necessary condition at all heights. (ii) refereed spot-check of five rows. (iii) rank 2 unconditional: two points independent modulo 2, and the referee's 2-Selmer bound. The sieve was not replayed | — | [`squares/profiles/PART6.md`](squares/profiles/PART6.md), [`review`](reviews/squares-profiles/REVIEW-PART6.md) |

Safe statements:

1. At `2^11, 3^6` exactly 14,634 profiles of norm at most 74 survive the census. **Exact, independently reproduced.**
2. `(35,22,51)` is impossible at every height: it fails the census tests at `2^12, 3^6`. **Exact computation reproduced by the
   referee; the tests are refereed necessary conditions.**
3. `(32,19,41)`, `(16,23,47)` and `(55,47,62)` fail the tests at `2^12, 3^7`. **Author's exact computation, not replayed by the
   referee.**
4. The norm-13 reciprocal boundary quotient `Y² = X³ + (7+4i)X² + π(−11−10i)X + π²` (`π = 3−2i`) has rank exactly 2 over
   `Q(i)`, with trivial torsion. **Unconditional, referee's computation.**
5. Parts 2–7 leave 29 two-support profiles of norm at most 74 open. **Refereed.**
