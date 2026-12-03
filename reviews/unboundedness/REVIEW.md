# Referee report: the two "height is not bounded here" claims

Independent referee of this attack. Reviewed read-only:

1. [`classical/packet-rank2/REPORT.md`](../../classical/packet-rank2/REPORT.md) and its scripts (rank-two packets, relation curves, lattice bound, census).
2. [`literature/bounded-height/REPORT.md`](../../literature/bounded-height/REPORT.md): the deduction "unbounded heights at exact ranks 4, 5 and 6 over the algebraic closure", the "direct explicit corollary" of Viada's Proposition 5.1, and `benchmarks.py`.

Nothing in those folders was modified. Every script named below is in this folder and was run here.

## Outcome

| Item | Verdict |
|---|---|
| Part 1 (i): six families, their relations, exact rank two, unbounded height | **Correct.** All six relations checked exactly over Q(t). The rank-two certificates work, and they persist on congruence classes of the parameter. |
| Part 1 (ii): classification for sup-norm ≤ 2 | **Correct where checked.** I checked all identity components (degrees, absolute irreducibility, geometric genera) and replayed the singularities. Both genus-one exclusions were replayed symbolically. I checked 3 of the about 40 torsion entries. |
| Part 1 (iii): degree ‖λ‖² − 1 and genus ≤ 1 + 9‖λ‖² | **Correct.** The proof was checked. The degree formulas were confirmed exactly for all 33 canonical words with sup-norm ≤ 3. |
| Part 1 (iv): lattice bound and μ₀ | **Correct.** The abstract inequality is unconditional. Its constants come from the earlier attack's refereed Gram "safe inequalities" (level Prior here) and from Voutier–Yabuta, and both use the same normalisation. |
| Part 1 (v): census at H ≤ 30 | **Reproduced exactly** by an independent re-implementation: 14,442 / 13,986 / 455 / 1, with 152 positive, and the same per-word table. |
| Part 2: barrier at exact ranks 4, 5, 6 over the algebraic closure | **Correct as stated.** One fixable gap of interpretation, (b1): every point it produces lies on a proper closed "coincidence" subset of W. |
| Part 2: Viada corollary and its benchmarks | **Correct deduction.** There is one transcription defect, (a1): C₂ is quoted with denominator m^(4m−5) instead of 2^(4m−5). It raises the m = 1 benchmarks by 0.6 orders of magnitude (2.4 at s = 8). The quoted "≈ 10^336" survives. |
| Adjacent (outside my scope) | `classical/geometry` evaluates the same Proposition 5.1 for the packet surface as `< 2·10^56`. Its script misreads C₄. With its own inputs the value is ≈ 1.2·10^65. See (a2). |

## Part 1: `classical/packet-rank2`

### Checks performed

- **Identities** ([`families.gp`](families.gp), [output](families.out)). I wrote my own chord–tangent law on y² = x³ + 16D and checked everything exactly in Q(t):
  - the chord abscissa x(P_a+P_b) = 4(T² − c³(a+b))/c²;
  - the four exact families: P_a+P_b = P_c on the conic c(a+b) = T, P_c = 2(P_a+P_b) on T = c², P_c = 2P_a on (a−c)²(a+2c) = b³, and P_b+P_c = 2P_a on a = b+c;
  - the order-three relation x(P_c − P_a) = 0 on b³ = (a−c)²(a+c);
  - x(P_a+P_b) = 0 on T² = (a+b)c³, through the model Y² = X³ − 48 and the line (8+2Y : 8−2Y : X²).

  The sixth multiple of (4,4) reproduces the quoted 16-digit line. 2(4,4) = (28,−148), (4,4) has infinite order, and #E(F₂₉) = 30, #E(F₈₉) = 90.
- **Rank two on infinitely many members** ([`family_certs.gp`](family_certs.gp), [output](family_certs.out)). A reduction certificate at primes p₁, p₂ (p ≡ 2 mod 3, ℓ = 5 exactly dividing p+1) depends only on the projective line modulo pᵢ. Suppose t ≡ t₀ modulo p₁ and p₂, with pᵢ not dividing the denominator. Then the primitive representative reduces to a non-zero multiple of the example's line, and D is non-zero modulo pᵢ. So the same F₅-rows recur.

  The relation gives rank ≤ 2, so these members have rank exactly two. This is a valid proof. Each congruence class is dense in the positive interval.

  Tested on 40 random positive scalene members of each class: the certificate and the relation persisted every time. For the genus-one family, n·(4,4) with n = 96 and 186 (lines of 4,054 and 15,217 digits) reduce like n = 6 modulo 29 and 89, have F₅-rank 2, and keep a relation of order 3. Numerically, 30 of the n ≡ 6 mod 90 below 18,000 land in the positive arc |Y| < 4.
- **Degree formulas** ([`degrees.gp`](degrees.gp), [output](degrees.out)). The fibres were restricted to three random rational lines, with the point at infinity kept generic. Exact counts held for all 33 canonical primitive words with ‖λ‖_∞ ≤ 3:
  - identity: 2(‖λ‖² − 1) poles of x(Q_λ) off D = 0, all multiplicities even;
  - order two: 3‖λ‖²;
  - order three: 2‖λ‖² with x = 0 and 6‖λ‖² with x ≠ 0.

  (A first random line with a = c + 10 put the a = c point at infinity. My script now excludes such lines.)
- **Genus and irreducibility** ([`components.gp`](components.gp) → [`components.sing`](components.sing), [output](components.out)). I generated the equations with my own group law and checked them in Singular (`absFactorize`, `genus`). This covers 11 of the 13 identity components with ‖λ‖_∞ ≤ 2 (the line a = c and the (−1,−1,−1) conic, both of genus 0, only through the author-pipeline replay), plus the order-two components of (−1,−1,0) and (−1,−1,1) and the x = 0 order-three quartic of (−1,−1,0). Every degree and genus matches the tables, every component is absolutely irreducible, and every identity component has multiplicity 2 in the denominator.

  The author's pipeline (`relations.py`, `geometry.py`, Singular) also reproduces in [`author_replay/`](author_replay/), including the (δ, τ, branches) data such as (14,26,3) at A for the (−2,−1,2) octic. Arithmetic genus minus δ agrees with every tabulated genus.
- **Genus-one exclusions** ([`genus_one.py`](genus_one.py), [output](genus_one.out)). Every substitution in the (−2,−1,1) quintic chain and in the residual (−2,1,1) quartic chain was checked symbolically.

  The four rational points of Y² + UY = U³ + U are O, (0,0), (1,1) and (1,−2). Only t = −1 is reachable, where the quadratic is q(q+1). The three rational points of Y² + Y = Z³ + Z² + Z − 1 all give r = 0. PARI: both curves have rank 0 (`ellrank` lower = upper = 0), with torsion Z/4 and Z/3.

  The degenerate charts (a = c, c = 0, x = 1) contain no point of U, so there is no positive scalene point. The Fermat-cubic argument for (−2,−1,0) and the positivity arguments for (−1,−1,−1) and (−2,−1,−1) were checked by hand.
- **Small points** ([`small_points_check.gp`](small_points_check.gp), [output](small_points_check.out)). Primitive scalene lines with H ≤ 30 lie on these components as follows:
  - (−2,−2,1) sextic, (−2,−2,−1) octic, both quintics, (−2,−1,0) quartic and residual (−2,1,1) quartic: none;
  - (−2,−1,2) octic: only (3,2,4);
  - (−1,−1,1) conic, (−2,0,1) cubic and the line a = b + c: 13, 7 and 415 lines. That is the census counts 12, 6 and 414 plus the rank-one line (−1,2,3), which lies on all three.
- **Census** ([`scan_check.gp`](scan_check.gp), [output](scan_check.out), 7 s). This is an independent re-implementation:
  - my own enumeration and canonical form;
  - numerical rank from the eigenvalues of the ½h(x) Gram matrix;
  - relations found by `lindep` on a random real combination of the Gram rows, then verified exactly (some multiple n | 6 of the combination is O);
  - lower bounds from my own F_ℓ-reduction certificates, ℓ ∈ [5, 23].

  Result: 14,442 lines, 13,986 of certified rank 3, 455 of certified rank 2 (152 positive), and one of certified rank 1, (−1,2,3). None are unresolved. The per-word table matches the report exactly: (−2,−2,1) 18/3, (−2,−1,2) 1/1, (−2,0,1) 6/4, (−2,1,1) 414/138, (−1,−1,1) 12/4, (−1,0,1) of order 3 4/2.

  The author's own `scan.gp` also reruns to `summary [30, 14442, 455, 1, 0, 0, 0]` ([output](author_replay/scan.out)).
- **Constants, numerically on all 14,442 lines.**
  - max_i ĥ(P_i) − log H ≤ 0.3419 (claimed < 0.63445);
  - tr G − log H ≥ −0.2430 (claimed ≥ −1.9114);
  - on all 455 rank-two lines, the true lattice minimum exceeds μ₀ by at least 0.0837;
  - tr G/(√3 μ) − ‖λ‖₂ ≥ 0.127.

  Uniform floor: over 599,977 non-torsion integral points (|x| ≤ 150, y ≤ 2,000) on Mordell curves, the smallest ½h(x)-normalised height is 0.07505, at (6,18) on y² = x³ + 108 ([`floor_sanity.gp`](floor_sanity.gp)). There t = 2, the extremal value of `height_floor.py`, which also reruns (1,531 pairs, at least 665 bits). So 0.074 is consistent and nearly sharp.

### Assessment of the written arguments

- **Degree.** The degree-six cover B: w⁶ = 16D over a general line has the six branch points, each pulled back once by every normalised mark (the leading formal parameters are proportional to (u,v,z)). The chord formula gives deg(φ_a + φ_b) = 12, hence Gram matrix 6I. The μ₆-equivariant count then gives the plane degrees.
- **Genus.** The argument is sound:
  - V ≡ 3(D_a+D_b+D_c);
  - H_λ = ker λ is connected for primitive λ (unimodular completion);
  - V·V·H_λ = 9·2‖λ‖² = 18‖λ‖²;
  - curves on an abelian surface have non-negative self-intersection and pairwise intersection, so F² ≤ (V|_H)²;
  - adjunction with K = 0;
  - the twist cover is birational onto V on the packet open, where the inverse is explicit;
  - a plane component is dominated by a component of its preimage.

  The same holds for torsion translates H_λ + τ.
- **Rational torsion** of Mordell curves has exponent dividing 6, and the order-3 (x ≠ 0) and order-6 loci force rank-zero twists. Both arguments were checked.
- **Lattice.** The minors of the 2×3 coordinate matrix equal ±A·λ because the marks generate the lattice. Then Cauchy–Binet with det ≤ (tr/2)², each minor ≤ h, and the two-dimensional Hermite bound A ≥ √3μ/2. This is correct. The rank-r Hermite/Cramer remark is also correct: the index is ≤ (γ_r h/μ)^{r/2} and Cramer coefficients lie in [−1,1]·(1/I)Z.

### (a) Clear defects

None found.

### (b) Fixable gaps

- **(b-P1) Status of the constants in (iv).** The numbers 0.36621, (log 5)/6, 0.354 and 0.5216 are the earlier attack's Gram "safe inequalities" (refereed there, level **Prior** here). I checked that they are used within scope:
  - h ≤ log H + 0.63445 combines "diagonal correction ≤ (log 2)/3 + U = 0.36621" with "K + ΣXᵢ ≤ log H + (log 5)/6", valid for both signs of D;
  - μ ≥ K_fg − 0.354 is the floor for all non-identity integer combinations, with D > 0 the worse case (D < 0 gives (log 2)/3);
  - ĥ ≥ h(t)/6 − 0.5216 is stated there for marks. Its proof (ĥ = h(t)/6 + Σ_v Ξ_v(t), with Ξ₂ ≥ 0, Ξ₃ ≥ −(log 3)/4 and Ξ_∞ ≥ −L±) depends only on t and the sign class, so it applies to every rational point of every rational Mordell curve, as the 0.074 argument needs.

  Repair: label the explicit form of (iv) "conditional on the Prior Gram safe inequalities". The abstract inequality ‖λ‖₂ ≤ tr G/(√3μ) is unconditional.

  Voutier–Yabuta was checked against the arXiv text:
  - their ĥ is ½ lim h(x(2ⁿP))/4ⁿ, half of PARI's `ellheight` and the same as the Gram normalisation;
  - cases (a)–(d) of Theorem 1.2 exhaust all b, because Tamagawa numbers at p > 3 on y² = x³ + b are 1, 2, 3 or 4;
  - for log|b| ≥ 10 cases (a)–(c) dominate log|b|/36 − 0.2262, which is case (d) verbatim;
  - |b| ≥ |d|/4 gives −0.2647, which rounds outward to −0.265.

### (c) Weak concerns

- Most torsion-table entries (degrees above 18, the "aggregate δ = 126" argument, and the positivity statements on high-genus torsion factors) were not independently recomputed. I replayed only three of them.
- The Eisenstein-word version of the degree formula is plausible from the Hermitian Gram 6I but was not tested.

### (d) Optional remarks

- In section 2 the persistence argument ("fixing the two residue classes of the parameter") deserves one more sentence. Say that the primitive representative reduces to a non-zero scalar multiple of the example's line, that D stays non-zero modulo p, and that the denominator of t must be prime to p.
- "Each family has a small certificate at 29, 59": the large line example uses 29 and 179. This is harmless, since the small example (1,2,3) uses 29 and 59.
- The rank-one line (−1,2,3) lies on the (−1,−1,1) conic, the (−2,0,1) cubic and the line a = b + c. This explains the small-point counts above and may be worth a footnote in the census.

## Part 2: `literature/bounded-height`

### The barrier at exact ranks 4, 5, 6

Checks ([`barrier_check.py`](barrier_check.py), [output](barrier_check.out)):

1. **The curves lie on W.**
   - In the Cayley chart y = (w+1)/(w−1), the packet equation y_a y_b + y_a y_c + y_b y_c + 1 equals 4(w_a w_b w_c − 1)/∏(wᵢ − 1). So each row and column of the mark array (the two parallel classes of the six transversals) imposes product one, and x³ = 4w/(w−1)² on y² = x³ + 1.
   - The nine characters of the 4-dimensional torus are primitive and pairwise non-parallel. The divisors wᵢⱼ = 1 are therefore distinct and irreducible, and the radicands have valuation −2 along exactly one of them. So the full cube-root cover is an irreducible fourfold.
   - Its product-polarisation degree is 4!·3⁵·Σ_S |det χ_S| = 4!·3⁵·81 = **472,392**, exactly the Stage-0 degree of the nine-cell image. This is a strong consistency check that W is this cover.
   - The monomial curves wᵢⱼ = t^(aᵢⱼ), with zero row and column sums, lie on it for every choice of cube roots.
   - Exponent −m gives y ↦ −y with the same x³, that is, the opposite point.
2. **The matrices.** The three matrices have zero row and column sums and magnitude sets {2,4,8,10}, {3,4,7,8,15} and {3,4,6,7,8,14}. Each magnitude occurs at most three times.
3. **Kummer independence.** For m < l, a primitive l-th root of unity is a pole of order 2 of f_l = 4tˡ/(tˡ−1)² and a unit for f_m. So the classes are distinct, and they are non-trivial at t = 1.

   Distinct classes give distinct characters of the Galois group of the compositum. The forms dx_m/(2y_m) lie in distinct eigenspaces and are therefore linearly independent. Full independence of the classes is not needed. A numerical check of the r×r differential matrix at random points of the curve gives a non-zero determinant for r = 4, 5, 6.
4. **Transversality.** A translate of a proper abelian subvariety containing the curve gives a non-zero ψ ∈ End(E)^r with ψ∘φ constant, hence Σ a_m φ_m^*ω = 0. This is a contradiction, so the curve in E^r is transverse. This step is correct.
5. **From transverse curve to exact rank r.** For a curve X ⊂ E^r and s = 1, a curve Y = X is anomalous only inside a proper translate. So X^{oa,[1]} = X when X is transverse. Habegger's theorem (for transverse curves also the earlier result cited as [7] in Viada's optimality paper) then bounds the height on X ∩ (E^r)^{[1]}, the points of rank < r.

   A non-constant coordinate is surjective on the projective normalisation, so ĥ is unbounded on the curve. Rank ≤ r holds because the nine coordinates are ±(unit)·φ_m. The theorem is applied correctly.

**(b1) Fixable gap: the points lie on a proper closed "coincidence" subset.** With r < 9 magnitudes for nine cells, two cells always share a magnitude (pigeonhole). So every point produced satisfies P_ij = ε·P_kl for two cells and a unit ε ∈ {±1, ±ω, ±ω²} of End(E). Twisting by cube roots of unity makes the abscissae distinct but does not leave this locus.

Call this locus Z_coinc. It is a proper Zariski-closed subset of W. The deduction therefore proves unboundedness at exact rank r **on Z_coinc**, not on a dense open subset of W.

The README sentence "the height is unbounded at each exact rank 4, 5 and 6" is literally true. But the message "any bound at ranks 4–6 must use rationality" is shown only for bound statements that do not exclude Z_coinc.

Repair, with a dense version available from what is already in the report:

- The frozen cross gives W^{oa,[5]} = ∅, hence W^{oa,[4]} = W^{oa} = ∅. Viada, *The optimality of the Bounded Height Conjecture*, Theorem 1.3 (checked against the JTNB text) then gives: on **every** non-empty Zariski open U ⊂ W, the points of rank ≤ 5 have unbounded height.
- Habegger at s = 6 bounds the rank ≤ 3 points on W^{oa,[6]}. So on every non-empty open U ⊂ W^{oa,[6]}, **points of rank exactly 4 or 5 have unbounded height**. This is conditional on W^{oa,[6]} ≠ ∅, the Stage-0 claim.
- Exact rank 6 on a dense open, and the separate exact ranks 4 and 5 on a dense open, are not established by the report or by this repair.

### What it says about rational squares with nine distinct positive entries

Nothing. In detail:

- The points are over number fields of unbounded degree, not over Q. A rational square needs all nine marks rational on one sextic twist E_d, and nothing in the construction controls this.
- The points lie on Z_coinc, where two cells carry equal or opposite marks up to a unit. The repaired dense statement says nothing about positivity, distinctness or rationality either.
- No lift to an algebraic additive grid with non-degenerate lines (abcD ≠ 0) is shown, and no real or positive chamber condition is imposed.

What it does say over Q̄:

- No height bound holds on W at exact rank 4, 5 or 6 (on Z_coinc).
- No height bound holds at rank 4 or 5 on any non-empty open subset of W^{oa,[6]} (by the repair).

So a bound for squares at ranks 4 and 5 must use rationality on one twist, or positivity and distinctness, and not only geometry over Q̄. At rank 6 this has been shown only for bounds that do not exclude Z_coinc.

### The direct explicit corollary (Viada, arXiv:1609.04615, Proposition 5.1)

I checked the statement against the arXiv PDF (page 14, Proposition 5.1; page 18, the end of its proof):

- deg(H+P) ≤ C₃|D_K|^s T and h₂(H+P) ≤ C₄|D_K|^(N/2+s+2) T^(1−N/(ms)) ĥ(P) + C₁C(E)|D_K|^s T;
- C₃ = 3^N N!(12^(N−1)·2)^s, C₁ = N(N−s+1)C₃;
- C₄ = C₁C₂(m)N²s·2^(N+2)(2(2N)^(2N))^(2/m)/(ω_{2(N−s)}ω_{2s});
- C₂(m) = m³(2m!)⁴/**2**^(4m−5);
- Proposition 2.1: |h₂ − ĥ| ≤ N·C(E), with C(E) = log(432)/4 + 4 for y² = x³ + 1;
- Theorem 2.2 (Philippon): the arithmetic Bézout constant C₀ as quoted.

The deduction of (1) is correct:

- P ∈ V^{oa,[s]} makes P isolated in V ∩ (H+P), because a positive-dimensional component through P would be anomalous with dim Y > max(0, s − codim H) = 0;
- component heights are non-negative by Zhang's lower inequality;
- with T = max(1, (2Ad)^(1/α)) and α = N/(ms) − 1 > 0, the ĥ-term is absorbed.

The hypotheses are: CM by the maximal order (true for j = 0), ms < N, P of rank ≤ m in V^{oa,[s]}, and the bound in Viada's Segre normalisation. All are stated correctly. Proposition 5.1 allows every 1 ≤ s ≤ N (Lemma 5.4).

**(a1) Clear defect, small effect.** The report and `benchmarks.py` use C₂ = m³((2m)!)⁴/m^(4m−5). Viada's statement has 2^(4m−5) in the denominator. The two agree at m = 2; at m = 1 the report's C₂ is 16 instead of 32. My recomputation ([`viada_bound.py`](viada_bound.py), [output](viada_bound.out)) reproduces the author's numbers exactly with their C₂ and gives, with Viada's:

| Case | Report | Corrected (log₁₀) |
|---|---|---|
| packet surface, deg 162 | ≈ 64 (63.82) | 64.43 |
| W, m=1, s=6, deg 10⁴ / 10⁶ / 10⁹ | ≈ 330 / 336 / 345 | 330.24 / 336.24 / 345.24 |
| W, m=1, s=6, Stage-0 Segre degree 3⁴·472,392 | — | 340.99 |
| W, m=1, s=6, ceiling 3⁹·9! | — | 347.80 |
| W, m=1, s=8, deg 10⁶ | ≈ 1288 | 1290.43 |
| W, m=2, s=4, deg 10⁶ | ≈ 793 | 792.81 |

So "≈ 10^336 at degree 10⁶" survives rounding. The fix is to change one line in `benchmarks.py` and the C₂ formula in the report.

The benchmarks remain illustrative, because h₂(W) = deg W is assumed and not computed (the report says so). At the Stage-0 degree the scale is ≈ 10^341. The coarse ceiling 3⁹·9! is a valid Bézout bound: W is a component of X(E,9) cut by five hyperplane sections, three rows and two columns, the sixth condition being implied on the torus.

### (a2) Adjacent defect, outside the assigned scope: `classical/geometry`

`classical/geometry/REPORT.md` and its `height_bound.py` evaluate the same Proposition 5.1 for the packet surface (N = 3, m = 1, s = 2) and print ĥ < 2·10^56. The README status table quotes this figure. The script's translate-height constant is c₁·16·3²·2⁸·(2·6⁶)·486/(27/2). Viada's C₄|D_K|^(11/2) is c₁·C₂·N²·s·2^(N+2)·(2·6⁶)²·3^(11/2)/(π³/2), with C₂ = 32.

The script raises (2(2N)^(2N)) to the power 1 instead of 2/m = 2. It also uses 16·2⁸ in place of C₂·s·2^(N+2) = 32·64. Its A is therefore smaller by a factor of about 2·10^−5, and with T = (2Aδ)² the bound comes out about 9 orders of magnitude too small. With that report's own Chow-height bound h₂(S) < 30,456, the corrected value is ≈ 1.2·10^65 (log₁₀ = 65.08). This needs the attention of whoever owns that report.

### (c) Weak concerns

- The text says "Distinct algebraic abscissae are also possible …". This is true, but a reader may take it to address degeneracy, and it does not (see (b1)).
- It would help to say once, explicitly, that W is *defined* as the closure of the Cayley chart (the full Kummer cover), and that the image of grids is dense in it. Dimension 4 and irreducibility give this, and the degree 472,392 confirms it.
- The "Viada optimality" paragraph says "Once W^{oa,[4]} = ∅ is confirmed". This is already implied by the frozen-cross argument two paragraphs earlier (W^{oa,[5]} = ∅ and the open grows with s), so the condition can be dropped.

### (d) Optional remarks

- The construction gives every exact rank r for which an integer 3×3 matrix with zero row and column sums has exactly r distinct non-zero magnitudes. That includes r = 9, for example rows (1,2,−3), (4,8,−12), (−5,−10,15). For r ≤ 3 the curves lie in the anomalous locus at index 6, consistent with s₀ = 6.

## Verdict per claim and safe statements

| Claim | Verdict | Level after this review |
|---|---|---|
| P1 (i) six families, exact rank two, unbounded height | Correct | Refereed (written proof), with exact certificates |
| P1 (ii) classification for ‖λ‖_∞ ≤ 2 | Correct on everything checked; the torsion table is mostly unchecked | Refereed for the identity fibres; torsion entries written only |
| P1 (iii) degree and genus | Correct | Refereed; degree formula checked exactly for ‖λ‖_∞ ≤ 3 |
| P1 (iv) lattice bound with μ₀ | Correct | Abstract inequality refereed; explicit constants conditional on Prior Gram inequalities and Voutier–Yabuta |
| P1 (v) census H ≤ 30 | Correct | Reproduced exactly (independent code) |
| P2 barrier, exact ranks 4, 5, 6 over Q̄ | Correct as stated; gap (b1) on interpretation | Refereed, restricted to Z_coinc |
| P2 Viada corollary (1) | Correct; C₂ transcription (a1) | Refereed; benchmarks corrected above |

**Safe statements.**

1. On the open set abcD ≠ 0 these six relations hold, for the marks P_a = (4bc, 4(a³−b³−c³)) and their cyclic companions on y² = x³ + 16D:
   - a + b = c ⇒ P_a + P_b = 2P_c;
   - c(a+b) = a² + ab + b² ⇒ P_a + P_b = P_c;
   - a² + ab + b² = c² ⇒ P_c = 2(P_a + P_b);
   - (a−c)²(a+2c) = b³ ⇒ P_c = 2P_a;
   - b³ = (a−c)²(a+c) ⇒ P_c − P_a has order 3;
   - (a²+ab+b²)² = (a+b)c³ ⇒ P_a + P_b has order 3.

   Each of the six curves carries infinitely many primitive positive scalene lines whose three marks span rank exactly two, certified by reduction modulo two fixed primes on congruence classes of the parameter. Consequently, for each of these fixed relation words, positive scalene packets of rank two have unbounded height.
2. For every primitive λ ∈ Z³, the closure of {Q_λ = O} on abcD ≠ 0, with multiplicities and axes retained, is a plane curve of degree ‖λ‖₂² − 1. Each geometric component of the identity fibre or of any torsion fibre has genus ≤ 1 + 9‖λ‖₂².
3. For marks spanning a rank-two lattice with shortest non-zero height μ: ‖λ‖₂ ≤ tr G/(√3 μ) and ‖λ‖_∞ ≤ 2h/(√3 μ). Assuming the earlier attack's refereed Gram safe inequalities and Voutier–Yabuta's Theorem 1.2, both in the ½h(x) normalisation: ‖λ‖₂ ≤ √3(log H + 0.63445)/μ₀ with μ₀ = max{0.074, K_fg − 0.354, (log|d|)/36 − 0.265}.
4. Among the 14,442 primitive scalene lines with H ≤ 30 and abcD ≠ 0, exactly 455 have rank two (152 positive) and exactly one, (−1,2,3), has rank one. All rank-two lines carry one of six words, distributed as tabulated.
5. Over Q̄, for each r ∈ {4, 5, 6}, the nine-mark fourfold W contains an explicit curve on which the height is unbounded and all points of large height have rank exactly r. All these points lie on the proper closed subset where two marks agree up to a unit of End(E). Separately, on every non-empty Zariski open subset of W^{oa,[6]}, points of rank exactly 4 or 5 have unbounded height; this assumes W^{oa,[6]} ≠ ∅. None of this concerns rational squares, distinct entries or positivity.
6. For P ∈ V^{oa,[s]} of rank ≤ m with ms < N, (1) holds with C₂(m) = m³((2m)!)⁴/2^(4m−5). For W with m = 1, s = 6 and h₂(W) = deg W (illustrative), log₁₀ of the bound is about 336.2 at degree 10⁶ and about 341.0 at the Stage-0 degree.

## Reproduction

Run from this folder. The checks need PARI/GP 2.17 and Singular (with `normal.lib` and `absfact.lib`). The Python scripts need SymPy and mpmath (`python3 -m venv .venv && .venv/bin/pip install sympy`).

~~~sh
nice -n 19 gp -fq families.gp           > families.out
nice -n 19 gp -fq family_certs.gp       > family_certs.out
nice -n 19 gp -fq degrees.gp            > degrees.out
nice -n 19 gp -fq components.gp         > components.sing
nice -n 19 Singular -q components.sing  > components.out
nice -n 19 .venv/bin/python genus_one.py     > genus_one.out
nice -n 19 gp -fq scan_check.gp         > scan_check.out          # SCAN_H=n to change the box
nice -n 19 gp -fq small_points_check.gp > small_points_check.out  # needs components.sing
nice -n 19 gp -fq floor_sanity.gp       > floor_sanity.out
nice -n 19 .venv/bin/python barrier_check.py > barrier_check.out
nice -n 19 .venv/bin/python viada_bound.py   > viada_bound.out
~~~

`author_replay/` holds the outputs of the author's `relations.py 2 identity`, `geometry.py` with Singular, and `scan.gp`, all run unchanged.
