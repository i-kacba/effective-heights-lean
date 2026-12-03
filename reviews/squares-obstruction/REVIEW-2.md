# Re-audit of `squares/OBSTRUCTION.md`, with the family document

Under review: [`squares/OBSTRUCTION.md`](../../squares/OBSTRUCTION.md) as it stands at `0f66ca5`, together with
[`squares/profiles/FAMILY.md`](../../squares/profiles/FAMILY.md) as refereed in
[`REVIEW-FAMILY.md`](REVIEW-FAMILY.md). First audit of the page: [`REVIEW.md`](REVIEW.md).

Reading audit. **No computation was run**: the resource condition under which the task allowed one light
verification process was not met.

## Verdict

> **Yes, in a restricted sense that has to be stated with it.** The page and the family document together are
> a precise obstruction **to local and finite-descent methods**, on an explicit family. The family: the
> two-support relations whose two coefficients are two of the three roots of a primitive progression of three
> squares, about `0.41·N` relations of norm at most `N`, the Pell relations `(0,q,1)` among them. The reason,
> a theorem for every member: there are boards over every completion of `Q` with nine distinct non-zero
> squares, the exact relation and local ranks exactly `(2,3)`, converging to a rational degenerate board, so
> no local test at finitely many places, no finite family of torsors unramified at that board and no finite
> Mordell–Weil sieve excludes any member. Each member is one explicit curve, with a rational quotient of genus
> `(a² + b² − 2)/4 − 1`, and members have been excluded one at a time by global arguments. **It is not the
> obstruction for the sector.** Three clauses of the definition hold only in part: "each known mechanism" is a
> theorem for the class just named, a statement about ambient surfaces for fibrations and étale covers, and no
> theorem at all for heights and depths; "small enough to be attacked curve by curve" is true of one member
> and false of the family, which is infinite with genera growing like the square of the norm; and the family
> is not the open sector, which also contains the relations with three non-zero coefficients, two-support
> relations outside the family that pass every test run, and both tails.

## 1. The corrections of the first audit

My first audit listed fifteen numbered items, four of them partly made at the time; the brief counts eleven.
All are applied.

| # | Correction | Applied |
|---|---|---|
| 1 | Both count pairs, with what each rests on; link the two data files | Yes. `33, 233` → `31, 231` → `30, 211` → `28, 203`, checked: `33 − 1 − 2`, `233 − 1 − 21`, then `− 2` and `− 8` |
| 2 | Precision of the full-support counts | Yes: 14,560, 14,531, 14,527 with their precisions and labels; "finite-test lists" |
| 3 | "First pass" labels | Yes for `(0,5,1)` and `(1,0,7)`. The rows for the three-column descent and the signed system say "Refereed"; acceptable for the first, which a second referee has since re-implemented |
| 4 | Step-class corollary is refereed; Heard's floor 34 | Yes |
| 5 | Who checked the three-column test (optional) | Sentence removed |
| 6 | "primitive boards … with an ineffective constant" | Yes |
| 7 | The triangles' genera: what each referee checked | Yes |
| 8 | Unlabelled sentence under "Refereed starting point" | Yes, moved |
| 9 | Anchor | Yes |
| 10 | Two-support bound | Yes |
| 11 | Omitted mechanisms | Yes: full-support descent, second descents, the `(0,q,1)` results, Theorem C, joint rank five |
| 12 | Name the square-boundary family, 30 of 33 and 204 of 233, the eight with neither | Yes |
| 13 | "Work in progress" | Yes, replaced by three concrete computations |
| 14 | Six-square configurations, subsequences | Yes |
| 15 | Title and first line | Yes |

## 2. New points on the page

None changes a mathematical statement.

1. **The page does not link `profiles/FAMILY.md`.** Its opening claims "a precise obstruction to specified
   local methods" and the reader cannot find the proof. Name the methods: local tests, finite descents
   unramified at the boundary, finite Mordell–Weil sieves.
2. **Two statements are made for the Pell boundary only and hold for every member**: "its boundary also lifts
   to the first unit descent" and "The Pell boundary survives the first descent". The analytic continuation
   "at every completion" is likewise proved for every member in `FAMILY.md` (a); before that document it was
   refereed for the 30 members through norm 74 and for the Pell indices.
3. **Stale label.** The feasibility note at `q = 29` (`profile-curves/PART4.md`) is refereed:
   [`reviews/squares-profile-curves/REVIEW-PART4.md`](../squares-profile-curves/REVIEW-PART4.md). The row
   "Quotients and Chabauty" still calls it unrefereed.
4. **Two typographical defects.** In the counts paragraph, `((0,5,1))`. In the row "Full-support unit descent
   and diagonals", the formula has lost its backslashes: it should read
   `\(K_S>\tfrac7{12}\log e+\tfrac76K_D\)`.
5. **Profiles outside the family with no obstruction.** The row on `(0,q,1)` names 3401. Its referee found
   that `6161` and `8399` behave in the same way (no obstruction at odd primes up to 200,000; one
   implementation), and that below 10,000 these three are the whole open non-Pell list. Add them, and say in
   the text that the family is where survival is proved, not the list of survivors. "The eight
   neither-boundary entries … need separate arguments" should be updated when the report on them is committed
   (reported to me, not in the tree: two excluded by a 7-adic argument, six with local certificates up to
   50,000).
6. **"abelian torsors"** in the first row: the refereed statement holds for torsors under any finite étale
   group scheme.
7. **"the refereed Part 4 second descent"**: refereed, first pass.

## 3. What may be reported

> In the open sector (one axis of rank two, the other of rank three) there is now a precise obstruction to
> local and finite-descent methods. For every relation with a zero coefficient whose two other coefficients
> are two of the three roots of a primitive progression of three squares (an explicit infinite family, about
> `0.41·N` relations of size at most `N`, including `(0,q,1)` for the Pell numbers `q = 5, 29, 169, …`), there
> are magic squares of nine distinct squares over the real numbers and over every `p`-adic field, with exactly
> the required relation and ranks, arbitrarily close to a rational degenerate square. So no local test, no
> finite descent unramified at that degenerate square and no finite Mordell–Weil sieve can exclude any of
> them. Each relation of the family is one explicit curve, and only global arguments on that curve can decide
> it; this has been done for `(0,5,1)` and for the relations `(a,0,b)` with `a² + b² = 2·5^{2k}`, leaving
> 27 of the 30 members up to size 74 and 182 of the 204 up to size 500.

**It covers:** every member of the family, at every height; local solubility at every place; all finite
descents unramified at the degenerate board, the first quadratic-unit descent and the second Gaussian descent
among them; finite Mordell–Weil sieves.

**It does not cover:**

- **Full support.** The first open profiles, `(2,3,5)` and `(2,5,3)`, and about 14,500 survivors of finite
  tests through norm 74. No family is identified and no all-place statement is proved.
- **Two-support profiles outside the family that pass every test run:** `(0,q,1)` for `q = 3401` (refereed, to
  `10^6`), `6161` and `8399` (one referee's computation, to 200,000); the eight pairs up to norm 500 with
  neither expression square; the 21 with only the reverse expression square.
- **Both tails**: two supports above norm 500, full support above norm 74.
- **Global methods on single curves** (Chabauty, rank arguments, covers ramified at the boundary). These are
  not obstructed; they are the open route, and their cost grows with the genus.
- **Heights and depths.** The refereed bounds are one-sided. Nothing is proved either way.

**Still resting on first-pass or unrefereed material:**

| Statement | Status |
|---|---|
| `FAMILY.md` (a)–(c) for every member | This review: first pass, by reading and hand derivation, no computation |
| Exclusions of `(0,5,1)`, `(1,0,7)`, endpoints with `c = 5^k`; the first descent | Refereed, first pass. Their reviews ask for a second pass before any outside announcement |
| 25 of 30 and 174 of 204 (`profiles/PART5.md`), `PART6.md`, `PART7.md` | Unrefereed |
| Genus `J/8 − 1` and least-quotient minimality outside `(0,q,1)` | Author's count; refereed for `(0,q,1)` |
| `6161`, `8399` | One implementation |
| The eight pairs: two 7-adic exclusions, six certificates | Not in the tree; not seen |

## 4. Corrections

**For the author of `profiles/FAMILY.md`** (details in [`REVIEW-FAMILY.md`](REVIEW-FAMILY.md) §7):

1. Restate the square-boundary law: sufficient (theorem), not known to be necessary and not expected to be.
   Drop or condition the sentence on survivor density of order `1/N`.
2. §1: the mark carrying the coefficient `b` is `±[a]R`, and conversely.
3. §1: the reverse expression belongs to `d = ∞` (middle column) and `d = ±1` (outer columns).
4. (b): the Hasse–Weil step is an addition to the refereed statement, needed only for integrality at almost
   all places.
5. (c): say why the unit at the boundary is the forced one.
6. (e): `J/4 − 1` is a corollary of refereed branch data outside `(0,q,1)`; `J/8 − 1` is refereed for
   `(0,q,1)` only.
7. §3: "refereed, first pass"; add `6161` and `8399`; update the eight pairs when their report is committed.
8. (d): keep the present wording, and add one line that it is not a theorem about height methods.

**For the author of `OBSTRUCTION.md`:** the seven points of §2, in that order of importance.

**For the README row on `FAMILY.md`:** replace "so fibration and étale-cover arguments are unavailable" by
"so classical fibrations and connected étale covers of the ambient division surfaces are unavailable"; replace
"unrefereed as a whole" by "refereed, first pass (reading audit)".

## 5. A paragraph safe to quote in the README

> **The square-boundary family (open sector, ranks two and three).** A relation `(0,b,a)` or `(a,0,b)` has a
> direct square boundary when `2b² − a²`, respectively `(a² + b²)/2`, is a square. These are exactly the
> placed pairs of roots of primitive progressions of three squares: an explicit infinite family with about
> `0.41·N` members of norm at most `N`, containing the Pell relations `(0,q,1)`. For every member there are
> boards over every completion of `Q` with nine distinct non-zero squares, the exact relation and local ranks
> exactly `(2,3)`, converging to a rational degenerate board. Consequently no local test at finitely many
> places, no finite family of torsors unramified at that board and no finite Mordell–Weil sieve excludes any
> member, and the boundary classes survive the first quadratic-unit descent (refereed, first pass, by reading
> and hand derivation). Each member is one explicit curve of genus `24(a² + b²) − 55`, and only global
> arguments on it remain; they have excluded `(0,5,1)` and the members `(a,0,b)` with `a² + b² = 2·5^{2k}`
> (refereed, first pass), leaving 27 of the 30 members through norm 74 and 182 of the 204 through norm 500.
> This is an obstruction to local and finite-descent methods on this family, not a description of the open
> sector. It says nothing about relations with three non-zero coefficients (the first open profiles,
> `(2,3,5)` and `(2,5,3)`, are of that kind), about height arguments, or about either tail. The family is not
> known to contain every locally surviving two-support profile: `(0,q,1)` for `q = 3401` (refereed, primes up
> to `10^6`) and for `q = 6161, 8399` (one computation, up to 200,000) lies outside it and has no known local
> obstruction.

## What I did not check

- Nothing was computed. Counts are taken from the cited reviews and data files, or recounted by hand where
  `REVIEW-FAMILY.md` says so.
- The unrefereed reports linked from the page (`profiles/PART5.md`, `PART6.md`, `PART7.md`,
  `fibrations/GAUSSIAN.md`, `fibrations/UNTRIED.md`), beyond their summaries.
- Sentences of the page unchanged since the first audit were not re-audited.
