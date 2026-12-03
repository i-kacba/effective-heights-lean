# Referee report: the square-boundary family (`squares/profiles/FAMILY.md`)

Under review: [`squares/profiles/FAMILY.md`](../../squares/profiles/FAMILY.md) as committed at `0f66ca5`.
Referee of a different model family from the author. First pass.

**How it was checked.** By reading and by hand. Each statement the document calls a theorem for the whole
family was re-derived from the definitions or traced to the exact refereed statement it cites. **No computation
was run**: the resource condition under which the task allowed one light verification process was not met.
Where a number rests on a count I say whether I recounted it by hand or took it from a refereed census.

## Verdict

**No significant issues with the theorems. Every statement that `FAMILY.md` calls a theorem for the whole
family is correct, and each is either proved in full there (with the cited argument applying verbatim to
arbitrary members) or is a refereed statement applied correctly.**

Three things need repair. None is an error in a theorem.

1. **The "square-boundary law" must be restated** (§6). Its forward half is a theorem. Its converse, that a
   profile passing the first descent at every place must have a square boundary expression, is presented as
   an open law with a density consequence. The evidence now on record points the other way: `(0,q,1)` for
   `q = 3401, 6161, 8399`, and six of the eight pairs listed in the document, have no obstruction in any range
   computed. The family is the set of profiles for which survival is **proved**, not the set of profiles that
   survive.
2. **One sentence of §1 names the generator multiples the wrong way round** (§1). The formulas that follow are
   right.
3. **Labels** (§7): three statements are corollaries or extensions of refereed statements and are worded as if
   refereed for every member; the exclusions of §3 are refereed "first pass".

| Item | Statement | Verdict | Kind |
|---|---|---|---|
| §1 | Definition; direct boundary `Z(0) = c²/(ab)²` | Correct; the right notion | Theorem, proved there |
| §1 | Reverse expression gives no member | Correct; incomplete as worded | Theorem (rational points of the generator conic) |
| §1 | Parametrisation by `(r, s)`; each placed pair once; infinitude; Pell sub-family `O(log N)` | Correct | Theorem, proved there |
| §1 | Density `(A + 2B)N` with `A = 1/(2π)`, `B = √2 log(1+√2)/π²` | Correct | Theorem; arithmetic refereed earlier, integral re-derived here |
| §1 | Square-boundary law | Forward half correct. **Converse: restate** | Theorem / computation on a finite range that speaks against the converse |
| (a) | Strict local points at every completion, every member, on the primitive charts at 2 and 3, positive at the real place | Correct | **Theorem, complete proof** |
| (a) | Local ranks exactly `(2,3)` | Correct | **Theorem**: the proof of `profiles/PART2.md` §4 is written for arbitrary indices; both key coefficients re-derived here |
| (b) | No local test, no finite family of torsors unramified at the boundary, no finite Mordell–Weil sieve excludes a member | Correct | **Theorem**: refereed statement D, applied correctly through (a) |
| (b) | The adelic refinement by Hasse–Weil | Correct; new in this document | Theorem, standard argument, checked here |
| (b) | Scope sentence | Accurate | — |
| (c) | Boundary classes survive the first descent, all members, all three columns | Correct | **Theorem**; previously "read" by a referee, re-derived here |
| (c) | Boundary classes survive the second Gaussian descent, endpoint members | Correct | Theorem; an instance of (b) plus a soundness remark |
| (d) | The refereed bounds give no cap on the norm; compatibility is scalar | Correct as worded | Restatement of refereed theorems. Not a theorem that height arguments must fail |
| (e) | Root genus `24J − 7` | Correct | Refereed for every coprime odd pair and placement |
| (e) | Rational middle-square quotient, genus `J/4 − 1` | Correct | Corollary of the refereed branch data; refereed as stated for `(0,q,1)` and for seven further profiles |
| (e) | First unit descent, genus `J/8 − 1` | Consistent with every refereed value | Refereed for `(0,q,1)` only; a degree count of the author's otherwise |
| (f) | Division surfaces: simply connected, irregularity zero | Correct | Refereed theorem about the ambient surfaces; nothing specific to the family |
| §3 | 27 of 30 through norm 74; 182 of 204 through norm 500 | Correct | 30 recounted by hand; 204 from the refereed census |
| §3 | The classes modulo 28 do not meet the family | Correct | Theorem (Pell recurrence modulo 28: `1, 5, 1, …`) |
| §3 | Table of smallest open members | Correct | Follows from the parametrisation and the refereed exclusions |

## 1. Definition, parametrisation, infinitude, density

**The direct boundary is the right notion.** A member is a two-support profile whose root curve has a rational
point above `d = 0`. With `R` the Bézout generator and `x(R)` scaled to 1, the normalised abscissa `x_n(d)` of
`[n]R` is regular at `d = 0` with `x_n(0) = 1/n²`: at `d = 0` the curve is the cusp `y² = x³`, on which
`[n](1,1) = (n^{-2}, n^{-3})`. The three rows at `d = 0` are therefore `1/a²`, `1/b²` and the missing middle
`Z(0)`, and a rational lift exists exactly when `Z(0)` is a rational square. `Z(0) = 2/a² − 1/b²` or
`(1/a² + 1/b²)/2`, which is `c²/(ab)²` with `c² = 2b² − a²`, respectively `(a² + b²)/2`. No other boundary
point of the `d`-line can be rational on the root curve: at `d = ±1` a generator cell vanishes and the other is
2, at `d = ∞` the generator conic `α² + β² = 2` has `t² = −1`.

**A wording slip.** §1 says the two supported marks are "`[b]R, [a]R` up to sign, in the positional order of
the coefficients". From `bP_0 = ±aP_+` and `ub + va = 1`, the generator is `R = vP_0 ± uP_+`, and
`P_0 = [a]R`, `P_+ = ±[b]R`: the mark **carrying** the coefficient `b` is `[a]R`. The formulas used afterwards
(`Z = 2x_a − x_b`, the rows `a^{-2}, b^{-2}`, the pair `(U, V) = (a, b)` with `2V² − U² = c²`) agree with
this, not with the sentence.

**The reverse expression.** `2a² − b²` is the value of the missing-cell class of column `j` at the point
`x = −j` of the `x = 1/d` line: at `d = ∞` for the middle column and at `d = ∓1` for the outer columns (it is
the derivative of `Z + j` there, as the genus review records). Those points lie over `Q(i)` and `Q(√2)` on
the generator conic, so a square reverse expression gives no rational boundary point and no statement at
every place; two reversed-only profiles of the census fail at 2. The document's claim is correct. It should
name `d = ±1` as well as `d = ∞`.

**Parametrisation.** With `L = |r² − s² − 2rs|`, `M = r² + s²`, `H = r² − s² + 2rs`: `L² + H² = 2M²`,
`0 < L < M < H`, all odd, pairwise coprime, and prime to 3. Adjacent members have `b = M` and `a ∈ {L, H}`;
endpoint members are `(L, H)`. Conversely a member gives a primitive progression `a², b², c²` (or
`a², c², b²`), whose roots are `L, M, H` for a unique `(r, s)`, through the primitive Pythagorean triple
`((H+L)/2, (H−L)/2, M)`. So each primitive progression of three squares gives exactly three members, and each
member arises once. Checked.

**Density.** The denominator `3N²/π²` is right (coprime odd pairs have density `8/π²` among odd pairs). The
numerator is `P_M(N) + 2P_H(N)` because the norm is `M` for `(L, M)` and `H` for `(H, M)` and `(L, H)`. I
re-derived both areas: `πN/8`, and
`∫_0^{π/4} N dθ / (2(cos 2θ + sin 2θ)) = N log(1+√2)/(2√2)`. With density `4/π²` for coprime pairs of opposite
parity this gives `(A + 2B)N`, `A + 2B = 0.41174`. Consistency with the refereed census at `N = 500`: it has
142 adjacent and 62 endpoint members, so `P_H = 62` and `P_M = 80`, against `63.1` and `79.6`.

**Count at norm 74, by hand.** `M ≤ 74` for twelve pairs `(r, s)`; `H ≤ 74` for nine. So `12 + 2·9 = 30`
members, the 30 direct survivors of the census: 21 adjacent and 9 endpoint.

## 2. (a) Local solubility and local ranks

**Strict local points.** The nine cells are `x_a + jd`, `x_b + jd`, `Z + jd`, regular at `d = 0` with the
non-zero rational square values `1/a²`, `1/b²`, `c²/(ab)²`. Non-zero squares are open in every `Q_v`, so for
small `d ≠ 0` all nine are squares in `Q_v`; the relation holds by construction, since the two supported marks
are multiples of `R`. The three limits are pairwise distinct because `a ≠ b`, so entries of different rows are
distinct, and entries of one row differ by `d`. At the real place all are positive. Scaled by `(ab)²` the
boundary rows are `b², a², c²`: odd and prime to 3, so the board is a unit at 2 and 3, its transverse step is a
difference of two such squares, divisible by 24, and `d ∈ 8Z_2`, `d ∈ 3Z_3` keeps the arc in the primitive
charts used by the sieve. Nothing in this uses a bound on the norm. **Complete.**

**Rank two on the deficient axis.** With `λ = s + d²s⁵/10 + O(d⁴)`, `s = x^{-1/2}`, one has
`x_n = n^{-2} + (n² − n^{-2})d²/5 + O(d⁴)`. For `Z = αx_{n₁} + βx_{n₂}`, `α + β = 1`, `U = n₁^{-2}`,
`V = n₂^{-2}`, I recomputed the `d²` coefficient of `λ(Z)/λ(R)`:

`10 Z_0^{5/2} · [d²] = 1 − (αU + βV)(α/U + β/V) = −αβ(U − V)²/(UV)`.

This is the document's formula. It is non-zero because `αβ = −2` (adjacent) or `1/4` (endpoints) and
`U ≠ V`. So `λ(P_miss)/λ(R)` is not constant, no word outside `Z·c` holds identically, and each such word
holds only on a discrete set. `λ` converges on the whole arc for small `d` (the marks stay on the smooth part
of the degenerating cubic), so no index needs to be cleared on this axis.

**Rank three on the opposite axis.** At `d = 0` the three opposite marks coincide at a non-zero rational
double of the smooth curve `E_{S(0)}`, hence a non-torsion point; a word holding identically has coefficient
sum zero. The logarithm of `Q_j − Q_0` is `jd/(2Y_0) − j²d²(3m² − S²)/(8Y_0³) + O(d³)`; the variation of `m`
and `S` enters only at order `d³`, because both are even in `d`. The first term forces equal end
coefficients, the second forces their sum to vanish, since `3m² − S² > 0` when the rows are positive. So no
non-zero word holds identically.

**The countable union.** For each word and, at the real place, each multiple of the period, the relation is
the vanishing of an analytic function that is not identically zero: by the two jets above, or because its
value at `d = 0` is a non-zero multiple of a non-torsion logarithm, or, on the deficient axis at the real
place, because the period grows like `|d|^{-1/2}` while the logarithms stay bounded. Such a function has
isolated zeros. Countably many discrete sets do not cover a disc of `Q_p` or an interval. **Complete for
every member**: the only facts used are `a ≠ b`, `αβ ≠ 0` and positivity of the boundary rows.

## 3. (b) Finite local tests, finite descents, finite sieves

**Statement D** of [`reviews/squares-sector23/REVIEW-PART4.md`](../squares-sector23/REVIEW-PART4.md) §2.2 reads:
if the root curve of a profile has a rational boundary point that is a limit of strict local points at every
place, then no finite family of torsors under finite étale group schemes unramified at that point, and no
Mordell–Weil sieve with finitely many primes and finite quotients, excludes strict local points. Its referee
already noted that it is not specific to the Pell indices. By (a) its hypothesis holds for every member. The
root cover is étale above `d = 0` for every member, because all nine cells are non-zero there. **Applied
correctly.**

**The Hasse–Weil step** is not in statement D. It is needed only for one refinement: that the local points
can be chosen integral on the strict chart at almost all places, so that they form an adelic point of the
open chart and not only of the projective curve. The argument is sound. The fibre product of the twisted
torsors has a rational point over the boundary; its connected component through that point is a smooth
curve with a rational point, hence geometrically irreducible, of a genus that does not depend on `p`; for
large `p` of good reduction it has `F_p`-points off the finitely many excluded points, and they lift. The
finite set of excluded places depends on the family of torsors.

**Scope sentence.** "Covers ramified at `d = 0`, conditions on a fixed square class of the step, the full
descent set and global Chabauty are outside its scope" matches the referee's four exclusions exactly.

## 4. (c) The two descents

**First descent.** In column `j` the missing cell is a unit square times `2V_j² − U_j²` (adjacent) or
`(U_j² + V_j²)/2` (endpoints), and the descent asks that `U_j + √2 V_j`, respectively `(U_j + iV_j)/(1+i)`,
be a fixed unit times a square, the unit being forced by the dyadic residues. At `d = 0` all three columns
give the integer pair `(a, b)` up to sign, with `2b² − a² = c²` or `a² + b² = 2c²`. For coprime odd integers
the two conjugate factors are coprime in `Z[√2]`, respectively become coprime after removing `1 + i`, so the
factor is a unit times a square in a principal ring. That unit is the forced one: the quotient by it is a
global square, hence a 2-adic square, and the refereed computation shows that the dyadic residues admit only
one unit class. Nearby points have the same residues. So the boundary value is a non-zero square of the
quadratic field in every column, and squares persist on small discs at every place. **Correct for every
member.** The source statement (`sector23/PART3.md` §3, "direct boundary") was marked "read" by its referee,
with the Pell case refereed; this is its first re-derivation.

**Second descent, endpoints.** The factors `f_j(T)` do not vanish at `T = 0`, so the twists
`W_j² = f_j(T)/f_j(0)` are unramified there and carry the point `T = 0`, `W_j = 1`; `T = d²` is a square for
every small `d`. This is statement D for these particular covers. The additional content is that the tuple of
classes `[f_j(0)]` is among those the support calculation allows, which it must be if that calculation is
sound, and which the document's valuation argument shows directly. **Correct.** The exclusions of §3 come from
a rank-zero curve and from elliptic Chabauty, which are global and are not in conflict with this.

## 5. (d), (e), (f)

**(d).** `N < 0.652L + 0.226` and `N < 2·sqrt((L + ½ log 2)/log 1201)` are the refereed bounds; inverted they
give `L > (N − 0.226)/0.652` and `e > 1201^{N²/4}/√2`. Checked. The document says these "give no cap on `N`"
and that "compatibility here is scalar". That is exactly right and should not be read as more: it is the
observation that the known inequalities bound `e` from below, not a theorem that no height argument can work.
The document says so itself, and correctly keeps the six-square configurations apart as a relaxation.

**(e).** `24J − 7 = 24(a² + b²) − 55`, the refereed formula. The 31 quadratic quotients have genera
`(sJ + t)/2 − 1`; I summed them: `(6J − 7) + 3·6J = 24J − 7`. `J ≡ 0 mod 8` because `a² ≡ b² ≡ 1 mod 8`,
so `J/4 − 1` and `J/8 − 1` are integers. The middle class is even in `d`, has `J` private simple branch places
and none at `d = 0` or `∞` (refereed), which gives a squarefree polynomial of degree `J/2` in `T` and genus
`J/4 − 1`. For `(0,q,1)`: `24q² − 31`, `(q² − 5)/4`, `(q² − 9)/8`, all refereed. The table values 17 and 8 for
`(0,5,7)`, 53 and 26 for `(0,13,7)`, 209 for `(0,29,1)` follow.

| Formula | Refereed for |
|---|---|
| `24J − 7` | every coprime odd pair, three placements |
| `J/4 − 1`, as the genus of the rational middle-square quotient | `(0,q,1)`, every odd `q`; otherwise a corollary of refereed branch data |
| `J/4 − 1`, as the **least** positive automorphism-quotient genus | `(0,q,1)` and seven further profiles; open in general, as the document says |
| `J/8 − 1` | `(0,q,1)` only |

**(f).** The relation locus of a member lies in the image of the division cover of class `c mod ℓ`, with the
lift `Q = O`. The refereed theorems (irregularity zero; simply connected) are statements about those surfaces,
and each surface carries every profile of its class, inside or outside the family. The document words this
correctly ("restrictions on the ambient surfaces"). It adds nothing specific to the family, and it does not
touch minimum-multiplicity bases or covers that are étale only on the open chart, as the document says.

## 6. Section 3, and the square-boundary law

**Counts.** Through norm 74 the refereed exclusions inside the family are `(0,5,1)`, `(1,0,7)`, `(17,0,31)`:
27 of 30. Through norm 500 they are `(0,5,1)` and the 21 endpoint rows with `5 | c`: 182 of 204. All 62
endpoint survivors of the census are members, so the subtraction is legitimate. With Part 5: 25 and 174.
The three pure powers through norm 500 are `c = 5, 25, 125`, that is `(1,0,7)`, `(17,0,31)`, `(73,0,161)`.

**Modulo 28.** The excluded classes concern the shape `(0,q,1)` only. Its members are the Pell indices,
`q_{j+2} = 6q_{j+1} − q_j` from `1, 5`: modulo 28 the sequence is `1, 5, 1, 1, 5, 1, …`. Both residues are
among the six allowed classes. Checked on `1, 5, 29, 169, 985, 5741`.

**Table.** The smallest members of each shape follow from the list above: `(0,29,1)`; `(0,13,7)`; `(0,5,7)`;
endpoints `(7,0,17)` and `(7,0,23)` if Part 5 is not adopted, then `(1,0,41)`, then `(23,0,47)`.

**The law.** Three facts now bear on the converse.

1. `(0,3401,1)` has strict local points on the three-column descent at the real place, at 2 and at every odd
   prime up to `10^6` (refereed). Its referee found the same behaviour for `q = 6161` and `8399` up to 200,000
   (one implementation).
2. Of the eight pairs through norm 500 with neither expression square, another author reports, in work not
   yet committed and not seen by me, that two are excluded at every height by a 7-adic lift and that the other
   six have strict local certificates at every odd prime up to 50,000.
3. For every profile, all sufficiently large primes admit strict discs away from the boundary (refereed
   limitation of the residue tests). So the status of each of these profiles is decided by a finite, very
   large, set of primes.

The forward half, "direct membership implies survival at every place", is untouched: it is (a)–(c). The
converse is not refuted, because no profile outside the family is certified at every prime. But nine explicit
candidates for counterexamples exist, and nothing supports it. The sentence "an all-place square-boundary law
would give survivor density of order `1/N`" describes a consequence of a hypothesis that the data do not
favour: among odd `q < 10,000` in the shape `(0,q,1)` there are five Pell members (`5, 29, 169, 985, 5741`)
and three non-members without known obstruction (the referee's list of open indices below 10,000). **Restate as follows.**

> A direct square boundary is sufficient for survival of every local test and of the first descent at every
> place (theorem). It is not known to be necessary, and it is not expected to be: `(0,q,1)` for
> `q = 3401, 6161, 8399` and six pairs of norm at most 500 have neither boundary expression square and no
> obstruction in the ranges computed. The family is the set of two-support profiles whose survival has a
> proved structural reason; the set of locally surviving two-support profiles is larger, and is not described.

The 21 reversed-only survivors through norm 500 are in the same position: they pass the residue tests, and no
all-place statement is proved for them.

## 7. Findings

### (a) Clear defects

None.

### (b) Repairs

1. Restate the square-boundary law as in §6, and drop or condition the density consequence.
2. §1: "the mark carrying the coefficient `b` is `±[a]R`, the mark carrying `a` is `±[b]R`".
3. §1: the reverse expression belongs to `d = ∞` (middle column) and `d = ±1` (outer columns), over `Q(i)` and
   `Q(√2)`.
4. (b): say that the Hasse–Weil step is an addition to statement D, needed only for integrality on the strict
   chart at almost all places.
5. (c): add the reason the unit at the boundary is the forced one (uniqueness of the dyadic class).
6. (e): label `J/4 − 1` and `J/8 − 1` as in the table of §5.
7. §3: "refereed, first pass" for the four exclusions; the reviews say a second pass is required before they
   are announced outside the repository.
8. §3: add `6161` and `8399`; update the eight pairs when the 7-adic report is committed.

### (c) Weak concerns

1. **(d) is not on the same footing as (a)–(c).** For local tests and finite descents the family is a
   theorem-level obstruction. For heights the document proves nothing beyond "the known bounds are one-sided".
   A reader of the README row ("give no cap on the norm") can take it for more.
2. **(f)** is true of every profile, so it is not evidence about the family.
3. **Finiteness per member** is not mentioned: each root component has genus `24J − 7 ≥ 2`, so each member has
   finitely many boards (ineffective).

## 8. Statements I sign

> **F1.** The two-support profiles with a direct rational square boundary are exactly the placed pairs
> `(L, M)`, `(H, M)` (adjacent, centre coefficient `M`) and `(L, H)` (endpoints) for the roots `L < M < H` of
> a primitive progression of three squares. There are `(A + 2B)N + O(√N log N)` of them of norm at most `N`,
> `A + 2B = 0.4117…`.
>
> **F2.** For every member and every completion of `Q` there are boards over that completion with nine
> distinct non-zero squares (positive at the real place, in the primitive charts at 2 and 3), carrying the
> exact relation, with local ranks exactly `(2,3)`, converging to a rational degenerate board.
>
> **F3.** Consequently no test of local solubility at finitely many places, no finite family of torsors under
> finite étale group schemes unramified at that degenerate board, and no Mordell–Weil sieve with finitely many
> primes and finite quotients excludes any member. In particular the boundary classes survive the first
> quadratic-unit descent in all three columns and, for endpoint members, the second Gaussian descent.
>
> **F4.** Not covered: covers ramified at the degenerate board, the full descent set, Chabauty-type and
> rank arguments on a single curve, and height arguments on actual boards. Global arguments of the second
> kind have excluded `(0,5,1)` and every endpoint member with `c = 5^k` (refereed, first pass).

## What I did not check

- Nothing was computed. The count 204 at norm 500, the 21 rows with `5 | c`, and all prime-by-prime
  statements about `3401, 6161, 8399` and the eight pairs are taken from the cited reviews or from the
  orchestrator's brief.
- The unrefereed reports cited in §3 (`profiles/PART5.md`, `PART7.md`) beyond their summaries.
- The proofs of the refereed statements used: statement D, the unit computation of the first descent, the
  branch data behind the genus, the division-cover theorems. I checked that each is applied within its scope.
- The 7-adic report on the eight pairs, which was not in the tree at `0f66ca5`.
