# Referee report: odd division covers of one axis (`squares/covers/REPORT.md`)

Subject: [`squares/covers/REPORT.md`](../../squares/covers/REPORT.md) with `local_witness.py`, `local_witness.gp` and
`polar_resolution.py`, at commit `5ba2829` (the folder is unchanged since). It is a negative result for two routes to
the target theorem that both axes have rank three. I checked it as I would a positive theorem.

## Verdict

**Both negative claims are correct. I found no clear defect.** The scope wording needs one addition.

1. **§1 (covers, classes) is correct and consistent with the refereed facts.** The cover `Y_{ℓ,a} = {[ℓ]R = A_a}` is
   the pullback of an étale isogeny of degree `ℓ²`. A primitive exact relation `c` gives a rational point on
   `Y_{ℓ, c mod ℓ}`. The class counts are 10 admissible out of 13 at three, 31 at five and 57 at seven. Geometric
   irreducibility at three agrees with `reviews/squares-22/REVIEW-PART3.md` §3, which proves it by a Kummer argument.
   The report proves it for every odd `ℓ` by cohomology (§3).
2. **§2 (local points everywhere) is correct, and its proof is better than a search.** One rational boundary point
   (the repeated row from `[2ℓ]H` on `E_6`, `S = 0`) lies on every cover `Y_{ℓ,a}`, for every class. Perturbing `S`
   `p`-adically and dividing in the formal group gives local points over boards of nine distinct nonzero `p`-adic
   squares at **every** prime, including 2, 3 and `ℓ`. At the real place the same works because `[ℓ]` is surjective
   on `E(R)` for odd `ℓ`. I checked each step. Independently I found `p`-adic division points in all 2,020 cases
   (`ℓ = 3, 5, 7`, every class, every prime ≤ 71).
   - My own search by the textbook route (a smooth `F_p`-point plus Hensel) **fails** for some classes at some good
     primes. These failures are real but harmless, and they show that the report's formal construction is needed
     (see §2). It fails in 58 of 2,626 cases, at `ℓ = 3`, `p = 11, 23` and `ℓ = 5`, `p = 13, 17, 19, 29`; every one is
     settled by the report's construction.
3. **§3 (irregularity zero) is correct.**
   - The proof is not a computation with covering characters. It is a Lefschetz argument: the twist-trivialised
     cover is a divisor of an ample class in an abelian threefold `A_{ℓ,a} ≅ E³`. After explicit point and curve
     blow-ups of its polar boundary, it has only ordinary double points. Kodaira vanishing for
     `L ⊗ I_{polar curves}` then gives `H¹(O_Z) = H¹(O_{E³})`, so `q = 3`. Descent by simultaneous negation acts by
     `−1` on that `H¹`, so `q = 0`.
   - This is valid for every odd `ℓ`. The nodes of the root surface appear as ordinary double points, which are
     rational and change no `h¹(O)`.
   - The deduction "no nonconstant rational map to a curve of genus ≥ 1" is stated correctly.
   - **Not addressed by the report:** fibrations over `P¹` whose multiple fibres make an orbifold base of general
     type (Campana / Darmon–Granville), and étale covers of positive irregularity. `q = 0` excludes neither. The
     report's "rules out the proposed reduction by Faltings" should be qualified accordingly (b)1.
   - An earlier draft of this review claimed that the inherited fibration over `x(H_i)` has four double fibres.
     **That observation is withdrawn**: the author's objection is correct (§3).
4. **§4 (scope) claims nothing stronger than "these two routes do not decide the target".** It says the (2,3)
   sector remains open. The local points are near the boundary `S = 0` and say nothing about global facts such as
   `K_S > 0.23 log e`. That is consistent.

Level after this report: **Refereed** for both negative statements (written proofs, re-derived). The local
solubility is also confirmed by independent exact `p`-adic computation.

## 1. §1: covers, components, classes

- **Equations.**
  - `[ℓ]*(dx/2y) = ℓ·dx/2y` gives `v·f_ℓ'(w) = ℓ·A_y`.
  - For `y² = x³ + ax` with `a = −d²`, the formulas `ψ₃ = 3w⁴ − 6d²w² − d⁴` and
    `ψ₄ = 4v(w⁶ − 5d²w⁴ − 5d⁴w² + d⁶)` are right.
  - Changing integer lifts, or scaling the class by `λ`, gives isomorphic covers, so the covers are indexed by
    `P²(F_ℓ)`.
- **Lifts of exact relations.** `A_{c mod ℓ} = [ℓ]Σ[(a_i − c_i)/ℓ]P_i` when `Σ c_iP_i = O`. Correct.
- **Ten classes at three.** On a primitive board, all three marks reduce to the same nonzero point of the 3-adic cusp
  up to sign, so an exact relation has a signed sum `≡ 0 mod 3`. Hence its class has weight ≥ 2: six of weight two
  and four of weight three. The replay's direct enumeration agrees. At five and seven parity and the norm bound
  exclude no direction (CRT argument). Correct.
- **The prime 2.** The marks have rational halves and `E_n[2]` is rational, so the 2-division pullback splits into
  four copies. Correct.
- **Galois image (not load-bearing).** The Frobenius witnesses I checked:
  - `#E(F₅) = 8`, trace `−2`, Frobenius of orders 8 and 48 in `F_{ℓ²}^×` at `ℓ = 3, 7`;
  - at 37, eigenvalues `1, 2 mod 5`, the conjugate prime giving the interchanged pair.

  These give the full normalizers of the Cartan subgroups, of orders 16, 32 and 96. The arithmetic closures then
  have orders 144, 800 and 4704. Correct.
- **Consistency with PART3 §3.** Same covers, same degree 9 at three, same ten classes, geometrically irreducible.
  The PART3 referee also found all nine classes of `E(F_p)/3E(F_p)` occurring at large primes, consistent with the
  local solubility here.

## 2. §2: local points at every place

**The argument.**

- `P = [2ℓ]H` on `E_6` (`H = (12, 36)`) gives a rational square progression `m − 6, m, m + 6`. This uses the
  duplication identity `x(2Q) − e_i = (…)²`.
- Repeating the row (`S = 0`) makes all three marks equal to `P`, so `A_a = [Σa_i][2ℓ]H = [ℓ]([2Σa_i]H)`. This is
  a rational point on every cover, for every class, including the three single-support directions at three.
- Take `S = p^N` with `N` large. The cells `g_j²(1 + iS/g_j²)` stay `p`-adic squares. The secant `P_i − P` has
  slope `(y_i + y_0)/(iS)`, so it lies in the formal group with depth `N − v_p(2y_0) ≥ 3`.
- For `p ≠ ℓ`, `[ℓ]` is invertible on the formal group. For `p = ℓ`, the series `[p](z) = pz + Σ_{k≥2}c_kz^k` with
  integral `c_k` maps depth `r ≥ 2` onto depth `r + 1`: for `v(z) ≥ 2`, every term `c_kz^k` has valuation
  `≥ 2v(z) > v(z) + 1`. So every formal point of depth ≥ 3 is an `ℓ`-th multiple.
- Then `R = [2Σa_i]H + Z` with `[ℓ]Z = Σa_i(P_i − P)`.

**Is it a board with nine distinct nonzero squares?**

- The cells `m + iS + jD` are distinct exactly when `S ∉ {0, ±D, ±2D, ±D/2}`, which `v_p(S) = N` large guarantees.
- They are nonzero and `p`-adic squares by Hensel.
- At 2 and 3 the progression is first scaled to coprime integer roots, so the roots are prime to 6 and
  `24 | D, S` (the primitive chart).
- At the real place: `0 < S < min(D/3, m − D)`, positive roots, and `[ℓ]` surjective on `E(R)` because `ℓ` is odd.

This also holds when `p | D` (the cusp): the formal group of the integral model is all that is used. Correct.

**My independent recomputation** ([`independent.gp`](independent.gp), output [`independent.out`](independent.out)).

- **A: hardest places.** I built the boards explicitly (`S = p^N`, nine cells tested as `p`-adic squares, chart
  conditions at 2 and 3 checked). I then found the division point among **all** `p`-adic roots of
  `x([ℓ]R) = x(A_a)`, using `polrootspadic` on the `ℓ`-division polynomial and its reciprocal. This does not use the
  report's rational base point `[2Σa_i]H` or its formal-group step. Result: **2,020 of 2,020** cases
  (`ℓ = 3, 5, 7`; all 13, 31 and 57 classes; all 20 primes ≤ 71, including 2, 3 and `ℓ`) have a `Q_p`-point on the
  cover over a board of nine distinct nonzero `p`-adic squares. In 145 of them, at `p > 3`, the scaled board has
  `p | D` (the cusp case).
- **B: my own search by the textbook route.** For each good prime `5 ≤ p ≤ 113`, `p ≠ ℓ`, I took the residue boards
  with all nine cells nonzero squares and `d ≢ 0`. For every root-sign pattern and every class, I tested whether
  `A_a ∈ [ℓ]E_d(F_p)`, which gives a smooth `F_p`-point of the cover and Hensel lifts it. Result: of 2,626 (`ℓ, p`, class) cases with a
  unit-cell residue board, **58 have no smooth `F_p`-point** over any such board:
  - `ℓ = 3`, `p = 11, 23`: the three single-support classes;
  - `ℓ = 5`, `p = 13, 17, 19, 29`: 13 classes each.
  - Why this route fails at, for example, `p = 11`, `ℓ = 3`: for `p ≡ 3 mod 4`, `E_d(F_p) ≅ Z/2 × Z/((p+1)/2)`. At
    `p = 11`, `2E_d(F_11)` is the subgroup of order 3, and every mark (a double) lies in it. So `A_a` is a signed sum
    of `±T`, while `[3]E_d(F_11) = E[2]`. A single-support class therefore has no `F_11`-point over any unit-cell
    board.
  - The report's local point at 11 exists anyway. The base `P = [6]H` reduces to `O` modulo 11, so the scaled board
    has `11 | D`. It lies over the cusp, not over a good residue board.

  So the textbook route is not enough, and the report's formal construction, which works on the integral model also
  when `p | D`, is what proves the claim. Every failing case of B is re-proved by construction A.
  - All 58 are re-proved by construction A.
- **C: real place.** Division points of `A_a` in `E(R)` (normalised curve), by the elliptic logarithm, for four
  classes per `ℓ`, including a single-support class. All pass.

## 3. §3: irregularity, fibrations, and what remains

**The proof.**

- **Model.** After adjoining `√d`, each row's root triple is the genus-one curve `E`, via the explicit half `H_i`.
  So the twist-trivialised root surface is birational to the progression divisor
  `Z₀ = {x(2H_−) − 2x(2H_0) + x(2H_+) = 0} ⊂ E³`.
- **The cover.** The twist-trivialised division cover is the pullback of `Z₀` under the étale isogeny
  `A_{ℓ,a} → E³`, where `A_{ℓ,a} = {[ℓ]R' = 2Σa_iH_i} ≅ E³` because `gcd(2, ℓ) = 1`.
- **Singularities and blow-ups.**
  - The cleared divisor has class `L = O(2D_− + 2D_0 + 2D_+)`, which is ample.
  - It has multiplicity 2 along the pairwise polar curves and 4 at the triple points.
  - Blowing up the points, then the curves, gives a smooth `B`.
  - The strict transform `Z` has only ordinary double points: at a critical progression the local equation is a
    nondegenerate quadratic form, with Hessian `diag(2, −4, 2)` up to units.
  - Discrepancies 2 and 1 against multiplicities 4 and 2 give `K_B + Z = b*L − 2E_pt − E_curv`.
- **Vanishing.** `b_*O(K_B + Z) = L ⊗ I`. Its higher direct images vanish by the standard vanishing for blow-ups of
  smooth centres in the stated ranges. The resolution
  `0 → L(−D_tot)² → ⊕ L(−D_i − D_j) → L⊗I → 0` involves only ample bundles, whose higher cohomology vanishes on an
  abelian variety. Hence `H^{>0}(K_B + Z) = 0`, and by duality `H^{<3}(O_B(−Z)) = 0`.
- **Conclusion.** `H⁰(O_Z) = C` and `H¹(O_Z) ≅ H¹(O_B) = H¹(O_{E³})`, so `q = 3`. Ordinary double points are
  rational, so the resolved surface also has `q = 3`.
- **Descent.** Negation of the four points acts by `−1` on `H¹(O_{A_{ℓ,a}})`. Quotient singularities are rational,
  so `q` of the quotient is `dim H¹(O)^{±} = 0`.

I re-derived each step, and found no gap. The replay `polar_resolution.py` checks the quartic nodes, the transforms
of the pair poles and the five critical value triples; it passes. The argument uses only that `ℓ` is odd, so it
holds for every odd `ℓ`, prime or not.

**Use of resolution data.** The 256 nodes of the projective root surface do not enter as such. The proof works on
the different compact model `Z ⊂ B`. That is legitimate, because `q` is a birational invariant. Its singularities
(ordinary double points at critical progressions) are resolved without changing `h¹(O)`.

**The deduction.** `q = 0` excludes every nonconstant rational map to a curve of genus ≥ 1: the pullback of a
regular 1-form would be a nonzero regular 1-form on a resolution. The report states exactly this. It does not claim
more about maps to `P¹`; it says that inherited fibrations have Stein base of genus zero.

**What remains possible (not addressed in the report).** A fibration `Y_{ℓ,a} → P¹` with multiple fibres can have
an orbifold base of general type (Campana's orbifold curves; Darmon–Granville). In that case Faltings applies after
an orbifold cover, even though `q = 0`. Étale covers of positive irregularity (Chevalley–Weil) are a related route.
The report says neither.

The report's sentence "rules out the proposed reduction by Faltings or a rank-zero elliptic base" should be read as
"rules out a map from the cover itself to a curve of positive genus". Whether some fibration of a division cover has
an orbifold base of general type is **open**.

**Withdrawn observation.** An earlier draft claimed that the inherited fibration `Y_{ℓ,a} → E/{±1} = P¹` (the
`x(H_i)`-line) has a double fibre over each of the four branch values. The author objected (in
`squares/OBSTRUCTION.md`, "Cross-report checks"), and **the objection is correct**. My argument assumed that the
descent involution `ι` has only isolated fixed points. That is true on `Z₀ ⊂ E³`, but false on the resolved model:

- The triple poles with `R' = O` are fixed by `ι`.
- `ι` acts on the tangent space there by the scalar `−1`, so it fixes the exceptional `P²` of the point blow-up
  pointwise, and with it the plane quartic curve `Q = Z ∩ E_pt`.
- Along `Q` the quotient map is ramified (index 2). The row parameter `u∘H_i` vanishes to order 1 along `Q`, while
  the base parameter `x(H_i) − x(T)` vanishes to order `2·1`.
- The image of `Q` therefore has multiplicity `2·1/2 = 1` in the fibre of `Y_{ℓ,a}` over `x(T)`.
- Such a fixed triple pole exists over every `T ∈ E[2]`. So each of these fibres has a reduced component and is not
  a multiple fibre.

This fibration therefore gives no orbifold point at the branch values, and the observation does not stand. It was
mine, not the report's, so the verdict on the report's claims is unaffected.

**Not load-bearing, not independently checked.** The geometric genera `256ℓ² + 2` and `128ℓ² − 17` were not
recomputed. At `ℓ = 1` they reduce to 111, which matches `p_g` of the complete intersection of six quadrics in `P⁸`
(`h⁰(O_V(3)) = 165 − 54`). The fibre genera are right: 49 (`2g − 2 = −128 + 32·7`) and `1 + 48ℓ²`. The rank of `E`
is 0 over `Q` and over `Q(i)`.

## 4. §4: scope

- The report claims: no admissible class at 3, 5 or 7 is excluded by local solubility; no map to a curve of positive
  genus; adelic points by Lang–Weil plus the explicit small primes. It explicitly leaves global occupation and the
  (2,3) sector **open**.
- It claims nothing about non-emptiness. Correct.
- **Consistency with the refereed facts.** The local points are `p`-adically close to the repeated-row boundary
  (`S → 0`). The refereed constraints on the sector are global (heights: `K_S > 0.23 log e` on the opposite axis when
  one Gram is singular), or local for **exact integer relations** (the sieve tests). The division covers test only
  divisibility. Nothing conflicts.
- **The adelic statement.** The open cover is smooth and geometrically integral (§3), so Lang–Weil gives smooth
  `F_p`-points and Hensel gives integral points for all large `p`. The finitely many remaining places are covered by
  §2. Correct.

## 5. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **Orbifold bases.** In §§3–4, qualify "rules out the proposed reduction by Faltings": `q = 0` rules out maps from
   the cover itself to curves of positive genus. It does not rule out a fibration over `P¹` with an orbifold base of
   general type, nor an étale cover of positive irregularity. List this as open. The author's
   `squares/OBSTRUCTION.md` already analyses the inherited fibration; at its branch values there are no multiple
   fibres (see the withdrawn observation in §3).
2. **Which proof applies at which prime.** §2 should say explicitly that at some good primes the smooth-reduction
   route fails for some classes. Examples: `ℓ = 3`, `p = 11, 23` for the single-support classes, and `ℓ = 5`,
   `p = 13, 17, 19, 29` for 13 classes each. The proof there goes through the
   integral model with `p | D` after scaling, which the formal-group argument already covers. The replay
   `local_witness.py` checks only depth inequalities, not points, and does not exhibit this case.

### (c) Weak concerns

1. The genus numbers in §3 are not replayed (they are not load-bearing).
2. The two `.gp`/`.py` replays verify the base progression and the valuation inequalities. They do not construct any
   `p`-adic division point; my `independent.gp` does.

### (d) Optional

1. A one-line remark would help the reader: the single rational point at `S = 0` already forces local solubility
   everywhere, because every cover is étale and has a rational point on the boundary of the distinct chart. Local
   tests on these covers could therefore never obstruct, whatever the class.

## 6. Paste-ready README row

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares: the odd division covers `[ℓ]R = Σ a_iP_i` of one axis (`ℓ = 3, 5, 7`, every class, in fact every odd `ℓ`) have points over every completion above the distinct-entry chart, and every smooth model has irregularity 0. So local tests on these covers and maps to curves of positive genus cannot decide the (3,3) target. Fibrations over `P¹` with an orbifold base of general type are not excluded (open). | **Refereed** (written proofs re-derived; local points confirmed by independent exact `p`-adic computation in 2,020 cases: all classes, all primes ≤ 71, 2 and 3 included) | — | [`squares/covers/`](squares/covers/REPORT.md), [`reviews/squares-covers/`](reviews/squares-covers/REVIEW.md) |

## 7. Statements safe to put in the README

1. **For every odd prime `ℓ` and every class `a ∈ P²(F_ℓ)`, the division cover `Y_{ℓ,a}` of one axis has points over
   `R` and over every `Q_p` lying over boards of nine distinct nonzero squares, primitive at 2 and 3.** *Refereed*.
   There is an explicit construction from one rational boundary point, and an independent exact check for
   `ℓ = 3, 5, 7`, all classes, all primes ≤ 71. Consequently no admissible class at 3, 5 or 7 can be discarded by
   local solubility, and the covers have adelic points.
2. **Every smooth projective model of `Y_{ℓ,a}`, for odd `ℓ`, has irregularity 0.** So it has no nonconstant rational
   map to a curve of genus ≥ 1, even over `Q̄`. The twist-trivialised cover has `q = 3` with Albanese `E³`.
   *Refereed* (written proof: Lefschetz/Kodaira for an ample divisor in an abelian threefold, after an explicit
   resolution).
3. **Whether some fibration of a division cover over `P¹` has an orbifold base of general type is open.** `q = 0`
   does not decide it. An earlier referee claim that the inherited fibration has four double fibres was **withdrawn**:
   on the resolved model the descent involution fixes curves over the fixed triple poles, and these give reduced
   fibre components.
4. **These two routes do not decide whether both axes of a magic square of distinct squares have rank three. The
   (2,3) sector remains open.** *Refereed* (scope).

## 8. Reproduction

```sh
cd squares/covers && python3 local_witness.py && gp -q local_witness.gp && python3 polar_resolution.py   # author
nice -n 19 gp -q reviews/squares-covers/independent.gp < /dev/null                                     # referee
```

`polar_resolution.py` needs SymPy. Output of the author's replays: [`author_replay.out`](author_replay.out).
