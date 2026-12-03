# Referee report on the gap marks, part 4 (exact search for four rank-one gap packets)

Report under review: [`stage0/gap-index/PART4.md`](../../stage0/gap-index/PART4.md) with
`enumerate_rank_one.py`, `strip_height_bounds.gp`, `fixed_word_candidates.gp` and the transcripts
`rank_one_*.out`, as on `main` since `a1dd941`. The referee is the same agent that refereed Parts 2
and 3, and is different from the author.

## Verdict

**No significant issues found.** The headline holds as stated.

> There is no positive primitive additive cube grid with nine distinct roots, largest root
> `≤ 10^80`, and at least four rank-one gap packets.

Its evidence level is an exact computation with a proved completeness argument.

1. **The reduction is proved, not just plausible.** "Four rank-one packets" reduces to the searched
   space by two steps.
   - **Choice of primary packet.** At most one packet of type `(1,2,3)` or `(1,2,4)` occurs per
     axis, so four rank-one packets contain one of another type. That packet has a rank-one packet
     on the other axis.
   - **Necessary bounds.** The generator ratio, the indices and the perpendicular relation all
     satisfy bounds derived from the refereed Part 3 inequalities.
   - Every filter in the code is a necessary condition, and I found no class of grids that the
     construction misses. Only the scope limits listed below apply.
2. **No finite classification is used.** PART4 relies only on the shared-row lemma of Part 3, and on
   its extension to the union of the two words whose top two reads are `G, [2]G`.
3. **Replays and an independent check.** All replays reproduce the transcripts. The independent PARI
   enumeration at `10^27` shares no code with the author and uses only the cruder Part 3 bound. It
   finds **exactly the same 672 primitive rank-one strips** as the author's script. Its Gram
   determinant test finds no dependent perpendicular pair, with any coefficients (smallest relative
   determinant 0.94 over all 2,016 pairs). The author's degree-sieve list at `10^27` (87 strips) is
   exactly the referee's strips of maximal index ≥ 4 other than `(1,2,4)`, so the sieve does not
   over-prune.
4. **Implications.** Each implication runs in the claimed direction.
   - Six distinct gap classes and joint gap rank ≤ 8 imply at least four rank-one packets, hence
     largest root `> 10^80`. Contrapositive: every grid of height `≤ 10^80` with six distinct
     classes has joint gap rank ≥ 9.
   - The search says nothing about repeated classes beyond "four rank-one packets", and the report
     says so.
   - The stage-0 index 10 is not affected. "Including on the Habegger open at index ten" is a
     correct restriction of an empty set, not a new statement about the index.

## Per-claim table

| # | Claim (section of PART4) | Verdict | Level of evidence |
|---|---|---|---|
| 1 | Headline: no grid with ≥ 4 rank-one gap packets and largest root `≤ 10^80`, repeated classes allowed | **Correct** | Exact computation with a proved completeness argument. Replayed (identical counts and digest, 15.5 min); independent check of the enumeration and the perpendicular test at `10^27` |
| 2 | §1 reduction to (primary strip, perpendicular pair, relation `[a]P = [b]Q` with `\|a\|,\|b\| ≤ N_Z`) | **Correct** (proved) | Re-derived. Uses the refereed Part 3 bounds (1)–(3) and the shared-row lemma |
| 3 | §1 (1): `H([2^j]G)^{3N²} ≤ 6^{N²}(3Z³)^{4^j}`; `N ≤ N_Z` with `4^{N²} ≤ 3^{N²+1}Z³` | **Correct** | Re-derived from Part 3 (1)–(2); integer roots in the code are exact |
| 4 | §1 height window for relations: `48q/log 2 ∈ [3s−6, 3s+2]`; modular sieve at six primes; exact check | **Correct**, never discards a true relation | Re-derived: window bounds, exact integer square roots, good reduction for `p ∤ 6g` |
| 5 | §1 plane-cubic doubling and chord formulas | **Correct** | Re-derived (Vieta on the chord). Author's self-test replayed; independent Weierstrass arithmetic gives the same strip set at `10^27` |
| 6 | §2 degree `D = i²+j²+k²−Σgcd²+1` | **Correct** | Symbolic strip degree equals (2) for all 19 primitive triples with max ≤ 6 |
| 7 | §2 height loss `H(strip) ≥ B^D/C`, `C = 522; 96,843; 75,059,638; 115,456,965` | **Correct** | Bézout argument re-derived (gcd ≤ lcm of the two chart denominators; archimedean bound on `[−1,1]`). GP certificate replayed. Exact test on all 24,462 coprime ratios with `B ≤ 200`: never violated, smallest slack `log(HC/B^D) ≥ 2.96` |
| 8 | §2 at most one packet of type `(1,2,3)` or `(1,2,4)` per axis; degree sieve keeps a primary packet | **Correct** | `(1,2,4)` is the only admissible signing of `{1,2,4}`, with `G, 2G` on top (Part 3 referee check). The shared-row proof applies to the union |
| 9 | §3 transcripts at `10^27`, `10^48`, `10^56`, `10^80` | **Reproduced** | `10^27` (counts and SHA-256 digest identical), `10^48`, `10^56` and `10^80`: all counts identical, and digests identical where the transcript has one |
| 10 | §3 at `10^27`: no grid with any perpendicular pair of rank-one packets | **Correct** | Replayed; independent enumeration and Gram test (claim 1) |
| 11 | §4 counts: `O(Z^{1/12}√(1+log Z))` for four rank-one packets; `O(Z^{1/6})` strips and `O_ε(Z^{1/6+ε})` boards for one rank-one packet; the five-class branch | **Correct** (asymptotic) | Re-derived. The single-packet and five-class board counts use Programme B's refereed packing envelope |
| 12 | §4 rank arithmetic: `d` classes and rank ≤ 8 give `≥ 2d−8` classes of merged rank one; `d = 6` gives four packets; `d = 5` gives two; `d ≤ 4` gives nothing | **Correct** | Elementary |
| 13 | §5 Lattès argument: at most `82,944·N_Z^{10} = O((1+log Z)^5)` boards with two perpendicular rank-one packets | **Correct** | Re-derived. Two rational maps of different degrees `v²d ≠ u²d` agree at most `(u²+v²)d` times; `d ≤ a²+b²`; the descent of `[n]` to the ratio line has degree `n²` |
| 14 | §5 effective perpendicular index range `M ≤ (1 + 3C_{a,b}/log(4/3))/2` for a fixed first pair | **Correct** | Re-derived from Part 3 (1) and `\|u²−v²\| ≥ 2M−1` |
| 15 | §5 no positive rectangle with a doubled pair on one axis and dependent reads on the other | **Correct** | Re-derived: equal gcds, ratio-height gap `< (log 2)/3`, `q`-gap `< (log 36)/3 < 4/3 < 3·0.4467` (refereed floor) |
| 16 | §5 fixed-word routine (`((1,−3,5),(1,2,3))` and `((1,2,3),(1,2,3))` give no board; the division control returns `(84,756)`) | **Reproduced** | Replayed |
| 17 | §5 transversality proof (Habegger at index one, Faltings) | **Not checked** in detail | Side argument; no claim depends on it |
| 18 | §6 rank-two remarks | **Not checked** beyond the trivial example | Comparison only |

## Findings

### (a) Clear defects

None.

### (b) Fixable gaps

None that affect a claim. One wording point: the opening of §1 calls the Part 3 inputs "Refereed
inputs", but the extension of the shared-row lemma to the union of types `(1,2,3)` and `(1,2,4)`
(§2) is new in PART4. It is a one-line consequence and I checked it here.

### (c) Weak concerns

1. **Scope.** The search covers positive primitive grids with nine distinct roots. The joint-rank
   consequence holds only for six distinct gap classes. With five classes, rank ≤ 8 forces only two
   rank-one packets: the perpendicular case is excluded up to `10^27`, and the same-axis case is not
   searched. With four or fewer classes nothing is forced. PART4 and the README row both say this.
   Summaries must keep "six distinct classes" next to "rank ≤ 8".
2. **Transcript provenance.** The `10^48` and `10^56` transcripts were produced by earlier versions
   of the script, whose header lines differ. The current script reproduces every count, and the
   `10^56` digest, exactly. Nothing is lost.
3. **The counts are asymptotic.** The exponents in §4 and the power of `log` in §5 carry large or
   uncomputed constants (`82,944·N_Z^{10}`; Programme B's envelope). They complement the exact search
   and do not replace it.

### (d) Optional remarks

1. The §5 doubled-rectangle exclusion is tight. It needs `3·0.4467 = 1.3401 > 4/3`, a margin of
   `0.007`, so it depends on Programme B's refereed minimum `0.14904…` on the Fermat curves and not
   only on the elementary floor of Part 3.
2. The degree-sieve constants `C` are conservative. On every ratio with `B ≤ 200`, the actual loss is
   at least `e^{11}` times smaller for the two words of degree 24.

## Verification

### What exactly was searched (question 1)

- **Objects.**
  - A primitive positive additive grid `c_ij³ = P_i − Q_j` with nine distinct positive integer roots
    whose gcd is 1.
  - Its height is the largest root `z`, and the bound `Z` is on `z`.
  - A gap packet is the three reads of one pair of rows or columns.
  - Rank one means the three reads are `±[k]G` for one point `G` of the (torsion-free) Fermat twist,
    with `gcd(k) = 1`.
- **Parametrisation of the primary packet.**
  - The generator `G` is given by its primitive ratio `[A:B]`, sign-normalised to `−B < A < B`,
    `A ≠ 0`, `B ≥ 1`. The ratios `0, ∞, ±1` would give classes 1 or 2, or the identity.
  - Computations are done on the raw twist `b³ − a³ = B³ − A³`. Cube-free reduction is unnecessary
    because shapes are projective.
  - The absolute indices satisfy `i < j < N`, `gcd = 1`, and `N ≥ 4` (`N ≥ 3` for the
    perpendicular-pair run). Each absolute index has at most one positive read up to negation.
  - With the degree sieve, `N = 4` is allowed only for the absolute words `(1,3,4)` and `(2,3,4)`,
    with `B ≤ ⌊(CZ)^{1/24}⌋`.
- **Bounds.**
  - `N ≤ N_Z` (25 at `10^27`, 43 at `10^80`).
  - For `j = 0,1,2`, `H([2^j]G)^{3N²} ≤ 6^{N²}(3Z³)^{4^j}`, from Part 3 (1)–(2). This is valid because
    the largest read of the packet has ratio height at most `z`.
- **Strip.** The six roots are scaled to integers and divided by their content. A strip is kept if
  its height is `≤ Z` (a strip's height is at most that of any board containing it) and its six
  roots are distinct.
- **Perpendicular test.** For each of the three column pairs, the two known reads `P, Q` must
  satisfy `[a]P = [b]Q` with `1 ≤ a ≤ N_Z`, `1 ≤ |b| ≤ N_Z`, `a ≠ |b|` and `gcd = 1`. These are
  necessary, because both reads are multiples of the generator of the perpendicular packet's cyclic
  marked subgroup, with indices `≤ N_Z`.
  - Candidates are filtered by the exact height window, then by good reduction modulo six primes,
    then checked exactly over `Q`. Each step is necessary.
  - No pair passed the exact check, so the completion step never ran.
- **Why the reduction is complete.**
  - Four rank-one packets among `3 + 3` give at least one on each axis.
  - At most one packet per axis has type `(1,2,3)` or `(1,2,4)` (the shared-row lemma of Part 3:
    both types have the reads `G, [2]G` on top). So at least two packets are of another type.
  - Take one of those as primary, transposing if needed. Its perpendicular partner exists.
  - The column order of a strip is the common order of root sizes, so all three column pairs and
    all three positions of the missing row are covered.
- **Could anything be missed by construction?** I looked for grids with ≥ 4 rank-one packets
  outside this space and found none. The space excludes only:
  - signed grids, which are out of scope;
  - grids with repeated classes and joint rank ≤ 8 but fewer than four rank-one packets, which are
    not claimed.

### Replays

| Run | Result |
|---|---|
| `--self-test` | Passes |
| `strip_height_bounds.gp` | Degrees 12, 16, 24, 24 and constants 522, 96,843, 75,059,638, 115,456,965 |
| `--minimum 3 --emit-strips 10^27` (11 s) | 2,177,302 ratios, 672 strips, 2,016 tests, 0 boards; SHA-256 `70ff7c95…` as in the transcript |
| `10^48` (19 s) | 2,102,322 / 733,201 / 321,854 / 11,915 / 35,745, 0 boards: identical to the transcript, which an earlier version produced |
| `10^56` (3 min) | 21,018,334 ratios, 100,619 strips, 301,857 tests, 0 boards; SHA-256 `ef413d1c…` identical |
| `--degree-sieve 10^80` (15.5 min) | 13,256,582 ratios, 1,279,519 strips, 3,838,557 tests, 0 boards; SHA-256 `91557c67…` identical |
| `--degree-sieve --emit-strips 10^27` | 482 ratios, 87 strips, 261 tests, 0 boards |
| `fixed_word_candidates.gp` | `[]`, `[]`, `[[84, 756]]` |

The outputs are in `part4_author_strips27.out`, `part4_author_sieve27.out`, `part4_replay48.out`,
`part4_replay56.out`, `part4_replay80.out` and `part4_replay_small.out`.

### Independent check (`part4_independent.gp`, `part4_words.gp`, `part4_compare.py`)

This check shares no code with the author.

- **Arithmetic.** PARI/GP, short Weierstrass model `Y² = X³ − 432D²`, a hand-written chord-tangent
  law over `Q`. Positivity is tested as `X > 0` and `±Y > 36D`.
- **Bounds.** Only the cruder Part 3 bound `H(G)^{3N²} ≤ 6^{N²}·3Z³`. The doubled-height filters, the
  degree sieve and the modular sieve are not used. So any over-pruning by the author's filters would
  show as a difference.
- **Perpendicular test.** The relative Néron–Tate Gram determinant of the two known reads, which
  detects dependence with **any** coefficients. On the control pair `(P, −3P)` of class 7 it gives
  `−2·10^{−38}`.

Results:

- **`10^7`.** Exactly two strips, both on class 7 with ratio `1/2`: the words `(1,3,4)` (largest
  root 48,070) and `(1,3,5)`, the latter being the Part 3 example `(1,−3,5)`. The author's list
  contains both.
- **`10^27`.** 2,177,302 ratios, 672 strips: **identical** to the author's set.
  - By absolute word the 672 strips are: 570 `(1,2,3)`, 15 `(1,2,4)`, 35 `(1,3,4)`, 7 `(2,3,4)`, and
    45 with maximal index 5–9.
  - The 87 strips of maximal index ≥ 4 and word other than `(1,2,4)` are exactly the author's
    degree-sieve list at `10^27` (minimum index 4). So the height-loss constants do not discard a
    genuine strip there; this sub-range is a real test, because the sieve cuts the ratio bound from
    90 to 28.
  - **Gram test.** All 2,016 perpendicular pairs have relative Gram determinant ≥ 0.9378, far from
    0. So no pair is dependent, with any coefficients. (The two algebraic factors of each gap are
    factored first, so that PARI's global reduction is fast.)
  - **Bounded-coefficient relation test (`part4_relations.gp`).** Using PARI's `E(F_p)` arithmetic at
    three primes near `10^9` and exact checks over `Q`, it finds 0 modular survivors and 0
    relations over all 2,016 pairs. Positive controls `(P, −3P)` and `(2P, −5P)` on class 7 return
    `(3,−1)` and `(5,−2)`.

This sub-range could have failed: a pruning error in the author's height filters, a bug in the
plane-cubic arithmetic or positivity logic, or a missed relation would each have produced a
difference.

### Degree and height loss (`part4_degree.gp`)

- The symbolic strip degree equals formula (2) on all 19 primitive triples with largest index ≤ 6.
- `H(strip)·C ≥ B^D` holds on all 24,462 coprime ratios `A/B` with `B ≤ 200`, for each of the four
  low words. The smallest values of `log(HC/B^D)` are:

| Word | Smallest `log(HC/B^D)` | Attained at |
|---|---:|---|
| `(1,2,3)` | 2.96 | `1/200` |
| `(1,2,4)` | 7.09 | `1/200` |
| `(1,3,4)` | 11.36 | `38/151` |
| `(2,3,4)` | 11.79 | `38/151` |

### Implications (question 4)

- **Six distinct classes.** Joint gap rank is the sum of the six packet ranks (refereed rank rule),
  each ≥ 1. So rank ≤ 8 forces at least four rank-one packets, hence `z > 10^80`.
  - Contrapositive: every grid with six distinct classes and `z ≤ 10^80` has joint gap rank ≥ 9.
  - Correct in this direction only. Nothing says that rank ≥ 9 holds for grids with repeated
    classes, or that four rank-one packets are equivalent to rank ≤ 8.
- **Habegger open.** The 18-mark bounded-height statement on the index-10 open (rank ≤ 8, Part 1) is
  empty below `10^80` for six distinct classes. The index itself, and the open set, are unchanged.
- **Perpendicular pairs.** Up to `10^27` no grid has any perpendicular pair of rank-one packets.
  For five classes this excludes the perpendicular branch of the rank ≤ 8 sector up to `10^27`,
  and only that branch.

## Statements safe to put in the README

Replacement for the row "Gap marks, part 4", ready to paste:

> | I | Gap marks, part 4: exact search for rank-one gap packets. There is no positive primitive additive cube grid with nine distinct roots, largest root `≤ 10^80`, and at least four rank-one gap packets (repeated cube classes allowed; 1,279,519 two-row configurations, 3,838,557 perpendicular tests, none dependent). Up to `10^27` there is no such grid with even one rank-one packet on each axis. Hence every grid with six distinct gap classes and largest root `≤ 10^80` has joint gap rank ≥ 9; for repeated classes nothing beyond the four-packet statement is claimed. Counts: `O(Z^{1/12}√(1+log Z))` grids with four rank-one packets, `O((1+log Z)^5)` with two perpendicular ones (asymptotic, explicit but large constants); a rectangle with a doubled pair on one axis and dependent reads on the other is excluded at every height | **Refereed** (no defect): exact computation with a proved completeness argument; independent PARI enumeration at `10^27` reproduces all 672 strips and finds no dependent perpendicular pair | no | [`stage0/gap-index/PART4.md`](stage0/gap-index/PART4.md), [`reviews/gap-index/REVIEW-PART4.md`](reviews/gap-index/REVIEW-PART4.md) |

Evidence levels for the individual statements:

- **No four rank-one packets up to `10^80`:** exact computation with a proved completeness
  argument, refereed. Inputs are the refereed Part 3 bounds and lemma, the Bézout certificate
  (replayed), and exact integer and rational arithmetic.
- **No perpendicular rank-one pair up to `10^27`:** the same, plus an independent PARI enumeration
  and Gram test.
- **Joint gap rank ≥ 9 for six distinct classes, `z ≤ 10^80`:** the refereed rank rule plus the
  above.
- **The counts `O(Z^{1/12}√log)` and `O((log Z)^5)`:** written proofs, refereed here; asymptotic.
- **No positive doubled rectangle with perpendicular dependence:** written proof, refereed here.
  It uses Programme B's refereed floor `0.4467`.

To reword: nothing is wrong in the current README row. If it is shortened, keep "six distinct
classes" attached to "joint gap rank ≤ 8".

## What was not checked

- The §5 transversality proof through Habegger and Faltings.
- The §6 rank-two remarks.
- Rémond, Habegger and Faltings as literature inputs.
- Signed grids, which are out of scope.

## Reproduction

From this folder (`gp` is PARI/GP 2.17), with the author's commands run from `stage0/gap-index/`:

```sh
nice -n 19 gp -q part4_independent.gp < /dev/null > part4_independent.out   # about 1.5 min
nice -n 19 gp -q part4_words.gp < /dev/null > part4_words.out
nice -n 19 gp -q part4_degree.gp < /dev/null > part4_degree.out
nice -n 19 gp -q part4_relations.gp < /dev/null > part4_relations.out    # needs part4_independent_strips27.txt
python3 -B part4_compare.py part4_author_strips27.out part4_independent_strips27.txt
python3 -B part4_compare.py part4_author_sieve27.out part4_independent_strips27.txt part4_independent_words27.txt
# author's runs (from stage0/gap-index/)
nice -n 19 python3 -B enumerate_rank_one.py --minimum 3 --emit-strips 1000000000000000000000000000
nice -n 19 python3 -B enumerate_rank_one.py --degree-sieve --emit-strips 1000000000000000000000000000
nice -n 19 python3 -B enumerate_rank_one.py --degree-sieve "$(python3 -B -c 'print(10**80)')"
```
