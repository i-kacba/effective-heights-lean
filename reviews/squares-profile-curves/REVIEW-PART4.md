# Referee report: the Pell index 29, and the repairs to parts 2 and 3 (`squares/profile-curves/PART4.md`)

Subject, as committed at `0cffa53` and unchanged since:

- [`PART4.md`](../../squares/profile-curves/PART4.md) with `part4_pell_size.py`;
- the repaired [`PART2.md`](../../squares/profile-curves/PART2.md) and [`PART3.md`](../../squares/profile-curves/PART3.md).

My earlier reports are [`REVIEW-PART2.md`](REVIEW-PART2.md) and [`REVIEW-PART3.md`](REVIEW-PART3.md). This is a light pass: one
verification process at a time, each started with at least 4 GB available, peak 287 MiB.

## Verdict

**No significant issues.**

- **Part 2.** The repairs are applied as I meant them.
- **Part 3.** The repairs are applied as I meant them. Written out, the inertia and homology steps of §2 are
  correct; I re-derived them. Claim (iii), the automorphism group of order 32, moves from "checked for structure" to
  **refereed**, with three named inputs (§2 below).
- **PART4.** It is a feasibility note, and it is worded as one. All its finite claims at `q = 29` reproduce by a
  route independent of the author's:
  - degree 420 and genus 209;
  - irreducibility over `Q`;
  - exactly one rational 2-torsion class;
  - signature `(70,175)`, unit rank 244;
  - the Selmer thresholds 208 and 209.
- **The uniform claim at 3 is correct for every Pell index.** It covers the two physical discs at `(0, ±k)`, good
  reduction of `H_q` at 3, and the final Strassmann step. Per `q` it still needs a rank bound `≤ g − 1`, the
  3-adic logarithms of a spanning set, and an annihilator with a unit constant coefficient (§4 below).
- **One wording gap.** PART4's opening names only the last of those three missing inputs.

## 1. Part 2 repairs

**End-to-middle wording and the two other placements.** The title, the first sentence and the closing sentence of
the disc count now state "an end mark is not `±5` times the middle mark", which is `(0,5,1)` and `(1,5,0)`. A
separate corollary paragraph excludes `(0,1,5)` at 19 and `(1,0,5)` at 2 from the refereed single-axis table,
citing the table and its independent replay, and only then states "no mark is `±5` times another". As meant.

**Even index, support paragraph, §5.**

- **Even index.** The added paragraph is accurate: the three point images span two dimensions because
  `(1−θ)(4−θ)` is a square, ι-images only add the kernel class, and so the total is at most 4 against 5.
- **Support paragraph.** It is now the two-case version: good primes via PS 12.2–12.3, and the primes 89 and
  91842593 via one field factor per residue.
- **§5.** "No CRT product … is empty" is removed.

All as meant.

## 2. Part 3 repairs, and the re-derived §2

**Field of definition, direct branch certificates, labels.**

- **Field of definition.** The opening now reads "a curve `C` defined over `k` admitting a nonconstant map
  `X_k → C` defined over `k`". It states the `Q̄` degree bounds separately, and §4 says "`k`-morphism to a
  `k`-curve". As meant.
- **§6.** It no longer relies on the unrefereed general branch theorem. It states the direct mod-65537 checks, and
  the lift argument is right: preserved degree with squarefreeness mod `p` gives a nonzero discriminant, and
  coprimality mod `p` gives a nonzero resultant. The added "no branch at infinity since `N` is even" is correct,
  because the pole denominators are squares.
- **Labels.** The status labels match my report.

**The expanded inertia step, re-derived.**

1. Near a private branch value `x_0` of `x(V)`, which is not a branch value of `E_V → P¹`, a local section `V(x)`
   picks one representative of each simultaneous-negation pair. The 24 sheets of `X` become pairs `(R, W)`, with
   `R` one of the six roots of `C → E_Q` over `Q = 2V(x)` and `2W = R`.
2. At `x_0` the sextic has a simple transposition. The fibre of `C` over the disc is therefore four unramified
   discs and one disc of degree two.
3. `[2]: E_W → E_R` is étale, so over each simply connected source disc it splits into four copies.
4. The loop therefore fixes the 16 sheets in the four ordinary packets and acts on the two ramified packets by four
   disjoint transpositions, each pairing a sheet of one packet with a sheet of the other. This is exactly the
   statement.

The block count (`binom(5, j−1) > 4` for `2 ≤ j ≤ 5`) and the bound `g(Z) ≥ 1 + 35h` for `j = 1` follow: `h/6`
transpositions at each of 432 points give `2g−2 ≥ 70h`.

**The expanded homology step, re-derived.**

- Write `Λ = π_1(E_R × E_Q)`. The pullback of `[2]×[2]` to `C` has fibre `Λ/2Λ`, on which `π_1(C)` acts by
  translation through `L mod 2`. Connectedness of the halving cover (the square-class rank four) is equivalent to
  `L + 2Λ = Λ`.
- A loop lifts closed exactly when its image lies in `2Λ`. So the image of `π_1(X̃)` in the halved lattice is
  `M = {μ : 2μ ∈ L} ⊇ L`, which still surjects mod 2, and so does its projection to `π_1(E_V)`.
- A connected étale cover of `E_V` of even degree through which `X̃ → E_V` factors corresponds to a sublattice of
  even index containing that projection. Some nonzero character to `Z/2` would kill the projection, contradicting
  the surjectivity.
- The étaleness used here holds because inertia at private points fixes every block that meets all six packets.
- Hence `h = 1` when `j = 6`. With Castelnuovo–Severi this gives the unique pencil. The kernel on the pencil lies in
  `Aut(X/Y) = E[2]_W`, using the unique degree-6 intermediate and the trivial centraliser of `S_6`. The image is
  the order-8 stabiliser of `{0, ±1, ∞}`: six transpositions there against four at private points.

**Status of claim (iii).** The argument is now complete and correct. I classify it as **refereed**, with three
inputs:

- **(a) Geometric monodromy `S_6` of the sextic.** From the Frobenius cycle types `(6)`, `(5,1)` at 17 and the
  simple factor `D_b`. Replayed, and the logic was checked in my PART3 review.
- **(b) Connectedness of the halving cover.** The square-class rank 4 of the first report: certificate replayed.
- **(c) No branching of `C → E_Q` outside the private points.** In two parts:
  - *Away from `Q ∈ E[2]`* I checked this independently here ([`part4_ref.py`](part4_ref.py)). Every repeated
    discriminant factor of the sextic is non-branching. The factors of degree 2, 4 and 21 with multiplicity 2 are
    pairs of ordinary nodes with non-vertical tangents, at two primes each, for both triangles. The factor
    `t² + 6t − 3`, of multiplicity 4, divides the leading coefficient; at `u = ∞` above its roots the curve has a
    tacnode. Its Newton polygon is a single slope-2 segment whose quadratic has distinct roots, checked exactly in
    `Q[t]/(t² + 6t − 3)`. So both branches are graphs over `t`, unramified. The remaining linear factors are `t`
    and `t − 1`.
  - *Over `Q ∈ E[2]`* (`t ∈ {0, 1, ∞}`, where `E_Q → P¹_t` is itself branched) it rests on the Riemann–Hurwitz
    total `2g(C) − 2 = 216`, that is on `g(C) = 109` from the first report's written genus count, which I checked
    there for consistency.

Suggested level text for the PART3 row: "(ii) the automorphism group: written proof, re-derived by the referee;
inputs: `S_6` certificate and square-class rank (replayed), no non-private branching (checked independently away
from `t ∈ {0,1,∞}`; at those points from the first report's genus count)".

## 3. PART4, claim by claim

[`part4_ref.py`](part4_ref.py) reads the branch polynomial straight from `x([q]P) = 2x(P)`, with no square roots and
no shared code. With `R_q = num/den`, `g = (num − 2x·den)/x` is even of degree `q² − 1`, `g(x) = h(x²)`, and
`f_q(T) = c·T^{deg h}·h(1/T)`, so factor degrees and real roots transfer.

- **Degree 420, genus 209, irreducible over `Q`.**
  - My own chord-and-tangent law mod 3 and mod 17 gives `deg f_29 = 420`, squarefree at both primes.
  - Genus `(420 − 2)/2 = 209`, root genus `24·29² − 31 = 20153`, descended genus `840/8 − 1 = 104`.
  - Irreducibility follows as written from the irreducibility of `A_29 ± √2B_29` over `Q(√2)` (degree 210), which
    was reproduced in `reviews/squares-sector23/REVIEW-PART4.md` §2.1, together with disjoint roots.
- **Rational 2-torsion of dimension exactly one.**
  - The factor degrees of `f_29 mod 17` are `[1, 7, 12, 22, 75, 100, 203]`, the author's cycle type.
  - A nontrivial rational class is a Galois-stable pair `{S, S^c}` of blocks of size 210, because `f` is
    irreducible, hence transitive.
  - Frobenius has odd cycles, so it preserves both blocks. The only cycle unions of size 210 are `{7, 203}` and its
    complement, so there is at most one partition, and the conjugate factors realise it.
- **Signature `(70,175)` and unit rank 244.** Sturm counts of `h` (PARI `polsturm`, a different route from the
  author's Descartes subdivision) give 13, 14, 28, 15 real roots on `T < −1`, `−1 < T < 0`, `0 < T < 1`,
  `T > 1`: 70 in total, so the unit rank is `70 + 175 − 1 = 244`.
- **Thresholds.** The `T − θ` kernel has order 2 by Poonen–Schaefer 11.3 (rational point `(0,41)`, `g` odd, no odd
  factor), and `dim J(Q)[2] = 1`. So `rank ≤ dim Sel_fake + 1 − 1`, and fake Selmer `≤ 208` gives rank
  `≤ 208 = g − 1`. For the true Selmer group, `rank + 1 ≤ dim Sel²`, so `≤ 209` suffices. The count of the support
  group, `245 + |S| + dim Cl_S[2]`, is the standard one.
- **Replay.** `part4_pell_size.py` passes ([`part4_author_replay.out`](part4_author_replay.out)).

## 4. The claim beyond 29, as a statement uniform in `q`

Let `q > 1` with `k² − 2q² = −1`. Then `3 ∤ qk`: `3 | q` would give `k² ≡ −1`, and `3 | k` would give `q² ≡ 2`.

| Step | Uniform in `q`? | Why |
|---|---|---|
| Board → `H_q(Q)` with `T ∈ 9Z_3 \ {0}` | **Yes** | As in my PART2 review §1. It uses only the identity `x([q]P)/x(P) = (A_q/B_q)²` with `B_q(0) = q` odd, so `B_q(T)` is a 2-adic unit. The rest is `3 ∣ d, s`, `d, s ≠ 0`, nonzero cells. |
| Two discs over `T ≡ 0 (mod 3)`, at `(0, ±k)` | **Yes** | `f_q(0) = 2q² − 1 = k²`, with `2k` a 3-adic unit, so Hensel applies. |
| Good reduction of `H_q` at 3 | **Yes**, by the written argument, which I re-derived | Over `F̄_3`, `x([q]P) = 2x(P)` becomes `x([q]P) = x([i]P)`, so `P ∈ ker(q − i) ∪ ker(q + i)`. Each kernel has `q² + 1` points (degree prime to 3); their intersection is `{O, (0,0)}`. The remaining `2(q² − 1)` points form free `⟨i⟩`-orbits, separated by `T`. This gives `(q² − 1)/2` distinct roots, the full characteristic-zero degree. Checked numerically at `q = 5, 29`. |
| Strassmann on the disc, given `ω = (Σ c_j T^j) dT/Y` integral with `c_0` a unit | **Yes** | Purely local: `b_0 = c_0/(±k)` is a unit, and terms of degree `n ≥ 2` have valuation `≥ nh − v_3(n) > h`. |
| `rank J(H_q)(Q) ≤ g(H_q) − 1 = (q² − 1)/4 − 2` | **No** | A 2-descent over a field of degree `(q² − 1)/2` (420 at 29, 14280 at 169) or another rank bound. Not supplied at 29; it might also fail (rank `≥ g`). |
| A spanning set of `J(H_q)(Q) ⊗ Q` and its 3-adic logarithms, to enough precision to fix the annihilator mod 3 | **No** | Explicit divisors and logarithm computations, as at 5. |
| An annihilator with `c_0 ∈ Z_3^×` | **No** | It may fail for a given `q`; then a finer zero count or another prime is needed. |

What remains for each Pell `q` is exactly the last three rows. Nothing about them is uniform, and none is claimed
in PART4.

## 5. Wording

Nothing in PART4 is stated as more than feasibility.

- "Feasibility result", "Exact target, computation open", "Conditional disc argument" and "No class group,
  Selmer dimension or Mordell–Weil rank … is asserted" are accurate.
- The README row's "Missing at 29: the global rank bound and an annihilating differential" is complete.
- **Fixable (wording).** PART4's first paragraph says only "The missing input at 29 is a global annihilating
  differential whose constant coefficient is a 3-adic unit". That differential presupposes `rank J(Q) ≤ 208` and
  the logarithms of a spanning set. Add these so the opening matches the README row and §3 of the note.

## Findings

**Clear defects.** None.

**Fixable gaps.** One, the PART4 opening sentence (§5).

**Weak concerns.** Claim (iii) of Part 3 now depends, at `t ∈ {0, 1, ∞}` only, on the first report's genus
`g(C) = 109`. That count is consistent with every later computation: the Hasse–Witt unit-root counts, the
dimension total 853, and the other author's uniform genus computation. Only its consistency has been checked.

## What I did not check

- The degree-420 Galois group beyond the cycle type at 17.
- The `Q(√2)` irreducibility certificates (refereed elsewhere).
- The Puiseux structure of the sextic at `t ∈ {0, 1, ∞}`.

## Reproduction

From `reviews/squares-profile-curves/`, with Python 3 (cypari2, python-flint, SymPy). Check `free -g` first: at least
4 GB available. Peak 287 MiB, about 30 s.

~~~sh
nice -n 19 python3 -B part4_ref.py      # q=29 degrees, factor degrees mod 17, real roots; PART3 branch types incl. u = infinity
cd ../.. && nice -n 19 python3 -B squares/profile-curves/part4_pell_size.py
~~~

Output: [`part4_ref.out`](part4_ref.out).

## Statements safe to quote

- **Written proof with exact checks, refereed.** For `(0,29,1)`, `H_29: Y² = 2B_29(T)² − A_29(T)²` has genus 209 and
  `f` is irreducible of degree 420 over `Q`. `J(H_29)(Q)[2]` has dimension exactly one. The field `Q[T]/(f)` has
  signature `(70,175)` and unit rank 244. A fake 2-Selmer dimension `≤ 208` (true 2-Selmer `≤ 209`) would give
  `rank J(H_29)(Q) ≤ 208`.
- **Written proof, refereed, uniform in `q`.** For every Pell index `q > 1` (`k² − 2q² = −1`):
  - every primitive board with an end mark equal to `±[q]` times the middle mark gives a rational point of `H_q`
    in one of the two 3-adic discs at `(0, ±k)`, with `T ≠ 0`;
  - `H_q` has good reduction at 3;
  - an annihilating differential of `log J(H_q)(Q)` with integral coefficients and unit constant coefficient would
    exclude the profile at every height.
- **Not to be said.** That `(0,29,1)` or any Pell profile beyond 5 is excluded; any rank, Selmer or class-group
  value at 29.

README row (replaces the current "unrefereed" PART4 row):

| II | Magic squares of squares: can the genus-five argument treat the next Pell index? A feasibility result. For `(0,29,1)` the same rational quotient exists, `H_29: Y² = 2B_29(T)² − A_29(T)²`, of genus 209 with `f` irreducible of degree 420; its 2-descent uses one number field of degree 420, signature `(70,175)`, unit rank 244; the Jacobian has exactly one independent rational 2-torsion class, and a fake 2-Selmer dimension at most 208 would give the rank bound the method needs. Uniformly for every Pell index `q` (`k² − 2q² = −1`): the physical boards land in the two 3-adic discs at `(0, ±k)`, `H_q` has good reduction at 3, and an annihilating differential with unit constant coefficient would finish by Strassmann. Missing for each `q ≥ 29`: a rank bound `≤ g − 1`, the logarithms of a spanning set, and a unit constant coefficient. No class group, Selmer dimension or rank at 29 is asserted; the profile remains open | **Refereed** (no significant issues; degree, factor degrees mod 17, signature and good reduction at 3 reproduced by an independent route; the uniform 3-adic argument re-derived) | index 2 (refereed); a Chabauty plan, not a height bound | [`squares/profile-curves/PART4.md`](squares/profile-curves/PART4.md), [`reviews/squares-profile-curves/REVIEW-PART4.md`](reviews/squares-profile-curves/REVIEW-PART4.md) |
