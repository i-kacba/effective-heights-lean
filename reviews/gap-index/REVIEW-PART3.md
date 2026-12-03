# Referee report on the gap marks, part 3 (rank-one gap packets)

Report under review: [`stage0/gap-index/PART3.md`](../../stage0/gap-index/PART3.md) with
`verify_rank_one.py`, at commit `c2c3d67`. The same commit applied the repairs requested in
[`REVIEW-PART2.md`](REVIEW-PART2.md); this report checks them. The referee is the same agent that
refereed Part 2 and is different from the author.

Untracked files the author added after that commit are **not** reviewed here:
`enumerate_rank_one.py`, `rank_one_48.out`, `rank_one_56.out`, `rank_one_perpendicular_27.out`, `strip_height_bounds.gp`.

## Verdict

**No significant issues found in PART3.** Every claim I checked is correct as stated. One citation is
stale, and two summaries outside the author's folder need a wording repair.

1. **Part 2 repairs.** All four were made, correctly.
2. **§1, models, heights and floors.**
   - The model isomorphism holds as an identity.
   - The normalisation is confirmed against PARI: PART3's heights are half of `ellheight`.
   - The degree-three isogeny multiplies heights by exactly 3.
   - The ratio-height inequality (1) and the floor (2) hold on all 1,956 test points.
   - The index bounds (3) and (4) hold on explicit packets up to `log z ≈ 1.7·10⁶`.
   - The final text is consistent with the author's mid-task correction. The floor `ℓ(m)` is
     claimed only on the image of the marked isogeny; the ambient floor is `ℓ(m)/9`. The correction
     was necessary: at `m = 70` the ambient minimum on `Y² = X³ + 16m²` is `0.4134 < ℓ(70) = 0.588`.
3. **§2, which words occur: proved.**
   - The arc criterion (5) is right: exact positivity of `±nP` on class 7 agrees with
     `θ ∈ (0, 1/3)` for every `n ≤ 400`.
   - I built explicit positive rank-one packets on class 7 for the words `(5,7,12)`, `(11,13,17)`
     and `(9,−14,19)`, with denominators of up to 751,401 digits. Exact checks confirm each lies on
     the curve, is positive, has six distinct endpoints, and has a primitive word.
   - A width-limited packet with word `(1,39,402)` exists.
   - The shapes are genuinely projectively distinct.
4. **§3, at most one maximal-index-three packet per axis: proved.** I re-derived it.
5. **§4, the count `O(Z^{1/8}·√(1+log Z))`: correct.**
   - It needs the six gap classes to be distinct only to pass from "joint gap rank ≤ 8" to "at least
     four rank-one packets". The count itself holds for that larger sector whatever the classes.
   - With repeated classes, joint gap rank ≤ 8 is **not** covered (profiles below).
   - The bound is asymptotic: the second term dominates until about `Z ≈ 10^115`.
6. **§5 and Programme B Part 3.**
   - The two reports' floors are mutually consistent, and PARI lattice minima respect all six
     floors for every cubefree `m ≤ 100` of positive rank.
   - PART3 still cites Programme B's ambient floor with the retired constant `0.074`. Programme B
     now has `0.2965`.
   - PART3's elementary image floor `ℓ(m) = (log m − log 12)/3` beats Programme B's `log m/3 − 2.080`.
7. **Replay.** `verify_rank_one.py` passes.

## Per-claim table

| # | Claim (section of PART3) | Verdict | Level of evidence |
|---|---|---|---|
| 1 | Part 2 repairs: the sign argument, the parametrisation by `F`, the Siu scope, the introduction wording (and §4 reworded) | **Made, correctly** | Read against `REVIEW-PART2.md` |
| 2 | §1: `F_m ≅ E⁻_m` via `X = 12m/(b−a)`, `Y = 36m(b+a)/(b−a)`; `φ: F_m → E⁺_m` of degree 3; `ĥ_{E⁻} = ĥ_F`, `ĥ_{E⁺}(φP) = 3ĥ_F(P)`, with `ĥ = (1/2)lim 4^{−j}h(X)` | **Correct** | Symbolic identity; PARI 2.17 (`ellheight/2` equals the stated normalisation); kernel `x = 0` checked for every cubefree `7 ≤ m ≤ 133` with a known point |
| 3 | §1 (1): `log H − (log 6)/3 ≤ q ≤ log H + (log 3)/3`, with `q = 3ĥ_F` | **Correct** | Written proof re-derived (doubling ratio, gcd \| 3, the two bounds on the maximum). PARI on 1,956 primitive ratios of height ≤ 40: margins ≥ 0.32 and ≥ 0.10 |
| 4 | §1 (2): `q ≥ ℓ(m) = max(log(4/3), log(m/12))/3`; `F_m(Q)` torsion-free; image floor `ℓ(m)`; ambient floor on `E⁺_m` equal to `ℓ(m)/9` | **Correct** | Written proof re-derived. PARI lattice minima for 48 classes; ambient `ℓ(m)` would fail at `m = 70`, so the restriction to the image is needed |
| 5 | §1 (3), (4): `N²ℓ(m) ≤ N²q(G) = max q(P_j) ≤ min(log z, ½log g) + (log 3)/3`; `H(G) < 2z^{1/N²}`; `m < 16z^{3/N²}`; `6⁹·3 < 2²⁷` | **Correct** | Elementary. Checked on the four explicit packets of claim 7 |
| 6 | §2: positive reads occupy `0 < θ < 1/3`; both endpoints decrease along the arc; criterion (5) is exact; every primitive triple of distinct absolute indices occurs on class 7 | **Correct** (proved) | Written proof. Exact positivity of `±nP`, `n ≤ 400`; an independent grid-midpoint decision of (5); all 196 primitive triples `≤ 12` realised, 34 verified exactly |
| 7 | §2: unbounded indices, infinitely many projectively distinct shapes on class 7; width-limited packets with unbounded index; the class-7 word `(1,−3,5)` with denominators `(1,38,40049)` | **Correct** | Written proof. Explicit exact packets `(5,7,12)`, `(11,13,17)`, `(9,−14,19)`; two distinct shapes for `(5,7,12)`; `(1,39,402)` with width `0.18 < 7`; prior example reproduced |
| 8 | §2: every admissible word occurs on infinitely many cubefree classes | **Correct** | Written proof re-derived: real isomorphism `F_m(R) ≅ F_1(R)` preserving the ratio, and `v_p(B³ − A³) = 1` by congruences |
| 9 | §3: maximal index 3 forces the word `(1,2,3)` with `θ < 1/9`; `L` and `U` monotone with `L < 1/2 < U`; at most one such packet per axis; also the word `(1,2,4)` | **Correct** (proved) | Written proof re-derived. Doubling endpoints checked symbolically and against the group law; derivative numerators checked; independent word enumeration (`(1,2,4)` is the only admissible signed word on `{1,2,4}`) |
| 10 | §3: a width-limited packet has `N ≥ 5`; survivors at `N = 5` are `(1,3,5)` and `(3,4,5)` | **Correct**, given a prior input | The doubled-pair exclusion was re-derived here. The unit-secant exclusion is the earlier attack's reflected secant bound, not checked. "A largest gap" must mean the largest of all six gaps |
| 11 | §3: Everest–Ingram–Stevens gives two distinct primes in the packet denominators; two integral positive reads exclude rank one | **Correct** as a deduction | Published input checked at the abstract only ("all terms beyond the first have a primitive divisor", `u³ + v³ = m` cube-free) |
| 12 | §4: six distinct classes and joint gap rank ≤ 8 imply ≥ 4 rank-one packets, of which ≥ 2 have `N ≥ 4` and a perpendicular rank-one packet exists | **Correct** | Elementary; uses the refereed rank rule and claim 9 |
| 13 | §4: reconstruction from (ratio of `G`, word, labels, index of the last read) is injective; count `O(Z^{1/8}N_Z + Z^{2/25}N_Z⁴) = O(Z^{1/8}√(1+log Z))` | **Correct** | Written proof re-derived: torsion-free saturation, unique division, the additive rectangle. Exponents checked. Asymptotic: the second term dominates below `Z ≈ 10^115` |
| 14 | §4: when `N² ≥ log z`, `H(G) ≤ 5` and the class lies in `{7, 9, 19, 26, 28, 35, 37, 61, 63, 65, 91, 98, 117, 124, 126, 133}`; finite count via the two-fixed-class theorem | **Correct**, given a prior input | Class list recomputed independently. The fixed-pair theorem is Prior (refereed there), not checked |
| 15 | §5: consistency with Programme B; rank-one packets inside higher-rank twists | **Correct**, with a stale citation | Floors compared numerically for 48 classes (see Verification) |

## Findings

### (a) Clear defects

None in PART3. Two summaries outside the author's folder over-state it:

1. **README row "Gap marks, part 3".** It reads: "six distinct gap classes and joint gap rank ≤ 8
   (equivalently at least four gap packets of rank one)". These are **not** equivalent. With six
   distinct classes, rank ≤ 8 forces at least four rank-one packets, but not conversely: four
   rank-one packets plus two packets of rank 3 give joint rank 10. The count proved actually covers
   the larger sector, so the row should say so (paste-ready text below).
2. **Attack log, entry "Dead end: a finite classification of rank-one gap packets".** It reads
   "`O(Z^{1/8}√log Z)` grids with joint gap rank ≤ 8". It should say "with six distinct gap classes".
   With repeated classes, joint gap rank ≤ 8 is not counted (weak concern 2).

### (b) Fixable gaps in PART3

1. **§1, citation of Programme B.** "Programme B gives the stronger ambient estimate
   `ĥ_{E⁺}(S) > max(.074, (log m)/9 − .496)`" quotes a superseded form. The refereed Programme B
   Part 3 states `max(.2965, u/9 − .496)` and says the cell floor `0.074` is unnecessary.
   - The quoted bound is weaker, so nothing breaks.
   - The constant should be updated to `0.2965` to match the refereed source.

### (c) Weak concerns

1. **The count is asymptotic.** Both terms of the bound matter in practice.
   - With `N_Z = ⌊√((3 log Z + log 3)/log(4/3))⌋`, the term `Z^{2/25}N_Z⁴` exceeds `Z^{1/8}N_Z` until
     `log Z ≈ 265` (`Z ≈ 10^115`).
   - At `Z = 10^30` the two terms are about `1.1·10⁸` and `1.5·10⁵`.
   - Any explicit use should quote `O(Z^{1/8}N_Z + Z^{2/25}N_Z⁴)` rather than the leading term.
2. **Repeated classes.** When classes coincide, joint gap rank ≤ 8 no longer forces four rank-one
   packets.
   - Example with two rank-one packets: one class covers two packets on different axes, each of
     rank 2, with merged rank 2; the four other classes have ranks `(2,2,1,1)`. Joint rank is
     `2 + 6 = 8`.
   - Example with none: three classes each cover a perpendicular pair, with merged ranks `(3,3,2)`.
   - PART3 says the distinct-class condition is needed for the implication, which is correct. The
     repeated-class part of the rank ≤ 8 sector is simply not counted here.
   - Programme B Part 3's small-class exception covers some of it: both packets with `N ≥ 4` have
     `m < 16z^{3/16}`.
3. **Prior inputs behind two side claims.** Two claims rest on inputs I did not check.
   - The `N ≥ 5` floor for width-limited packets uses the earlier attack's reflected secant bound.
   - The finite count when `N² ≥ log z` uses the earlier two-fixed-class theorem.
   - Neither is used in the main count. "A largest gap" in §3 and §4 must be read as the largest of
     all six gaps; then its perpendicular spread is automatically at most the gap.

### (d) Optional remarks

1. **A sharper image floor for Programme B.** PART3's elementary image floor `q ≥ ℓ(m)` gives
   `μ ≥ (log m − log 12)/3 = log m/3 − 0.828` on the image subgroup. This improves the term
   `u/3 − 2.080` in Programme B's (2). Programme B's ratio constant `18/δ` could tighten accordingly.
2. **Placement of the counted sector.** The sector of §4 has two classes `m < 16z^{3/16}`, so it lies
   inside Programme B's counted small-class exception at `δ ≈ 3/16`. PART3's count `Z^{1/8+o(1)}` is
   sharper there. The two counts are consistent.
3. **The doubling ratio.** The formula `[B(B³−2A³) : A(A³−2B³)]` is the ratio of `[2]P` as written
   (checked: for `(1,2)` it gives `[−4:5]`, the ratio of `2P = (−4/3, 5/3)`).

## Verification

### Part 2 repairs (claim 1)

- **Sign argument.** §2 now says that cancellation at each point of a largest-kernel coset needs a
  term of the opposite sign, and that two such cosets of size `≤ |K|/3` cannot cover it. This is
  complete; repeating over the kernels handles equal-size kernels.
- **Parametrisation.** "The elliptic direction … has a nonzero projection to `F`, so composing with a
  reverse isogeny from `F` parametrizes it surjectively". This is correct.
- **Siu scope.** The text now says the cap holds only off the union of supports of small sections,
  and that intersecting with the open needs another argument.
- **Introduction.** It now cites Rémond and says nothing was computed.
- **§4 rewording.** The cell-rank sentence was replaced by "no hypothesis on the cell rank. No square
  of any cell rank is known to satisfy those hypotheses".

### Heights and floors (`part3_heights.gp`, PARI 2.17)

- **A.** `Y² − X³ + 432m²` vanishes identically after substituting `m = b³ − a³`.
- **B. Normalisation and the factor 3.**
  - For `(a,b) = (1,2)` on class 7, `ellheight/2 = 0.14904596` and
    `(1/2)h(x(2⁸P))/4⁸ = 0.14906`. So PART3's convention is half of PARI's `ellheight`.
  - The isogeny with kernel `x = 0` maps `E⁻_m` to `Y² = X³ + 11664m² ≅ E⁺_m` (a sixth-power twist),
    with height ratio exactly 3 for every cubefree `7 ≤ m ≤ 133` with a point.
- **C. Inequalities (1) and (2).** On 1,956 primitive ratios with `max(|A|,|B|) ≤ 40` and class
  `m ≥ 3`, the smallest margins are 0.3227 (lower bound in (1)), 0.1040 (upper bound in (1)) and
  0.3512 (floor (2)).
- **D. Floors against lattice minima.** For the 48 cubefree `m ≤ 100` of positive rank: `ellrank`
  bounds agree, points saturated at primes ≤ 200, minimum via `qfminim`. These are numerical checks
  of lower bounds, conditional on `ellrank` and the saturation bound.
  - Every minimum respects PART3's three floors (`ℓ/3` on `F_m`, `ℓ` on the image, `ℓ/9` ambient).
  - Every minimum respects Programme B's three floors (`max(.1489, u/9−.693)`,
    `max(.4467, u/3−2.080, u/9−.496)`, `max(.2965, u/9−.496)`).
  - Programme B's stated minima reappear: `0.1490` (class 7, Fermat) and `0.2967` (class 20,
    ambient `E⁺`).
  - Ambient `E⁺` minima can be far below image minima, for example `m = 20`: `0.2967` against `2.67`.
  - At `m = 70` the ambient minimum `0.4134` is below `ℓ(70) = 0.588`. So the uncorrected ambient
    claim would have been false, and the final text's restriction is necessary.
- **E. §3 identities.**
  - The double of `(a,b)` is `(b(2a³−b³), a(2b³−a³))/(a³+b³)`: it lies on the curve and agrees with
    PARI's group law at `(1,2)`.
  - `(log L)'` and `(log U)'` have numerators `−2v²+8v+1` (roots `−0.12, 4.12`) and `−v²−8v+2`
    (roots `−8.24, 0.243`). So on `(1/2, 1)`, `L` increases to `1/2` and `U` decreases to `1/2`.

### Packets on class 7 (`part3_packets.gp`)

- **1. The arc.** The circle coordinate `θ = ±ℜ(ellpointtoz)/ω₁`, oriented so that `θ(1,2) = 0.2369`.
  For `n = 1…400`, exact positivity of `nP` and of `−nP` agrees with `0 < θ < 1/3` in every case
  (134 positive multiples). Along the arc both endpoints decrease strictly.
- **2. Explicit packets.** Each is exact, positive, has six distinct endpoints and a primitive word,
  and satisfies (3) and (4). The table lists `log z`, `N²q(G)` against the right side of (3), and
  `log H(G)` against `log 2 + log z/N²` from (4).

| Word | `G` | Digits of the common denominator | `log z` | (3) | (4) |
|---|---|---:|---:|---|---|
| `(1,−3,5)` | `P` | 7 | 15.05 | 11.18 ≤ 15.41 | 0.69 < 1.30 |
| `(5,7,12)` | `11P` | 5,075 | 11,686 | 7,791 ≤ 11,687 | 54.4 < 81.8 |
| `(11,13,17)` | `2P` | 448 | 1,032 | 517 ≤ 1,032 | 1.61 < 4.26 |
| `(9,−14,19)` | `78P` | 751,401 | 1,730,166 | 982,060 ≤ 1,730,166 | 2,720 < 4,793 |

  The same word `(5,7,12)` at `11P` and at `17P` gives different normalized read sets, so two
  projectively distinct shapes.
- **3. Width-limited packet.** The word `(1,39,402)` is positive, primitive, and has lower-cube width
  `0.18 < 7`.
- **4. Every primitive triple.** All 196 primitive triples `k₁ < k₂ < k₃ ≤ 12` are realised by a
  multiple with `θ < 1/(3N)`; the 34 with `k₃ ≤ 7` were verified exactly.

### Finite checks (`part3_words.py`, independent of the author's code)

- **Words.** Admissibility (5) was decided by testing the points `(2i+1)/(6L)`, `L = lcm|k_j|`.
  - Admissible signed words with first index positive number 1, 6, 16 and 24 for largest index
    3, 4, 5 and 6.
  - Largest index 3: only `(1,2,3)`, with `θ ∈ (0,1/9)`. Absolute set `{1,2,4}`: only `(1,2,4)`,
    with `θ ∈ (0,1/12)`. In both, `G` and `2G` are the top two reads.
- **Width-limited triples.** None with `N ≤ 4`; at `N = 5`, `(1,3,5)` and `(3,4,5)`.
- **Classes.** Ratio height ≤ 5 gives the stated list of 16 classes.
- **Exponents.** `2/25 < 1/8`, and the sizes of `N_Z` were tabulated.

### Hand re-derivations

- §1: the gcd of the doubled ratio divides 3, the bounds `H⁴/2` and `3H⁴`, the telescoping in (1),
  `H ≥ 2` and `m | B³ − A³` for `m ≥ 3`, and the dual isogeny step (`q(ψS) = 9ĥ_{E⁺}(S)`).
- §2:
  - `F_m(R)` is connected: `Δ < 0`, and the ratio map is a homeomorphism onto `P¹(R)`.
  - The three real flexes are the real 3-torsion.
  - Multiples of a non-torsion point are dense.
  - A gcd-one word makes `G` the generator.
  - The arithmetic-progression lemma gives six distinct endpoints.
- §3: the shared-row argument.
  - The column order of root sizes is the same in every row.
  - `L < 1/2 < U` excludes mixed types.
  - Strict monotonicity forces equal `v`.
  - The shared largest root then fixes the other row.
- §4: the existence of a perpendicular rank-one packet among four, injectivity of the reconstruction,
  and the bound `2N_Z` for the last read inside a cyclic saturation.

### Replay

`verify_rank_one.py` (plain `python3`, under a second) passes all assertions. Its output is in
`part3_replay.out`.

## Statements safe to put in the README

Replacement for the row "Gap marks, part 3", ready to paste:

> | I | Gap marks, part 3: packets of rank one on the gap twists. A single positive gap packet of rank one admits every primitive triple of distinct absolute indices (exact criterion: the multiples must fall on the positive third of the real Fermat circle), with unbounded indices and infinitely many projectively distinct shapes already on the twist of class 7 and on infinitely many classes, so no finite list and no absolute height bound exists (unlike scalene cell packets). On a full grid at most one rank-one packet of maximal index three occurs on each axis. Primitive positive grids with largest root ≤ `Z` and at least four gap packets of rank one number `O(Z^{1/8}N_Z + Z^{2/25}N_Z⁴) = O(Z^{1/8}·√(1 + log Z))`, `N_Z = ⌊√((3 log Z + log 3)/log(4/3))⌋` (asymptotic: the second term dominates below `Z ≈ 10^115`). With six distinct gap classes this sector contains every grid of joint gap rank ≤ 8; with repeated classes it need not. No hypothesis on the cell rank or the index-10 open set; whether such a grid exists is open | **Refereed** (correct; one stale citation). Inputs: Everest–Ingram–Stevens (published) for a side remark; Prior inputs only in the side claims on width-limited packets and on fixed class pairs | no | [`stage0/gap-index/PART3.md`](stage0/gap-index/PART3.md), [`reviews/gap-index/REVIEW-PART3.md`](reviews/gap-index/REVIEW-PART3.md) |

Attack log wording: "What survives is a count: `O(Z^{1/8}√log Z)` grids with at least four rank-one
gap packets, which includes all grids of joint gap rank ≤ 8 with six distinct gap classes."

## What was not checked

- The full text of Everest–Ingram–Stevens: only the abstract, so not Definition 1.2 or the hypotheses
  on the point.
- The earlier attack's reflected secant width bound and the two-fixed-class uniformity theorem (both
  Prior).
- Rank and saturation in the floor table: these come from PARI `ellrank` and `ellsaturation` up to
  200, so that table is numerical.
- The author's later untracked files (listed at the top).
- Lean: no Lean certification is claimed in PART3.

## Reproduction

From this folder; `gp` is PARI/GP 2.17, and the Python scripts need only plain `python3`.

```sh
nice -n 19 gp -q part3_heights.gp < /dev/null > part3_heights.out     # about 3 s
nice -n 19 gp -q part3_packets.gp < /dev/null > part3_packets.out     # about 11 s, up to 2 GB of PARI stack
nice -n 19 python3 -B part3_words.py > part3_words.out
# author's certificate, from stage0/gap-index/
nice -n 19 python3 -B verify_rank_one.py
```
