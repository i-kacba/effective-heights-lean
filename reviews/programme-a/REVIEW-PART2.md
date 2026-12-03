# Referee report on Programme A, part 2

Under review: [`barrier/programme-a/PART2.md`](../../barrier/programme-a/PART2.md) as committed on
`main` (commit `7047b56`; unchanged since), its scripts and outputs, and
[`Part2Identities.lean`](../../barrier/programme-a/Part2Identities.lean). The referee is a different
agent from the author. The repairs to Part 1 listed at the top of PART2 were checked against the
referee's report [`REVIEW.md`](REVIEW.md); Part 1 itself was not re-refereed. Every finite
enumeration whose completeness carries a proof was cross-checked against a direct implementation
written from the definitions, with no screening code shared with the author (see "Direct cross-checks
of the enumerations"). All referee scripts in this folder start with `part2_`. They are independent
implementations unless stated otherwise. The full log is [`part2_checks.out`](part2_checks.out).
PART3 was not reviewed; "Relation to PART3" says where it extends PART2.

## Verdict

**No clear mathematical defect was found. Every load-bearing claim of §§1, 2 and 5 is correct.** One
certificate step was missing from the text. The referee supplied and checked it, so the stated results
stand after the repairs below.

- **§2, the A/B exclusion.** The shape equation, the reduction to the Thue equation
  `U³ − 3UT² + T³ = 3`, the covariant point `(4H, 4J)` on `y² = x³ − 432` and the final
  factorisation were all verified symbolically. The arithmetic conclusion is correct: on the sector
  where the mixed conic crosses the identity cubic at their positive slots there is **no rational
  physical board**. The written argument can be formalised as stated (see "Lean").
- **§2, crossing pairs.** The list of crossing pairs of the six branches A–F is complete. The genus of
  every component of every crossing curve was recomputed by an exact method different from the
  author's (absolute factorisation, then Riemann–Hurwitz). Singular normalisation cross-checks 15 of the
  curves. All components have genus ≥ 2, from 2 to 25. Every exact value PART2 states (4, 5, 13, 3, 4)
  is confirmed. The finiteness theorem for mixed-axis triples, and hence for five-packet systems, is
  correct as stated. Its boundary needs one addition: parallel triples of the two non-symmetric
  branches B and E are not covered (B3).
- **§5, the ten components and genus ≥ 10.** All exact certificates were replayed, and the decisive ones
  recomputed independently: the correspondence `S(u,v)`, the smooth point counts 123 (p = 97) and
  138 (p = 107), and the nine Latin phase lifts. The genus certificate needs one step the text omits:
  that the counted space-curve points give distinct places on the special fibre of the *plane*
  residual (B1). The referee checked it at both primes, so the genus bound stands.
- **Enumerations.** Direct implementations from the definitions reproduce every proof-carrying
  count: the scalar footprints (5104, 493, 1; 244, 17; 1, 1 for the example), the value-curve point
  counts at five small primes, the 45 zero-cell strata, the Latin phase lifts (9) and the crossing role
  pairs. The torus count at 97 and 107 was reimplemented and gives the same numbers.
- **Lean.** `Part2Identities.lean` compiles standalone (peak about 1.6 GB, one process). It contains no
  `sorry`, and every theorem depends only on `propext` and `Quot.sound`. It certifies nine polynomial
  identities and nothing beyond them.

## Per-claim table

| Claim (PART2 location) | Verdict | Level of evidence after this review |
|---|---|---|
| Repairs of Part 1 (top list) | Correct. All three `R_5` occurrences now read `j+1`. `intersection.py` and `values_intersection.py` handle both return forms of `sat` and saturate by distinctness by default. Wording B2/B3 of `REVIEW.md` adopted | Checked on the diff of `7047b56` |
| §1 Two perpendicular mixed conics impossible; three parallel ones force the circulant Latin family; no physical real point | Correct | Written proof re-derived line by line; identities recomputed (sympy) and kernel-checked (Lean) |
| §1 Latin curve is the only local component at strictly positive points | Correct | Linearisation `I − f′(u)P` re-derived |
| §1 Pure dimension one on the nonzero-cell, `D ≠ 0` chart (degrees `(5,5,6)`, `(15,15,18)`, private prime) | Correct | Written proof followed; pole counts re-derived |
| §1 Generic relation lattice is exactly the three row words, marked rank 6 | Correct | `modular_jets.py` replayed (rank 6, unit minor); lifting argument checked |
| §2 Screen: shape read from one signed mark excludes perpendicular pairs; with opposite monotone off-slots also parallel triples; ≤ 2 per type for the four types | Correct; wording repair B2 | Invariants and all monotonicity claims recomputed (sympy) |
| §2 Real sum of packet marks in `(−1/3, 0)`; nine-slot sum never `O`; fully symmetric rank-five lattices | Correct | Proof checked step by step; PARI probe on 20,000 random packets (numerical only) |
| §2 A/B crossing at positive slots: shape curve genus 4; no rational physical board | **Correct** | All identities recomputed; affine smoothness, points over `r = ∞` and poles checked; brute-force search consistent; two identities in Lean |
| §2 Other A/B role pairs, B/B, and C–F crossings: genus bounds | Correct (exact genera in the table below) | Absolute factorisation + exact RH (`part2_fibre_genus.gp`); Singular normalisation for 15 curves |
| §2 Completeness of the list of crossing pairs | Correct | All sign-compatible role pairs enumerated |
| §2 Finiteness for every mixed-axis triple and every five-packet system on A–F | Correct as stated; boundary repair B3 | Written argument checked (dimension, fibres, Faltings model) |
| §3 Degree formula, subgroup degree, relation-divisor degree `162(‖λ‖² − 1)` | Correct where checked | Arithmetic and six special cases checked by hand (`e_a − e_b`, `e_a + e_b`, `2e_a`, order 3 of `e_a`, both conic words); general derivation not re-derived |
| §3 Canonical cycle, `L·C = 26244`, `p_a = 20413` | Arithmetic correct | Graph counts `6·6 + 18·4 = 108` and `6·5 + 18·3 = 84` recomputed by hand; toric Hurwitz derivation not checked |
| §4 Genus descent, the bound `g(C) ≥ h_C + 1 − d_J`, footprint bound 280/142, open set `𝒰_h` | Correct as stated (conditional parts stay conditional) | Riemann–Roch step and codimension count re-derived; footprint counts 5104, 493, 1 and 244, 17, 1 recomputed directly (`part2_direct_checks.py`) |
| §4 Rank-five example with only the origin footprint | Correct | Footprints recomputed directly (one of each order); `example_genus_direction.py` and its Singular input replayed |
| §5 Value elimination of the mixed conic is exact; phases realisable simultaneously | Correct | Both directions re-derived; Lean covers the forward identity |
| §5 `S(u,v)` of bidegree (5,5), irreducible, equal to the image | Correct | Independent check by substitution of the packet readings; factorisation over Q |
| §5 Nested resultant: degree 187, order 63, residual (120, 210) after content `d^80` | Correct | Replayed over Q (54 s, 118 MB) and modulo 23, 97, 101, 107 |
| §5 Residual absolutely irreducible; lift to characteristic zero | Correct | Factorisation and smooth-point replays; the lifting argument is sound |
| §5 Exactly diagonal + residual on the oriented torus (`124 = 4 + 120`) | Correct | Argument checked; degrees confirmed by the resultant |
| §5 Row-phase radicals independent (`AB` not a cube) | Correct | Singular input regenerated from the public generator and rerun (length 240, all smooth); identical character rows; unipotent-action argument checked |
| §5 Exactly ten geometric components (nine Latin row-phase lifts + residual over Q) | Correct | Independent phase-lift count (9, all row phases); uses the refereed nine-mark inverse of the geometry report |
| §5 Residual value curve genus ≥ 2, original residual genus ≥ 10 | **Correct with repair B1** | Independent point count (123, 138); missing mod-p birationality step checked by the referee |
| §5 Complete intersection: degree 5184, `p_a = 38881`, geometric genus ≤ 38881 | Correct | Recomputed; the 9 + 36 zero-cell strata recomputed directly in the root ring (`part2_boundary_direct.py`); `conic_boundary.py` replayed |
| §5 Repeated-axis components (circulant and anti-circulant) | Correct | Checked |
| `Part2Identities.lean` | Correct for exactly its nine statements | Compiled here; axioms `propext`, `Quot.sound` |
| §6 Superseded Gröbner runs | No claim depends on them | Every claim traced to a completed computation |
| §6 Signed scan: no primitive signed board with nine distinct nonzero entries and roots ≤ 1000 | Correct as replayed; not load-bearing | Replayed at 1000; direct row/column enumeration agrees up to 25 (both empty, so a weak cross-check) |

### Exact genera of all crossing shape curves

The curve is `z_X(slot) = z_Y(slot)`, with `z = x³/(64D)` and the parameters of PART2: A on `r`, B and
E on `t` (with `q = t³`), C and D on `t`, and F on `r` with `w³ = (1−r+r²)²`. Off-slots that are
symmetric are listed once.

| Pair (sign-compatible) | Components: genus | PART2 says |
|---|---|---|
| A_c / B_a | 4 | 4 (no rational board) |
| A_a / B_b | 11 | ≥ 3 |
| A_a / B_c | 11 | ≥ 5 |
| B_b / B_c | 16 | ≥ 2 |
| C_a / D_c, C_b / D_a | 3; 3 | ≥ 2; exactly 3 |
| C_a / E_a, C_b / E_b, C_b / E_c | 2; 6; 3 | ≥ 2 |
| C_a / F_c, C_b / F_a | 7; 7 | ≥ 2 |
| D_a / E_b, D_a / E_c, D_c / E_a | 9; 6; 11 | ≥ 2 |
| D_a / F_a, D_c / F_c | 10; 25 | ≥ 2 |
| E_b / E_c | 4 and 4 (split by the sign of `v`) | 4 |
| E_a / F_c, E_b / F_a, E_c / F_a | 13 and 7; 7 and 7; 7 and 4 | ≥ 2 |
| *A_a / B_a, A_c / B_b, A_c / B_c (sign-incompatible, physically void)* | *5; 2 and 9; 13* | *5; 2 and ≥ 2; 13* |

The 18 unsplit curves are absolutely irreducible. The five split ones (A_c/B_b, E_b/E_c and the three
E/F pairs) have two absolutely irreducible components, both over Q. For the F pairs the cube-root
cover is connected: it ramifies at a point lying simply over a root of `r² − r + 1`.

## (a) Clear defects

None. No stated theorem is false and no computation fails to reproduce.

## (b) Fixable gaps and their repairs

**B1. The genus certificate omits the mod-p birationality of the space curve onto the plane residual
(§5, "To turn such a point surplus…" and "Certified lower bound", PART2 lines 327–329).** The text proves
that the plane residual `f(x,d)` reduces mod 97 and mod 107 to an absolutely irreducible polynomial of
the same bidegree. From this it builds a flat model with integral special fibre. The points counted,
however, are smooth points of the *three-equation space curve* in `(u₀,u₁,u₂,d)`. The sentence "Every
counted smooth torus point defines a rational place on that special normalization" needs the projection
`(u₀,u₁,u₂,d) ↦ (u₀,d)` to be birational onto `f̄ = 0` in characteristic p, and that step is not
written. It is not cosmetic. At p = 97, only 218 of the 246 counted oriented points map to smooth points
of `f̄ = 0`, and 14 pairs collide at nodes. Without birationality only 109 unoriented places are
certified, below the genus-one ceiling 117.

- *Repair.* Repeat the characteristic-zero section count `124 = 4 + 120` mod p. The corner lengths
  and the lifting of resultant roots are characteristic-free for p > 3. What remains is to exhibit one
  fibre where `diag·f̄` is squarefree of x-degree 124 with nonzero constant term. Then each of the 124
  nonzero x-values carries exactly one of the 124 non-corner points, and `u₁, u₂` are determined by
  `(u₀, d)`. The referee checked this at `d = 3` for both p = 97 and p = 107 (`part2_torus_count.py`).
  With this sentence added the certificate is complete.
- *Independent confirmation of the counts.* The referee's own enumeration gives the same numbers:
  readings computed from the packet formulas, rows joined by the column rule, smoothness from its own
  Jacobian. The oriented counts are `(180, 66)` at 97 and `(156, 120)` at 107, giving 123 and 138
  unoriented smooth points.

**B2. "The symmetric opposite slot has the reciprocal shape parameter in all three families" is false
as written (§2, line 67).** For the line `(t+1, t, 1)` the swap `b ↔ c` is `t ↦ 1/t`. For the second
conic `(2t−1, 1−t², t²−t+1)` the swap `a ↔ b` has its fixed point at `t = √3 − 1`, not at 1. For the
torsion quartic it is `a ↦ 1 − a`. The proof only needs the swap to be an orientation-reversing
involution of the branch interval, which holds in all three cases.

- *Repair.* Replace "has the reciprocal shape parameter" by "is obtained by the decreasing involution
  of the branch interval exchanging the two off-slots".

**B3. The boundary of the finiteness statement omits parallel triples of B and E (§2, line 174, and the
README row).** The parallel exclusion of the screen covers the four symmetric types A, C, D and F. For
B and E (identity and torsion cubic) PART2 only bounds same-type occurrences by three (line 69).
Three parallel B packets, or three parallel E packets, are therefore not covered. Neither are parallel
triples of mixed types. "Not covered: parallel mixed triples" is too narrow.

- *Repair.* Write "Not covered: systems whose packets all lie on one axis (parallel triples of mixed
  types, and parallel triples of the identity-cubic or torsion-cubic branch)".

**B4. README wording "nine are rational Latin curves".** These are genus-zero curves. One is defined
over Q and eight have minimal field `Q(ω)`, as §5 says. "Rational" can be misread as "defined over Q".

**B5. Reproduction of the row-phase certificate.** `row_phase_check.txt` is produced from a Singular
log whose generating command is not given in §6. The referee reconstructed it, and it reproduces the
author's input byte for byte:

```sh
python3 values_intersection.py --characteristic 23 --slice 5 --separating-form 1 2 3 \
    --smooth-slice --row-phase-vectors > rowphase.sing
Singular -q rowphase.sing > rowphase.log    # about 2 minutes, < 50 MB
python3 row_phase_check.py rowphase.log 23
```

Add this to §6. Do the same for `cayley_resultant.py 0|97|101|107`, `cayley_torus_count.py 97 107` and
`slice_factors.py`, which are linked but not listed there.

## (c) Weak concerns

- **Sign-incompatible role pairs are computed as if relevant (§2, lines 130–146).** "Genus at least five
  for shared slots a, c of B" includes the pairing of an off-slot of A, which is negative, with the
  positive slot a of B. The same holds for the designated slot c of A with slots b and c of B. A shared
  mark cannot have two ordinate signs, so these curves carry no physical point. The bounds are correct
  (5, 13, and components 2 and 9), but labelling them would avoid suggesting they are needed.
- **Stale sentence in §6 (line 345).** "The corrected characteristic-zero run has a two-hour budget …
  Its eventual output is separate from the proofs above." Line 351 then reports the same run as
  superseded after 5,823 s. Keep only the second statement. (The private log prints `exit 0` for that
  run. This is harmless but inconsistent with "superseded".)
- **`run_singular.py` fails outright** when the caller's hard address-space limit is below its default
  2,900 MiB: `setrlimit` raises `ValueError`. Passing `--address-space-mib` works.

## (d) Optional remarks

**D1. A single crossing pair already gives finiteness.** This is a referee's observation that uses only
inputs refereed here or in `REVIEW.md`. It is not a claim of PART2 and needs its own check if adopted.

1. A rational physical board with a row packet and a column packet on sign-compatible crossing branches
   gives a rational point of the shape curve, because the shape parameters are rational functions of
   the roots with Q-coefficients.
2. Every component of every crossing shape curve has genus ≥ 2 (table above). Faltings therefore leaves
   finitely many shape pairs.
3. Over a fixed shape pair, the boards lie on finitely many frozen crosses. A cross through a physical
   point has genus 82 (Part 1, refereed), so Faltings applies again.

Hence the third packet in "mixed-axis triple" is not needed: one row packet and one column packet from
A–F already leave finitely many rational physical boards.

**D2. Lean route for the A/B exclusion.** The statement to formalise is
`∀ r t : ℚ, t³ · M(r(1−r)) = 3 → r = 0 ∨ r = 1`, with `M(p) = −p³ + 6p² − 9p + 3`. Steps:

1. Put `s = 2 − r(1−r)` and `(U, T) = (s t, t)`. Then `F = t³(s³ − 3s + 1) = 3`; this needs
   `M(2 − s) = s³ − 3s + 1`, a `ring` identity.
2. `H = t²(s² − s + 1) > 0`, by `nlinarith`.
3. `crossing_hessian` gives `(4J)² = (4H)³ − 432`.
4. With `X = (36 + 4J)/(24H)` and `Y = (36 − 4J)/(24H)`, `field_simp; ring` gives `X³ + Y³ = 1`.
5. Mathlib's `fermatLastTheoremThree` with `fermatLastTheoremFor_iff_rat` gives `X = 0 ∨ Y = 0`.
   Hence `4J = ±36`, `(4H)³ = 1728`, and `H = 3` by `nlinarith` on `(x − 12)(x² + 12x + 144)`.
6. `H³ = 27` and `F² = 9` give `(s² − s + 1)³ = 3(s³ − 3s + 1)²`. Then `crossing_rational_factor`,
   the rational root test for `s³ + 3s² − 6s + 1` (`den_dvd_of_is_root` and `num_dvd_of_is_root`, or
   clearing denominators by hand) and `r(1−r) ≤ 1/4` finish the proof.

The written remarks about points over `r = ∞` and poles of `t` concern the projective curve. They are
not needed for boards, where `r ∈ (0,1)` and `t` is finite. The real formalisation cost is the bridge
from a board to the shape equation. That needs packet products, the mark `x = 4bc`, and equality of
`x³/(16D)` at the shared mark. It can first be stated as a hypothesis.

**D3. What the nine Lean identities are.**

| Lean theorem | Statement in PART2 |
|---|---|
| `mixed_discriminant` | §1, `D = −t³Q²(4t²+7t+4)` for the mixed conic |
| `mixed_first_ordinate` | §1, numerator of `A(t)` (ordinate at slot a) |
| `mixed_monotonicity_numerator` | §1, sign of `A′(t)` |
| `difference_of_cubes_elimination` | §5, the cubic `(U−V)³ = U³ − V³ − 3UV(U−V)` behind the value elimination |
| `mixed_value_elimination` | §5, the cubed mixed conic lies on `((A+B)C − (A−B)²)³ = 27A²B²C²` (forward direction) |
| `identity_cubic_discriminant` | §2, `D_B = −27(t³−1)³(t³+3)` |
| `crossing_hessian` | §2, `J² + 3F² = 4H³` |
| `crossing_rational_factor` | §2, factorisation of `(s²−s+1)³ − 3(s³−3s+1)²` |
| `crossing_quartic_square` | §2, `4g_c − 1` numerator `3(q²+4q+1)²` (A_c / B_c) |

Lean does not contain the shape equation, the Fermat step, the rational-root test or any genus,
irreducibility or point-count certificate.

## Direct cross-checks of the enumerations

Every finite enumeration whose completeness carries a step of a PART2 proof is listed here. Each was
checked against an implementation written from the definitions, sharing no screening code with the
author's scripts.

| Enumeration (PART2 use) | Direct implementation | Agreement |
|---|---|---|
| Scalar footprints on `V` and on fibres (§4: contribution ≤ 280; the example has only `O⁹`) | `part2_direct_checks.py`: order two from even subgraphs of `K_{3,3}` times the three 2-torsion abscissae; order three from sign patterns of circulations (every used edge on a directed cycle); fibre conditions in `F_2²` and `Z/3` | 5104, 493, 1; 244, 17; 1 and 1 for the example: identical |
| Smooth point count of the residual value curve (§5 genus certificate, p = 97, 107) | (i) `part2_torus_count.py`: own `F_{p²}` arithmetic, readings from the packet formulas, own Jacobian. (ii) `part2_direct_checks.py`: semi-magic cube grids over `F_p` (p ≡ 2 mod 3), root conics tested for all cube-root phases in `F_p(ω)`, circulant Latin grids dropped | (i) 123 and 138, identical. (ii) 6, 9, 9, 36, 24 points at p = 11, 17, 23, 29, 41, identical to the author's additive count (smooth + singular). The torus count is 6, 6, 9, 36, 24; the three extra points at 17 are singular, so the torus count never exceeds the direct count |
| Zero-cell strata (§5 complete intersection: 9 single, 36 double patterns) | `part2_boundary_direct.py`: root ring of `P⁸` modulo 32003, cells set to zero, saturation by the other cells | Every single-zero stratum has projective dimension 1 ("at most one"); every double-zero stratum is empty: identical. The same direct test for the `D = 0` stratum with all cells nonzero (`--discriminant`) did not finish in 14 minutes and was stopped. That stratum rests on PART2's short written argument, which the referee checked |
| Latin phase lifts (§5: exactly nine) | `part2_latin_phases.py`: all `3⁸` phase patterns on the parametrised Latin grid | 9, all row phases |
| Coordinate bases and minors for `p_a = 20413` (§3) | By hand: complements of perfect matchings are 6-cycles (6), of two-to-one maps are unicyclic with a 4-cycle (18), constant maps isolate a vertex (3) | 81 bases; 6/18/3; `L·C = 26244`; `p_a = 20413` |
| Crossing role pairs (§2) | Enumeration of all sign-compatible slot pairs for the six branches (table above) | Complete; every pair is treated in PART2 |
| Signed scan (§6, not load-bearing) | Row-0/column-0 construction with the centre free | None up to `|root| ≤ 25`, as the author's scan finds none up to 1000; agreement on an empty set is a weak check |

Not covered by such a check, because they are not completeness enumerations: the rank of the
differential jets (`modular_jets.py`, a matrix rank), the cubic-character rows (one nonzero character
suffices), and the 240-point slice length (used only for the residue fields and a degree lower bound).
These were replayed.

## Relation to PART3

PART3 (in the working tree, unreviewed here) does not change any PART2 statement. It extends PART2 in
two places that bear on this review.

- §2 of PART3 claims that the residual curve has no real points at all on the nonzero-cell, `D ≠ 0`
  chart. This strengthens PART2's "no strictly positive board".
- §3 of PART3 treats parallel triples of the six branches. It excludes the four symmetric
  single-type triples and the all-same-role triples of B or E, and leaves five plus 26 decorated
  patterns, including one `BBB`, with dimension at most one but no genus. PART2's boundary as
  written (B3) stays correct. If PART3 is accepted, the "not covered" list for parallel triples
  shrinks to those patterns.

## What "finitely many" does and does not cover (§2)

- **Covers.** Projective rational root grids with nine distinct positive entries in which at least
  three packets lie on the specified components and real intervals of branches A–F (B and E on
  `a > c`), with both axes present. Five-packet systems on A–F are covered automatically, since five
  packets always use both axes.
  - The finiteness is independent of the marked rank and of any further relation.
  - It is qualitative (Faltings): there is no height bound, no count and no list.
  - The exception is the A_c / B_a sector, which is empty.
  - Mixed-sign triples (one of A, B with one of C–F) are empty, because a board has a single `D`.
- **Does not cover.**
  - Systems on one axis only: parallel triples of mixed types, and B,B,B or E,E,E. Parallel A,A,A,
    C,C,C, D,D,D and F,F,F are excluded outright.
  - Two-packet systems, unless D1 is adopted.
  - Other components or real intervals of the same words, for example the identity cubic on `a < c`,
    the further identity components of the line and second-conic words, and other torsion targets.
  - Lattices of rank five not generated by packet words.
  - Real algebraic boards, which do exist on several of these loci (coupled-packets witnesses).
- **Faltings is applied on the original root model.** An original curve through a physical point maps
  to a component of the crossing shape curve, so its genus is at least that component's genus (≥ 2).
  The alternative is a constant pair of shapes, a frozen cross of genus 82. In a triple, a constant pair
  cannot occur, because the third packet cuts each cross in finitely many points. Each curve is handled
  over its field of definition, and rational points on non-Q curves are finite as well.

## Statements safe to put in the README

Ready to paste as the content and status cells of the PART2 row:

> Programme A, second report. (i) Three simultaneous mixed conics on three packets of a board: no physical real board. For three parallel packets the positive real locus is exactly the circulant Latin family (repeated values); two perpendicular such packets are impossible. (ii) For three parallel mixed conics with diagonal designations (a relation lattice of rank 3, which is exactly the generic lattice of the distinct-value component), on the original model with all cells non-zero and `D ≠ 0`: exactly ten geometric components. Nine are genus-zero Latin curves with repeated values (one over `Q`, eight over `Q(ω)`). The only component with distinct values is defined over `Q`, has geometric genus between 10 and 38,881, and contains no strictly positive board; Faltings gives finitely many rational points on it. Its exact genus and rational points are not determined. (iii) Screen: a positive packet type whose shape is determined by any one signed mark cannot occur on two perpendicular packets of a physical board. The mixed conic, the line `a = b + c`, the conic `c² = a² + ab + b²` and the torsion quartic also cannot occur on three parallel packets, so each occurs on at most two packets, both on one axis. (iv) The sum of the three marks of any positive packet with `D ≠ 0` has real Abel coordinate in a fixed open third of the circle. So the sum of all nine marks is never `O` on a physical real board, and both fully symmetric rank-five lattices have no physical point on their exact identity locus. (v) On the six packet branches A–F, every component of every crossing shape curve has genus ≥ 2 (exact genera 2 to 25). Hence rational physical boards with three packets from these branches on both axes, in particular with any five such packets, are finitely many (Faltings; ineffective; independent of the marked rank). For the mixed conic crossing the identity cubic at their positive slots there is no rational physical board at all, by a reduction to Fermat's theorem for exponent three. Not covered: systems on one axis only (parallel triples of mixed types, and of the identity-cubic or torsion-cubic branch), other components and real intervals of the packet words, relation words that are not packet words, effective bounds.

> **Refereed** (no clear mathematical defect; genera of all crossing curves recomputed by an independent exact method; the genus-10 certificate needed one added step, the mod-p birationality of the space curve onto the plane residual, which the referee supplied and checked at both primes; wording repairs). Nine polynomial identities kernel-checked standalone.

## Reproduction

From `reviews/programme-a` (needs Python with sympy and python-flint, PARI/GP, Singular; every process
stays well under 1 GB; about three minutes):

```sh
PYTHON=python3 GP=gp SINGULAR=Singular ./part2_run_all.sh   # writes part2_checks.out
```

The partial Singular normalisation cross-check (mod 32003, 900 s cap per curve) was run with
`python3 part2_cross_genus.py OUTDIR 32003` followed by `Singular -q` on each generated file. 15 of
23 curves finished, all in agreement with the exact method. The other eight did not finish:
normalisation was too slow, or the run was stopped once the exact method had covered them.

Author scripts replayed here; each output was identical to the committed file or log:

```sh
cd barrier/programme-a
python3 cross_genus_check.py; python3 cross_positive_check.py; python3 canonical_counts.py
python3 scalar_footprints.py; python3 modular_jets.py; python3 cayley_intersection.py --verify
python3 cayley_resultant.py 0          # 54 s, 118 MB: (187, 63), residual (120, 290), content d^80
python3 cayley_resultant.py 23; python3 cayley_resultant.py 97   # also 101 and 107
python3 cayley_torus_count.py 97 107   # 123 and 138
python3 conic_boundary.py; python3 signed_scan.py 1000
python3 example_genus_direction.py --singular-input | Singular -q
# row-phase certificate: see B5
cd ../..
nice -n 19 lake env lean -j1 barrier/programme-a/Part2Identities.lean
```

## What was not checked

- §3: the toric canonical-cycle derivation `K = 2ΣF_i − ΣC_ρ`, the Cohen–Macaulay/flatness argument for
  special fibres, and the general Cauchy–Binet polarisation. Only the arithmetic and special cases were
  checked. The projection-degree input `3⁵` per basis comes from the geometry track and was not redone.
- §4: the conditional rank-four finiteness in `𝒰_4` was checked for logic only, since it rests on the
  prior surface exclusion and the Programme B sector. The local cone equations at footprints and the
  generic-sector citations were not checked.
- §5: the Cayley inverse at common sum zero and the nine-mark birationality, taken from the refereed
  geometry report; the 240-point value slice beyond its rerun inside the row-phase job; the mod-23
  geometric irreducibility of the unoriented quotient, beyond replaying the mod-23 resultant
  factorisation.
- §1: the private-prime surface exclusion was checked as a written argument, with no computation.
- The superseded long Gröbner jobs were not rerun. No claim depends on them.
- Part 1 claims, which were refereed in `REVIEW.md`, and the coupled-packets report.
