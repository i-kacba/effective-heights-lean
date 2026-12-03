# Addendum: literature check for the final axis-rank theorem

3 December 2026. All URLs below were accessed on 3 December 2026. This addendum supplements [REPORT.md](REPORT.md) and does not repeat its source notes. It checks the final form of the theorem in [squares/THEOREM.md](../../squares/THEOREM.md), which has an independent internal review in [reviews/squares-theorem/REVIEW.md](../../reviews/squares-theorem/REVIEW.md). Internal review is not external refereeing. Nothing here claims novelty. "Not found" means only that the result was absent from the sources and searches listed in §5.

## Outcome

- **Main statement.** No consulted source states that the two axial triples of a magic square of distinct squares cannot both generate subgroups of rank at most two. No source states that some axis has three independent marks, or gives any joint rank floor for the six (or eight) natural points. The strongest published or posted rank statement on these points is still R. Heard's per-axis floor: **each** triple generates a subgroup of rank at least two. Heard's paper says explicitly that it does not know how to reach rank two. The final theorem is therefore **not found** in this form. Its rank-one-and-rank-two content on a *single* axis remains Heard's.
- **Centre floor `e ≥ 65`.** The four-representation argument has a **2010 precedent in a weaker form**: e is composite. The prime condition `p ≡ 1 (mod 4)` is classical. Unrefereed public projects claim stronger structural floors, namely at least three distinct split primes, which gives `e ≥ 1105`. Computational exclusions reach a centre root of `10¹³` to `10¹⁵`. The floor is an elementary input to the proof and is not advertised as a result.
- **Coupling of the axes.** No precedent was found for the exact local identity: the finite part of a pairing on one axis equals the common pole depth on the other. No precedent was found for any coupling of the two progression families through heights or 2-descent. The general machinery is standard: local heights, polarization and formal groups.
- **Short relations.** Exclusion of the `(1,1,2)` shape **has a public precedent**: the MagicNumbers "group progression" note. The parity of coefficient sums is **not found**. The earlier collinearity exclusion is a special case of it. The norm-four shapes `(1,2,3)`, `(1,1,4)`, `(1,3,4)` were **not found** outside the same owner's earlier attacks.

## 1. Rank statements about the natural points of a magic square of squares

| Source | What is proved or stated, exactly | Relation to the theorem |
|---|---|---|
| Robertson, *Magic squares of squares*, Math. Mag. 69 (1996) 289–293. [DOI](https://doi.org/10.1080/0025570X.1996.11996457) · [JSTOR 2690537](https://www.jstor.org/stable/2690537) | Full text not accessed (paywall). Secondary sources (Bremner I, Heard, Auel–Singer) agree that it introduces the correspondence with three doubled points whose abscissae are in arithmetic progression. | Construction only. |
| Bremner, *On squares of squares*, Acta Arith. 88 (1999) 289–297, §1, pp. 290–291. [PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8837.pdf) | “the existence of a magic square of squares is equivalent to the existence of three points in 2E(Q) with x-coordinates in arithmetic progression … seems to be a very restrictive condition, certainly when the rank of E(Q) is small.” §2 has rank computations for auxiliary fibrations, and rank 2 over `Q(s)` for curves giving 7-sum squares, not for the progression subgroup. | A heuristic remark on small rank, with no theorem. One axis only. |
| Bremner, *On squares of squares II*, Acta Arith. 99 (2001) 289–308. [DOI](https://doi.org/10.4064/aa99-3-6) | Six-square configurations and the surface. See REPORT.md. | No rank floor for marks. |
| Cilleruelo–Granville, *Lattice points on circles, squares in arithmetic progressions and sumsets of squares*, §8, around (8.1). [arXiv](https://arxiv.org/abs/math/0608109) | 3-by-3 GAPs of squares correspond to `(Δ; P₁,P₂,P₃)` with `x(2Pᵢ)` in arithmetic progression. Citing Bremner–Silverman–Tzanakis: “if there is such an arithmetic progression of rational points then the rank of E_Δ must be at least 2.” Only one curve `E_Δ` is considered. | A one-axis **ambient** rank floor of 2, resting on an integral-points theorem. REPORT.md explains why that citation does not cover rational doubles. No second axis. |
| Heard, *rank1-exclusion* working paper and Lean repository, single commit `e44c180` of 6 Nov 2026. Theorem 1.1, Corollary 1.2, Remarks 5.3–5.4. [Repository](https://github.com/rheard/magic-squares-rank-one) · [Paper](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) | Theorem 1.1: “These three points generate a subgroup of E_n(ℚ) of rank at least two. The same holds for the three points that the a-progressions give.” Corollary: the squarefree part of either diagonal difference has `rank E_n(ℚ) ≥ 2`. Remark 5.4: rank two is left open. The README and Lean code (`two_le_finrank_a`, `two_le_finrank_b`) treat the axes **separately**, with no joint claim. | **Weaker, different form.** Per-axis rank ≥ 2 against our claim that both axes cannot have rank ≤ 2. Heard excludes rank one on each axis unconditionally. Our theorem does not imply that. Combining the two gives joint Gaussian rank ≥ 5 for distinct step classes (THEOREM.md §2). |
| MagicNumbers (O. Tiber Labs), “Certified elliptic research” and the research index. [Page](https://labs.ofertiber.com/magic-square/research.html?doc=CERTIFIED_ELLIPTIC_RESEARCH.md) · [Collinear triples](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fthree-prime-20260909%2Fgroup-law%2FPROOF.md) · [Group progression](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fvaluation-complement-20260909%2FGROUP_PROGRESSION.md) | The three points “can never be collinear, and never form a group progression A + C = 2B in any order. … Only these two shapes are excluded; arbitrary triples remain open.” Its gap list still says “Must the related elliptic curves have rank at least 2?” and “neither proved nor refuted”. No joint or two-axis statement. Self-described as AI-reviewed and not refereed. | Single-axis shape exclusions. See §2(c). |
| Auel–Singer, *The algebraic geometry of 3-by-3 magic squares of squares*, arXiv:2609.09351v1, 8 Sep 2026 (only version). [arXiv](https://arxiv.org/abs/2609.09351) | Geometry of the surface: automorphisms, Hodge diamond, a Picard sublattice of rank 518 against an upper bound of 544, and hyperplane sections linked to `y² = x³ − d²x` over biquadratic fields. See REPORT.md for section numbers. | No Mordell–Weil rank statement about the marks. |
| Bruin–Thomas–Várilly-Alvarado, Algebra & Number Theory 16 (2022), Theorem 1.5. [arXiv v3](https://arxiv.org/abs/1912.08908) | The surface is algebraically quasi-hyperbolic. | Geometric finiteness only. |
| Kominers, *Center-zero magic squares of squares over number fields*. [PDF](https://www.scottkom.com/assets/articles/Kominers_Center-Zero_Magic_Squares.pdf) | Center-zero squares over `Q(i,√n)`, using `rank E(K) = 2 rank E_n(Q)`. | Different locus (centre 0). |
| Boyer, survey, search chronology and prizes. [Survey](http://www.multimagie.com/English/SquaresOfSquares.htm) · [Chronology](http://www.multimagie.com/English/SquaresOfSquaresSearch.htm) | Prizes: Gardner's $100 (1996, open problem 1) and Boyer's €1000 plus champagne (sub-problem 2). The chronology runs to 18 May 2020 and contains no rank statement. | History and searches. |
| Gardner (Quantum, 1996), LaBar (Problem 270, Coll. Math. J. 15 (1984)), Guy D15, the Parker square (Numberphile 2016) and Parker's US$10,000 bounty (Feb 2025). [Wikipedia summary](https://en.wikipedia.org/wiki/Magic_square_of_squares) · [Aperiodical, Feb 2025](https://aperiodical.com/2025/02/double-maths-first-thing-issue-19/) | Problem statements and prizes. | No rank content. |
| Rabern, *Properties of magic squares of squares*, Rose-Hulman UMJ 4(1) (2003), Theorems 1.1–1.4. [Author copy](https://landon.github.io/graphdata/Papers/magic.pdf) | Congruence and prime-divisor restrictions. | No rank content. |
| Buell, *A search for a magic hourglass* (2004). [PDF](http://www.multimagie.com/Buell.pdf) | Computational search. See §2(a). | No rank content. |
| Kepler71, *magic-square-of-squares*, lab notebook of 10–25 Sep 2026. [Repository](https://github.com/Kepler71/magic-square-of-squares) | Excludes three edge-pair ratios via a genus-2 curve, `rank E₁(k) = 1` and elliptic Chabauty, unconditional for three of eleven sections. | Different curves. No statement on the marks. |
| drew2apps, *magic-square-of-squares-lean*, release 0.8.3 of 2 Dec 2026. [Repository](https://github.com/drew2apps/magic-square-of-squares-lean) | Elliptic quotients `E±` of `y² = F0·F8·GL` have rank ≥ 1 (≥ 2 under a side condition) “for all rational m, n”. A census closed with rank-0 curves, and the three-split-prime centre claim (§2(a)). “Written by AI models, read by no person.” | Ranks of auxiliary quotient curves, not of the progression subgroups. |
| Rigidity Lab (Samieinejad–Wolinski), *magic-squares-agents*. [Repository](https://github.com/ksamiein-eng/magic-squares-agents) | Recasts the board through the four Pythagorean points on the rational unit circle `T(Q)` for the four lines through the centre. Studies the **multiplicative** exponent rank of those points, with numerical evidence and a “degeneracy-rank lemma” (rank ≤ 3 for degenerate points). | **Different group.** A rank of natural points in the norm-one torus, not on the congruent-number curves. It is the closest structural analogue found and is unrelated to elliptic heights. |
| MathOverflow, via the Stack Exchange API, title and body search for “magic square(s) of squares”. Threads 409340, 476374, 479128, 506272, 509941. [Example: 409340](https://mathoverflow.net/questions/409340) | Parametric six-square families, a rank-2 elliptic curve in an hourglass construction (409340), and proposed solutions. | No rank floor for the marks. |

**Eight points.** None of the sources defines or studies the two extra marks attached to `S ± D`. No statement about eight points was found.

## 2. Auxiliary statements

### (a) Lower bounds for the centre

| Bound | Source and location | Status |
|---|---|---|
| Every prime factor of the primitive centre root is `≡ 1 (mod 4)` | Rabern 2003, Theorems 1.1–1.4 and Corollary 1.1, pp. 1–3, quoted in REPORT.md: “The only prime divisors of e are of the form p ≡ 1(mod 4)”. Also Hang Lung Mathematics Awards 4 (2010) 201–224, P. H. Li, Property 5. [HLMA PDF](https://hlma.hanglung.com/assets/F1C84AA0-03F5-458F-87AF-84A6159D7F8B/011.pdf) | Published (student journals). |
| The centre root is not prime. The proof notes that `2y₅²` has four essentially different representations as a sum of two squares. | HLMA 2010, Property 8, p. 207 | Published. **This is the same four-representation argument as ours in weaker form.** Counting representations then gives `e ≥ 5·13 = 65` at once. |
| The centre root has at least three distinct prime factors `≡ 1 (mod 4)`, so `e ≥ 5·13·17 = 1105` | MagicNumbers, labelled “reconstructed known result”, first claimed by an AI-generated external project. drew2apps “Run 15”. Rojas Avilés, *Biprime Center N2*, Lean repository (exactly two primes excluded). [MagicNumbers](https://labs.ofertiber.com/magic-square/research.html?doc=CERTIFIED_ELLIPTIC_RESEARCH.md) · [N2 repository](https://github.com/ojco142857-code/3x3-Magic-Squares-of-Squares-Biprime-Center-N2) | Unrefereed. Stronger than `e ≥ 65` if correct. |
| Every entry exceeds `10¹⁴` | Morgenstern, reported 19 Dec 2006 on Boyer's chronology (original page on the Wayback Machine). Later searches by step `d` went up to `2.4·10²¹`, and up to `6.0·10²³` for primitive steps of the form `4mn(m²−n²)` (Feb 2014). | Unrefereed search. |
| Centre cell `> 25·10²⁴`, so `e > 5·10¹²` | Buell 2004, Theorem 1.1. Quoted by Pierrat–Thiriet–Zimmermann, note dated 13 March 2015, p. 1. [PTZ](https://members.loria.fr/PZimmermann/papers/squares.pdf) | Unrefereed manuscript. REPORT.md notes PTZ's caveat on common factors. |
| No square of 7 or more squares with square centre cell `≤ 10²⁸`, so `e ≤ 10¹⁴` is excluded, apart from Bremner's known square | Chaffin, post of 17 Nov 2019, work around 2008. [Page](https://benchaffin.com/magic-squares/magic-squares.html) | Unrefereed. Covers nine-square boards as a subfamily. |
| `e ≤ 10¹³` | tcox-coding *m2o2* (undated, 2026), with CPU/GPU agreement and a brute-force cross-check. [Repository](https://github.com/tcox-coding/m2o2) | Unrefereed. |
| `e ≤ 10¹⁵` | MagicNumbers completed validation, 4 Oct 2026 (date inferred from the document path). [Page](https://labs.ofertiber.com/magic-square/) · [Validation](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fcompleted-validation-20261004%2FREADME.md) | Unrefereed. It is the largest exclusion found. |

No refereed journal publication of an exhaustive centre bound was found. The best publicly documented exhaustive exclusion is a centre root `≤ 10¹⁵` (MagicNumbers, October 2026). The best older independent one is `≤ 10¹⁴` (Chaffin, 2019). The theorem's `e ≥ 65` and its analytic threshold `e ≥ 24` are far weaker. They are elementary inputs and should be presented that way. The proof needs no search, which is the only point in their favour.

### (b) Coupling of the two families of progressions

- **Through heights.** THEOREM.md §2 shows that the odd-prime part of a pairing between two marks on one axis equals the common pole depth on the other axis, plus the crossing divisibility `g_i g'_j | m + iS + jD`. No source was found that relates canonical heights or local heights of points on `E_D` to denominators of points on `E_S` for a common configuration. The nearest relatives all concern **one** curve:
  - Cremona–Prickett–Siksek and Voutier–Yabuta give local heights and explicit comparisons (REPORT.md, row B).
  - Heard, Remark 5.4, notes shared denominator primes within one triple.
  - Silverman's gcd theorem on denominators is conditional on Vojta ([arXiv](https://arxiv.org/abs/math/0407415)).
  - Stange's elliptic nets ([arXiv](https://arxiv.org/abs/0710.1316)).
  - Lowry-Duda (appendix by Hassett), *Congruent number triangles with the same hypotenuse*, Simons Symposia 2021, §3.2 ([arXiv](https://arxiv.org/abs/2002.01024)): hypotenuse `h ≥ H(P)/2t` for a point on `E_t`, comparing a common hypotenuse with heights on a single curve. Our magic-square centre root is the common hypotenuse of four triangles of *different* areas `D/4, S/4, (D±S)/4`.
- **Through 2-descent.** Heard's Lemma 2.1 and Remark 5.3 use full 2-descent on each axis separately. Euler's concordant forms (Euler E758; Ono, *Euler's concordant forms*, Acta Arith. 78 (1996)) are the classical frame for simultaneous squareness of `x² + My²` and `x² + Ny²`. Our centre satisfies four such conditions, `e² ± S` and `e² ± D` squares. The concordant-forms literature consulted ([arXiv:1408.1522](https://arxiv.org/abs/1408.1522), [arXiv:1610.03430](https://arxiv.org/abs/1610.03430) §5) studies one curve `y² = x(x+M)(x+N)` per pair, with no coupling of Mordell–Weil lattices across two pairs. **No precedent found.**

### (c) Short relations on one axis

- **`(1,1,2)` excluded, all placements.** Found in the MagicNumbers “Group progression” note (opening statement, local argument at 3). Our proof is also 3-adic. **Same statement, found.**
- **Collinear triples.** Found in MagicNumbers “Collinear triples”. This is the `(1,1,1)` profile, a special case of our parity lemma (odd coefficient sum).
- **Parity: every relation has even coefficient sum.** Not found.
- **No primitive relation of norm `≤ 4`.** Shapes `(1,2,3)`, `(1,1,4)`, `(1,3,4)` were not found externally. The result comes from the same owner's earlier attack and is re-proved in THEOREM.md §3.
- **Gram tools.** The positivity test `b Σ (hᵢ+b)⁻¹ < 1` and the covolume bound `A ≥ √3 μ/2` are standard linear algebra: Gershgorin-type domination, and Lagrange–Gauss reduction (Hermite's constant in dimension 2). Their combination with the board's height envelope was not found.

## 3. Triples with abscissae in arithmetic progression on congruent-number curves

| Result | Source | Scope |
|---|---|---|
| Heuristic that x-progression points “seem to have a tendency to be independent” | Attributed to Bremner, *On arithmetic progressions on elliptic curves*, Exp. Math. 8 (1999) 409–413. Quoted by García-Selfa–Tornero, Exp. Math. 15 (2006) ([arXiv:math/0604385](https://arxiv.org/abs/math/0604385)) and in [arXiv:0910.0904](https://arxiv.org/abs/0910.0904). | Observation or conjecture. No theorem for three points. |
| A rank-one subgroup contains no non-trivial **integral** arithmetic progression | Bremner–Silverman–Tzanakis, J. Number Theory 80 (2000), Theorem 1.1 ([PDF](https://www.math.uoc.gr/~tzanakis/Papers/BrSiTz.pdf)) | Integral only. Never applies to primitive boards (REPORT.md). |
| `2P ∉ E_D(Z)` for non-torsion `P` | Chan, Lemma 9.3 ([arXiv:2004.03331](https://arxiv.org/abs/2004.03331)) | Explains why BST does not reach doubles. |
| Three doubled points from a magic square (one axis) generate rank ≥ 2 | Heard, Theorem 1.1, via primitive divisors (Voutier–Yabuta, Verzobio) | Rational. Per axis. Lean-checked modulo named hypotheses. |
| Non-collinearity and no `A + C = 2B` | MagicNumbers (above) | Two shapes on one axis. |
| Long x-progressions force large rank (fixed `j`), with uniform and effective variants | García-Fritz–Pasten, [arXiv:1910.14485](https://arxiv.org/abs/1910.14485), Theorem 1.1. It treats `y² = x³ − n²x` with Heath-Brown's moments. Also [arXiv:2604.04850](https://arxiv.org/abs/2604.04850), [arXiv:2603.06483](https://arxiv.org/abs/2603.06483) | Asymptotic in the length. Silent for length 3. |
| Four independent points in x-progression over `Q(t)` on Mordell curves `y² = x³ + k(t)` | Ulas, [arXiv:0901.2076](https://arxiv.org/abs/0901.2076) | Different family. Constructions, not obstructions. |

No result was found that forces rank three for a three-term x-progression of doubled points on a congruent-number curve, alone or paired with a second curve. On a single axis such a statement would go beyond every result above. The theorem asserts it only for one of the two axes, and only under the magic-square coupling.

## 4. Conclusion, claim by claim

| Claim in THEOREM.md | Verdict | Closest source |
|---|---|---|
| The two marked subgroups cannot both have rank `≤ 2`, so some axis has three independent marks | **Not found in the sources consulted** | Heard, Theorem 1.1 (each axis ≥ 2, separately). Cilleruelo–Granville §8 (ambient ≥ 2, one axis). |
| Immediate consequence: `rank E_{sf(D)}(Q) ≥ 3` or `rank E_{sf(S)}(Q) ≥ 3` | **Not found** | Heard, Corollary 1.2 (each ≥ 2). |
| Joint Gaussian rank `≥ 4` for distinct step classes (`≥ 5` with Heard) | **Not found** | Heard (per axis). |
| Six or eight natural points, any joint rank floor | **Not found** | None. |
| Rank 0 excluded on each axis (doubles are non-torsion) | **Found in weaker or equivalent form**: standard torsion of `E_n` plus Heard's floor | Heard, Theorem 1.1. |
| Centre floor `e ≥ 65` | **Found in weaker form** (HLMA 2010, Property 8: same four-representation argument, conclusion “not prime”). Stronger unrefereed claims (`e ≥ 1105`) and searches (`e > 10¹⁵`) exist. | §2(a) |
| Cross-axis local height identity and crossing divisibility | **Not found**. The machinery is standard. | REPORT.md row B. Lowry-Duda (single curve). |
| Coupling through 2-descent | **Not found** | Heard Lemma 2.1 (per axis). Concordant forms (per pair). |
| Parity of relation coefficients | **Not found**. The collinear special case is public. | MagicNumbers. |
| `(1,1,2)` exclusion | **Found** | MagicNumbers “Group progression”. |
| Norm-four one-axis exclusions, shared-prime estimate | **Not found** outside the same owner's earlier attacks | — |
| Gram positivity test and covolume bound | **Standard tools**. The specific envelope was not found. | Lagrange–Gauss reduction. |

## 5. Search scope and gaps

- **Search terms**, run through web search (US index) and the arXiv/GitHub/Stack Exchange APIs, 3 Dec 2026:
  - “magic square of squares elliptic curve rank congruent number three points arithmetic progression”
  - “magic square of squares rank three / rank at least three … both diagonals”
  - “rheard magic-squares-rank-one rank two”
  - “two congruent number curves common x-coordinate canonical height magic square”
  - “concordant forms Euler magic square of squares”
  - “points x-coordinates arithmetic progression elliptic curve linearly independent rank”
  - “3x3 generalized arithmetic progression of squares elliptic curve rank”
  - “magic square of squares centre root three distinct primes 1 mod 4”
  - “magic square of squares search bound 2025/2026 center exhaustive”
  - “Pierrat Thiriet Zimmermann”
  - “Gardner 1996 Quantum prize / LaBar Problem 270 / Parker square bounty”
  - arXiv 2026 “magic square(s) of squares”
  - GitHub repositories “magic square of squares” sorted by update
  - Stack Exchange `search/advanced` on mathoverflow and math.stackexchange for “magic square(s) of squares”
- **Excluded as prior art:** the repositories of this project's owner that showed up in the GitHub search. They are the same owner's work.
- **Not accessed:**
  - Robertson 1996 full text.
  - LaBar's original problem and Guy D15.
  - Gardner's Quantum articles.
  - Boyer's Mathematical Intelligencer article (paywall).
  - Morgenstern's archived pages, cited through Boyer's chronology.
  - Bremner's Experimental Math. paper, cited through García-Selfa–Tornero.
  - The repository `dzoba/magic-squares-of-squares`, which returned 404.
  - MathOverflow pages, which were reached only through the Stack Exchange API. Direct fetching was blocked.
  - Auel–Singer, read only at the abstract level today. REPORT.md read the full v1.
