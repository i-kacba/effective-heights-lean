# Referee report on `exotic/fibrations/PART2.md` (rational elliptic images, the residual genus-four curve, rectangle determinants)

**Verdict.** No significant issues found. All five groups of claims are correct as stated, and the
scripts reproduce every quoted number. The proofs were re-derived line by line, and each key
computation was redone by an independent method:

- the Ramanujan-line sieve, in C with a disjoint set of primes and with positive controls;
- the Frobenius data, with own finite-field arithmetic;
- the rank witnesses, by an exhaustive search over all quadratics;
- the plane of index two, by the chord–tangent law;
- the twelve genus-two points, by canonical heights over cubic fields;
- the archive, with own factoring.

Of the six repairs requested in the [first review](REVIEW.md), all six were made. One leftover
inconsistency: `REPORT.md` still advertises the bound 54, which PART2 lowers to 18. This is not
wrong, only superseded. There are no mathematical defects. The weak concerns are wording and
scope; they are listed below.

Reviewed versions (SHA-256 prefixes): `PART2.md` `b1b16a2f`, `REPORT.md` `b4f67c8d`,
`remaining_height.py` `cabc0979`, `residual_search.py` `a416580b`, `residual_descent.py` `ec133a62`,
`remaining_line.py` `d8a90764`, `halphen_period.py` `f6bb8aac`, `archive_obstructions.py` `4d72dd04`,
`residual.gp` `82379c09`, `remaining_jacobians.gp` `9dd0cde9`, `archive_gap_ranks.gp` `16a63acb`,
`near_grids.csv` `5504a061`. They were unchanged at the end of the review. Several files appeared in
the author's folder during the review: `PART3.md`, `cubic_selmer.gp`, `quadratic_divisors.py`,
`residual_covers.gp` and `gap_density.gp`. They are not referenced by the reviewed PART2 and were not
reviewed. I had no part in writing the reviewed files.

## Per-claim table

| # | Claim (PART2 section) | Verdict | Evidence after this review |
|---|---|---|---|
| 1 | **Ramanujan line** (§3): every primitive positive completion has common denominator `D > 10^8`, hence largest root `> 3.6·10^9` | Correct | **Refereed.** Parametrisation, reduction to `D`, primitivity and the bound `≥ 36D` re-derived. Emptiness modulo 61 and 211 recomputed; these are the only such primes `p ≡ 1 (mod 3)` below 5000. Author's sieve rerun over the full range (6 s, no candidate reaches the exact test). Independent C sieve with disjoint primes: full range, plus every `D ≤ 10^6` without the 61·211 reduction, both empty; positive controls recover planted points |
| 2a | Genus four (§2): `J` absolutely simple | Correct | **Refereed.** Counts over `F_{13^k}`, `k ≤ 4`, recomputed with own field arithmetic. The Frobenius polynomial is irreducible and the ratio resultant has no cyclotomic factor. Second route: `Frob^n` irreducible for all 108 `n` with `φ(n) ≤ 56` |
| 2b | `J(Q)_tors ≅ Z/3` | Correct | **Refereed.** `#J(F_7) = 3·7³·13` and `#J(F_13) = 3²·8311`, gcd 3; `div(t/(t+1)) = 3(P_0 − P_{−1})` |
| 2c | `rank J(Q) ≥ 4` | Correct | **Refereed.** The quadratic-character argument was re-derived: even divisor, value at `I`, Weil reciprocity, odd torsion. The witnesses were re-found by an exhaustive search over all quadratics at 23, 29, 31 and 43; joint `F_2`-rank 4 |
| 2d | Only `t = −1, −1/3, 0, 1/3, 1` with `max(|u|,v) ≤ 10^9` | Correct (bounded search) | **Refereed.** The `{2,3}`-descent lemmas were checked by hand and on residues. Author's search rerun (6 s). Own descent search with a different cube test, plus brute force up to height 1500: same five points |
| 3a | At most one elliptic value image; Galois-stable on rational planes (§1) | Correct | **Refereed.** Riemann–Hurwitz on one exceptional line: `(m−1) + N·m/2 ≤ 2m−2` |
| 3b | Halphen indices 2 and 4 excluded on rational planes | Correct | **Refereed.** `E(Q)[3]` has order ≤ 3, so at least three `D_i` share a class. For `n = 1` this contradicts disjointness. For `n = 2` the value map factors through a degree-two pencil |
| 3c | Root-image degree ≤ 18 (was 54) | Correct | **Refereed.** `e ≤ 3`, because the cell-ratio Kummer group injects into `Jac(B_0)(Q)[3]`; `n = m/2 ≤ 6` |
| 3d | Physical plane `u = (−4,−1,5)`, `v = (2,−5,1)` of index exactly 2 | Correct | **Refereed.** Exact jet dimensions over Q are `d_j = 1,2,2,3,3,4` (`j ≤ 6`), as index two predicts. The cubic is smooth over Q, and its Jacobian has torsion `Z/2`. The chord–tangent law gives a period of order exactly 2 |
| 3e | Determinantal test (`d_{m−1} = 1`, `d_m = 2`) for an arbitrary rational plane | Correct | **Refereed.** Proved from the restriction sequence on an integral cubic smooth at the marks. Consistent on both test planes; on the first report's plane `d_j = 1` for `j ≤ 8` |
| 4a | Each of the nine twists `X³ + Y³ = rc` has positive rank (§4) | Correct | **Refereed.** Identity `bc − ae = (b−a)(c−a)` checked. The torsion argument was re-derived, and torsion was checked for all cube-free `d ≤ 200` |
| 4b | The six gaps span dimension ≥ 2 mod cubes; if one axis spans a line, the other axis avoids it | Correct | **Refereed** (written proof re-derived) |
| 4c | Original-board determinant and permanent threefolds with rank-zero `d` have no physical square | Correct | **Refereed.** Rank 0 rechecked for `d = 1,2,3,4,5,10,11,14` (also true for 18) |
| 4d | Archive: all 227 grids have gap dimension 6; no incidences; near hit `8.99·10^-13` | Correct (data) | Reproduced by the author's scripts and by an independent implementation with own factoring |
| 5a | Genus-ten table: ranks ≥ 13, 9, 11, 11; only row 2 can satisfy `r < g` | Correct | **Refereed.** Character decomposition `10 = 3·1 + 1 + 3·2` re-derived. The non-torsion of all 12 genus-two points was rechecked independently: their images in `E(K)` have positive canonical height |
| 5b | Genus-two factor ~ trace-zero part of `Res_{K/Q} E`; rank 9 iff `rank E(K) = 2, 2, 1` | Correct | **Refereed.** All substitution identities checked symbolically. Radicands 91, 28, 5957; `rank E(Q) = 1, 1, 0` (2-descent bounds, and analytic rank) |
| 5c | Ten linear triples exhaust three-term identities (Mason–Stothers) | Correct (remark) | Rerun; degree bound re-derived |
| — | §5: Kummer description, exact positivity test (degrees 1 and 2), forest point-finiteness | Plausible | Checked only at the level of the reasoning; no computation, no defect found |
| — | Six repairs of the first review | Made | See "Repairs of Part 1" |

## (a) Clear defects

None.

## (b) Weak concerns

1. **Stale bound in Part 1.** `REPORT.md` (summary, §4 bold sentence) still says "degree at most
   54". The README row for Part 1 says "degree ≤ 54 over Q". Both remain true but are superseded by
   PART2's 18. A forward pointer in `REPORT.md` §4 avoids two different bounds for the same object.
2. **Scope of the Ramanujan-line statement.** The bound concerns one line, in the finite menu of the
   first threefold. The genus-55 curve has rational points above infinity, so no congruence sieve
   can ever close the line; the open question is exactly what PART2 says. PART2 compares this with
   Morgenstern's general search (roots `< 10^6`) correctly. A reader should not take `3.6·10^9` as a
   search bound for squares in general.
3. **Elementary nature of §4.** The rectangle statements follow at once from the determinant
   identity, Euler's theorem for exponent three and the torsion of Fermat twists. PART2 claims no
   priority, which is right. As in Part 1, the substantive new mathematics is the plane geometry of
   §1: the exclusion of indices 2 and 4, and the bound 18.
4. **Wording.**
   - §3: "denominators dividing `D`". They equal `D`, since `(N³ + cD³)/D³` is in lowest terms; this
     is harmless.
   - §3: "no affine `s` modulo 61 and 211". This means no affine value of `x = N/D (mod p)` when
     `p ∤ D`.
   - §2: "These are targets of covers of C". The Picard curves are images of the covers
     `s/d = z³` of `C`, not quotients of `C` (which would contradict simplicity). The sentence after
     it says so, but it is easy to misread.
5. **Citation not verified at the source.** Fujita–Nara, *Acta Arith.* 168 (2015) 1–16 (DOI
   correct, paywalled): Remark 1.9 was not consulted. It is not load-bearing. PART2 proves the torsion
   statement itself, and I re-checked it computationally.

## (c) Optional remarks

1. **The sieve extends cheaply.** The referee's implementation over all multiples of `61·211` up to
   `D ≤ 10^9` also finds nothing (6 s), i.e. largest root `> 3.6·10^10`. Level: one implementation
   (the referee's), not replayed by a second. The author's script would need an estimated one to two
   minutes for the same range (not run).
2. **Near points.** The four genus-ten subcurves of the Ramanujan line have the rational points
   `s = 46656, 45657, 729, 1`, all with `D = 1`. Each satisfies three of the four cube conditions and
   repeats a fixed value. The control run of the referee's sieve recovers `s = 1`.
3. The cubic of the explicit index-two plane has Jacobian torsion `Z/2`. Its rational 2-torsion
   point is the period, which is consistent with the Halphen description.
4. In §2 the absolute-simplicity step has an equivalent, more elementary form. A root-of-unity
   ratio of two Frobenius roots has order `n` with `φ(n) ≤ 56`, so it suffices that `Frob^n` stays
   irreducible for those 108 values of `n`. This is checked in `part2_checks.gp`.

## Repairs of Part 1

| Requested in `REVIEW.md` | Status in `REPORT.md` |
|---|---|
| (a)1 Boyer link | Made: §5 now links Boyer's multimagie page on 3×3 squares of cubes |
| (a)2 Mazur DOI | Made: `10.1007/BF02684339` in §4 and PART2 |
| (b)1 Rational points `t = 1, ±1/3` and the surviving line | Made: §3 lists `t = −1, 0, 1, ±1/3, ∞`; the line at `1/3` is in the menu |
| (b)2 What the threefold really constrains | Made: the evidence paragraph states `A22 = 64A00` and the two root equations |
| (c)1 Framing of Sections 2–3 | Made: "apply Euler–Legendre, Euler and Faltings to the indicated loci"; the companion threefold is described as Euler's theorem |
| (d)1 At most one elliptic value image | Made: summary and §4, credited to the review |

Not adopted, optional in the first review: (d)2, the short proof of zero Albanese. `REPORT.md`
still credits it to the earlier attacks, which is acceptable.

## How the claims were checked

**1. Ramanujan line.**

- *Parametrisation.* At `t = 1/3` the roots of `(B00, B20, B21, B22)` are proportional to
  `(1, 4, t², t+1)`, i.e. `(9, 36, 1, 12)`. `B10 = 10³` with common sum 48,385. The kernel of the
  four selected cells moves `B12, B01` by `+1` and `B11, B02` by `−1`, which gives the four open
  cells `s, s+999, 47385−s, 46657−s` (all row and column sums checked symbolically).
- *Normalisation.* A positive point on the projective line needs the fixed values to be
  `λ·(9³, 1, 12³, 10³, 36³)` with `λ` a rational cube, so `λ = 1` is no restriction. Write
  `s = (N/D)³` in lowest terms. Then `(N³ + cD³)/D³` is in lowest terms for every integer `c`, so
  all four moving roots have denominator exactly `D`. The integral grid is
  `(9D, D, 12D, 10D, 36D, N, M_1, M_2, M_3)`, and it is primitive because `gcd(N, D) = 1`. Hence the
  primitive grid has largest root `≥ 36D`.
- *The congruence step.* For `p ∤ D` the residue `N/D (mod p)` is an affine point modulo `p`, so
  `61 · 211 | D`. The first admissible `D > 10^8` is `12871 · 7770`, so the largest root is at least
  `3,600,276,120`.
- *Completeness of the sieve.* Over every multiple of 12871 up to `10^8` it enumerates
  `0 < N < 37D`, which covers `0 < s < 46657`. It drops a prime from the CRT and the filters exactly
  when it divides `D`, and requires `gcd(N, D) = 1`. Every filter is a necessary condition. Signs
  are handled by the cube symmetry. The exact test does not require distinct values, so degenerate
  completions are excluded too.
- *Runs.* The full author run takes 6 s and reports `exact final checks 0, solutions []`. Sub-ranges
  `10^6`, `4·10^6`, `10^7` take 0.2–0.8 s, each with 0 exact checks.
- *Independent sieve* (`part2_sieve.c`). It uses primes not used by the author (CRT on
  109, 199, 193, 157, 139; twelve further filters) and exact 128-bit cube tests:
  - multiples of 12871 up to `10^8`: 1,207,275 CRT candidates, none passes the filters;
  - every `D ≤ 10^6`, with no use of 61 or 211: 37,309,702 candidates, none passes;
  - two positive controls, a planted point `N/D = 4/7` and the genus-ten subcurve through `s = 1`:
    both are found.

**2. Genus-four curve.**

- *Absolute simplicity.* `f = t(t+1)(t⁴ − t³ + t² + 3)` and `|disc f| = 2²·3⁶·761`, so 7, 13, 23, 43
  are good primes. Own counts over `F_{p^k}` agree with the author's. If the characteristic
  polynomial of Frobenius is irreducible and no ratio of roots is a root of unity, then all its
  powers stay irreducible. This is because Galois acts transitively on the roots, so each `α^k` has
  eight distinct conjugates. Absolute simplicity follows by Tate/Honda over `F̄_13` and by
  specialisation of an isogeny decomposition at a good place.
- *Torsion.* Good reduction at `p ≥ 3` is injective on torsion over `Q_p` (`e = 1 < p − 1`), so the
  gcd 3 bounds the torsion. The class `P_0 − P_{−1}` is nonzero because `g > 0`.
- *Rank.* `h − q` has even divisor:
  - a zero with `q = 0` would make `f` non-squarefree;
  - the poles at infinity have order two because `c³ ≠ 1`.

  After division by `(t − u)²` the value at `I` is `1 − c`, and Weil reciprocity makes evaluation a
  homomorphism `J(F_p)/2 → F_p^×/F_p^{×2}`. Four `F_2`-independent images in `J(Q)/2J(Q)`, with odd
  torsion, give rank ≥ 4. The exhaustive search finds 6 witnesses at 23 (rank 3), none at 29 or 31,
  and 2 at 43 (rank 2); joint rank 4.
- *Descent lemmas and searches.*
  - `gcd(u, W) | 3` and `gcd(u+v, W) | 6`.
  - `v_3(W) = 1` when `3 | u` or `3 | u+v`.
  - Hence `u = A x³` with `A ∈ {1, 9}` and `u+v = B y³` with `B ∈ {1, 2, 4, 9, 18, 36}`.

  The author's search scans all nine coprime pairs `(A, B)`; the 729-adic test is used only for the
  descent remark. The referee's search tests `A·B·W` instead of `u·w·W`. It has the same result up
  to `10^9`, and the brute force agrees up to 1500.

**3. Planes.** The text was checked line by line. The parametrisation `p_ij = p_i0 + p_0j − e_1` is
general once `p_00, p_10, p_01` are independent, which the triple determinants guarantee. Cantat–Dolgachev, Proposition 2.2
([arXiv:1106.0930](https://arxiv.org/abs/1106.0930), read at the source) is the equivalence between a
Halphen surface of index `m`, the period of order `m` on the anticanonical curve, and the pencil of
degree `3m` with nine base points of multiplicity `m`. The determinantal test uses exactly this. The
same section notes that in characteristic zero a nontrivial period forces the curve to be smooth or
nodal. This is consistent with PART2's bound six for singular integral cubics (only 6 survives).

**4. Rectangles.**

- The torsion of `X³ + Y³ = d` was re-derived:
  - primes `p ≡ 2 (mod 3)` bound the torsion by 6;
  - 2-torsion requires `2d²` to be a cube, i.e. class 2;
  - 3-torsion requires `x³ = 1728d²`, i.e. class 1.
- A rectangle point has `XY ≠ 0` with opposite signs, so it is never `(1,1)` and never the origin.
- The span argument uses Euler twice: no gap is a cube, and the three gaps `u, v, u+v` of one axis
  are not all in one class.
- The original-board rectangle `(B00, B21, B22, B10) = (A00, A01, A10, A11)` is checked through
  `B_ij = A_{i+j, i−j}`.
- The quadric is irreducible because it has rank 3 in `(a, u, v)`.

**5. Remaining genus-ten curve.**

- *Characters.* The `(Z/3)³` characters split into:
  - three pairs of genus 1 (two exponents, both nonzero, with branching at infinity): the Fermat
    quotients;
  - one pair `(1,1,1)` of genus 1: the diagonal cubic, whose Jacobian was confirmed by `ellisisom`
    on three examples;
  - three pairs `(1,1,2)` of genus 2;
  - the remaining pairs have genus 0.

  Total: 10.
- *Quotient maps.* The genus-two quotient is the discriminant of `s² − (a+b+z³)s + ab + cz³`. The
  involution quotient and the Weierstrass model `[0, 9, 0, −6(k−2), (k−2)²]` were verified
  symbolically; `(0, k−2)` is a flex.
- *Trace zero.* The trace-zero argument holds: `1 + ρ + ρ²` kills `J_2` because the rotation
  quotient has genus zero, and the three rotated differentials span `H⁰(Ω)`.
- *Independent non-torsion check.* `I_+` maps to `(0, k−2)`. The image of `P − I_+` in `E(Q(∛C_0))`
  has canonical height between 4.4 and 31.2 in all twelve cases, so `P − I_+` has infinite order.
  This does not depend on the torsion bound 9 or the jet ranks.

**Literature checked at the source.**

- Cantat–Dolgachev (above).
- Selmer, *Acta Math.* 85 (1951) 203–362, DOI correct (Crossref). Its use, the Jacobian of a
  diagonal cubic and the Selmer curve, is classical, and the Jacobian was rechecked computationally.
- Poonen–Schaefer, *J. reine angew. Math.* 488 (1997) 141–188, DOI correct. It is background only.
- Mazur's DOI was checked in the first review.
- Morgenstern's multimagie page (January 2013): "no 3x3 semi-magic square of distinct positive cubes
  with all entries under (10^6)^3"; its larger search is restricted to scaled taxicab pairs. PART2
  describes it correctly.
- Fujita–Nara: not consulted (see (b)5).

## Statements safe to put in the README

Proposed replacement for the Part 2 row (level and wording):

> Special loci, continued. On the value line over `t = 1/3` that contains Ramanujan's
> `1³ + 12³ = 9³ + 10³` (original board `B00, B21, B22, B10, B20 = 9³, 1³, 12³, 10³, 36³`, open cells
> `s, s+999, 47385−s, 46657−s`), every primitive grid of positive rational cubes has `61·211 | D`
> for the denominator `D` of `s^{1/3}`, and `D > 10^8`; hence its largest root is `> 3.6·10^9`
> (exact sieve, two independent implementations). The line carries rational points above infinity,
> so no sieve can close it; existence above the bound is open. The genus-four curve
> `h³ = t⁶ + (t+1)³ − 1` has an absolutely simple Jacobian with `J(Q)_tors ≅ Z/3` and rank ≥ 4
> (proofs with finite-field certificates), so it has no map to a curve of genus 1–3 and classical
> Chabauty does not apply; its only finite rational parameters with `max(|u|, v) ≤ 10^9` are
> `−1, −1/3, 0, 1/3, 1`. On a rational value plane with nine distinct cell lines and no triple point,
> all elliptic curves of the root surface share one value image, defined over `Q`; the Halphen index
> is then 6, 8, 10 or 12 (indices 2 and 4 are excluded) and every elliptic root curve has degree ≤ 18
> in `P^8` (was 54); the index is decided by a finite rank test, and there is a physical rational plane of index
> exactly 2 (hence without rational or elliptic root curves). Necessary conditions for every square of
> nine distinct positive rational cubes: each of the nine products of a row gap and a column gap is a
> difference of two positive cubes giving a non-torsion point on `X³ + Y³ = rc` (positive rank), and
> the six gaps span a space of dimension ≥ 2 modulo cubes (all 227 archived eight-cube grids have
> dimension 6). The remaining genus-ten curve on the line, `S = {−999, 46657, 47385}`, has Jacobian
> rank 9 if and only if `y² = x³ + 9x² − 6(k−2)x + (k−2)²` has rank 2, 2, 1 over `Q(∛91)`, `Q(∛28)`,
> `Q(∛5957)` (rank over `Q`: 1, 1, 0). No priority is claimed; the rectangle statements are
> elementary.
>
> Level: **Refereed** (all claims correct as stated; computations reproduced, key ones redone
> independently; referee report `reviews/fibrations/REVIEW-PART2.md`).

The same five statements, one per line, for other uses:

1. *Every primitive grid of positive rational cubes on the `t = 1/3` Ramanujan line has largest root
   `> 3.6·10^9`.* (Refereed; exact sieve, two implementations.)
2. *`J(h³ = t⁶ + (t+1)³ − 1)` is absolutely simple of dimension 4, with `J(Q)_tors ≅ Z/3` and
   `rank J(Q) ≥ 4`; its finite rational parameters of height ≤ `10^9` are exactly
   `−1, −1/3, 0, 1/3, 1`.* (Refereed; the last part is a bounded search.)
3. *On a rational nine-line plane without triple points an elliptic root curve forces Halphen index
   6, 8, 10 or 12 and has degree ≤ 18; the plane `u = (−4,−1,5)`, `v = (2,−5,1)` meets the physical
   chamber and has index exactly 2.* (Refereed.)
4. *In any semi-magic square of nine distinct positive rational cubes, all nine twists `X³ + Y³ = rc`
   (row gap times column gap) have positive rank, and the six gap classes span dimension ≥ 2 in
   `Q^×/Q^{×3}`.* (Refereed; elementary.)
5. *The genus-ten curve for `S = {−999, 46657, 47385}` has Jacobian rank ≥ 9, with equality iff three
   explicit elliptic curves have ranks 2, 2, 1 over `Q(∛91)`, `Q(∛28)`, `Q(∛5957)`.* (Refereed.)

## Not checked

- PART2 §5 beyond the reasoning: the degree-two positivity test (no implementation), the
  forest point-finiteness paragraph (argument read, plausible), and the "universal multiplicative
  form" (argument read, correct as far as checked).
- The 729-adic local test of the descent was rerun but not reimplemented. It is not used by any
  claim.
- Fujita–Nara, Remark 1.9 (paywalled; not load-bearing).
- No literature search for novelty beyond the first review's; no priority is claimed by the author.
- Files added to the author's folder after the reviewed versions (`PART3.md` and four scripts).

## Files and reproduction

Files in this folder:

- `REVIEW-PART2.md`: this report.
- `part2_sieve.c`, output `part2_sieve.out`: the independent sieve, its two controls, the full range,
  every `D ≤ 10^6`, and the extension to `10^9`. About 20 s in total.
- `part2_genus4.py`, output `part2_genus4.out`: point counts, Frobenius polynomials, the exhaustive
  witness search, the descent lemmas, the brute force and the own descent search to `10^9`. Stock
  Python, about 20 s.
- `part2_checks.gp`, output `part2_checks_gp.out`: the line, simplicity (two routes), torsion, the
  planes (exact jets, chord–tangent period, control plane), the Jacobian models, the twelve heights
  over cubic fields, the rational quotient ranks, and Fermat torsion. About 10 s.
- `part2_archive.py`, output `part2_archive.out`: gap ranks, incidences and the near hit, with own
  factoring. About 45 s.

```sh
# author's scripts (all fast; the full sieve to 1e8 takes about 6 s)
cd exotic/fibrations
nice -n 19 python3 -B remaining_height.py
nice -n 19 python3 -B residual_search.py
nice -n 19 python3 -B residual_descent.py
nice -n 19 python3 -B remaining_line.py
nice -n 19 python3 -B halphen_period.py
nice -n 19 python3 -B archive_obstructions.py
for f in residual.gp remaining_jacobians.gp archive_gap_ranks.gp; do nice -n 19 gp -fq "$f" < /dev/null; done

# referee's checks
cd ../../reviews/fibrations
cc -O2 -o "${TMPDIR:-/tmp}/part2_sieve" part2_sieve.c -lm
nice -n 19 "${TMPDIR:-/tmp}/part2_sieve" 12871 100000000 37     # the claim
nice -n 19 "${TMPDIR:-/tmp}/part2_sieve" 1 1000000 37           # every D <= 1e6
nice -n 19 "${TMPDIR:-/tmp}/part2_sieve" 1 300 2 121813 -113581 957752   # control: finds 4/7
nice -n 19 python3 -B part2_genus4.py
nice -n 19 gp -fq part2_checks.gp < /dev/null
nice -n 19 python3 -B part2_archive.py
```
