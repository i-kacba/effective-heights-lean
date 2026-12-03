# Referee report: explicit Habegger, Part 4 (exact rank-two fibres and the favourable sector)

**Reviewed.**
- [`classical/explicit-habegger/PART4.md`](../../classical/explicit-habegger/PART4.md) at commit `c2c3d67`, with its scripts `fibre_plane.py`, `flex_fibres.py`, `two_torsion_real.py` and `fibre_limits.py`.
- The repaired §4 of PART3, at the same commit.

The referee is an agent of this attack, independent of the author. My scripts are prefixed `part4_` in this folder. The author's scripts, replayed unchanged, have their outputs in [`author_replay/`](author_replay/).

## Verdict

**No significant issues found. There are no clear defects; two counts are stale.**

- **§4 headline: correct.**
  - My exact recomputation gives log Z < **8.2300·10¹⁷**. PART4 rounds this up to 8.24·10¹⁷.
  - Every input is refereed: D_V, h₂(V) ≤ 225·D_V, Viada's comparison and PART2 (8).
  - C₀(4, 2, 3⁹−1) < 13,642.86 is Philippon's constant in Viada's normalisation.
  - The bound holds under three hypotheses: the sector h/μ < 97, which depends on the Prior floor 0.074 through Programme B; marked rank exactly two; and isolation.
- **§2 torsion offsets: correct and complete.**
  - My own GP code reproduces all 2,187 flex offsets, with 0 residual factors.
  - The order-two exclusion is correct. My re-implementation of the inert-prime test excludes 121 of 128 at p = 5, including the author's four real-log survivors. The zero vector is the refereed identity fibre. The other six fail the shifted real-log test. Its clipping core is refereed in Coupled Packets II; I derived its two shift rules myself.
- **§§1, 3 Δ = 4 list: correct.**
  - The repaired companion enumerator reproduces the 283-list.
  - My own elimination, by a different method from the author's, shows the real survivor's rank-two chart is empty over Q̄.
  - The same method shows the witness is empty mod p. The author proves it empty in characteristic zero.
  - PART4's counts 48,245 and 47,962 predate the enumerator repair in Coupled Packets II. They should read **48,247** and **47,964**. The list of 283 is unchanged.
- **§3 structural reduction: complete.** In the sector, rank two reduces to isolated points below the bound and to physical span-two curves at index 7.

**Recommended level:** Refereed, after the count repair. The headline is conditional in the same way as Programme B.

| Claim | Verdict | Level after this review |
|---|---|---|
| §4 log Z < 8.24·10¹⁷ for an isolated rank-two point, h/μ < 97 | Correct; recomputed exactly (8.2300·10¹⁷) | Refereed; conditional on the sector constant (Prior floor 0.074) |
| §4 Σp² < 254,043, coset degree 18Σp², h₂(B+τ) ≤ 243·d_A | Correct | Refereed |
| §1 plane chart (1) and two-torsion norm | Correct (SymPy) | Refereed |
| §2 offset menu: C₃ and C₂ only, 3⁷ + 2⁷ tuples after gauging the pivots | Complete (Olson; case split re-derived) | Refereed |
| §2 2,187 flex offsets: marked affine chart empty over Q̄ | Correct; independently reproduced | Refereed; computer-assisted |
| §2 128 order-two offsets finite or empty on the rank-two chart | Replayed, not recomputed | Author's computation, replayed |
| §2 no rational physical point at any order-two offset | Correct: inert test reproduced, shift rules checked, clipping core refereed | Refereed; computer-assisted |
| §1 all 283 identity-target directions finite or empty; 271 empty lists | Replayed: 283 finite or empty, rows 0–59 empty | Author's computation, replayed; 12 rows have no point list |
| §1 real survivor: rank-two chart empty over Q̄ | Correct; independent elimination in characteristic zero | Refereed |
| §1 nine-label witness: empty triangular list | Consistent; my independent check is mod p only | Author's characteristic-zero computation, replayed; independent mod-p confirmation |
| §1 counts 48,245 / 47,962 | Stale after the companion's repair: 48,247 / 47,964 | Wording repair (b1) |
| §3 dichotomy isolated / span-two curve; anomaly at index 7 | Complete | Refereed (marked genera 10, 10: Riemann–Hurwitz arithmetic only) |

## 1. The headline: isolated rank-two points in the favourable sector (PART4 §4)

**The chain is correct and the number reproduces.** My exact rational recomputation is in [`part4_headline.py`](part4_headline.py), with [output](part4_headline.out); it gives log Z < **8.2300·10¹⁷**. Step by step:

- **Label matrix and split embedding.** A is the 9×2 matrix of the free labels in a basis of the lattice the marks generate. Its 2×2 minors therefore have gcd 1. So A has an integral left inverse, and A: E² → E⁹ is a closed embedding onto an abelian surface B. A point of marked rank two lies in B + τ, with τ the torsion offsets, and this is its minimal torsion coset. Correct.
- **Σp²_ij < 254,043.** Let B be the 9×2 matrix of the marks in orthonormal Néron–Tate coordinates. Then det(BᵀB) = det(AᵀA)·covol² = Σp²·covol² by Cauchy–Binet. Also det(BᵀB) ≤ (tr/2)² ≤ (9h/2)², and planar Hermite gives covol² ≥ 3μ²/4. Hence Σp² ≤ 27(h/μ)², which is < 27·97² = 254,043.

  The ratio h/μ is invariant under normalisation, so the normalisation does not matter. A random check on 2,000 lattices gives the ratio at most 0.34 of the bound. The single-minor bound |p_ij| ≤ (2/√3)(h/μ) < 112.01 is consistent with the coupled-packets referee's Δ ≤ 112.
- **Coset degree 18·Σp².** The Segre hyperplane class is 3L, and L²·[B] = 2·det(AᵀA). So deg = 9·2·Σp². Correct.
- **h₂(B + τ) ≤ 243·d_A.** Torsion points are dense in B + τ. Each has h₂ ≤ ĥ_Viada + 9·C_E < 81, by Viada's Proposition 2.1 with C_E < 8.29. Zhang's inequality h₂ ≤ (dim + 1)·deg·μ₂, as stated in Viada's Theorem 2.3, then gives the bound. Correct.
- **D_V = 38,263,752 and h₂(V) ≤ 225·D_V.**
  - D_V is the Segre degree 3⁴·472,392. The product degree 472,392 is the Stage 0 value, refereed in [`reviews/nine-cell-index/`](../nine-cell-index/REVIEW.md) and recomputed by my point counts in [`fibre_degrees.py`](fibre_degrees.py).
  - h₂(V) ≤ 5·45·D_V is Part 1's bound. Its root-of-unity Cayley points have h₂ < 4.96 per coordinate, which I confirmed in [`constants.py`](constants.py).
  - Both are refereed inputs. The nine-cell referee's own constant, h₂(S) < 30,456, concerns the packet surface S, not V, and is not used here.
- **Arithmetic Bézout.** Philippon's Théorème 3, as stated in Viada's Theorem 2.2 for subvarieties of P^m with the normalised height h₂ (checked against the arXiv text in my first report):

  Σ h₂(Z_i) ≤ deg X·h₂(Y) + deg Y·h₂(X) + C₀(dim X, dim Y, m)·deg X·deg Y,

  with C₀(4, 2, 3⁹−1) = Σ_{i≤4, j≤2} 1/(2(i+j+1)) + (3⁹ − 1 − 3)·log 2 < **13,642.86** < 13,700. Every component has h₂ ≥ 0 (Zhang), and the isolated point is one component. Correct.
- **Canonical comparison and root transfer.** 3ĥ_M ≤ h₂(P) + 81 holds by Viada's Proposition 2.1, with the factor 3 checked in my first report. log Z ≤ ĥ_M + 3 log 3 + 4 log 2 is PART2 (8), refereed. The final number is (D_V·d_A·(243 + 225 + C₀) + 81)/3 + 6.07 < 8.2300·10¹⁷.

**Hypotheses.** The bound needs three things:
- the favourable sector h/μ < 97 (Programme B, refereed in [`reviews/programme-b/`](../programme-b/REVIEW.md); its constant 97 depends on the Prior uniform floor 0.074);
- marked rank exactly two;
- isolation of the point in V ∩ (B + τ).

It holds for every torsion offset τ. It is far above the published search range (2 log Z < 27.6).

## 2. All torsion offsets of the Part 3 direction (PART4 §2)

**The offset list is complete.**
- **Which torsion is possible.** A rational square of marked rank two lives on a Mordell twist y² = x³ + k of positive rank. Rational torsion there is 0, C₂ (k a cube) or C₃ (k a square, points (0, ±√k)). C₆ forces k to be a sixth power, and the order-three points off x = 0 force k = −432·(sixth power); both are rank-zero twists. This is Olson's classification, restated in `coupled-packets/PART2.md` §3; I re-derived the case split.
- **Normalisation.** The twist normalisation sends C₃ to the flex subgroup {O, ±T} of E₀. It sends C₂ to one order-two point, which up to the simultaneous [ω]-rotation, a symmetry of V, is the point used in the script.
- **The menus.** The pivots P₅ = U and P₈ = V′ are a basis of the free lattice, so their offsets can be gauged to zero. That leaves 3⁷ = 2,187 flex tuples and 2⁷ = 128 order-two tuples, never mixed.

**Flex offsets: correct, independently reproduced.**
- The Cayley formulas used are S₁(w) = 1/(1−w), S₂ = S₁⁻¹, F(w) = (2w−1)³/(w(2−w)³) and w(−P) = 1/w(P). I checked each against the group law on an explicit point over Q(√141) in [`part4_flex.gp`](part4_flex.gp) ([output](part4_flex.out)).
- My own GP code redoes the last-row elimination, factors over Q, and tests each factor in its residue field. Over all 2,187 tuples it finds **2,592 factor tests: 405 boundary, 2,187 failing a packet, 0 residual**. This is exactly the author's classification; the author's `flex_fibres.py` replays to the same.
- So the marked affine chart is empty over Q̄ for every flex offset. The argument tests every irreducible factor of a polynomial that the actual u = w(U) must satisfy, and every intermediate reading is the reading of a mark up to a flex shift, so poles are boundary. It is complete.

**Order-two offsets.**
- **Geometric.** `fibre_plane.py --part3-two-torsion` replays to "finite-or-empty" for all 128 norm schemes ([replay](author_replay/fibre_plane_part3_two_torsion.out)). I did not recompute this. My chord-chain elimination over F₁₀₀₀₀₃₇ ([output](part4_order_two_fibres.out)) settles only the zero vector, with DIM −1. The first non-zero vector did not finish in 36 minutes, so I stopped it and did not run the other five. The rational exclusion below does not need these runs.
- **Rational exclusion.** It combines two tests, the inert-prime test written out in PART4 and the shifted real-log screen `two_torsion_real.py`. The author's run ([replay](author_replay/two_torsion_real.out)) has the real-log screen reject 124 vectors; the 4 left fail at p = 5.
  - **Inert-prime test: reproduced.** I re-implemented it from its written description in [`part4_order_two.py`](part4_order_two.py) ([output](part4_order_two.out)), without importing the author's code. It has two parts:
    - good models, whose reduction is cyclic of order p+1;
    - the "small image" formal-group case. I re-derived its leading conditions: Σ lead³ = 0 for three images O, a pair sum for two images T₂, and impossibility for an odd number of T₂ images.

    At p = 5 it excludes **121 of the 128** vectors, including the author's four real-log survivors.
  - **Seven vectors pass every inert prime up to 83** ([list](part4_order_two_local.out)). One is the zero vector, which is the identity fibre refereed in PART3. The other six fail the shifted real-log test.
  - **Shifted real-log test: correct.** `two_torsion_real.py` feeds its own case rules into `feasible_with_offsets`, the exact polygon clipping of `coupled-packets/real_log_screen.py`. That core is refereed in [`reviews/coupled-packets/REVIEW-PART2.md`](../coupled-packets/REVIEW-PART2.md) ("§2 inert-prime and real-log necessity: Refereed"). The case set S is defined by ordinate signs. I checked the rules that depend on the shifts. Write T₂ = (e, 0); then y(P + T₂) = −3e²·y/(x − e)², which `part4_chart.py` checks on the scaled model.
    - *Equal free labels, offsets differing by T₂:* the ordinates have opposite signs, so the two marks must be split by S. This is the same rule as the refereed `torsion_real.py` (its `shared` pairs).
    - *Opposite free labels, offsets differing by T₂:* P_i = −P_j + T₂ has ordinate 3e²·y_j/(x_j − e)², which has the sign of y_j, so the two marks are on the same side of S. This is a valid constraint that `torsion_real.py` does not impose.
    - *Packets whose primitive word has odd T₂-target* drop the identity-target sign rule, exactly as in `torsion_real.py`.
    - *The equality and opposite cuts* concern only pairs with equal offsets. For the Part 3 lattice they never reject anything. Its equal pair (P₀, P₁) shares a packet, and its opposite pairs (P₂, P₇) and (P₄, P₆) share none.

    I did not re-implement the clipping itself; it is refereed.

## 3. The Δ = 4 directions, the real survivor and the nine-label witness (PART4 §§1, 3)

**What PART4 inherits from Coupled Packets II.**

*Status of the companion.* At the reviewed commit `c2c3d67`, Coupled Packets II was not yet in the repository: `PART2.md`, `bounded.cpp`, `local_screen.cpp` and `real_log_screen.py` arrived three commits later, at `d6be1b9`, so PART4's links resolve only from then on. The companion has since been refereed with a repair ([`REVIEW-PART2.md`](../coupled-packets/REVIEW-PART2.md)). Its inert-prime and real-log necessity are refereed, and its enumerators were repaired and rerun.

*What PART4 takes from it:*
- **The input list.** These are the torsion-free Δ = 4 candidate orbits of `bounded 4 2 4` at local word bound two: 48,245 before the repair, **48,247** after.
- **The inert-prime local screen** that reduces the list to 283. The two restored orbits fail at p = 5, so the 283 are unchanged. The rational exclusion of the other **47,964** orbits rests on this screen; PART4 says 47,962.
- **The real-log screen and the claim that exactly one of the 283 is real.** The other 282 are excluded rationally by that refereed screen, including the twelve rows without point lists.
- **The physical sign and axis templates** reused in §2.

PART4 says this itself ("their geometric fibres unclassified by that sieve"). Its own contribution is geometric: dimension certificates and triangular point lists in characteristic zero.

**Plane chart (1).** The identity a(t² − z³) = t² − 2t + z³ follows from b² − 1 = z³(a² − 1) with b = 1 + t(a − 1). The degenerate cases t ∈ {0, 1} are a flex basis point or V = [ω]ʲU, both off the rank-two chart. Correct. The two-torsion norm formula A³ + γB³ + γ²C³ − 3γABC is the standard norm of the cubic algebra.

**The Δ = 4 list: reproduced.** The runner is [`part4_run_sieve.sh`](part4_run_sieve.sh), with [output](part4_sieve.out).
- With the repaired `bounded.cpp` and `local_screen.cpp` of current main, `bounded 4 2 4` gives **48,247** orbits. The ten-prime local screen leaves **283**, as REVIEW-PART2 predicts.
- `fibre_plane.py --batch` replays all 283 as finite-or-empty.
- `--points` on rows 0–59 gives 60 empty lists. All twelve unresolved rows lie beyond 59. I did not replay the point lists of rows 60–282.

**The unique real survivor and the nine-label witness.** Both replay to "empty" with `fibre_plane.py` ([survivor](author_replay/fibre_plane_survivor.out), [witness](author_replay/fibre_plane_witness.out)). I checked both with my own code, which shares no code or chart with the author's.
- **Chord–tangent chains** ([`part4_fibres.py`](part4_fibres.py)).
  - *Method.* It builds the nine marks from U, V by explicit chord–tangent chains and imposes the six packet equations. One Rabinowitsch variable inverts all chord denominators, doubled ordinates and flex conditions.
  - *Result.* It confirms the Part 3 identity fibre: DIM −1 over F_p, consistent with the refereed PART3. For the witness (34 variables) and the survivor (31 variables) the Gröbner basis outgrew the memory and time limits, so there is no result ([output](part4_fibres.out)).
- **Cayley readings and line norms** ([`part4_witness_cayley.py`](part4_witness_cayley.py)).
  - *Unknowns.* The Cayley readings of the eight or nine multiples of U and V that occur.
  - *Equations.* Each packet gives "product of readings = 1". Doubling gives B₂ = F(b) and the like. Each addition relation P + Q + R = O that ties the readings together gives one equation: collinearity is x_P(y_Q − y_R) + x_Q(y_R − y_P) + x_R(y_P − y_Q) = 0, and since a + b + c = 0 implies a³ + b³ + c³ = 3abc, its norm over the cube roots of the abscissae is (A₁ + A₂ + A₃)³ = 27·A₁A₂A₃, with A_i = (y_i² − 1)(y_j − y_k)³. Readings and their differences to 1 are inverted, which excludes only O and the flexes.
  - *Why emptiness is a proof.* All conditions are necessary, so an empty scheme over Q is a proof that the rank-two chart is empty over Q̄. I checked the board-to-reading dictionaries and relations against the labels by hand. The survivor is used in a basis of its lattice, which differs from the author's basis by a matrix in SL₂(Z).
  - *Results.*
    - **Survivor:** DIM −1 over Q and over F₁₀₀₀₀₀₃ ([output](part4_survivor_cayley.out)). This independently confirms that its chart is empty over Q̄.
    - **Witness:** DIM −1 over F₁₀₀₀₀₀₃ in 99 s ([output](part4_witness_cayley.out)). The characteristic-zero run did not finish in 36 minutes, at about 0.3 GB, and I stopped it. A mod-p emptiness at one large prime is strong evidence, not a proof. The proof is the author's characteristic-zero computation; my run is an independent consistency check. The witness also fails the inert-prime screen at p = 5 (REVIEW-PART2), so its rational exclusion does not depend on either computation.

The nine-label witness is the one found by `reviews/coupled-packets/find_delta4.py`. Its labels generate Z² with largest determinant 4, and its signed packet torus is four-dimensional. So the emptiness comes from the elliptic addition relations, not from the torus test, as PART4 says.

## 4. The structural reduction (PART4 §3) and what remains open

**The dichotomy is complete.** Let P be a physical point of marked rank exactly two; rank ≤ 1 is excluded by the scalene theorem. Its minimal torsion coset B + τ is two-dimensional. Either P is isolated in V ∩ (B + τ), or it lies on a positive-dimensional component Y.
- If dim Y = 2, the abelian translate B + τ lies in V. Then elliptic translates through P would project onto packet surfaces through physical packet points. The refereed packet classification puts all 15 elliptic translates of S on the boundary, so every coordinate would be constant, which is a contradiction.
- So Y is a curve of span exactly two: span one would again be an elliptic translate.
- Such a curve is anomalous at index 7 (and 6): dim Y = 1 > max(0, 7 − 7).

The six small Latin curves and their root genera 0, 2, 4 are refereed in [`reviews/exceptional/REVIEW-PART3.md`](../exceptional/REVIEW-PART3.md), conditional on the short-reference restrictions stated there. PART4's marked-lift genera 7, 10, 10 agree with the Riemann–Hurwitz arithmetic: orders 3,3,2,2,1,1 mod 6 give 7, and 28 − 18 = 10. I read the δ-invariant analysis but did not recompute it. The packet-divisor genus bound 1 + 9Σp² repeats the packet-rank2 argument, which was refereed.

**What remains open for rank two in the favourable sector:**
1. **Physical span-two curves.** These are the positive-dimensional components of V ∩ (B + τ) through physical points, at index 7. Only the small reference catalogue is classified. A general classification over all Δ ≤ 112 directions and torsion targets is missing, and so are the rational points on the resulting root curves. Faltings gives finiteness for genus ≥ 2, but no search height.
2. **Isolated points below the cutoff.** They are bounded by log Z < 8.24·10¹⁷ but not excluded; the published search reaches only 2 log Z < 27.6.

Together with the dichotomy, this is the complete list *inside* the sector h/μ < 97. Outside it, Programme B's two exceptional regimes, excess-dominated and real-dominated, are untouched.

## Findings

**(a) Clear defects.** None.

**(b) Fixable gaps and wording.**
- **(b1) Stale Δ = 4 counts.**
  - *Problem.* PART4 §1 quotes 48,245 candidate orbits, in "Refereed elsewhere" and "Computed / scope", and 47,962 locally discarded orbits, in the 283 paragraph. These come from the Coupled Packets II enumerator before its repair. At current main, `bounded 4 2 4` gives 48,247, and 47,964 are discarded. This is REVIEW-PART2's (b2), and I reproduced it here.
  - *Impact.* None of PART4's conclusions change.
  - *Repair.* Change 48,245 to 48,247 (three places) and 47,962 to 47,964.

**(c) Weak concerns.** None of these is a defect.
- **(c1) The headline is a bound, not an exclusion, and it is conditional.** It assumes the sector h/μ < 97, whose constant depends on the Prior floor 0.074 through Programme B, and it assumes isolation. PART4 states both, but a README row should carry them too.
- **(c2) Independent confirmation of the witness is mod p only.** My characteristic-zero run did not finish. The proof over Q̄ is the author's computation, which I replayed. Rationally the witness is excluded anyway, at p = 5.
- **(c3) Order-two fibres were not recomputed geometrically.** That the 128 order-two norm schemes are finite or empty rests on the author's replayed computation. The rational exclusion does not need it.

**(d) Optional remarks.**
- **(d1) Dangling links at the reviewed commit.** At `c2c3d67`, PART4 linked Coupled Packets II files that were not yet committed. This is resolved at current main and needs no action.
- **(d2) The twelve unresolved rows.** PART4 could say in one clause that their rational exclusion is the companion's refereed real-log screen. At present the reader has to infer it.

## Statements safe for the README

Status row:

> **Explicit Habegger, Part 4: refereed** (no significant issue; two counts corrected). In the favourable sector h/μ < 97 of Programme B, a physical point of marked rank exactly two that is isolated in its minimal torsion coset satisfies log Z < 8.24·10¹⁷. This follows by arithmetic Bézout from refereed inputs; the sector constant depends on the Prior floor 0.074. The Δ = 4 direction of Part 3 is excluded for every rational torsion offset: its 2,187 flex offsets have empty marked affine chart over Q̄, and its 128 order-two offsets carry no rational physical point (inert-prime and real-log tests). At identity targets, all 283 Δ = 4 local survivors of Coupled Packets II are finite or empty on the rank-two chart, and the chart of the unique real survivor is empty over Q̄.

Open problem:

> Rank two in the favourable sector reduces to two cases:
> - isolated points with log Z < 8.24·10¹⁷, far above the searched range 2 log Z < 27.6;
> - physical span-two curves, anomalous at index 7, which are classified only for the small reference catalogue.
>
> Outside the sector, Programme B's excess-dominated and real-dominated regimes are untouched.

**Not safe to claim:**
- that rank two is excluded in the favourable sector;
- that the twelve unresolved Δ = 4 rows have computed point lists;
- that the 128 order-two fibres were recomputed independently.

## What I did not check

- **The 128 two-torsion norm schemes.** I replayed `fibre_plane.py --part3-two-torsion` but did not recompute them independently. My F_p chord-chain runs finished only for the zero vector.
- **The real-log clipping core.** I did not re-implement `feasible_with_offsets` or the sign and axis templates. They are refereed in Coupled Packets II; I checked only the shift-specific case rules of `two_torsion_real.py`.
- **The witness in characteristic zero.** My independent check of it is mod p only; the run over Q was stopped after 36 minutes.
- **Rows 60–282 of the 283-list.** I did not replay their triangular point lists.
- **The twelve unresolved rows** (indices 78, 80, 81, 84, 86, 88, 96, 98, 112, 170, 172, 229). Neither the author nor I computed their points.
- **The δ-invariant analysis behind the marked genera 10, 10.** I checked only the Riemann–Hurwitz and adjunction arithmetic.
- **The input-size counts in §4.** These are the ceiling 2.58·10²² and the lower comparison 5.23·10¹¹. They are illustrative, and I only replayed them.

## Reproduction

Run the commands from this folder. They need Singular (set `SINGULAR`), PARI/GP, and Python with SymPy and python-flint in `.venv`.

~~~sh
nice -n 19 .venv/bin/python part4_headline.py   > part4_headline.out     # section 4 chain, exact
nice -n 19 .venv/bin/python part4_chart.py      > part4_chart.out        # section 1 identities, T2 translation
nice -n 19 gp -fq part4_flex.gp                 > part4_flex.out         # all 2,187 flex offsets
nice -n 19 .venv/bin/python part4_order_two.py  > part4_order_two.out    # inert test, 128 order-two offsets
nice -n 19 .venv/bin/python -c 'import part4_order_two as m; r = m.locally_passing(); print(len(r)); print(*r, sep="\n")' > part4_order_two_local.out
nice -n 19 .venv/bin/python part4_witness_cayley.py 0 survivor           # survivor over Q: DIM -1
nice -n 19 .venv/bin/python part4_witness_cayley.py 1000003 witness      # witness mod p: DIM -1 (99 s)
PY=.venv/bin/python ./part4_run_fibres.sh   # chord-chain Part 3 fibre and all Cayley runs; ORDER_TWO=1 adds the heavy F_p order-two runs
SCRATCH=... REPO=../.. PY=$PWD/.venv/bin/python ./part4_run_sieve.sh > part4_sieve.out   # Delta = 4 list, fibre_plane batch
~~~

The author's scripts were run unchanged with `nice -n 19` from `classical/explicit-habegger/`. Their outputs are in `author_replay/`.
