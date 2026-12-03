# Second (slow) referee report: the endpoint family `a² + b² = 2·5^{2k}`

Under review: [`squares/profiles/PART4.md`](../../squares/profiles/PART4.md), part (i), the family statement:

> For every `k ≥ 1`, with `a < b` the coprime odd integers such that `a² + b² = 2·5^{2k}` (one pair per `k`:
> `(1,7)`, `(17,31)`, `(73,161)`, `(191,863)`, …), no magic square of nine distinct integer squares has, on either
> axis, outer marks with a relation of magnitudes `(a,0,b)`, at any height.

First report, "no clear defect": [`REVIEW-PART4.md`](../squares-profiles/REVIEW-PART4.md). This is the fifth result
of the same slow pass as [`REVIEW.md`](REVIEW.md) in this folder; the notation (T1)–(T5), (M1)–(M5) and sections
1.2 and 1.4 of that report are used without repetition. As there, I worked out the chain and ran my own computation
before opening the first referee's report.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is left
running, on either machine.

## Verdict

**No clear defect. The statement is proved for every `k ≥ 1`, and I would sign it in the form of section 7.**

The three points I was asked to check all hold:

- **(a) `T − π` divides for every `k`.** `π = 1 + 2i`. The norm of `a + ib` is `2·5^{2k}`, so a prime of norm 5
  divides `a + ib` and its conjugate divides `a − ib`. Hence `E[π]` and `E[π̄]` lie one in each of the two kernels
  `E[a + ib]`, `E[a − ib]`, whose Weber values are the roots of `U² + V²`. The Weber values of `E[π] ∪ E[π̄]` are
  `1 ± 2i`, by a two-line identity (section 1, step 3).
- **(b) The cofactor is a unit at `π` at every prime not dividing `2c = 2·5^k`.** The argument never refers to `a`
  or `b`, so primes dividing `a` or `b` are covered like any others. Checked exactly for `k = 1, …, 4`: the norm of
  the cofactor at `π` is `2^{2c²−5}·5^{2k−1}`, with no other prime.
- **(c) The analysis at 2 and 5 does not depend on `k`.** It looks only at the number `u² − πv²`, never at the
  cofactor.

**Is the proof as written complete for every `k` without the first referee's three gaps?** Yes. In the text I read,
two of the three are already closed (the formula `G(π) = F′(π) = lc(F)∏(π − τ)` is in §3, and the opening sentence
states "on either axis and in either endpoint order"); the third concerns the ranks of part (iii), not this
statement. One short justification is still missing in §3 (why the roots `1 ± 2i` of the reversed `ψ₅` belong to
`E[π] ∪ E[π̄]`); section 1 supplies it. It is an omission of one line, not a hole.

## 1. The chain, for every `k`

Let `c = 5^k`. Board notation and inputs as in [`REVIEW.md`](REVIEW.md), section 1.

1. *Board to equation.* The relation is `a·P = ±b·P′` for the two outer marks, in either order. By section 1.2 of
   the first report they are `±[b]R` and `±[a]R` for a rational double `R`; for `k ≥ 2` the generator is not a
   mark, so (T3), (T4) and (T5) are all used. `d = D/x(R) = u/v` with `8 | u`, `v` odd, `3 | u`, `d ≠ 0`. The middle
   column gives, by section 1.4, integers `U = A_{a,0}B_b`, `V = A_{b,0}B_a` (polynomials in `T = d²`, homogenised
   at `(u², v²)`) with `U² + V² = 2W²`, `W ≠ 0`, `U, V` odd and coprime, and each of `U ± iV` equal to a unit times
   `1 ± i` times a square in `Z[i]`. The middle column is symmetric in the two ends, so the endpoint order does not
   matter.
2. *The roots of `H = U² + V²`.* `H ∈ Z[T]` has degree `c² − 1`, leading coefficient `a² + b² = 2c²` and
   `H(0) = a² + b²`. Let `τ` be a root, `x² = 1/τ`, and `P` a point of `E : Y² = X³ − X` above `x`. Then
   `X([a]P) = −X([b]P) = X([i][b]P)`, so `[a]P = ±[i][b]P`, that is `P ∈ E[a − ib] ∪ E[a + ib]`. (If `B_a` or `B_b`
   vanished at `τ`, both would, and `P = O`.) Conversely every point of the union other than `O` and `(0,0)` gives
   a root. Each kernel has `2c²` points; they meet in `E[1+i] = {O, (0,0)}` because `gcd(a,b) = 1`; no remaining
   point is fixed by `−1` or by `[i]`. So there are `(4c² − 4)/4 = c² − 1` orbits under `μ₄`, hence `c² − 1`
   distinct roots: **all roots of `H` are simple**, and all are Weber values `1/x(P)²` of points of `E[2c²]`.
3. *The root `π`.* `5 | N(a + ib)` and `5 ∤ gcd(a,b)`, so exactly one of `π`, `π̄` divides `a + ib` and the other
   divides `a − ib`; thus `E[π] ∪ E[π̄]` lies in the union of the two kernels. Since `2 ∓ i = ∓i(1 ± 2i)`,

       P ∈ E[π] ∪ E[π̄], P ≠ O   ⟺   [2]P = ±[i]P   ⟺   x(2P) = −x(P)   ⟺   5x⁴ − 2x² + 1 = 0   ⟺   T² − 2T + 5 = 0.

   So `1 + 2i` and `1 − 2i` are roots of `H` for every `k`. `T − π` divides exactly one of `U + iV`, `U − iV` (not
   both, since `π` is a simple root of `H`). Call that one `F`, the other `F̄`, and write `F = (T − π)G`,
   `G ∈ Z[i][T]`.
4. *The cofactor at `π`.* `G(π) = F′(π)` and `G(π)·F̄(π) = H′(π) = 2c²·∏_{τ ≠ π}(π − τ)`, the product over the other
   roots of `H`. Let `𝔓` be a prime of the field of the roots above a rational prime `p ∤ 2c`. Each `τ` is integral
   at `𝔓`, because the leading coefficient `2c²` is a unit. If `τ ≡ π (mod 𝔓)`, the points `Q`, `P₀` behind `τ`
   and `π` have reductions with `x(Q̃)² = x(P̃₀)²`, a unit, so `Q̃ = ζP̃₀` for some `ζ ∈ μ₄`; both `Q` and `ζP₀` lie
   in `E[2c²]`, of order prime to `p`, on which reduction is injective (good reduction at every odd prime); so
   `Q = ζP₀` and `τ = π`. Hence `H′(π)` is a unit above `p`, and so is its divisor `G(π)` in `Z[i]`.
5. *Valuations of `u² − πv²`.* Homogeneously, `F(u², v²) = (u² − πv²)·G(u², v²)`, of even valuation at every odd
   Gaussian prime by step 1.
   - `𝔭 ∤ 10`: if `𝔭 | u² − πv²` then `𝔭 ∤ v`, `u²/v² ≡ π`, and `G(u², v²) ≡ v^{2 deg G}G(π)` is a unit. So
     `v_𝔭(u² − πv²)` is even.
   - above 2: `u² − πv² ≡ −π (mod 8)`, a unit.
   - at `π`: valuation 1 if `5 | u`, else 0.
   - at `π̄`: valuation 0, because `π ≡ 2 (mod π̄)` and 2 is not a square modulo 5.
6. *Class.* So `u² − πv² = i^ε π^j s²`. As in result 2: squares of odd-norm Gaussian integers are
   `(1,0), (3,4), (5,4), (7,0)` modulo 8, so `−π = (7,6)` forces `j = 1`, and then `−1 = (7,0)` forces `ε = 0`.
7. *Norm.* `(d² − π)/π` is a square in `Q(i)`; `(X, Y) = (5d², 25dz)` with `z² = (d⁴ − 2d² + 5)/5` lies on
   `Y² = X(X² − 10X + 125)`, whose rational points are `O` and `(0,0)` (result 2). So `d = 0`, contradicting (T1).

Steps 5 to 7 are word for word those of `(1,0,7)`. Only steps 2 to 4 are new, and none of them contains a
computation depending on `k`.

**Inputs.** (T1)–(T5); (M1)–(M4) for the indices `a, b`, with (M2) in characteristic at least 5; the endomorphism
`[i](x,y) = (−x, iy)`; injectivity of reduction on torsion of order prime to the residue characteristic (Silverman,
VII.3.1(b)); unique factorisation in `Z[i]`; `E(Q)` of the rank-zero curve, from result 2.

**Not an input.** The "main theorem of complex multiplication" quoted in PART4 §2 (Galois orbits of Weber values,
the degrees `e_γ`) is not used by this statement. Only the description of the roots in step 2 is, and it is
elementary. The orbit statement explains the full factor pattern, which the proof does not need.

## 2. The three questions in detail

**(a) Which kernel contains `E[1 ± 2i]`, and why.** `a + ib = (1+i)·ζ·ρ^{2k}` with `ζ` a unit and `ρ ∈ {π, π̄}`,
because the odd part has norm `5^{2k}` and is coprime to its conjugate. Then `E[ρ] ⊂ E[a + ib]` and
`E[ρ̄] ⊂ E[a − ib]`. Which of the two it is alternates with `k` and is irrelevant: `H` has rational coefficients, so
both `1 ± 2i` are roots as soon as one is. In my normalisation (`a < b`, `U = A_{a,0}B_b`), `T − π` divides
`U − iV` for `k = 1, 3` and `U + iV` for `k = 2, 4`.

**(b) Primes dividing `a` or `b`.** Step 4 needs two things at a prime `p`: the roots of `H` are `p`-integral, and
reduction is injective on `E[2c²]`. Both hold exactly when `p ∤ 2c`. The first-descent coprimality of `U, V` at
such a prime is (M2), which holds in every odd characteristic, also when the characteristic divides an index. For
`k = 1, …, 4` the norms of `G(π)` are pure products of powers of 2 and 5, so the primes `7`; `17, 31`; `73, 7, 23`;
`191, 863` do not occur.

**(c) Independence of `k` at 2 and 5.** Step 5 evaluates `u² − πv²` itself at the primes above 2 and 5. The
cofactor is not a unit there (its norm is `2^{2c²−5}·5^{2k−1}`), and it is never consulted there. The condition
"`1 ± d` are squares, so `d ≡ 0` or `∞` modulo 5", which PART4 and the first referee use, is not needed: the
valuation at `π` is 0 or 1 in every case, and at `π̄` it is 0 in every case.

## 3. The text of PART4, line by line

| Sentence of §3 (or the part of §§1–2 it uses) | Complete? |
|---|---|
| §1, first-descent inputs: `d ∈ 8Z₂`, `1 ± d` squares, `F = (U + iV)/η` a square in `K`, both conjugates | Yes, by reference to PART2 §3 (refereed twice; re-derived in [`REVIEW.md`](REVIEW.md) 1.2 and 1.4) |
| §2 "supports": the roots of `U² + V²` come from the two kernels of `[b ± ia]`, modulo the four units, with `O`, `(0,0)` removed; the kernels meet only in `E[1+i]` | Yes; simplicity of the roots follows from the count (step 2), which §2 states as "the degrees sum to the degree of `F`" |
| "For `5 ∣ c` the Gaussian ideal of norm 5 of one of the kernels gives `T = π` as a root, since the reversed fifth division polynomial has factors `T − 1 ± 2i`" | **One line missing**: that these two roots, among the six of the reversed `ψ₅`, are the Weber values of `E[π] ∪ E[π̄]`. Two proofs: the identity of step 3; or, the Weber value of `E[π]` lies in `Q(i)` and the other factor of the reversed `ψ₅` is an irreducible quartic over `Q(i)` |
| "Choose the conjugate of the first-descent equation that contains `T − π`. Its numerator is integral and its unit denominator is supported over 2" | Yes |
| "`G(π) = F′(π) = lc(F)∏_{τ ≠ π}(π − τ)` … each difference is a unit at every place over a prime outside `2c` … reduction is injective on their torsion … These roots also stay finite on reduction" | Yes. This is the formula the first referee asked for |
| "a zero of the linear factor in the integral chart has unit cofactor. In the pole chart the homogenized monic linear factor is already a unit" | Yes |
| The hypothesis at `p ∣ c`, `p ≠ 5`: "vacuous for `c = 5^k`" | Yes |
| The paragraph at 5 and 2, the classes `i^ε`, `i^ε π`, the residues `−π` and `−1` | Yes, and independent of `k` |
| The norm, the curve, rank zero, torsion of order two | Yes (result 2) |
| "One obtains its primitive progressions from the real and imaginary parts of `(2+i)^k`" | Yes; one pair per `k` because the odd part of `a + ib` is `π^{2k}` or `π̄^{2k}` up to a unit |

## 4. Recomputed ([`result5.gp`](result5.gp), [`result5.out`](result5.out))

All code is mine; the authors' and the first referee's scripts were not read.

| `k` | `(a, b)` | `deg_T H = c² − 1` | `T − π` divides | norm of `G(π)` | norm of `F̄(π)` | norm of `H′(π)` | how |
|---:|---|---:|---|---|---|---|---|
| 1 | `(1, 7)` | 24 | `U − iV` | `2⁴⁵·5` | `2⁵⁰` | `2⁹⁵·5` | exact polynomials, and pointwise |
| 2 | `(17, 31)` | 624 | `U + iV` | `2¹²⁴⁵·5³` | `2¹²⁵⁰` | `2²⁴⁹⁵·5³` | exact polynomials, and pointwise |
| 3 | `(73, 161)` | 15624 | `U − iV` | `2³¹²⁴⁵·5⁵` | – | `2⁶²⁴⁹⁵·5⁵` | pointwise only |
| 4 | `(191, 863)` | 390624 | `U + iV` | `2⁷⁸¹²⁴⁵·5⁷` | – | `2¹⁵⁶²⁴⁹⁵·5⁷` | pointwise only |

- **Exact polynomials (`k = 1, 2`).** `A_{n,0}` is taken as the normalised square root from the definition (M3) and
  checked by squaring; `U, V ∈ Z[T]`; `H` has the stated degree and leading coefficient `a² + b²`; `H` is
  squarefree; `gcd(U, V) = 1`; `T² − 2T + 5` divides `H` exactly once; the division of `U ± iV` by `T − π` is exact
  with cofactor in `Z[i][T]`; `G(π)·F̄(π) = H′(π)`.
- **Full factorisation over `Q(i)`.** `k = 1`: degrees `1, 1, 5, 5`. `k = 2`: degrees
  `1, 1, 5, 5, 25, 25, 125, 125`, as complex multiplication predicts.
- **Pointwise (`k = 1, …, 4`).** The values `H(π + e)`, `(U ± iV)(π + e)` modulo `e²` in exact Gaussian arithmetic,
  from a memoised division-polynomial recurrence, with no polynomial built. This gives `H(π) = 0`, which conjugate
  vanishes, `G(π) = F′(π)` and `H′(π)`. For `k = 1, 2` the values equal those from the exact polynomials.
- **The identities.** `x(2P) + x(P)` has numerator `5x⁴ − 2x² + 1`. The reversed `ψ₅` is
  `(T² − 2T + 5)(T⁴ + 52T³ − 26T² − 12T + 1)`, of degrees `1, 1, 4` over `Q(i)`. Modulo `π̄`, `u² − πv²` has no
  nonzero zero; modulo `π`, only `u ≡ 0`.

The whole run takes a few seconds.

**What I could not, or did not, recompute.**

- For `k = 3` and `k = 4` I did not build the polynomials `U, V` (degrees 7812 and 195312 in `T`, with
  coefficients of thousands of digits) and did not factor `U ± iV` over `Q(i)`. What is verified exactly for these
  `k` is the value and the first derivative at `T = π`, which is all the proof uses.
- The pointwise route uses the closed form `A_{n,0}(d) = δ_n ψ_n(d)`, the case `h = 0` of the translation formula
  (M5). It is proved in general and checked from the definition for `n = 7, 17, 31` here and for all odd `n ≤ 15`
  in the first report; for `n = 73, 161, 191, 863` it is used on the strength of the proof.
- The screening of the 18 further rows of norm at most 500 with `5 ∣ c` and `c ≠ 5^k` (PART4 §3, second paragraph)
  was not rerun in this pass. Those rows are outside the family statement.
- Parts (ii) and (iii) of PART4 were not reviewed.

## 5. The published statement, checked against sources

**Silverman, *The Arithmetic of Elliptic Curves*, VII.3, Proposition 3.1.** For `E/K` over a local field and
`m ≥ 1` prime to the residue characteristic: (a) `E₁(K)` has no nontrivial point of order `m`; (b) if the reduced
curve is nonsingular, the reduction map `E(K)[m] → Ẽ(k)` is injective. I could not open the book. The number
"Proposition VII.3.1" and part (b) are confirmed from four papers that quote it in this form; the wording above is
theirs and mine, not copied from the page. It is applied to `Y² = X³ − X` over the completion at `𝔓` of the field
of `E[2c²]`, with `m = 2c²` and `p ∤ 2c`; the model has discriminant 64, so the reduction is good at every odd
prime.

Nothing else published enters beyond what [`REVIEW.md`](REVIEW.md), section 6, lists for results 2 to 4.

## 6. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps (exposition).**

1. §3 should say why `T = 1 ± 2i` belongs to `E[π] ∪ E[π̄]`. One line: `[2]P = ±[i]P` is `5x⁴ − 2x² + 1 = 0`.
2. §3 should say that it uses from §2 only the description of the roots and their simplicity, not the reciprocity
   statement. As written, a reader may think the family rests on the main theorem of complex multiplication.

**(c) Weak concerns.**

1. The condition at 5 is over-used: "`d ≡ 0` or `∞` modulo 5" is not needed (section 2 (c)). Harmless.
2. Phrases such as "the Weber value of `E[1+2i]` is `1+2i`" depend on the normalisation of `[i]`. With
   `[i](x,y) = (−x, iy)` a hand computation of `y(2[i]P)` gives that `x² = 1/(1+2i)` belongs to `E[1+2i]`; I did
   not check this by machine, and the proof does not need to know which is which.

**(d) Optional.**

1. For `k ≤ 4` the norms follow the pattern `N(G(π)) = 2^{2c²−5}·5^{2k−1}` and `N(F̄(π)) = 2^{2c²}`. A proof of
   this closed form would replace step 4 by an explicit computation; it is not needed.

## 7. Comparison with the first referee

I agree with the verdict and with every step of the first report's table for claim (i). Differences:

| | First referee | This report |
|---|---|---|
| Root `π` | Factorisation of the reversed `ψ₅` over `Q(i)`; `ψ₅` vanishes at `x² = 1/(1 ± 2i)` | The identity `[2]P = ±[i]P ⟺ 5x⁴ − 2x² + 1 = 0`, which also shows which torsion points are meant |
| Unit claim | General argument; norm of `F′(π)` for `k = 1, 2` | Same argument, through `H′(π)`; exact values for `k = 1, …, 4` |
| At 5 | Uses `d ≡ 0` or `∞` | Shows the condition is unnecessary |
| Inputs | Lists "complex multiplication" as an input | Only `[i]` as an endomorphism and the root count are used; no reciprocity statement |
| Three gaps | Formula for the no-collision step; scope; README phrase on ranks | The first two are already in the text I read; the third is outside the family statement; one new one-line gap (6 (b) 1) |
| The 21 rows | Screening reproduced | Not rerun (outside the subject of this pass) |

**A newer, wider statement (context only, not refereed here).**
[`squares/sector23/PART6.md`](../../squares/sector23/PART6.md), section 1, claims the exclusion of every endpoint
profile with `(a² + b²)/2 = c²` and `5 ∣ c`. I read its proof once and did not check it. Its idea is the same in
skeleton and in ending (the factor `T − π`, the same analysis at 2 and 5, the same rank-zero curve), but **not** in
the step that this report examines: instead of showing that the cofactor is a unit outside `2c`, it proves an exact
valuation identity `v(H) = v(T − π) + v(b ∓ ia)` at every odd prime away from 5, from the formal logarithm near the
5-torsion point, which is what removes the screening at the other primes of `c`. For `c = 5^k` both arguments give
the same conclusion. The family statement signed below does not depend on it.

## 8. The sentence I would sign

**Result 5.** *Let `k ≥ 1` and let `a < b` be the coprime odd positive integers with `a² + b² = 2·5^{2k}` (one pair
for each `k`: `(1,7)`, `(17,31)`, `(73,161)`, `(191,863)`, …). On no board do the two outer marks `P, P′` of an axis
satisfy `a·P = ±b·P′`. Equivalently, neither axis carries a relation of magnitudes `(a,0,b)` or `(b,0,a)`.*

- Level: written proof, refereed twice; unconditional. Exact checks of the two `k`-dependent facts (divisibility by
  `T − π`, unit cofactor) for `k = 1, …, 4`.
- Inputs: (T1)–(T5) of `squares/THEOREM.md` §§1–2; the multiplication formulas (M1)–(M4), with coprimality after
  reduction in characteristic at least 5; the identity `5x⁴ − 2x² + 1`; Silverman VII.3.1(b); arithmetic of `Z[i]`;
  `E(Q) = {O, (0,0)}` for `Y² = X(X² − 10X + 125)`.
- Not to be said on its strength:
  - that every endpoint profile with `5 ∣ c` is excluded: only `c = 5^k` is, uniformly; a mixed `c` needs its own
    screening at the other primes of `c`, and the 18 such rows of norm at most 500 were refereed once, not twice;
  - that any endpoint profile with `5 ∤ c`, or any adjacent profile, is excluded by this argument;
  - that the relation curves have no rational point (each has `d = 0`);
  - that the family is evidence about the existence of a magic square of squares: it removes one profile of each
    norm `b ≈ 1.4·5^k`, a set of density zero among profiles;
  - anything about parts (ii) and (iii) of PART4 (factor patterns, the norm-13 and norm-17 curves).

## 9. Reproduction

From this directory, with PARI/GP 2.17 (a few seconds; PARI stack limit 1.5 GB, far from reached):

~~~sh
nice -n 19 gp -fq -s 1500M result5.gp < /dev/null > result5.out
~~~

## README row (paste-ready)

To replace the current row of `squares/profiles/PART4.md`. Parts (ii) and (iii) keep the level given by the first
referee.

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares, a second descent for two-support relations. (i) **For every `k ≥ 1`, no magic square of nine distinct integer squares has, on either axis, outer marks with a relation of magnitudes `(a,0,b)` where `a² + b² = 2·5^{2k}`** (one pair per `k`: `(1,7), (17,31), (73,161), (191,863), …`; either endpoint order), at any height. Proof: for every `k` the values `T = 1 ± 2i` are simple roots of the middle-column polynomial `U² + V²`, because the points with `[2]P = ±[i]P` (that is `5x⁴ − 2x² + 1 = 0`, `T = 1/x²`) lie in the kernels of `a ± ib`; the cofactor of `T − π`, `π = 1+2i`, is a unit at `π` outside 10, by injectivity of reduction on torsion of order prime to the characteristic; so `u² − πv²` has even valuation outside 10, valuation 0 or 1 at `π`, and 0 at `π̄` and above 2. Residues modulo 8 then force `(d² − π)/π` to be a square in `Z[i]`, and the norm lands on the rank-zero curve `Y² = X(X² − 10X + 125)` of the `(1,0,7)` case. The same descent, with a finite screening at the other primes of `c`, excludes all 21 endpoint survivors of norm at most 500 with `5 ∣ c` (below norm 74: `(1,0,7)`, `(17,0,31)`). (ii) The endpoint factor patterns over `Q(i)` follow from CM (two factors of degree `φ(γ)/4` per divisor `γ`). (iii) After both descents 31 of the 33 two-support profiles of norm at most 74 remain, and 212 of 233 placed pairs of norm at most 500. The next endpoint factors give curves over `Q(i)` of positive rank: norm 17, ranks 1 and 2 (exact), torsion 2; norm 13, ranks in `[1,2]`, torsion trivial. They exclude nothing | (i) the family: written proof, **refereed twice** (second, slow pass: chain written out for general `k` with every input named; the root located by an elementary identity; the unit claim verified exactly at `T = π` for `k = 1, …, 4`, the norm of the cofactor being `2^{2c²−5}·5^{2k−1}`; full factorisation over `Q(i)` for `k = 1, 2`; unconditional). The 18 further rows with `5 ∣ c`, `c ≠ 5^k`: refereed once (screening reproduced by independent code in the first pass, not rerun in the second). (ii) written proof, refereed once; three patterns factored directly. (iii) norm-17 ranks by an independent 2-isogeny descent over `Z[i]` (unconditional); norm-13 bounds reproduced with the class number certified; the direct norm-13 rank "exactly 1" rests on the author's unreplayed dyadic computation | index 2: refereed (not used: the proof is a descent) | [`squares/profiles/PART4.md`](squares/profiles/PART4.md), [`first review`](reviews/squares-profiles/REVIEW-PART4.md), [`second review`](reviews/squares-profiles-second/REVIEW-FAMILY.md) |
