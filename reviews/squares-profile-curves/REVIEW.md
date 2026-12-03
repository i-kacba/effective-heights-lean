# Referee report: rational points on the first single-axis profile curves (`squares/profile-curves/REPORT.md`)

Subject: [`squares/profile-curves/REPORT.md`](../../squares/profile-curves/REPORT.md) and its six scripts
(`triangles.py`, `five.py`, `crosscheck.py`, `characters.py`, `divisors.py`, `slice.gp`), as committed at
`628671d`. The folder is unchanged since. I refereed it adversarially: I re-derived the plane equations, the 3-adic
exclusion, the count of 177, the (0,5,1) descent, its genus and the rank bound with my own code, which shares no code
with `squares/`. Then I read the author's justifications line by line and replayed all six scripts.

## Verdict

**I could not break it. There is no clear defect: claims (i), (ii) and (iv) hold as stated, and so does (iii)
except that its genus 25 is only partly verified (below).** Claim (i) is the exclusion at
every height, and it is airtight. I re-derived the plane equation of `(1,4,5)` from the chord-and-tangent law, and
it is identical to the author's. Every nonconstant monomial of that equation has `v_3(coefficient) + degree > 1 =
v_3(constant)`, so it has no zero on the disc `d, s ∈ 3Z_3` that every primitive board occupies. The formal-logarithm
refinement is correct. My count of its exclusions from the definition gives exactly the same 177 profiles as this
report and as the other author's sieve.

For `(0,5,1)` I reproduced independently:

- the graph `1+s = (A/B)^2` with the printed `A, B`;
- the five square classes over `Q`, constants included;
- the genus 569 by Riemann–Hurwitz, and the formula `24q² − 31` for `q = 3, 5, 7, 9`;
- the descent to `G/Q(√2)`, which captures every placement and sign;
- `rank J(G)(Q(√2)) ≥ 3`, with my own Cantor arithmetic giving the same `F_3` rows at the same primes, and rank 3 from
  sixteen further split primes.

For `(2,3,5)` and `(2,5,3)` I reproduced the residue discs at 43 and the open 2-adic and 3-adic points exactly.
The genus-25 quotients rest on the written argument of §2, which I did not re-derive line by line. Its plane-genus
formula agrees with every independent Singular value on record (refereed for `q = 6, 14`). Its quotient formula is
confirmed modularly only at `q = 6`; see [§3](#3-claim-iii-the-triangles-235-and-253). This is the one place where
the evidence is thinner than the report's label.
The Pell family is correct, with the precise scope stated in [§4](#4-claim-iv-the-pell-family). The fixable points
below are wording and labels only.

## 1. Claim (i): `(1,4,5)` and the 177

### 1.1 The required disc (re-derived)

Write the cells as `m + iS + jD`, `m = e²`. A three-term progression of residues mod 3 that are all squares (0 or 1)
is constant, so `3 | D` and `3 | S`. All cells are then `≡ m (mod 3)`. If `3 | m`, all nine cells are divisible by
3, hence by 9, and `9 | m, S, D`, contradicting primitivity. So `m` is a 3-adic unit, and `d = D/m, s = S/m ∈ 3Z_3`.
The same argument mod 4 and 8 gives `24 | D, S`. All cells are units at 3, so no cell is zero, every ordinate
`y_i` (product of three cell roots) is a 3-adic unit, and every mark is nontorsion: on a congruent-number curve
`y ≠ 0` forces infinite order.

The marks on `E_D` have `x = m + iS`. After the twist to `y² = x³ − x` (over `Q(√D)`) their abscissae are
`X_i = (1 + is)/d`. The multiples have `x([n]P) = R_n(X)`, scaled back by `D`. The abscissae of three points with
`±U ± V ± W = O` satisfy `(u₁u₂ + u₁u₃ + u₂u₃ + 1)² = 4(u₁ + u₂ + u₃)u₁u₂u₃`. I checked this by hand against the
symmetric biquadratic of the addition law, and in code on `x(P), x(kP), x((k+1)P)`. This equation covers all
ordinate signs. The variants are handled as follows:

- Endpoint reversal `(5,4,1)` is `s ↦ −s`.
- Transverse reflection is `d ↦ −d`; the factor is even in `d`.
- The other axis uses `E_S` with `X_j = (1 + jd)/s`, so its equation is the same polynomial with `d, s` exchanged.
- At a physical point the denominators are nonzero, because the marks are nontorsion and `d ≠ 0`.

So a board with the relation lies on the nonboundary factor `F_c`.

### 1.2 The plane equation, independently

[`plane.py`](plane.py) computes `x([n]P)` over `Q(X)` by repeated chord and tangent. It does not use division
polynomials or `ellxn`. It checks the duplication formula and six three-point identities, then forms and factors the
cleared Kummer equation. Results:

| Profile | Raw eliminant | `F(0,0)` | `∂_dF(0,0)` | `∂_sF(0,0)` | No zero on `(3Z_3)²` |
|---|---|---:|---:|---:|---|
| (1,4,5) | `4 d² s F` | −120 | 0 | −5511 | yes |
| (5,4,1) | `4 d² s F` | 120 | 0 | −5511 | yes |
| (2,3,5) | `d² s F` | −840 | 0 | −34079 | no (expected) |
| (2,5,3) | `d² s F` | 120 | 0 | 769 | no (expected) |

All three factors are identical, coefficient for coefficient, to those of `squares/effective/curves.py`. The
criterion in the last column is checked on **every** monomial, so it does not rely on the degree-two truncation of
the report's argument. `−120 = 3·(−40)`, `−5511 = −3·1837`, and the factor is even in `d`. So on `d, s ∈ 3Z_3`,
`F ≡ −120 ≡ 6 (mod 9)` and `v_3(F) = 1`.

### 1.3 The uniform refinement (re-derived)

Align the ordinates mod 3. All aligned marks then reduce to the same smooth point `(m, y_0)` of the cuspidal
reduction `y² = x³`, whose smooth locus is `G_a(F_3)`, so `3 | C`. If `C = 0`, then `aT_- + cT_+ = O` with
`T_i = P_i − P_0` in the kernel of reduction. Applying the formal logarithm gives `a·log T_- + c·log T_+ = 0`;
additivity is used, injectivity is not.

On the residue disc of `P_0`, translation invariance of `ω = dx/2y` identifies `log(P − P_0)` with the integral
from `P_0`. With `x = m(1+v)` this integral is `(m/2y_0)·I(v)`. The integrand is
`(1 + w)^{−1/2}`, where `w` is a 3-integral power series with `w(0) = 0` and `w ≡ v³ (mod 3)`, because `3 | d`.
The binomial coefficients `binom(−1/2, n)` are 3-integral. This gives integral coefficients `α_k`, with
`3 | α_1, α_2`. The valuation bounds hold term by term:

- `k = 1`: `1 + h`;
- `k = 2`: `1 + 2h − 1 = 2h ≥ h + 1`;
- `k ≥ 3`: `kh − v_3(k+1) ≥ h + 1`.

So `I(±s) = ±s(1 + O(3^{h+1}))`, and then `c − a = aε_- − cε_+` gives `3^{h+1} | Δ`. The aligned branch of the square
root is the one with `y ≡ y_0`, which matches. For `(1,4,5)` the signed sums are `10, 0, 2, −8`, so only `(1,4,−5)`
is admissible, with `Δ = −6`, and `9 ∤ 6`. The other author proves the sharper `v_3(Δ) = s + 1` by the same logarithm
(`squares/profiles/REPORT.md` §2). The two are consistent.

### 1.4 The 177 (recomputed and compared exactly)

[`table177.py`](table177.py) applies the definition to each of the 20,349 survivors of the table: survival at `h = 1`
requires some signing with `3 | C ≠ 0`, or with `C = 0` and `9 | Δ`. Since the conditions only strengthen with `h`,
failure at `h = 1` is exclusion at every height. It finds **177**, all with three coefficients prime to 3, balanced
(`2·max = sum`), and with `9 ∤ Δ`. The set is **identical** to the set in this report's replay and to the set computed
by the other author's code in `squares/profiles/crosscheck.py`. That code takes the union of its residual and removed
files, which is exactly the 20,349. The first are `(1,4,5), (5,2,7), (7,1,8), (1,10,11), (4,7,11), (4,11,7)`. No
table survivor fails the basic `3 | C` test. The table's survivors of norm at most five are exactly `(1,3,2), (1,3,4),
(3,1,4)`, which the refereed norm-five lemma removes, and the four profiles named in the report.

## 2. Claim (ii): `(0,5,1)`

**Graph and square classes.** In [`zero51.py`](zero51.py), my own `x([5]P)` at `x(P) = 1/d` satisfies
`d·R_5(1/d) = (A(d²)/B(d²))²` with exactly the printed `A, B`. For each of the eight cell ratios on the graph I
searched the 32 products of the generators `1 − d`, `1 + d` and `C_j = ((2+jd)B² − A²)/(1+jd)`. Exactly one product
times the cell is a perfect square in `Q[d]`, constants included. So the cells generate 32 classes over `Q`, the
constants are rational squares, and the eight geometric root components are each defined over `Q`. The row-`+1`
classes agree with row 0 only up to `1 − d²`, since `P_0` is defined over `Q(d, √(1−d²))`. This does not change the
generated field, and the exact search confirms it.

**Genus 569 and the formula.** The `C_j` are squarefree of degree `q² − 1`, pairwise coprime and prime to `1 ± d`.
Infinity is branched through `1 ± d`. This gives `3q²` branch places, each with inertia of order two, and
Riemann–Hurwitz gives `2g − 2 = 32(−2) + 16·3q²`, that is `g = 24q² − 31`. This holds for `q = 3, 5, 7, 9`, where the
genera are 185, **569**, 1145 and 1913. The author's 28 positive character genera also sum to 569.

**No elliptic quotient over `Q`.** The `(Z/2)^5` cover has Jacobian isogenous over `Q` to the product of its 31
character Jacobians (Kani–Rosen). The reflection `d ↦ −d` maps a character curve to its mirror exactly, so reusing
certificates for mirrors is legitimate. I replayed `characters.py`: 28 characters certified, at `p = 3` except
`C_{−1}C_0C_1` at `p = 5`, in 114 s. As an independent spot-check, [`charspot.py`](charspot.py) builds the full
`L`-polynomial of `y² = C_0` (genus 11) at `p = 3` from brute-force counts over `F_{3^k}`, `k ≤ 11`. It equals PARI's
`hyperellcharpoly`, and it has no factor `Z² − tZ + 3`. The other 27 rest on PARI with the author's two-Newton-sum
check.

**Descent to `G`: every board is captured.**

- The relation `P_+ = ±[5]P_0` gives `1 + s = (A/B)²`.
- The cells of the multiplied row are then automatic.
- The middle cell of the remaining row is `1 − s = (2B² − A²)/B²`. On a board it is a nonzero rational square.
- Endpoint reversal `P_- = ±[5]P_0` exchanges the roles of `1 ± s`, with the same equation.
- `d ↦ −d` leaves `T = d²` fixed.
- On the other axis the same argument runs with `T = s²` and `1 ± d`.
- The 2-adic and 3-adic hypotheses used (`8 | d`, or `8 | s` on the other axis) hold on every primitive board.

I checked the descent step by step:

- With `d = a/b`, `8 | a`, `b` odd, the values `A_0, B_0` are odd.
- `Res(A, B) = −2^75`, recomputed; a prime dividing `b` cannot divide both, because the leading coefficients are 5 and 1.
- `A_0² − 2B_0² = −(B_0 z)²` with `z² = 1 − s`.
- `Z[√2]` is a PID, so the coprime conjugate factors are units times squares, and the negative norm forces the unit
  to be `±ε`.
- The sign is `+`: `(1 + 5√2)/ε = (1 − 2√2)²`, `T ∈ 64Z_2` keeps the class, `b^{12}` is a square, and `−1` is not
  a square in `Q_2(√2)`.

So **every** physical point of the profile gives `(T, V) ∈ G(K)` with `T ∈ (Q^×)²`; this is the meaning of
"rational-square parameter". The three printed points lie on `G`. Their parameters `T = 0, 1, 4` are degenerate or
outside the positive chart. The 23-adic exclusion of `d ≡ ±11` is correct under both embeddings.

**Rank at least three.** [`rankG.py`](rankG.py) works entirely in plain Python. It counts points over `F_p` and
`F_{p²}`, runs Cantor composition and reduction after moving a rational root to infinity, and maps
`D_t = 2[(t, V_t) − ∞]` into the 3-part. It reproduces the orders `87, 2937, 5289` and `55`, and the rows
`(1,2,2), (1,2,0), (1,0,2)`, whose determinant is `2 (mod 3)`. Sixteen split primes below 400 with `3 ‖ #J` give
rows of total rank 3 over `F_3`, so the conclusion does not depend on the choice of primes.

The argument is valid. Torsion injects at both primes above 7, which are unramified and of good reduction. Since
`gcd(87, 55) = 1`, `J(G)(K)` is in fact **torsion-free**, which is stronger than the report's "no 3-torsion". A
primitive relation modulo torsion would be a nonzero vector mod 3 killed by an invertible matrix. So
`rank J(G)(K) ≥ 3`, with the `D_t` 3-saturated in their span.

The report's remarks on Chabauty are accurate. Rank `≥ 3 > [K:Q](g − 1) = 2` defeats plain Chabauty over `K`. The
`T`-rational restriction-of-scalars method needs rank `≤ 3`, so at rank exactly 3 it would be borderline-possible,
and the report claims no more.

**Simplicity of `J(H)/Q` and `J(G)/K`.** Replayed in `five.py` and `crosscheck.py`, whose point counts are
independent of PARI. The resultant criterion for absolute simplicity is correct: an irreducible Frobenius polynomial
whose roots have no root-of-unity ratios stays irreducible over every residue extension.

## 3. Claim (iii): the triangles 235 and 253

**Residue discs at 43** ([`discs43.py`](discs43.py), using my own plane equations). There is no board with `43 | m`:
opposite cells `v, −v` would both be residues, but `−1` is a nonsquare mod 43. With `m = 1` the residues with all nine
cells square-or-zero and `F ≡ 0` are `(0,3)` for 235 and `(20,20), (23,20)` for 253. The partials are `(0,32),
(41,0), (2,0)`, and every cell is a unit. This matches the report exactly. These residues are in the normalised
orientation: the relation on the `D`-axis with endpoints in the listed order. With reversed endpoints the board
residues are `(0,40)` and `(20,23), (23,23)`. The two 253 discs are exchanged by the transverse reflection `d ↦ −d`.

**Local 2-adic and 3-adic points.** These follow from `F(0,0) = −840, 120` (`v_2 = 3`, `v_3 = 1`) and the unit
`∂_sF(0,0)`. Evenness in `d` gives `F(d,0) ≡ F(0,0)` mod `2^6` for `d ∈ 8Z_2`, and mod 9 for `d ∈ 3Z_3`. The cells are
`≡ 1` mod 8, respectively mod 3. These are genuine open local points on the plane curve with all cells local
squares, consistent with the cusp tests (`C = 4` at 2, `C = −6` at 3 for 235).

**Genus 25.** This rests on the "Proved here" intersection-theoretic argument of §2: `g(C) = 3q − 5`, twelve fixed
branches, `g(B) = (3q − 10)/2`, six CM-fixed branches, and `g(U) = (g(B) − 2)/2`. I did not re-derive its singularity
analysis line by line, and I could not compute the genus of the degree-73 curves directly: Singular's `genus`, even
over `F_32003`, did not finish in 25 minutes on the 235 quotient. The evidence I have is this.

- **Plane formula.** `g(B) = (3q − 10)/2` agrees with every independent value on record for a balanced profile. For
  `112, 123, 132, 213` the Part 5 referee computed base genera 4 and 16 with Singular from their own group-law
  curves. For `134` and `314` Part 6 reports 34, unrefereed. For `121` the referee's 3 is the excluded case where the
  signed vector is proportional to `(1,−2,1)`, so it does not test the formula.
- **Quotient formula.** In [`genus_check.out`](genus_check.out), Singular over `F_32003` gives plane genus 4 and
  quotient genus 1 for `(1,1,2)`, exactly as the formulas predict. For `123, 132, 134` both runs timed out after 20
  minutes.

So the quotient formula `g(U) = (g(B) − 2)/2`, which yields 25, is confirmed computationally only at `q = 6`. For
`q = 38` it rests on the written fixed-branch count. A wrong count would change the stated genus, but not the
finiteness, the local points or the 43-adic discs: any `g(U) ≥ 0` is consistent with those. `triangles.py` replays:
degrees 81/73/73, the gradient-factor test, root rank 4 and augmented rank 5 with witnesses.

## 4. Claim (iv): the Pell family

Correct. On the graph `1 + s = d·R_n(1/d)` the value at `d = 0` is `1/n²`. I checked that `B_n(0) ≠ 0` for
`n = 3, 5, 7, 9`; for `n = 5`, `A(0)/B(0) = 1/5`. The boundary rows are `1/n², 1, 2 − 1/n² = k²/n²`, all nonzero
rational squares, and the graph is regular there. So at each place `v`, all nine cells are `v`-adic squares for `d`
close to 0, which gives exact local points with distinct entries for `d ≠ 0` small, and positive entries at `∞`.

Pell `n` are odd and prime to 3: the recurrence `n_{r+1} = 6n_r − n_{r−1}` runs `1, 2, 2, 1, …` mod 3. So
`n² ≡ 1 (mod 24)` and `s_0 = (1 − n²)/n² ∈ 24Z_{(2,3)}`, and the points lie in the primitive 2- and 3-adic chart, not
just somewhere 2-adic. The middle-cell quotient degree `(n² − 1)/2` holds for `n = 3, 5, 7, 9`, with no repeated
roots there.

**Exact scope of "distinct local boards at every place".** For each fixed Pell `n` and each place `v` separately
there is an open `v`-adic arc of points on the exact `(0,n,1)` root curve. Along it the nine cells are nonzero,
distinct `v`-adic squares in the primitive chart, and positive at `∞`. All arcs accumulate at the one rational
boundary board `(k², n², 1)`. The statement makes no claim on:

- a single global or rational object;
- the local rank of the opposite axis (that is in `squares/profiles/REPORT.md` §5);
- Mordell–Weil sieves using global classes, which the report explicitly leaves possible.

Because the root curve has a rational boundary point, adelic points exist trivially. The content is that they can be
taken in the nondegenerate chart. The conclusion "no test that only asks for local points can exclude these words"
is then right.

## 5. Opening summary and inputs

The opening paragraph claims nothing beyond the body. Its single "Proved here" label covers sentences of different
status:

- The list of remaining norm-five profiles rests on the refereed single-axis table and the refereed norm-five lemma.
- The genus 25 is a written proof plus exact certificates, not refereed here line by line.
- The rest is proved here.

Inputs used:

- THEOREM.md (refereed): board arithmetic, marks, cusp and depth lemma, parity.
- The single-axis table and its independent replay (refereed).
- The Part 5 square-class method (refereed).
- Part 6 genera 565 (unrefereed, comparison only, labelled).
- The sector-23 subpower count, labelled "pending review" but in fact refereed (`reviews/squares-sector23/REVIEW.md`).
- Sector-23 Part 2 §§5–7 (labelled unrefereed; used only for comparison and for the identification of curve (12),
  which is a separate statement and not used in (i)–(iv)).
- Faltings, Fermat's rank-zero theorem, Kani–Rosen (standard).

No earlier-attack result enters (i)–(iv) beyond the refereed THEOREM.md inputs.

## Findings

**Clear defects.** None.

**Fixable gaps (wording and labels).**
1. §2, paragraph "Refereed elsewhere / uses an unrefereed report": the sector-23 subpower count is refereed. Replace
   "pending review" with a link to `reviews/squares-sector23/REVIEW.md`. `squares/OBSTRUCTION.md` already notes this.
2. §1, residue discs at 43: state the normalisation (relation on the `D`-axis, endpoints as listed, `m = 1`). Note that
   the two 253 discs are exchanged by `d ↦ −d`, so each profile has one disc up to the board symmetries.
3. Opening paragraph: give per-sentence evidence labels, as listed in §5 above.
4. §3, descent: say once that the other axis (`T = s²`) and reversed endpoints give the same curve `G`. The proof
   covers them, but the text only treats `P_+ = [±5]P_0` on the `D`-axis.

**Weak concerns.**
- The genus-25 and root-genus entries for 235/253 rely on a long written argument (singularities, fixed branches,
  nine branch places). This review checked it only for consistency with independent values at smaller `q` (§3). The
  CM-quotient count of six fixed branches is confirmed computationally only at `q = 6`. Label the genus 25 as
  "written proof, computer-checked at small norm" until a direct computation or a line-by-line check exists.
- "No elliptic quotient over `Q`" for the genus-569 component rests on PARI's `hyperellcharpoly` for 28 curves of
  genus up to 36, with first-two-Newton-sum checks and one full independent spot-check (genus 11).

**Optional remarks.**
- `J(G)(K)` is torsion-free (`gcd(87, 55) = 1`). Stating this simplifies the rank paragraph.
- The phrase "3-saturation in the rational span of the three classes modulo torsion" would read better as "the
  subgroup they generate is 3-saturated in `J(K)`".
- The `(1,4,5)` row of the §2 table is moot after (i); it could be marked "excluded".

## What I did not check

- The intersection-theoretic proofs of §2 line by line: triangle genus, node and triple-pole analysis, gradient
  elimination, fixed branches, the nine branch places. The squarefree-cubic and gradient-factor computations were
  replayed only.
- The rank-4 square-class certificates for the triangle root covers (replayed only), and the class-number
  certificate (replayed only).
- `slice.gp` (fixed `E_4896` slice; replayed: ranks `[3,3]` and `[1,3]` as reported).
- The general growing-genus proof in §4 (examples `n = 3, 5, 7, 9` only).

## Reproduction

From the repository root, with Python 3 (cypari2, python-flint, SymPy), PARI/GP and Singular:

~~~sh
scratch="$(mktemp -d)"
cd reviews/squares-profile-curves
nice -n 19 python3 -B plane.py --compare      # plane equations from the group law; 3-adic test; identity with curves.py
nice -n 19 python3 -B table177.py --compare   # 177 by definition; equality with both other implementations
nice -n 19 python3 -B zero51.py               # (0,q,1): classes, genus 24q^2-31, descent, 23-adic discs
nice -n 19 python3 -B rankG.py                # rank J(G)(Q(sqrt2)) >= 3 with own Cantor arithmetic
nice -n 19 python3 -B discs43.py              # residue discs at 43
nice -n 19 python3 -B charspot.py             # full L-polynomial of one character, brute force
for p in 112 123 132 134; do nice -n 19 python3 -B genus_check.py Singular $p 1200 >> "$scratch/genus.out"; done  # slow; 112 finishes
cd ../..
for s in triangles five crosscheck characters divisors; do nice -n 19 python3 -B squares/profile-curves/$s.py; done
nice -n 19 gp -fq -s 64M squares/profile-curves/slice.gp < /dev/null
~~~

Outputs: [`independent.out`](independent.out) (the first five referee scripts), [`charspot.out`](charspot.out),
[`genus_check.out`](genus_check.out), [`author_replay.out`](author_replay.out) (all six author scripts, all passing).

## Statements safe to put in the README

Paste-ready row (replaces the current "unrefereed" row for this report):

| II | Magic squares of squares, rational points on the first single-axis profile curves. (i) No primitive physical board has ordered coefficient magnitudes `(1,4,5)` on either axis, up to endpoint reversal, at any height (its normalised plane equation is `6 mod 9` on the 3-adic disc `3 \| D, S`, `3 ∤ m` that every primitive board occupies); the stronger 3-adic test (`3^(h+1) \| Δ` for an aligned zero-sum word) excludes 177 profiles of the earlier table at every height. (ii) Three norm-five profiles remain. For `(0,5,1)` each of the eight root components has genus 569 (and `24q²−31` for `(0,q,1)`, checked at `q = 3, 5, 7, 9`) and no elliptic quotient over `Q`; every board on it gives a point of one explicit genus-two curve over `Q(√2)` whose parameter is a rational square, and that curve's Jacobian has rank at least three over `Q(√2)`. For `(2,3,5)` and `(2,5,3)` there are fixed genus-25 quotients with genuine open 2-adic and 3-adic points, and one and two residue discs at 43 (one each up to reflection). Their physical rational points are undetermined. (iii) An explicit infinite Pell family `(0,n,1)` has, at every place separately, local boards with distinct entries on the exact profile curve, so no test that only asks for local points excludes it. The (3,3) theorem remains open | **Refereed** (no defect; (i), the 177, the `(0,5,1)` genus, descent and rank, the discs at 43 and the 2-, 3-adic points reproduced by independent code; the genus 25 is a written proof checked by the referee only against smaller cases) | index 2: refereed | [`squares/profile-curves/`](squares/profile-curves/REPORT.md), [`reviews/squares-profile-curves/`](reviews/squares-profile-curves/REVIEW.md) |

Safe statements with evidence levels:

- **Written proof, independently refereed (re-derived), plus exact computation with independent cross-check.** No
  primitive magic square of nine distinct squares has an exact relation of ordered magnitudes `(1,4,5)` (or
  `(5,4,1)`) among the three marks of either axis.
- **Written proof, independently refereed.** On a primitive board, an aligned exact word with `C = 0` has
  `3^{v_3(step)+1} | Δ`.
- **Exact computation, independently reproduced.** Exactly 177 of the 20,349 table survivors fail that test. All
  have three coefficients prime to 3 and are balanced.
- **Written proof, refereed; exact computation reproduced.** The `(0,5,1)` root components have genus 569. Every
  board gives a `Q(√2)`-point with `T ∈ (Q^×)²` on `G: V² = (A(T) + √2B(T))/(1 + √2)`.
- **Exact computation, independently reproduced.** `rank J(G)(Q(√2)) ≥ 3`, and `J(G)(Q(√2))` is torsion-free.
- **Exact computation with certificate, replayed plus one independent spot-check.** No elliptic quotient over `Q` of
  the genus-569 component.
- **Exact computation, independently reproduced.** 43-adic discs: one for 235, two for 253, which are exchanged by
  reflection.
- **Written proof, checked only against smaller cases** (plane formula against refereed Singular values at
  `q = 6, 14`; quotient formula at `q = 6` only). Genus-25 CM quotients for 235 and 253.
- **Written proof, refereed.** For 235 and 253, every `d ∈ 8Z_2` (resp. `3Z_3`) carries a unique point with
  `v_2(s) = 3` (resp. `v_3(s) = 1`) and all cells local squares.
- **Written proof, refereed.** Pell family: open local arcs of distinct boards at every place, for each Pell `n`.
- **Written proof, refereed.** No test using only local points (at any set of places) can exclude any Pell
  profile `(0,n,1)`.
