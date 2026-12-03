# Audit of `squares/OBSTRUCTION.md` against its sources

Under review: [`squares/OBSTRUCTION.md`](../../squares/OBSTRUCTION.md) as committed at `507990e`. Auditor of a
different model family from the author. This is a reading audit: every sentence of the page was compared with
the report and the review it links, and with the other reports under `squares/` that bear on it. I did not
re-referee the mathematics of those reports, and I ran nothing beyond counting rows in the data files.

**State of the sources.** The tree moved while I read. I therefore give each label twice where it matters:

- **at `507990e`**, the commit under review;
- **now**, at `10ce108`, which adds five reviews: the multiple-fibres report (`2f742f4`), the profiles
  `(0,5,1)` and `(1,0,7)` and the two-support descent (`53a9d05`, each marked "first pass"), and the
  three-column unit descent (`f9af957`). The page itself is unchanged in every commit up to `10ce108`. An
  uncommitted edit of the page in the working tree already repairs three of the items below; I mark them.

## Verdict

**No sentence on the page states a result that its source does not contain, and no mechanism is called failed
for a reason the source does not support.** What is wrong is of three kinds: counts and "in progress" items
that were already behind the reports in the same tree at `507990e`; evidence labels (one wrong
at the commit, six overtaken since); and omissions, of which the important ones are a refereed mechanism
(the full-support descent), a refereed bound on the two-support tail, and the fact that the Pell profiles are
only one sub-family of the everywhere-locally-soluble two-support profiles.

**Quotable paragraph.**

> `squares/OBSTRUCTION.md` is an accurate status page of the open sector (one axis of rank two, one of rank
> three). It is not yet "a precise obstruction, small enough to be attacked curve by curve". The residual set
> is explicit only in bounded ranges and only at stated finite precision: through relation norm 74 for
> relations with three non-zero coefficients (about 14,500 profiles surviving local tests, not known to be
> locally soluble everywhere), and through norm 500 for relations with a zero coefficient (about 200 placed
> pairs). Above these ranges nothing is listed, and the only control is a lower bound for the centre in terms
> of the norm (`‖c‖∞ < 0.652·log e + 0.226`), not a cap on the norm. The reason a mechanism fails is a theorem
> only for local tests on specified profiles (among them an explicit infinite family, the two-support
> profiles with a rational square boundary, which contains the Pell profiles `(0,n,1)`), for classical
> fibrations and étale covers of the division covers, and for bounded-genus automorphism quotients of the
> `(0,q,1)` curves. For heights and depths it is a feasible relaxed model on a finite range, and for the tail
> it is the absence of a theorem. Two things would turn the page into the obstruction: an absolute cap on the
> relation norm, which would leave a finite list of curves; or a restriction of the claim to one explicit
> infinite family together with a proof, mechanism by mechanism, that each fails on it.

## 1. Sentence by sentence

"Refereed" in the last two columns means: a review in `reviews/` covers the statement and found it correct.
"Author only" means the report is unrefereed.

### Opening paragraph

| # | Sentence (abridged) | In the source, same scope? | Label at `507990e` | Label now |
|---|---|---|---|---|
| 1 | The first unresolved profiles are `(2,3,5)` and `(2,5,3)` | Yes, given the exclusion of `(0,5,1)`: the refereed sieve leaves exactly `(0,5,1), (2,3,5), (2,5,3)` at norm five, and norm `≥ 5` is refereed | No label; rests on an author-only proof | Refereed (first pass) |
| 2 | An unrefereed all-height proof excludes `(0,5,1)` by Chabauty on its rational genus-five quotient | Yes ([`profile-curves/PART2.md`](../../squares/profile-curves/PART2.md)) | "Unrefereed": right | **Stale.** Refereed, first pass: "nothing in it is conditional" ([review](../squares-profile-curves/REVIEW-PART2.md)) |
| 3 | Three-column descent and two individual exclusions leave 31 two-support profiles through norm 74 and 231 placed pairs through norm 500 "on the current lists" | The arithmetic `33 − 2`, `233 − 2` is right for `profiles/PART2.md` and `PART3.md`. **But these were not the current lists at `507990e`:** [`profiles/PART4.md`](../../squares/profiles/PART4.md) and [`PART5.md`](../../squares/profiles/PART5.md), in the same tree, leave **29** through 74 and **204** through 500, both still containing `(0,5,1)`; so 28 and 203 | **Incomplete at the commit**: all of these exclusions were then author only, and the page counted two of them | 31 and 231 are now the counts from refereed inputs; 28 and 203 include Parts 4–5 (author only). The page should give both |
| 4 | The two-support descents leave the full-support list for separate treatment | A statement of organisation; true | — | — |
| 5 | The deeper cusp tests leave 14,531 full-support profiles through norm 74 | Yes, at precision `2^11, 3^6` (referee's computation: 14,634, of which 103 two-support). The sentence omits the precision. [`profiles/PART6.md`](../../squares/profiles/PART6.md), in the same tree, gives 14,527 at `2^12, 3^7` (author only) | Refereed for 14,531; precision missing | same |
| 6 | The bounded lists do not control the tail | True, and the most important sentence of the page | — | — |

### Refereed starting point

| # | Sentence (abridged) | In the source, same scope? | Label at `507990e` | Label now |
|---|---|---|---|---|
| 7 | Each axis has marked rank at least two, and at least one has rank three | Yes ([`THEOREM.md`](../../squares/THEOREM.md); `sector23/PART2.md` §1) | Refereed, twice each: right | same |
| 8 | On a rank-two axis the primitive word has `5 ≤ ‖c‖∞ < 0.652 log e + 0.226`, `e` the primitive central root | Yes, verbatim ([review](../squares-sector23/REVIEW-PART2.md), claim 5; second pass in `squares-rank-floor-second`) | Refereed twice: right | same |
| 9 | Opposite depth `K_S > 0.23 log e`; opposite least Gram eigenvalue `> (log e)/200` | Yes (same review, claim 9) | Refereed twice: right | same |
| 10 | The sector count up to `e ≤ H` is `O_η(H^η)` | Yes, **for primitive boards and with an ineffective constant** ([review](../squares-sector23/REVIEW.md)); for all boards the count is `cH + O_η(H^η)`. The page omits both qualifications | Refereed: right; scope loosened | same |
| 11 | Each odd division cover has local points in the strict chart everywhere; irregularity zero rules out maps to a curve of positive genus | Yes ([review](../squares-covers/REVIEW.md)) | Refereed: right | same |
| 12 | The Pell profiles `(0,n,1)`, `k² − 2n² = −1`, `n > 1`, have open local arcs of distinct square entries at every completion, separately; boundary rows `(k², n², 1)` | Yes, with exactly this scope ([review](../squares-profile-curves/REVIEW.md), §4) | Refereed: right | same |
| 13 | The profile-sieve referee also checked exact local ranks `(2,3)` | Yes ([review](../squares-profiles/REVIEW.md), §4, claim (iii)). The link points to §3 (the designated-prime families), not to §4 | Refereed: right; wrong anchor | same |
| 14 | The first Pell index `n = 5` shows that these arcs can coexist with an all-height exclusion over `Q` | True if `(0,5,1)` is excluded | **Placed under "Refereed starting point" while resting on an author-only proof** | Refereed (first pass) |

### Remaining profiles and curves

| # | Sentence (abridged) | In the source, same scope? | Label at `507990e` | Label now |
|---|---|---|---|---|
| 15 | The independently checked sieve leaves 14,663 profiles through norm 74 at `2^9, 3^5` and the stated odd-prime precision: 103 two-support, 14,560 full-support | 14,663 and the precision: yes ([review](../squares-profiles/REVIEW.md), claim (i)). The split is not in the review; I recounted it from `residual-74.csv.gz`: 103 + 14,560 | Refereed: right | same |
| 16 | The referee finds 14,634 at `2^11, 3^6`, removing 29 full-support profiles | Yes. The 29 are listed in the review and all have three non-zero entries | Referee's computation: right | same |
| 17 | The full-support equation `(Σ u_iu_j + 1)² = 4(Σ u_i)∏u_i` with `X_i = (1 + is)/d` | Yes (re-derived in two reviews) | Refereed: right | same |
| 18 | The two norm-five curves have plane degree 73, normalization genus 52, CM quotient genus 25, 16 root components of genus 853 | Degree 73: reproduced by the referee. Genera 52, 25, 853: the author's written argument; the referee did not re-derive it and could not compute the genus directly | See 19 | same |
| 19 | "The referee checked the genus arguments for consistency and independently reproduced the plane equations and the residue discs at 43" | Accurate, but compressed. The referee's own words: the genus 25 is "the one place where the evidence is thinner than the report's label", confirmed computationally only at a much smaller norm; recommended label "written proof, computer-checked at small norm" | Reads slightly stronger than the review | same |
| 20 | For two supports, equation (12) gives the missing three roots over a rational generator parameter | Yes (`sector23/PART2.md` §7; [review](../squares-sector23/REVIEW-PART2.md), claims 21–22) | Refereed: right (the page gives no label) | same |
| 21 | "The **independently checked** three-column test leaves 33 of 103" | Numbers: yes. At `507990e` the check was a second implementation by the author of another track; the referee later confirmed that the two are independent in the sense of the rules. The proof of the descent was author only at the commit, as row 31 of the page says | Right for the computation | Refereed (first pass); a third implementation agrees on all 103 rows |
| 22 | At norm 500, 233 of 76,050 placed pairs pass through 5000, eight without either square boundary expression | Yes (`profiles/PART3.md`) | Author only (no label on the page) | Reproduced in full by the referee |
| 23 | Both lists still contain `(0,5,1)` and `(1,0,7)` | Yes (checked in the data files) | — | — |
| 24 | `(1,0,7)` is excluded in an unrefereed second descent onto a rank-zero elliptic curve | Yes | "Unrefereed": right | **Stale.** Refereed, first pass, unconditional |
| 25 | An exhaustive second descent on the survivors is in progress | **Out of date at the commit.** `profiles/PART4.md` runs the second descent on all 233 (21 excluded, 212 retained) and `PART5.md` removes 8 more | Stale | Stale |

### Reach of the current methods

| # | Row | In the source, same scope? | Label at `507990e` | Label now |
|---|---|---|---|---|
| 26 | Scalar heights and signed Gram test: the six-square family on `E_4896` has genuine depths, unbounded word norm, and passes local square tests at any prescribed finite set of primes; the exact sign test rejects its large indices | Yes ([review](../squares-sector23/REVIEW-PART2.md), claims 14–16, 20). Two qualifications are in the source and not on the page: the local tests are passed along a subsequence of indices, and the family consists of six-square configurations, not boards | Refereed: right | same |
| 27 | Unrefereed Sector Part 3 identifies the compatible exact sign test on a profile curve with square completion | Yes: on an exact relation curve the single-sign test passes only if all nine cells are squares | "Unrefereed": right | **Stale.** Refereed: "a statement about the test, not about boards … it excludes nothing by itself" ([review](../squares-sector23/REVIEW-PART3.md)) |
| 28 | A numerical kernel off that curve remains open | The source is `sector23/PART4.md` §4, which the page does not link; author only | No label | Author only |
| 29 | Coupling digits and depths: Theorems A and B; a 59-adic example refutes the original valuation range; the size models tested exclude no profile; no impossibility theorem follows | Yes, all four ([review](../squares-depth/REVIEW.md)). The size models are floating-point computations on the 20,349 profiles through norm 74 | "Refereed with corrections": right | same |
| 30 | Local solubility: the extra triadic digit excludes `(1,4,5)` and 177 entries; one certified good prime per residual profile, so no test at that prime alone excludes it; at other primes tests can, as the 29 removals show; Pell profiles have witnesses at every place | Yes, and in the referee's corrected form ("at that prime") | Refereed: right | same |
| 31 | Three-column quadratic descent: excludes `(0,q,1)` for `q ≡ ±3, ±7, ±9, ±11 mod 28` at every height | Yes (the eight classes `3,7,9,11,17,19,21,25`) | "Unrefereed": right | **Stale.** Refereed (`f9af957`, `53a9d05`) |
| 32 | Pell profiles lift to the first descent at every place | Yes; refereed already at the commit ([tail review](../squares-tail/REVIEW.md), claim (iv), with the converse) | Covered by the row's "Unrefereed"; was in fact refereed | Refereed |
| 33 | The second descent for `(1,0,7)` shows that a square boundary does not settle global solubility | Yes | Author only | Refereed (first pass) |
| 34 | Fixed curves and quotients: on the genus-five quotient for `(0,5,1)` the two relevant 3-adic discs hold just the two rational boundary points | Yes | "Unrefereed": right | **Stale.** Refereed (first pass) |
| 35 | The refereed `(0,q,1)` root components have genus `24q² − 31`; smallest positive-genus automorphism quotient `(q² − 5)/4`; maps to a fixed positive-genus target with growing degree remain possible | Yes ([tail review](../squares-tail/REVIEW.md), claims (i), (iii): degree `≥ 8(q²−1)/(g+7)`) | Refereed: right | same |
| 36 | Classical orbifold bases: division covers simply connected; no classical hyperbolic orbifold fibration, no étale cover of positive irregularity; natural pencils negative even with minimum multiplicities; arbitrary minimum-multiplicity pencils open | Yes | "Unrefereed": right at the commit (the review was committed three minutes later) | **Stale.** Refereed ([review](../squares-fibrations/REVIEW.md)). Repaired in the working tree |
| 37 | Step classes and lattice searches: the radius-512 half-coordinate search excludes that box for the 53 rank-two classes through 1,000 | Yes ([review](../squares-classes/REVIEW.md)) | No label; it is refereed | same |
| 38 | "The **unrefereed** step-class corollary gives squarefree parts at least 1254 on a rank-three axis and 34 on the other" | Yes | **Wrong at the commit.** [`reviews/squares-classes/REVIEW-PART2.md`](../squares-classes/REVIEW-PART2.md) was in the tree: "correct, unconditional", with a credit correction (the floor 34 is Heard's Corollary 1.2) | Refereed |

### Work in progress

| # | Sentence | Finding |
|---|---|---|
| 39 | The depth author's conditional word-cap theorem is under correction; an explicit family refutes the common-divisor hypothesis as first stated | **Out of date at the commit.** `depth/PART2.md` in the tree carries the corrected Theorem C (restricted premise, `κ < 23√3/40`), refereed as a conditional deduction; its Proposition 1.4 is unrefereed. Repaired in the working tree |
| 40 | Further second descents on first-descent survivors, including the Pell law and a second descent at `q = 29` | Partly out of date: the second descents for endpoint profiles are written (`profiles/PART4.md`, `PART5.md`); for `q = 29` a computation is specified, not done (`sector23/PART4.md` §3) |
| 41 | A descent for full-support relations and rational-point work on the two norm-five triangles | **Out of date at the commit.** The full-support descent is written and refereed ([`full-support/REPORT.md`](../../squares/full-support/REPORT.md), [review](../squares-full-support/REVIEW.md)). Repaired in the working tree |

## 2. The residual family

### 2.1 What is excluded at every height

| Profiles | Source | Level now |
|---|---|---|
| Every profile of norm `≤ 4` | `THEOREM.md` §3 | Refereed twice |
| `(1,4,5)`; all 161,550 profiles through norm 74 removed by the sieve at `2^9, 3^5` | `profiles/REPORT.md` | Refereed (census reproduced in full) |
| 29 more through norm 74 at `2^11, 3^6` | sieve review | Referee's computation |
| 4 more at `2^12, 3^7` | `profiles/PART6.md` | Author only |
| 70 of the 103 two-support profiles through norm 74; `(0,q,1)` for eight classes of `q` modulo 28, every norm | `profiles/PART2.md`, `sector23/PART3.md` | Refereed (first pass) |
| `(0,5,1)`; `(1,0,7)` | `profile-curves/PART2.md`; `profiles/PART3.md` | Refereed (first pass) |
| `(17,0,31)`, `(7,0,17)`, `(7,0,23)`; 29 placed pairs through 500 in all, `(1,0,7)` among them; endpoint families `(a,0,b)` with `c² = (a²+b²)/2` and `c = 5^k`, `c = 17^r` or `c = 13^r17^s29^t` (`r ≥ 1`) | `profiles/PART4.md`, `PART5.md` | Author only |
| `(0,q,1)` for every odd non-Pell `q ≤ 3399`, and for a set of odd `q` of density at least 99.03% | `sector23/PART4.md` | Author only |

The page reports only part of rows 5–6 and none of rows 7–8.

### 2.2 Which lists are exhaustive, to which norm, at which precision

- **Full support, norm ≤ 74.** Exhaustive as a list of survivors of the stated finite tests: 14,560 at
  `2^9, 3^5` and first digits at the odd primes up to 947 (refereed); 14,531 at `2^11, 3^6` (referee);
  14,527 at `2^12, 3^7` (author only). The referee states that this is **not** a locally minimal list:
  further digits may remove more, and only 11,072 profiles have a certified exact local pair at 2 and 3.
  First entries: `(2,3,5)`, `(2,5,3)`, then `(1,6,5)` alone at norm six.
- **Two support, norm ≤ 74.** 103 → 33 after the first descent → 29 after the second descents of Parts 4–5 →
  28 without `(0,5,1)`. The 28 are in `profiles/remaining-two-support-74.csv`: 23 adjacent profiles `(0,a,b)`
  and 5 endpoint profiles `(a,0,b)`.
- **Two support, norm ≤ 500.** 76,050 placed pairs → 233 → 204 → 203 without `(0,5,1)`; residue tests through
  5000.
- **Beyond these norms.** Nothing is listed.

### 2.3 What is known about the tail

Refereed:

- `‖c‖∞ < 0.652 log e + 0.226` in general, and `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)` if `c` has a zero
  entry. **The second bound is refereed twice and is missing from the page.** Read backwards: norm above 74
  needs `e > 10^49`; a two-support relation of index 29 needs `e > 10^647`; index above 500 needs
  `e > 10^193,000`.
- Opposite depth `> 0.23 log e`; own depth `< 2H/(5√3)`; opposite Gram matrix `≻ (log e)/200`.
- Primitive boards in the sector with `e ≤ H` number `O_η(H^η)`, ineffectively; for each fixed word the
  number is finite.
- If a step class is one of the 53 rank-two classes below 1,000, then `e > 10^272,898`.

Not known: any cap on `‖c‖∞`; any effective bound for `e`; whether the sector is empty.

### 2.4 Is the list of open cores complete?

The four cores named in the brief (full-support relations, the Pell profiles, the two triangles, the 29
two-support profiles) leave out the following.

1. **The Pell profiles are a thin sub-family of a larger explicit family with the same obstruction.** A
   two-support profile whose boundary value at `d = 0` is a rational square has exact local points with
   distinct entries and ranks `(2,3)` at every completion, for the same reason as the Pell profiles (30 of
   the 33 at norm 74; refereed, first pass). Through norm 500 there are 204 such placed pairs with a direct
   square boundary, and their number grows linearly with the norm. The Pell profiles are the members
   with one coefficient equal to 1. The exclusion of `(1,0,7)`, which has such a boundary, shows that the
   family is not immune to global methods.
2. **Two-support profiles with neither square boundary expression** that still pass the residue tests: eight
   through norm 500. Whether they are soluble at every place is open.
3. **The tail in both supports**, which is the actual open core: every primitive profile of norm above 74
   (above 500 with a zero entry) that passes the preliminary tests and is not in one of the excluded
   infinite families.
4. **The count "29"** is the list before `(0,5,1)` is removed, and rests on the unrefereed Parts 4–5. With
   refereed inputs only the number is 31; with Parts 4–5 it is 28.

## 3. The mechanisms

### 3.1 What kind of statement is each "failure"

| Mechanism on the page | Why it does not close the sector | Kind |
|---|---|---|
| Scalar heights and depths | An explicit unbounded family with genuine heights and depths satisfies them | **Theorem about a relaxation**: the family consists of six-square configurations, not boards |
| Exact single-sign Gram test | On a relation curve it holds exactly when the nine cells are squares | **Theorem**: the test restates the problem; it is not shown to fail |
| Depth identity as a size comparison | Size models feasible for all 20,349 profiles through norm 74 | **Finite computation**, floating point; the report says it is not an impossibility theorem |
| Local tests at one prime | Exact local families at a certified prime for each residual profile through norm 74 | **Theorem per profile**, with a computed certificate; says nothing about other primes |
| Local tests at all places | Rational smooth boundary point on the relation curve | **Theorem**, for square-boundary two-support profiles only |
| First quadratic-unit descent | The Pell boundary lifts at every place; other survivors pass residue tests through 307 or 5000 | **Theorem** for Pell profiles; **finite computation** for the rest |
| Chabauty on a fixed quotient | Worked for `(0,5,1)`. Least automorphism-quotient genus `(q² − 5)/4` grows | **Theorem** on automorphism quotients; maps of growing degree to a fixed curve are **open** |
| Classical orbifold fibrations, étale covers | Division covers are simply connected, `q = 0` | **Theorem**; Campana-type bases are **open**, and finiteness over them would itself be conjectural |
| Lattice search, step classes | A finite box for 53 classes; class floors 1254 and 34 | **Finite computation** plus a theorem on the floors; the tails are **open** |

### 3.2 Mechanisms tried under `squares/` that the page omits

| Mechanism | Source | Result | Level now |
|---|---|---|---|
| **Full-support quadratic-unit descent** | `full-support/REPORT.md` | Restrictions proved; the scheduled single-prime tests through 251 exclude no profile (5,695 profiles tested, 8,865 have no scheduled test); for each triangle the two odd division denominators can share only eight explicit primes | **Refereed** (in the tree at `507990e`). The page lists it as "in progress" |
| Second Gaussian descents and split-prime elliptic Chabauty for endpoint profiles | `profiles/PART4.md`, `PART5.md` | 29 placed pairs through 500 and three infinite families excluded; positive-rank quotients leave a rational-square parameter problem | Author only |
| Uniform prime tests for `(0,q,1)`; limit of finite descents and Mordell–Weil sieves at a Pell index | `sector23/PART4.md` | See §2.1; and: twists of any finite set of abelian torsors étale at the boundary point keep strict local points | Author only |
| Quotients of the two triangles | `profile-curves/PART3.md` | Gonality 24; over `Q`, `Q(i)` and `Q(√2)` every curve of positive genus dominated by a root component has genus `≥ 25`; no Mordell–Weil rank known for the genus-25 Jacobians | Author only |
| Geometry of the 29 full-support profiles of norm ≤ 10 | `fibrations/FULL-SUPPORT.md` | No involution quotient of genus ≤ 8 | Author only |
| Diagonal marks, Gaussian factorisation of the steps | `fibrations/UNTRIED.md` | Tests through 251 remove charts, no profile; `K_S > (7/12) log e + (7/6)K_D` on the triangles; size model feasible | Author only |
| Conditional cap from a uniform elliptic gcd estimate | `depth/PART2.md` Theorem C; `tail/REPORT.md` (vi) | Both ranks three for large `e` **if** the estimate holds for board pairs with `κ < 23√3/40`; the unrestricted estimate is false | Refereed as a conditional deduction. On the page only as "under correction" |
| Classical bounded height | `effective/PART3.md` §2 | The sector has joint Gaussian rank five, outside the range `6 − s₀ = 4` of the theorem | Index refereed; this is a limit of the theorem's hypothesis, not a proof that heights are unbounded |
| Centre bounds by step class | `classes/PART3.md` | `e > 10^30038` if neither squarefree part exceeds 20,000 | A review appeared in the working tree during this audit; not read |
| Spacing inequalities near the Pell boundary | `tail/REPORT.md` (v) | Weaker than the height bound | Refereed |

Outside `squares/`, the README records a root-number and Selmer-parity attempt (`exotic/parity`) that gives
no exclusion; unrefereed.

No mechanism on the page is called failed for a reason its source does not support.

## 4. Is the page the obstruction?

No; it is a status page. The quotable paragraph of the verdict gives the reasons. In more detail:

1. **Not explicit beyond bounded ranges.** §2.2 and §2.3.
2. **Not small.** Through norm 74 alone the remainder is 28 two-support curves and about 14,500
   full-support curves. Their genera are large: 1,721 for `(0,5,7)`, 20,153 for `(0,29,1)` with least
   automorphism quotient of genus 209, and 853 for each triangle with least quotient genus 25 and no known
   Mordell–Weil rank. One profile, `(0,5,1)`, has been closed curve by curve.
3. **"Exactly why each mechanism fails" holds for some mechanisms and some profiles only.** §3.1.

**What would make it one.** Either of:

- **A cap on the relation norm.** The conditional Theorem C is the only route on record, and its premise
  (a uniform common-divisor estimate for board pairs) is open; the unrestricted form is refuted. A cap would
  leave a finite, explicit list of curves.
- **One explicit infinite family with a proof for each mechanism.** The candidate is the square-boundary
  two-support family, or its Pell sub-family `(0,n,1)`, `n = 29, 169, 985, …`. Already available for it:
  local points at every place (refereed); the first descent passes at every place (refereed); genus
  `24n² − 31` and least automorphism-quotient genus `(n² − 5)/4` (refereed); heights give only
  `n < 2·sqrt((log e + ½ log 2)/log 1201)` (refereed). Missing: a referee for the statement on finite
  descents and Mordell–Weil sieves; any statement about heights on boards, as opposed to six-square data; and
  any analogue for full-support relations, where no family is identified at all. Even then it would be an
  obstruction to local and finite-descent methods, not to Chabauty-type arguments on single curves.

The README's description of the page ("the explicit residual family of relation profiles, and for each
known mechanism … exactly why it does not close the sector") claims more than the page delivers.

## 5. Corrections for the author

Items marked † are already made in the uncommitted working-tree edit.

1. **Opening counts.** Give both counts and say what each rests on: "33 and 233 after the first descent;
   31 and 231 after the exclusions of `(0,5,1)` and `(1,0,7)` (all refereed, first pass); 28 and 203 after
   the second descents of Parts 4–5 (unrefereed)". Link `remaining-two-support-74.csv` and
   `chabauty-survivors-500.csv`.
2. **Precision of the full-support count.** "14,531 at `2^11, 3^6` (referee); 14,527 at `2^12, 3^7`
   (unrefereed); these are survivors of finite tests, not a locally minimal list."
3. **Labels to change now:** `(0,5,1)`, `(1,0,7)`, the three-column descent and the eight classes modulo 28,
   the signed system on relation curves: "refereed (first pass)". Fibrations: "refereed" †.
4. **Label wrong at the commit:** the step-class corollary is refereed; add the referee's credit note (the
   floor 34 is in Heard's working paper; new here is the floor 1254).
5. **"Independently checked three-column test"**: optional, say who checked: two implementations by
   different authors and, since `53a9d05`, a referee's third.
6. **The count** (sentence 10): "primitive boards … `O_η(H^η)`, with an ineffective constant".
7. **The triangles' genera** (sentences 18–19): "genera 52, 25, 853 by the author's written argument; the
   referee reproduced the plane equations and checked the genus formulas against independent values at
   smaller norm only".
8. **Sentence 14** belongs with the `(0,5,1)` exclusion, not under "Refereed starting point", unless its
   label is added.
9. **Anchor** in sentence 13: `#4-claim-iii-the-pell-family`.
10. **Add the refereed two-support bound** `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)` to the starting point.
11. **Add the omitted mechanisms** of §3.2, at least the full-support descent † (as a table row, with "the
    scheduled tests through 251 exclude no profile; 8,865 of 14,560 profiles have no scheduled test"), the
    second descents of Parts 4–5, the results of `sector23/PART4.md` on `(0,q,1)`, the conditional Theorem C †,
    and the note that bounded height does not apply at joint rank five.
12. **Replace "the Pell profiles" as the named locally soluble family** by "two-support profiles with a
    rational square boundary (the Pell profiles among them)", with the counts 30 of 33 and 204 of 233, and
    mention the eight "neither" survivors.
13. **"Work in progress"**: items 39 † and 41 † are done and refereed; item 25 and half of item 40 are done
    and unrefereed. What is actually pending: a descent for the triangles allowing the eight shared primes,
    a Mordell–Weil computation on the genus-25 quotients, the global computation at `q = 29`.
14. **Six-square family** (sentence 26): add "(six-square configurations, not boards; along a subsequence
    of indices)".
15. **Title or first line**: say that the page is a status page of an open sector and that the residual set
    is listed only through norm 74 (500 with a zero coefficient).

## 6. A paragraph safe to quote in the README

> **Open sector for squares of squares: one axis of rank two, the other of rank three.** Refereed: every axis
> has rank at least two and one has rank three; on a rank-two axis the primitive relation `c` satisfies
> `5 ≤ ‖c‖∞ < 0.652·log e + 0.226` (`e` the primitive central root), and `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)`
> if `c` has a zero entry; the opposite common depth exceeds `0.23·log e`; primitive boards in the sector with
> `e ≤ H` number `O_η(H^η)`, ineffectively. There is no cap on `‖c‖∞`, so the sector is not reduced to a finite
> list. Explicit, through norm 74: the single-axis local sieve at precision `2^11, 3^6` leaves 14,634
> profiles, 14,531 with three non-zero coefficients and 103 with a zero coefficient; these are survivors of
> finite tests, not a list of everywhere locally soluble profiles. Of the 103, 70 are excluded at every
> height by a quadratic-unit descent, and `(0,5,1)` and `(1,0,7)` by Chabauty and by a second descent
> (refereed, first pass); three more exclusions are unrefereed, which would leave 28. The first open profiles
> are `(2,3,5)` and `(2,5,3)`. [`squares/OBSTRUCTION.md`](squares/OBSTRUCTION.md) records this state and what
> each method achieves. It is a status page, not a classification of the obstruction: its lists are bounded
> and at finite precision, the tail above them is uncontrolled, and the failure of a method is a theorem
> only for local tests on two-support profiles with a rational square boundary (the Pell profiles `(0,n,1)`
> among them), for classical fibrations and étale covers of the division covers, and for bounded-genus
> automorphism quotients of the `(0,q,1)` curves.

## What I did not check

- The mathematics of the reports and reviews cited. I compared statements, scopes and labels.
- The unrefereed reports beyond their summaries, section headings and the passages the page relies on:
  `sector23/PART4.md`, `profiles/PART4–6.md`, `profile-curves/PART3.md`, `fibrations/FULL-SUPPORT.md`,
  `fibrations/UNTRIED.md`, `classes/PART3.md`.
- `reviews/squares-classes/REVIEW-PART3.md`, which appeared untracked during the audit.
- Reports outside `squares/` and `reviews/squares-*`, except the README rows mentioned.
- The working-tree edit of the page beyond the three hunks it contained when I looked.
