# Referee report: explicit Habegger, Part 3 (mixed relation sections and one rank-two lattice)

**Reviewed.**
- [`classical/explicit-habegger/PART3.md`](../../classical/explicit-habegger/PART3.md), both as committed in `b46556e` (SHA-256 prefix `e52860c34dc619cd`) and in its revision in `a9b275a` (`0e5f80ff657eb9d8`). The revision changes the outcome paragraph and adds the section *Selection in the rounded menu*.
- [`mixed_sections.py`](../../classical/explicit-habegger/mixed_sections.py) (`3a2447931cc174b8`), replayed unchanged in [`author_replay/mixed_sections.out`](author_replay/mixed_sections.out).
- For the repair status: `REPORT.md` and `PART2.md` at `a9b275a`.

The referee is an agent of this attack, independent of the author. My scripts are prefixed `part3_` in this folder.

## Verdict

**I found no significant issues in the main claims.** The lattice of PART3 (2) is excluded at every height, even over Q̄. Its compact identity fibre on V is exactly three torsion points: O⁹ and the two all-flex points. I confirmed this by two independent routes: an elimination in the three Cayley readings, and a boundary enumeration of E₀[6]² at a different prime. The construction of the explicit section of L_{44Φ} − M is correct, and the constants 131, 1908 and 44 reproduce. The fibre obstruction is correct. The revision's monomial examples of unbounded mixed sectors are correct and not physical.

**One small defect.** The §4 "section prescription at index six" divides G∘Φ by ∏ Z_i, but G∘Φ vanishes only to order one along the origin divisors, while ∏ Z_i vanishes to order three. The stated bundle 3((deg G)L_Φ − M) is not justified. The repair is immediate; see (a1).

The wording repairs I requested for REPORT and PART2 have all been made in `a9b275a`.

| Claim | Verdict |
|---|---|
| §1. Divisors of x∘f and y∘f; packet pair formulas; dy/(3x²) = −(x/24)·dlog w; generic multiplicity one | **Correct.** Formulas and the differential identity checked symbolically. The multiplicity argument was read and is sound. |
| §1. Boundary multiplicity rules (origin components, flex cycles) | **Plausible.** Read, not recomputed; see (c1). |
| §1. Fibre obstruction: every section of n(L_Ψ − cM), c > 0, vanishes on positive-dimensional fibres of Ψ | **Correct.** Standard argument: L_Ψ is trivial on the fibre and −cM is anti-ample there. |
| §2. Explicit section of L_{KΦ} − M for rank-seven Φ; K = 44 for (2) | **Correct.** Hermitian list identity, symmetric-bundle and axis argument, and the 81 rows u all reproduced. |
| §3. The compact identity fibre of lattice (2) is three torsion points; no physical point even over Q̄ | **Correct.** Two independent confirmations (see below). |
| §4. Degree 52,488·‖a‖²; chord and doubling coefficient norms ≤ 40 and ≤ 71 | **Correct.** Computed norms are (14, 20, 8) and (34, 71, 8). |
| §4. Section prescription at index six, G∘Φ/∏Z_i ∈ H⁰(3((deg G)L_Φ − M)) | **Defect (a1).** Off by the order of vanishing; repairable. |
| Revision: selection test; 44Φ outside the window | **Correct.** Singular values of Φ are √27, 3, 1,1,1,1,1, so no multiple of Φ fits the window [35.42, 44.58]. |
| Revision: fixed rounded matrices select monomial curves of exact rank 3 or 2 with unbounded height, which lie in Z_s and are not physical | **Correct.** Frames, window and equal readings on packet-disjoint slots checked. |

## 1. The excluded lattice (PART3 §3)

The lattice is P_i = m_{i,1}·U + m_{i,2}·V′ with U = P₅ and V′ = P₈, in packet order, with the weights of (2). The marks are ±U, ±V′, ±(U−V′) and their doubles. In particular P₀ = P₁, two equal marks in one packet.

All checks are in [`part3_checks.py`](part3_checks.py), [output](part3_checks.out).

- **Readings.** The six packet products, together with the equal and opposite pairs, force the readings w = q^(1, 1, −2, −4, −3, 7, 3, 2, −5) with q = w(2(U−V′)). I solved the linear system independently and the solution is unique. F(1/z) = 1/F(z) for the doubling map F(z) = (2z−1)³/(z(2−z)³).
- **Equations (4).** (2q⁴−1)³ − q³(2−q⁴)³ and (2q⁷−1)³ − q⁵(2−q⁷)³ are monic of degrees 15 and 26. Their gcd over Q, computed directly, is q − 1. This confirms the mod-2 argument.
- **Independent elimination.** Treat a = w(U), b = w(V′), c = w(U−V′) as free unknowns, which is a relaxation. Impose the six packet equations through F, and saturate away the boundary of the torus chart. The radical in Singular is zero-dimensional with the single point a = b = c = 1. So the interior of the fibre is O⁹ alone.
- **Boundary.** A flex forces two, and hence all three, of U, V′, U−V′ into E₀[6]. My own enumeration at **p = 43** (the author used 31) has 36 points killed by 6, so all of E₀[6] reduces injectively. A toric-closure test (signed flex edges on directed cycles, plus the contracted product equations) leaves exactly (O,O), (T,−T) and (−T,T), as reported.

So the identity fibre is three torsion points, none on the physical chart. **No point of V, over any field, has exactly this relation lattice with identity targets.**

**Scope.**
- The statement concerns exact identity relations only; torsion offsets of the same lattice are untreated, as the report says.
- It is one of the 48,245 Δ = 4 candidate orbits. I did not review the sieve itself.
- The lattice contains P₀ = P₁, which on a physical square means one transversal has two equal coefficients: a non-scalene packet. The exclusion is nevertheless not trivial, because non-scalene physical packets are not excluded a priori.

## 2. The explicit section (PART3 §2)

For each of the 81 generic origin components, the origin and opposite-pair rows r₀, r₁, r₂ span 3 dimensions and the kernel row space of Φ spans 7, so the intersection is nonzero (3 + 7 > 9). The cofactor row lies in it.

I recomputed all 81 rows u and checked that each restricts to zero on the parametrised E₀². The results are max ‖u‖² = 131, S_* = 1908, K = 44 and K² − S_* = 28.

The list {u} ∪ {v_jk} satisfies Σ ν^*ν = ‖u‖²·I exactly, checked for every u in Eisenstein arithmetic. With the axis argument — [a]^*(O) ~ |a|²(O) because 2 is inert in Z[ω] — this identifies Σ_ν(νΦ)^*(O) with L_{KΦ} as line bundles. The quotient by ∏ s_{D_i} is regular on the normalisation, since each origin prime is reduced and is met by its dedicated ν.

The section is honestly labelled an illustration. The revision adds that 44Φ itself fails the selection window, and I confirmed this.

## 3. Fibre obstruction (PART3 §1)

Correct. Ψ is constant on Y, so L_Ψ|_Y is trivial and n(L_Ψ − cM)|_Y = −ncM|_Y has negative degree on ample complete-intersection curves; every section vanishes on Y. Consequently a positive-dimensional exact fibre always lies in the support of any such section and must be handled separately. This is consistent with Habegger, since such fibres are the excluded sets.

## 4. Selection and the monomial examples (revision `a9b275a`)

- **Necessary selection conditions.** ‖ΨΠ_A‖²_F ≤ 3s and the Weyl window follow from UA = 0 and the rounding bound. Correct.
- **The examples a^(6) and a^(7).** Their rows and columns sum to zero, with magnitudes {1, 2, 4} and {1, 2}. The block frames orthogonal to the sign vectors have exactly s = 6 and s = 7 rows. Rounded at Q = 40 they give fixed integer matrices with singular values in [39.60, 40.74] and [39.60, 40.79], inside the window.
- **Exact rank.** The Kummer classes are independent (private poles at primitive roots of unity). Hilbert irreducibility then gives parameters with the full Galois group, which forces exact ranks 3 and 2 at large height. This is equivalent to the transversality argument of the literature report.
- **Location and physicality.** The curves therefore lie in Z_s, in both its chosen and its minimal version. Each has equal readings on two cells sharing no packet, hence sharing an additive axis, so they are not physical. Correct.

## 5. Repair status for REPORT.md and PART2.md (`a9b275a`)

All requested repairs are applied:
- **(b1)** Z_s is described as non-empty, choice-dependent, uncomputed, with no degree bound and unknown anomaly status. The §4 title is changed and the minimal version is stated.
- **(b2)** The root transfer 2 log Z ≤ 2ĥ_M + 6 log 3 + 8 log 2 replaces the Prior comparison.
- **(b3)** The coordinate sectors are stated to be empty for elementary reasons, regardless of rank.
- The Zhang limiting argument and the Viada normalisation note are added.

PART2 now adds a **small-tail screen**. If Φ_I is near a matching selector with ρ_I = (√(3s)+ν)/a_I ≤ 1/2, then (1 − 2ρ_I²)H ≤ C_s gives 2 log Z < 27.17 (s = 6) and < 22.16 (s = 7). Both are below 2 log 10⁶ = 27.631. The inequality chain and the arithmetic are correct ([`part3_checks.py`](part3_checks.py), section G). Note the s = 6 margin is small: 27.17 against 27.63. This extends the trivially empty sectors to mixed matrices with small tails, and says nothing about other sectors.

## Findings

### (a) Clear defects

- **(a1) §4, section prescription at index six.** Z_i is the plane-cubic coordinate, so div Z_i = 3D_i; §2 uses exactly this when it says "cubing (1) … divided by ∏Z_i". G is built from one equation per projected origin component, so G∘Φ is only guaranteed to vanish to order one along each prime of D_i, and Φ is generically unramified there. Hence G∘Φ/∏Z_i is in general **not** regular, and the claimed section of 3((deg G)L_Φ − M) is not established.

  Repair: G∘Φ/∏ s_{D_i} is a section of 3(deg G)L_Φ − M on the normalisation. Alternatively, G³∘Φ/∏Z_i is a section of 3(3(deg G)L_Φ − M). The coefficient of M relative to L_Φ becomes 1/(3 deg G). This affects nothing else: the prescription is unevaluated.

### (b) Fixable gaps

None beyond (a1).

### (c) Weak concerns

- **(c1)** The §1 boundary multiplicity rules were read but not recomputed. These are multiplicity three for a cancelling pair at an origin component, and multiplicity one along simple flex cycles. They are used only for the support bookkeeping of the (unevaluated) sections, not for §3.
- **(c2)** The Δ = 4 sieve and its candidate count of 48,245 come from `coupled-packets` and were not reviewed here.

### (d) Optional remarks

- The excluded lattice contains P₀ = P₁, so on a physical square it would force a non-scalene transversal. It would help to say this next to the exclusion; it explains part of why this orbit is special.
- The section presentations of §4 (coefficient norms, division-polynomial growth) are correctly labelled as presentation complexity with no metric content.

## Statements safe for the README

> **One rank-two relation lattice excluded at every height** (Stage I, refereed). Consider the lattice of `classical/explicit-habegger/PART3.md` (2): nine marks P_i = m_{i,1}P₅ + m_{i,2}P₈ with exact identity relations, maximal generated-lattice determinant 4, and a repeated mark in one packet. Its fibre in the nine-mark fourfold consists of three torsion points: all marks O, or all marks flexes. Hence no square, over Q̄ and in particular over Q, has exactly this relation lattice. Nonzero torsion offsets of the same lattice and the other Δ = 4 orbits are not covered.

> **Mixed sections and their limits** (refereed). Every rank-seven CM matrix Φ admits an explicit section of L_{KΦ} − M; for the example, K = 44. Every section of n(L_Ψ − cM), c > 0, vanishes on the positive-dimensional fibres of Ψ, so exact relation fibres must be treated separately. Over Q̄, fixed rounded mixed matrices at Q = 40 select monomial curves of exact rank 3 (s = 6) and 2 (s = 7) with unbounded height. These curves lie in the exceptional sets Z_s and are not physical, since two cells on an additive axis have equal readings. None of this yields a numerical height bound for mixed sectors.

## Reproduction

Run from this folder (`SINGULAR` = path to Singular; Python with SymPy and mpmath):

~~~sh
nice -n 19 .venv/bin/python part3_checks.py > part3_checks.out
nice -n 19 python3 -B ../../classical/explicit-habegger/mixed_sections.py > author_replay/mixed_sections.out
~~~
