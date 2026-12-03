# Referee report on `exotic/fibrations/PART3.md` (nine-line planes, the Ramanujan block, elliptic Chabauty, gap tests)

**Verdict.** No significant issues found. Every claim in PART3 is correct as stated. Every certificate
was replayed, and each one that carries a theorem was redone by an independent method:

- the 7-adic Chabauty data, with p-adic arithmetic in `Q_7[β]`;
- the descent classes, with a local test built on `nfislocalpower` and ball refinement;
- the six quartic-field Selmer bounds, by brute-force membership with independently assembled
  Tamagawa ratios;
- the genus-ten rank bound, with characters at 56 prime/root choices;
- the gap enumeration.

The log-Bogomolov–Miyaoka–Yau step of §1 is a correct application of Langer's Theorem 0.1, checked at
the source. All repairs requested in the [Part II review](REVIEW-PART2.md) were made.

There are no clear defects. The weak concerns are about wording and labelling:

- the README row overstates what §1 supersedes;
- the README rows for Parts I and II still carry the bounds 54 and 18;
- PART2's 3-adic exclusion of four `(A, B)` pairs is now load-bearing and should be named as an
  input;
- one notation slip in §3.

Reviewed versions (SHA-256 prefixes), all from commit `ec4d8c5`:

- `PART3.md` `5a4fddc6`, `PART2.md` `b9ef543f`, `REPORT.md` `2d77d43c`;
- `quadratic_divisors.py` `f74b23c0`, `quadratic_chabauty.gp` `dfda6eba`;
- `residual_covers.gp` `8bfd79bf`, `quartic_ranks.gp` `07d9760f`, `quartic_disk.gp` `50a9ac5e`;
- `cubic_selmer.gp` `01cc7058`, `cubic_two.gp` `94a0458c`, `gap_density.gp` `b8eaf885`.

They were unchanged at the end of the review. I had no part in writing them.

## Per-claim table

| # | Claim (PART3 section) | Verdict | Evidence after this review |
|---|---|---|---|
| 1a | Over `C`, an elliptic value image on a nine-line plane without triple points has Halphen index 2 or 4 (log BMY excludes 6, 8, 10, 12) | Correct | **Refereed.** Every ingredient was re-derived (below). The cited inequality is Langer, Thm 0.1, read at the source; its hypotheses hold |
| 1b | On every plane over `Q` with nine distinct cell lines and no triple point, the root surface has no rational and no elliptic curve, even over `Q̄` | Correct | **Refereed.** Indices 2 and 4 are excluded on rational planes by PART2's argument (refereed), which applies to geometric curves because the unique value image descends to `Q`. Rational curves are excluded by Part I (refereed) |
| 2a | Last genus-ten Jacobian (`S = {−999, 46657, 47385}`): rank ≥ 11 | Correct | **Refereed.** Mumford pairs re-solved exactly; 2-torsion characters evaluated at 56 (prime, root-pair) choices give `F_2`-rank 3; `#J(F_p)` from own point counts, gcd 9 (odd) |
| 2b | Ranks over `Q(∛91)`, `Q(∛28)`, `Q(∛5957)`: 4, `[2,3]`, `[1,5]`; genus-ten rank in `[11,16]` | Correct (unconditional) | **Refereed.** 3-isogeny descent code reviewed and replayed (`bnfcertify` on all three fields). Global Tamagawa ratios `2, −1, −1` recomputed independently, place by place, with Ogg's formula. Lower bounds come from 2a and PART2's trace-zero isogeny |
| 2c | Under GRH: `[1,3]` for the last field, genus-ten rank in `[11,14]` | Correct (conditional on GRH, as stated) | Replayed (11 s, 50 MB peak). The same 2-descent gives 4 for `Q(∛91)`, which agrees with 2b by a second method |
| 3a | `End⁰(J_Q̄) = Q(√−3)`, geometric NS rank 1, so the quadratic Chabauty inequality `r < g + ρ − 1` fails | Correct | **Refereed.** Factorisation at 7, irreducibility and the cyclotomic test replayed. The division-algebra argument was checked. Balakrishnan–Dogra Lemma 3.2 read at the source |
| 3b | Every rational point with `t(t+1) ≠ 0` lies on one of six diagonal cubics `3dz³ − δw³ = β` over the quartic field `F` | Correct | **Refereed.** Independent recomputation: the 3-adic exclusion of `(A,B) = (1,9), (1,18), (9,2), (9,4)`; the `S`-unit classes (243 → 27 per `d`); local solubility over `Q_2`, `Q_3` with an independent ball-refinement test (same survivors 1, 2, 1, 1, 1). The valuation argument off 2, 3 (including 761) was re-derived |
| 3c | Each of the six covering curves has rank < 4 (bounds 2, 3, 3, 1, 2, 2) | Correct (unconditional) | **Refereed.** Independent 3-isogeny Selmer computation, with explicit `E' : y² = x³ − 27B²`, Ogg-checked minimal scalings and `nfislocalpower` membership. Identical triples `(s_ψ, log₃c(ψ), bound)` for all six |
| 3d | **`(t+1)/t ∈ 4Q^{×3}` ⇒ `(t,h) = (1/3, 10/9)`**, at any height | Correct | **Refereed.** Rank exactly 1: upper bound 3c; `Q` is non-torsion because `log(793Q)/7 ≢ 0`. The disk data were recomputed independently with genuine 7-adic numbers: `log(NQ)/7 = 6β³+5β+2`; three disks over −1 eliminated; three over 1 are the disks of `Q, [ζ]Q, [ζ²]Q`, each with `ℓ ∉ F_7`; leading coefficients at `O` and `−T` not in `F_7`. The first-digit argument was checked line by line |
| 3e | The five other covers are not solved | Correctly stated as open | — |
| 4a | 15 positive-rank twists (6 single, 9 mixed); span ≥ 2 | Correct | Mixed twists and span refereed in the Part II review. The single twists follow from the same one-line argument, which PART3 writes out |
| 4b | Box `[1,20]⁴`: 160,000 shapes, 81 pass the fifteen tests; 112,440 with distinct cells, 56 passing, 32 with `a ≠ b, c ≠ d`, 0 after the diagonal test; four representatives | Correct | **Refereed.** Independent enumeration reproduces every count. Stronger: each of the 56 already has three cells in arithmetic progression (Euler–Legendre) |
| 4c | Densities: at most `0.6805⁴ < 0.215` of shapes pass the four adjacent single tests; at most 0.6805 along one-axis scalings; cube-free transfer; the six classes independent with density one | Correct as arguments | Koymans–Smith Thm 1.5 and Cor. 1.6 read at the source (`y² = x³ + Dn²`, all positive `n`, liminf ≥ 0.3195). The density-one argument was read and is sound; not formalised |
| 5 | Repairs requested in the Part II review | Made | See below |

## (a) Clear defects

None.

## (b) Weak concerns

1. **README wording for (i).**
   - The row says §1 "supersedes the second report's 'at most one elliptic value image'". That
     statement (Part I, with the first review's sharpening) is about *complex* planes, and it
     still stands there, now complemented by "index 2 or 4 only". On *rational* planes it is
     superseded by "none".
   - The Part I row still says "degree ≤ 54 over `Q`". The Part II row still says "Halphen indices 2
     and 4 are excluded and every elliptic root curve has degree ≤ 18". Both are now vacuous on
     rational planes and should point to Part III. The precise list is in "What §1 supersedes"
     below.
2. **Load-bearing input to name.** "Every rational point leads to one of six diagonal cubics" uses
   PART2's 3-adic exclusion of `(A,B) = (1,9), (1,18), (9,2), (9,4)`, which was rerun but not
   reimplemented in the Part II review because nothing depended on it then. It now does. The
   exclusion is correct (recomputed here, `part3_descent.gp` part A), but PART3 should cite it as an
   input.
3. **Notation in §3.** "`Q' = (ζ^i X_Q, H_Q)`" reuses `i`, the disk index (1, 230, 562), as the
   exponent. It should read `(ζ^k X_Q, H_Q)` with `k ∈ {0,1,2}`. The disks of `Q, [ζ²]Q, [ζ]Q` are
   230 ↔ `ζ²` and 562 ↔ `ζ` for the root `ζ` chosen in `part3_chabauty.gp`.
4. **Two implicit steps in §1 worth one sentence each.**
   - Langer's orbifold Euler number of a reduced simple-normal-crossings pair equals `e(W∖D)`
     (Def. 3.4: the local terms vanish at nodes).
   - Langer's Theorem 0.1 needs only that a multiple of `K + D` is effective, which holds for every
     `n ≥ 1`. "Nef and big for `n ≥ 3`" is harmless but not the hypothesis used. At `n = 2` the
     inequality is an equality (`18 = 18`), so BMY alone cannot exclude index 4 over `C`; PART3
     says this correctly ("only two or four").
5. **Labels in §4.**
   - "Theorem, refereed elsewhere" also covers the six single twists. The Part II statement was
     about the nine mixed twists and the span. The single twists use the same one-line argument,
     written out in PART3's proof paragraph, so this is only a labelling point.
   - The "unconditional PARI rank bounds" rely on PARI's documentation of `ellrank`, which states
     that the Selmer data are computed unconditionally.

## (c) Optional remarks

1. In the box `[1,20]⁴` the diagonal-difference test is not needed. Each of the 56 shapes with
   distinct cells that pass all fifteen rank tests already contains three cells in arithmetic
   progression, so Euler–Legendre excludes it directly.
2. In §2 the scaling is `z → 2z` together with `Y → 8Y`. Only the first is mentioned.
3. **The local tests at 2 for `d = 2` differ in resolution, not in result.** `6z³ = β` has a root
   in `Q_2` at the degree-one prime above 2, where `v(6z³ − β)` is unbounded.
   - The referee's test keeps every class near that root (27 survive at 2).
   - The author's test still fixes the class at the other prime above 2 (9 survive).
   - Both tests are sound, and both leave the same two classes after `Q_3`.
4. `nfislocalpower` in PARI 2.17.4 raises a type error on some non-integral arguments. The referee's
   scripts multiply by a cube of the denominator first, which leaves the class unchanged. The
   author's scripts do not use `nfislocalpower` on such inputs.

## What §1 supersedes

Over `Q` (planes defined over `Q`, nine distinct cell lines, no triple point):

- **PART2 §1, theorem.** "The Halphen index must be one of 6, 8, 10, 12; each root image has degree
  at most 18": now vacuous, since there is no elliptic root curve at all. "All such curves have the
  same value image, defined over `Q`": vacuous for the same reason.
- **PART2 §1, last paragraph** ("examples or existence of elliptic lifts at the four surviving
  indices are undetermined"): settled, none exist.
- **PART2 continuation 2** (testing the possible fibre on the loci of indices 6–12): obsolete.
- **REPORT.md §4.** Its degree-54 paragraph has already been repointed to Parts II and III.

Still valid and not superseded:

- PART2's determinantal test, which still describes the even-index locus;
- the physical plane of index exactly 2, whose conclusion now also follows from the general
  theorem;
- the rational-plane argument for `n = 1, 2`, which PART3 uses;
- over `C`, Part I's "no rational curve, at most one elliptic value image", now sharpened by
  PART3 to "and its index is 2 or 4".

## How the claims were checked

**§1, ingredient by ingredient.**

- *`G` and its tangencies.* `G` is the strict transform of the dual of the elliptic value image.
  Part I (refereed) proves that it is a smooth reduced fibre of `|mF|`, `m = 2n`. Each of its `n`
  cusp branches at `p_i` is an ordinary cusp, so its strict transform meets `E_i` with multiplicity
  exactly 2. These points are distinct because `G` is smooth, and `G·E_i = 2n` checks the count.
- *The double cover.* `W` is the double cover branched on `G ∈ |2(nF)|`; `Pic S` is torsion-free.
  It is smooth because `G` is smooth.
- *The boundary.* Over each `E_i` the branch section restricts to a square, so `π⁻¹E_i` splits into
  two smooth rational curves. Locally `G : u = t²v`, `v(0) ≠ 0`, so `w² = u − t²v` is smooth in
  `(t,w)`, and `u = 0` gives the two transversal branches `w = ±t√(−v)`. Hence `D` is a reduced SNC
  divisor with 18 components and `9n` nodes.
- *Numbers.*
  - `e(W) = 2·12 − 0 = 24`.
  - `e(D) = 36 − 9n`, so `e(W∖D) = 9n − 12`.
  - `K_W + D = π*((n−1)F + ΣE_i)`.
  - `(K_W + D)² = 2(18(n−1) − 9) = 36n − 54`.
  - `(n−1)F + ΣE_i` is effective for `n ≥ 1`; it is nef and big for `n ≥ 2`.
- *The inequality.* Langer's Theorem 0.1: for a normal projective surface with a log canonical
  boundary and some multiple of `K + D` effective, `3 e_orb(X,D) ≥ (K + D)²`. For a smooth surface
  with a reduced SNC boundary, `e_orb = e(X∖D)`. Hence `36n − 54 ≤ 27n − 36`, i.e. `n ≤ 2`.
- *The rational step.* For `n = 1, 2` the argument is PART2's (refereed). It needs only that the
  plane is rational, so it covers curves defined over `Q̄`. That justifies "even over the algebraic
  closure" for rational planes. For non-rational complex planes indices 2 and 4 remain open, and
  PART3 does not claim otherwise.

**§2.**

- *The scaled factors.* `(B,C) = (24010,91), (−11732,6048), (−12278,5957)` are PART2's factors for
  `c = −999, 46657, 47385` under `z → 2z, Y → 8Y`.
- *The divisors.* The two degree-two divisors are Mumford pairs. `Y_g = ∓(833z + 581)` and
  `∓(705z − 903)`; the sign is the choice of branch. The square congruences were re-solved over `Q`.
- *The characters.* `(z−α)/(z−β)` has divisor `2(W_α − W_β)`. Its value on the point is the
  character of `(5−3α)(5−3β)`, and on a Mumford divisor `(g, Y_g)` it is the character of
  `g(α)g(β)`. The `F_2`-rank 3 was reproduced from 56 independent choices.
- *The count.* With odd torsion, the genus-two rank is ≥ 3, and the genus-ten rank is
  `≥ 6 + 3 + 1 + 1 = 11`.
- *The cubic-field descent.*
  - The code is a standard ψ-descent: `K(S,3) = O_S^×/3` after adding class-group generators to
    `S`. Local images are spanned by genuine local points, and a condition is imposed only when the
    attained dimension equals `log₃ c_v + dim μ₃(K_v)`, so every gap is conservative.
  - The Selmer ratio is `s_ψ − s_φ = log₃c(ψ) − 1`, which gives `rank ≤ 2s_ψ − log₃c(ψ)`.
  - At the ramified place above 3, `μ₃ ⊂ K_v` holds because `D ≡ ±1 (mod 9)`, so
    `K ⊗ Q_3 = Q_3 × Q_3(√−3)`.

**§3.**

- *Descent.*
  - The quartic `β⁴ − 12β³ + 57β² − 135β + 162` is `27Q(β/3)`, so `N(3s − β) = 27Q(s)`.
  - Off 2 and 3 the valuations are multiples of 3: at most one degree-one prime divides
    `3s − β`, and at 761 the factor `(y+127)²` gives a ramified degree-one prime with a
    degree-two cofactor.
  - `Cl(F) = Z/2` (certified), so `K(S,3) = O_S^×/3` has dimension 5.
- *Rank bounds.*
  - The rank bounds are exact Selmer computations: the referee's brute-force membership over all
    `3⁵` or `3⁶` classes agrees with the author's linear algebra.
  - The Tamagawa ratios use `E' : y² = x³ − 27B²`. This is the codomain of the explicit isogeny
    `(x,y) ↦ ((x³+4B²)/x², y(x³−8B²)/x³)`, normalised so that `ψ*ω_E = 3ω_{E'}`. The minimal
    scalings were checked against Ogg's formula.
- *Chabauty for `d = 4`.*
  - The prime 7 is inert in `F`, of good reduction for `E`, with `M` a unit and `ζ₃ ∈ Q_7`.
  - Since `rank E(F) = 1`, every global point has logarithm in `Q·log Q`. In a residue disk, the
    difference from a centre `Q_ij` has logarithm in `7Z_7·u`.
  - *First-order test.* A rational value `f(P)` with residue `r = ±1` forces `o + λℓ ∈ F_7`. This
    eliminates the disks over −1. In the three disks over 1, the comparison points `[ζ^k]Q` have
    `f = 1`. For `P ≠ [ζ^k]Q` in such a disk, the first nonzero digit of `f(P) − 1` is a unit
    multiple of `ℓ ∉ F_7`, which is impossible for a rational number.
  - *Poles and zeros.* The pole at `O` and the triple zero at `−T` are excluded by the same digit
    argument, using the coefficients `−1/(ML³)` and `4B²L³/M`.
  - *Precision.* This is a Strassmann bound of one zero per disk, read off the linear term.
    Precision mod 49 suffices; the referee used `7^14` with exact inverses.
  - *Conclusion.* `f(P) = z³ = 1`, so `s = 4` and `t = 1/3`.

**§4.**

- *Exclusion criteria.* A shape is excluded when one of the following holds:
  - two cells coincide, which happens exactly when the gap sets meet;
  - one of the fifteen twists has rank 0;
  - three cells are in arithmetic progression;
  - some difference of two cells, `|r − s|` or `r + s`, has rank 0.
- *Invariance.* Every test depends only on cube classes, so it is invariant under translation of
  all values and under rescaling by a cube. Hence what is excluded is exactly every square of nine
  distinct positive rational cubes whose ordered adjacent gaps `(a,b,c,d)`, after a common
  rational-cube rescaling, lie in `{1,…,20}⁴`, for any offset of the values.
- *Completeness.* The search is complete as described: all 160,000 ordered shapes, with every
  needed rank decided by unconditional `ellrank` bounds and no undecided class.

**Literature checked at the source.**

- Langer, *Logarithmic orbifold Euler numbers of surfaces with applications* (arXiv
  math/0012180), Thm 0.1, Def. 3.4.
- Balakrishnan–Dogra (arXiv 1601.00388), Lemma 3.2.
- Koymans–Smith (arXiv 2405.09311), Thm 1.5 and Cor. 1.6–1.7.
- Bhargava–Klagsbrun–Lemke Oliver–Shnidman, *Duke Math. J.* 168 (2019) 2951–2989 (DOI correct).
- Bruin, *J. reine angew. Math.* 562 (2003) (DOI correct).
- PARI's `ellrank` documentation ("computes unconditionally" the Selmer data).
- Not verified beyond the abstract: Majumdar–Shingavekar (arXiv 2211.17118), cited for Sylvester,
  Selmer, Satgé and the two-prime results. It is background only.

## Statements safe to put in the README

Proposed replacement for the Part III row:

> Special loci, third report. (i) On every value plane defined over `Q` on which the nine cell lines
> are distinct and no three are concurrent, the surface of cube roots contains no rational and no
> elliptic curve, even over the algebraic closure. Over `C`, a logarithmic Bogomolov–Miyaoka–Yau
> inequality (Langer) on a double cover of the blown-up dual plane leaves only Halphen indices 2 and
> 4; on rational planes these are excluded by the second report's flex-divisor argument. This makes
> the second report's index list 6–12 and degree bound 18 vacuous on rational planes. Over `C` the
> first report's "at most one elliptic value image" stands, now with index 2 or 4. The statement
> concerns curves, not the heights of isolated rational squares. (ii) Genus-four curve
> `h³ = t⁶ + (t+1)³ − 1`: `End⁰(J_Q̄) = Q(√−3)`, so quadratic Chabauty's inequality fails as well.
> Every rational point with `t(t+1) ≠ 0` lies on one of six diagonal cubics over a quartic field,
> each of rank ≤ 3 (unconditional 3-isogeny descent). For the class `(t+1)/t ∈ 4Q^{×3}`, elliptic
> Chabauty at 7 shows that `(t, h) = (1/3, 10/9)` is the only point (Ramanujan's), with no height
> restriction. The other five covers are not yet solved. (iii) Ramanujan block: the last genus-ten
> Jacobian has rank ≥ 11, so none of the four curves satisfies `rank < genus`. Over the cubic fields
> with radicands 91, 28, 5957 the elliptic ranks are 4, in `[2,3]` and in `[1,5]` (unconditional),
> with `[1,3]` for the last under GRH. Hence the genus-ten rank is in `[11,16]` (`[11,14]` under
> GRH). (iv) Gaps: among the 160,000 ordered systems of four adjacent gaps in `[1,20]` (up to
> rescaling by a rational cube), 81 pass the fifteen rank tests, and none comes from a square of nine
> distinct positive rational cubes, whatever the offset of the values: every shape with distinct
> cells that passes the rank tests contains three cells in arithmetic progression.
>
> Level: **Refereed** (all claims correct; every certificate replayed; the Chabauty data, descent
> classes, quartic-field Selmer bounds, genus-ten characters and the gap search recomputed
> independently; GRH used only where stated; referee report `reviews/fibrations/REVIEW-PART3.md`).

Also update the Part I and Part II rows. Their degree bounds 54 and 18 are now vacuous on rational
planes ("see Part III").

## Not checked

- The Part I and Part II inputs to §1 were not re-derived again: the Plücker equality, `G` smooth
  in `|mF|` with ordinary cusp branches, and the rational argument for `n = 1, 2`. They were refereed
  in the earlier reviews.
- The author's mod-49 Jacobian-coordinate code in `quartic_disk.gp` was not audited line by line.
  It was replaced by an independent 7-adic computation that reproduces every printed value.
- The cubic-field 3-isogeny Selmer groups (models with `A ≠ 0`) were not reimplemented. The code was
  reviewed and replayed, the Tamagawa ratios recomputed, and the bound 4 for `Q(∛91)` confirmed by
  the author's separate 2-descent (GRH).
- `cubic_two.gp` (2-descent in degree-nine algebras) was replayed only. It is conditional on GRH
  anyway.
- Novelty of §1: a brief search found the classical setting (Hirzebruch–Kummer covers of line
  arrangements, Miyaoka–Sakai refinements of BMY) but no statement about elliptic curves on
  nine-line `(Z/3)⁸` covers via Halphen pencils. The search was not exhaustive.
- The density-one independence argument of §4 was not formalised. Majumdar–Shingavekar was read in
  abstract only.
- Files that appeared in the author's folder after commit `ec4d8c5` were not reviewed: `PART4.md`,
  `quartic_disks.gp`, `quartic_mws.gp`, `quartic_points.gp`, `quartic_search.cpp`,
  `quartic_twoadic.gp`, `residual_points.gp`.

## Files and reproduction

Files in this folder:

| Script | Output | What it checks |
|---|---|---|
| `part3_chabauty.gp` | `part3_chabauty_gp.out` | 7-adic data for the `d = 4` cover: reduction group, `log(NQ)/7`, all 2379 disks, comparison points, pole and zero coefficients (about 1 s) |
| `part3_descent.gp` | `part3_descent_gp.out` | (A) 3-adic `(A,B)` exclusion; (B) descent classes with local tests at 2, 3; (C) Selmer bounds for the six quartic covers (about 7 s) |
| `part3_cubic.gp` | `part3_cubic_gp.out` | Tamagawa ratios over the three cubic fields; rank intervals |
| `part3_genus10.py` | `part3_genus10_py.out` | Mumford pairs, characters, torsion gcd, rank ≥ 11 (stock Python) |
| `part3_gaps.gp` | `part3_gaps_gp.out` | Box `[1,20]⁴` enumeration with all four tests (about 22 s) |

All processes peaked below 60 MB. The author's GRH run, capped at 1.6 GB of PARI stack, used 50 MB.

```sh
# author's certificates (from exotic/fibrations), about 15 s in total
cd exotic/fibrations
nice -n 19 python3 -B quadratic_divisors.py
for f in cubic_selmer.gp quadratic_chabauty.gp residual_covers.gp quartic_ranks.gp quartic_disk.gp gap_density.gp
do nice -n 19 gp -fq "$f" < /dev/null; done
nice -n 19 gp -fq -D parisizemax=1600000000 <<'GP'
read("cubic_two.gp");
setrand(87); two(2,0);
setrand(87); two(3,0);
setrand(87); two(1,0);
GP

# referee's checks (from reviews/fibrations)
cd ../../reviews/fibrations
for f in part3_chabauty.gp part3_descent.gp part3_cubic.gp part3_gaps.gp
do nice -n 19 gp -fq "$f" < /dev/null; done
nice -n 19 python3 -B part3_genus10.py
```
