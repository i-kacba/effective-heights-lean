# Referee report: coupled packets, Part IV (`classical/coupled-packets/PART4.md`, commit `cd927c5`)

Adversarial review by the referee of Parts I–III. I was read-only on the author's folder; nothing outside `reviews/coupled-packets/` was modified. My scripts have the prefix `part4_`; [`part4_boundary_fixed.py`](part4_boundary_fixed.py) is a marked corrected copy of the author's script. Outputs are in [`out/`](out/). Binaries and large intermediates were kept outside the repository. Machine rules: one batch I started while available memory had just dropped to 0 GB (other threads' jobs) was stopped at once and restarted when memory allowed.

## Verdict

**Claim (i) holds.** Its new input (12a), Programme B VI §5, was unrefereed when PART4 was written. It has since been refereed with no defect found ([`reviews/programme-b/REVIEW-PART6.md`](../programme-b/REVIEW-PART6.md)). The theorem I would sign is in §3. My own enumerator shares no code with `bounded.cpp`. It reproduces the author's combinatorial orbit sets key for key at every Δ = 4, …, 9. My Δ = 10, 11 runs were stopped unfinished at the wind-down (§9). It also reproduces the "rectangle failures alone" column. The author's full pipeline, replayed here, reproduces every count in both census tables at Δ = 8, 9, 10, 11 and ends with zero, zero, two, zero leaves before the flex stage. I also re-implemented the new stages from the text: lift certificates, cubic jets and the rectangle test. My version agrees with the author's engine footprint for footprint on every tail board at p = 5 and p = 11. The two Δ = 10 leaves are the two displayed arrays. Both of their exclusions hold on independent code:

- My own Part II screen shows that the only mode passing at p = 5 is the flex map. The equal-depth contradiction applies to it.
- I derived the identity w(5V)w(4V)²w(2V)² = 1 separately, with F₅ interpolated exactly from PARI's group law. Its numerator in Y = y(V)/K has degree 48 and leading coefficient 269, and it is irreducible over ℚ.

The rectangle input (12a) is essential. Without it, all other implemented tests leave open 3 arrays at Δ = 8, 2 at Δ = 10 and 1 at Δ = 11.

**One implementation defect, which does not change the result.** `part4_boundary.py` applies the single-chord twist restriction B = −3r² to the order-two small mode. §1's own argument removes only the square good model and the flex modes. The nonsquare good model, which §1 keeps, has order-two images. My corrected copy gives stage outputs byte-identical to the author's at every Δ = 8–11, so the defect never fires in this census (F1).

**Claim (ii) holds.** I recomputed the K₃,₃ incidence statements independently. These lemmas hold for every Δ and use no determinant bound: transverse exclusion, good second residue with torsion-Hensel uniqueness, cubic jets, and equal-depth flex.

**Claim (iii) holds as scoped.** The family lies outside the word bound of (i), so it does not conflict with (i). A concrete member with P = {5, 11} passes my Part II screen and keeps surviving footprints in the author's Part IV engine at both primes.

**The `local_screen.cpp` change alters nothing certified in Parts II–III.** It only adds two output modes. The default path is unchanged.

## Per-claim table

| Claim | Status | Evidence here | Depends on |
|---|---|---|---|
| (i) no torsion-free marked rank two at Δ ≤ 11, words ≤ 2 | **Correct** | independent enumerator (sets equal at Δ = 4–9; 10, 11 not completed); full replay of both census tables; independent lift, cubic and rectangle stages (identical counters); both Δ = 10 exclusions recomputed independently; corrected tail (F1) | (12a) (refereed in `reviews/programme-b/REVIEW-PART6.md`); Prior; Lean `mark_ne_neg`; Part II doubling (PARI rank bounds); Parts II–III screens |
| (ii) incidence characters, transverse, second residue, cubic jets, equal-depth flex, all Δ | **Correct** | `part4_incidence_check.py`; proofs read in full | Part II §1.1, Part III lifting |
| (iii) unbounded family surviving any finite set of current prime tests | **Correct as scoped** | construction checked; instance `part4_family.py` | none beyond the tests themselves |
| `local_screen.cpp` change | **No effect** on Parts II–III | diff read | — |

## 1. Claim (i): the enumeration and the census, independently

**Enumerator ([`part4_enum.cpp`](part4_enum.cpp)).** I wrote it from the definitions, without reading `bounded.cpp`. Each board with largest pair determinant Δ is normalised by GL₂(ℤ) so that one pair with determinant +Δ becomes a frame v₁ = (g, 0), v₂ = (β, γ), with gγ = Δ and 0 ≤ β < γ. The remaining labels are chosen with |det| ≤ Δ against both frame vectors, under these filters:

- no opposites;
- the packet-plane word table at sup-norm 2;
- the no-opposites sign screen: the admissible positive sets are the empty set and the subsets of one additive line;
- the frame pair present exactly, with gcd of determinants 1 and maximum Δ.

Orbits are keyed by the 36 pairwise determinants, minimised over the 72 grid symmetries and a global sign. This is a complete invariant for configurations generating ℤ². The author's Cramer-chart boards are rekeyed by the same program in a separate mode (determinants divided by Δ). The rectangle column uses my own additive map: cell (a, c) goes to packet cell (2(a + c), 2(a − c)) mod 3.

| Δ | normalised boards | orbits (mine) | key sets | rectangle failures (mine) | PART4 table |
|---:|---:|---:|:---|---:|:---|
| 4 | 909,439 | 11,938 | identical | 2,304 | 11,938 / 2,304 |
| 5 | 167,765 | 1,134 | identical | 170 | 1,134 / 170 |
| 6 | 5,575,842 | 120,817 | identical | 19,282 | 120,817 / 19,282 |
| 7 | 1,120,109 | 27,274 | identical | 3,377 | 27,274 / 3,377 |
| 8 | 55,500,589 | 1,874,172 | identical | 229,681 | 1,874,172 / 229,681 |
| 9 | 3,526,568 | 89,116 | identical | 12,134 | 89,116 / 12,134 |
| 10 | — | not completed | — | — | 1,660,003 / 169,469 |
| 11 | — | not completed | — | — | 160,388 / 14,972 |

[Output](out/part4_enum.txt). The author's rectangle census (`local_screen --rectangle-census`) gives 229,681 / 12,134 / 169,469 / 14,972 at Δ = 8–11, the same as the table.

**Replay of the census.** I ran the author's §6 commands for Δ = 8–11, one determinant at a time. Every first-failure count in both tables is reproduced. The final `part4_census.py` totals are:

- **Δ = 8:** inert 1,807,654 / 11,242 / 52 / 23·6; order three 5·477, 11·38, 17·15; real 53,796; doubling 56; multiples 5; lift 518; cubic 307; rectangle 6; open 0 (of 1,874,172).
- **Δ = 9:** inert 79,130 / 615 / 5; real 9,070; multiples 22; order three 5·199, 11·14, 17·3; lift 41; cubic 16; rectangle 1; open 0 (of 89,116).
- **Δ = 10:** inert 1,598,322 / 10,630 / 36 / 23·2; order three (early) 5·26,261, 11·2,356, 17·93, 41·4; real 21,413; doubling 23; lift 490 + 4; cubic 362 + 2; rectangle 3; flex 2; open 0 (of 1,660,003).
- **Δ = 11:** inert 155,444 / 1,325 / 8; real 3,489; multiples 2; order three 52 / 3 / 1; lift 39 + 1; cubic 21; rectangle 3; open 0 (of 160,388).

**The new stages, re-implemented.** [`part4_lifts_check.py`](part4_lifts_check.py) implements PART4's new local tests from the text of §§1–2. It uses my own Hermite basis, my own curve arithmetic modulo p², and my own cubic expansion, and imports nothing from the author's engine. The tests are:

- formal, order-two and flex modes, each with transverse exclusion;
- the single-chord twist, corrected per F1;
- the Part III nonflex order-three jet;
- good-model transverse exclusion;
- the second residue modulo p²;
- rational six-torsion Hensel;
- with `--cubic`, the cubic-jet test.

I used the author's counting conventions so that I could compare per-board counters of surviving footprints and of first-rejecting certificates. The prime-to-p torsion lifts are characterised as the unique lift P of a generator with [n − 1]P = −P. The counters are identical for every board, at both p = 5 and p = 11 ([output](out/part4_lifts_check.txt)):

| Δ | lift stage, boards at 5 / at 11 | cubic stage, boards at 5 / at 11 |
|---:|:---|:---|
| 8 | 831 / 313 | 313 / 6 |
| 9 | 58 / 17 | 17 / 1 |
| 10 | 863 / 373 | 369 / 7 |
| 11 | 64 / 25 | 24 / 3 |

My own additive rectangle predicate also gives the same verdict as `part4_rectangles.py` on every board entering the rectangle stage (6, 1, 5 and 3 boards at Δ = 8, 9, 10, 11).

**Not re-implemented: the inert stage at Δ = 8–11.** The Part II referee check of `local_screen.cpp` covers it, and the PART4 change leaves that logic untouched (§6). The author's script `check_part4.py` also checks it at Δ = 5 against a direct implementation. The real elliptic-log, Cayley multiples and early order-three stages were replayed with the author's code, which was refereed in Parts II–III.

**What depends on (12a).** I reran the flex stage directly on the cubic-stage survivors, skipping the rectangle stage:

| Δ | cubic survivors | open without (12a) |
|---:|---:|---:|
| 8 | 6 | 3 |
| 9 | 1 | 0 |
| 10 | 5 | 2 |
| 11 | 3 | 1 |

So (12a) is load-bearing at Δ = 8, 10 and 11. Claim (i) is exactly as strong as (12a).

**Application of (12a).** Both [`part4_rectangles.py`](../../classical/coupled-packets/part4_rectangles.py) and the new `rectangle_violation` in `local_screen.cpp` test the nine four-slot equalities Z_ac + Z_bd = Z_ad + Z_bc. They use additive rows a < b and columns c < d, in the additive layout of the Part I dictionary. This is the form of (12a). On a torsion-free marked group, equality of labels is equality of points, so the test applies with no offsets. Its hypotheses hold in this setting:

- the board is positive, with nine distinct cubes;
- no cell pair sums to O, by the Lean theorem;
- the marks on one additive axis are distinct.

I read the real pair-uniqueness proof in Programme B VI §5 for both signs of B: the chord product argument for B > 0, and for B < 0 the monotone lift H(t) with total displacement below one. I found no gap. This is a reading, not a referee report on that part.

## 2. The two Δ = 10 arrays

The two `flex-in-10` leaves of the replay are the displayed arrays. Their 36 Cramer-chart determinants are 10 times those of the displayed generated-basis arrays, with sign +1 and −1 respectively. [`part4_final_two.py`](part4_final_two.py) uses only my own Part II screen ([`part2_local_check.py`](part2_local_check.py)) and checks the following ([output](out/part4_final_two.txt)):

- Both arrays generate ℤ², have Δ = 10, have no opposites and have no rectangle equality.
- At p = 5 the formal mode, the order-two modes and every good-model mode already fail the original inert test. The only passing maps are the flex maps (1, 2) ~ (2, 1) and (1, 1), respectively, each with one slope.
- In both arrays the third packet row has two equal nonzero readings mod 3 and one opposite reading. Its minority mark and one majority mark are multiples of a common primitive W:
  - array 1: [1](0, 1) and [2](0, 1);
  - array 2: [2](−1, −1) and [4](−1, −1).
  
  These multipliers have equal 5-adic valuation, so the equal-depth exclusion of §2 applies.

**The algebraic certificate ([`part4_identity.py`](part4_identity.py), [output](out/part4_identity.txt)).** I did not use the author's group-law formulas.

- F₂ is the closed form (2w − 1)³ / (w(2 − w)³), checked against PARI doubling.
- F₄ = F₂ ∘ F₂ agrees with an exact interpolation of [4] from PARI (degree bound 16, 40 fitting points, 10 checks).
- F₅ is interpolated exactly from 70 PARI samples on the twists y² = x³ + s² and confirmed on 30 more. It has degrees 24/25: F₅(∞) = 0, because w = ∞ is the flex (0, K) and 5T = −T.

The script also checks that both arrays contain the packets (R, R, −5V) and (R, 4V, 2V) as actual packets. The numerator of F₅F₄²F₂² − 1 in w is (w − 1) times an irreducible factor of degree 48. The factor w − 1 is forced, because F_n(1) = 1, and corresponds to V = O. Under w = (Y + 1)/(Y − 1) this becomes one irreducible polynomial of degree 48 in Y with leading coefficient 269, as PART4 states.

Y = y(V)/K has degree at most 2 over ℚ. For nontorsion V the three Cayley values are finite and nonzero. So the identity is impossible, independently of the local depth argument. I accept both proofs, and the remark that the certificate applies to any lattice with these two exact packets.

## 3. Hypotheses, and the theorem I would sign

- **"Torsion-free marked lattice."** The subgroup Γ ⊂ E_B(ℚ) generated by the nine cell marks, with B = 16D, is free of rank two. Labels are coordinates in a basis of Γ. The ambient E_B(ℚ) may have torsion and larger rank. The new local lemmas are stated for, and applied to, the actual marks and their generated basis. The footprint enumeration covers every reduction of the two basis points, whatever the ambient torsion. Nothing in the replay assumes E_B(ℚ)_tors = 0.
- **Δ** is the largest |det(v_i, v_j)| in a basis of Γ. It does not depend on the basis.
- **The word bound is a genuine hypothesis.** A rank-two packet with labels (1, 0), (0, 1), (1, 3) has Δ = 3 and primitive word (−1, −3, 1). Part III's arbitrary-word cutoff for torsion-free marks is only Δ ≤ 3. Rank-one packets carry no word bound; Prior's scalene rank-one classification handles them inside the enumeration.

**Theorem (computer-assisted).** Let a positive 3 × 3 semi-magic square consist of nine distinct rational cubes. Suppose its nine cell marks on y² = x³ + 16D generate a free group of rank two. Then the largest pair determinant of their labels is at least 12, or some packet whose three labels span rank two has a primitive integer relation of sup-norm at least 3.

The proof uses:

- (12a), Programme B VI §5, refereed in [`reviews/programme-b/REVIEW-PART6.md`](../programme-b/REVIEW-PART6.md);
- the earlier attack's six-shape theorem and scalene rank-one classification (Prior);
- the Lean theorem `EffectiveHeights.CubeGrid.mark_ne_neg`;
- Part II's doubling theorem with the named PARI two-descent rank bounds;
- the refereed real, Cayley and local screens of Parts II–III.

The PART4 lemmas it uses are refereed here, as are the census replay and the independent enumeration.

## 4. Claim (ii): incidence, transverse and lifting criteria

**Distinct labels.** [`part4_incidence_check.py`](part4_incidence_check.py) ([output](out/part4_incidence_check.txt)) checks all 512 supports S of the six packet equations with my own exact rank routine. A nonzero integer character supported in S exists if and only if S contains an edge cut. The cut sizes are 3, 4, 5, 6 and 9, and the 3-edge cuts are exactly the six stars. The formula 3(r + s) − 2rs holds for every vertex set. No character has support of size at most 2, and no (1, 1, 2)-pattern character fits on any three cells. The non-star minimal cuts are the (1, 1) and (1, 2) shapes, of sizes 4 and 5. The packet matrix has rank 5 and is totally unimodular (bipartite incidence), so the quotient is free of rank 4.

**One repeated label.** My script finds:

- the parametrisation (a, −2a, b, c, −b − c, −a − b, −a − c, 2a + b + c) spans the kernel;
- the only proportional pair is {1, 2};
- the minimal three-element dependencies are 136, 147, 158, 236, 247, 258, 345, 678;
- the minimal four-element dependencies are the 21 four-sets containing none of those;
- the only forced chord character is ±(2e₁ − e₅ − e₈).

All of this matches §1.

**The chord-twist step** is correct as mathematics. A forced chord through P₅, P₈, P₁ makes ((b₀ + K)/(b₀ − K))³ = w(P₁)³. The cube-root factor cannot be 1, because a horizontal line meets the real curve in only one distinct point. So B = −3r². Then v_p(B) is even, and at an inert p the unit part is a nonsquare. Only two cases remain:

- the nonsquare good model, which has order-two points because x³ = −b is solvable but no rational flex;
- e ∈ {2, 4} with a nonsquare unit, which has a trivial component group, so no flex mode.

The all-formal mode also remains. The code rejects more than this (F1).

**Transverse exclusion.** Q = [b]W − P gives w(Q) = 1/w(P − [b]W), so the packet product is the displayed identity. The valuation comparison is right in each case:

- finite nonflex P: a unit derivative and v(t) < 3v(t), since p ∤ b;
- P at O with smaller depth: 2v(z(P)) + v(t);
- P at a flex: the u coordinate, whose cube is w⁻¹ and whose local ratio is rational.

**Second residue and torsion-Hensel.** The square-unit model is ℤ_p-isomorphic to y² = x³ + 1, because cube roots of units exist at p ≡ 2 mod 3. The mod-p² system is affine in the two perturbation parameters, with the prime-to-p torsion lifts unique. A unit 2 × 2 minor at an exact torsion solution gives Hensel uniqueness, which excludes every free lift.

**Cubic jets.** Differentiating with dy/dℓ = 3x² and dx/dℓ = 2y gives 6xy and 4y² + 6x³. Since ℓ = z + O(z⁷) on y² = x³ + 1, these are the z² and z³ coefficients.

The test is sound:

- When J = 0, every quadratic vanishes identically. My implementation asserts this on every centre it meets. Then p^{3r}C_i(ζ) ≡ 0 for the primitive leading slope ζ.
- When J has rank one with a unit pivot J_ik, every quadratic is a multiple of its own row form. All rows are proportional, so the quadratics carry the factor h. This gives v(h) ≥ 3r, and the eliminated combinations have quadratic order at least 4r. So C_j(ζ) − (J_jk/J_ik)C_i(ζ) ≡ 0 mod p at the unique kernel slope. The conclusion does not depend on which unit pivot is chosen.

My implementation expands each packet directly from the marks, so it does not use the list of nine sorted footprints.

**Equal-depth flex.** In the good square model, W is a flex lift plus a formal displacement. With p ≥ 5 on a height-two formal group, v(z([p]D)) = v(z(D)) + 1, so multipliers of equal p-adic valuation give equal depth. In the bad-flex mode the same argument runs over ℚ_p(p^{1/3}), where the curve has good reduction with rational flex lifts (0, ±K). Positivity of the other majority depth uses that the marks are nontorsion. I accept the exclusion for all Δ.

## 5. Claim (iii): the unbounded family

The construction is correct.

- An alternating four-cycle meets each packet in zero or two cells of opposite sign. The projected packets are therefore (G, −G, O) or (O, O, O), and the trace vanishes exactly.
- The labels are ≡ (ε_i, 0) mod p^k. The pinned V sits at O, where the reciprocal ordinate has no linear term. So the Jacobian is ≡ 0 mod p. The unit-pivot cubic test then does not apply, and the rank-zero case has the common direction (1 : 0).
- Generic growth vectors avoid parallel pairs, rectangle equalities, transverse directions and any finite list of words. The real congruences modulo a large prime L are solvable.

[`part4_family.py`](part4_family.py) ([output](out/part4_family.txt)) builds one member with P = {5, 11} and M = 6·5²·11²: Δ ≈ 9.1·10¹¹, with largest packet word ≈ 2.2·10⁷. It passes my own Part II screen at 5, 11, 17 and 23. The author's full Part IV engine (transverse, chord twist, second residue, torsion-Hensel, cubic, flex depth) leaves surviving footprints at 5 and 11, including footprints on the good square model, as the construction predicts.

The scope statement is accurate. The family is a statement about the current fixed-prime predicates, not about squares. It imposes no actual rational packet trace and no condition at all inert primes. Its words are unbounded, so it does not conflict with (i).

## 6. The change to `local_screen.cpp`

The diff (`cd927c5~1..cd927c5`, +24 / −4) adds `rectangle_violation`, a `--ledger` mode that tags each board `pass` or `inert:p`, and a `--rectangle-census [--witnesses]` mode. The default invocation `local DELTA p₁ p₂ …` parses the primes from argv[2] as before and prints the same passing lines. The inert test logic is untouched. Nothing certified in the Part II and Part III reviews changes. The Δ = 8–11 inert counts above come from the new `--ledger` mode, whose pass set is the default output.

## 7. Findings

**F1 (latent implementation defect, no effect on any count).** In `part4_boundary.py`, `inspect` rejects every small-mode footprint when `chord_twist(board)` holds (lines 253–255). §1 justifies rejecting only the flex mode (m = 3) and the square good model (`b == 1`). The order-two small mode comes from the nonsquare good model, which §1 explicitly keeps, and must survive. The prose of §1 is right; only the code over-applies it.

The corrected copy [`part4_boundary_fixed.py`](part4_boundary_fixed.py) changes only that condition, to `special_twist and m == 3`. I reran the lift, cubic, rectangle and flex stages on the author's tail inputs. Every output file is byte-identical to the author's, so no chord-twist board in this census has an order-two footprint. The independent re-implementation of §1 implements the corrected rule and agrees as well.

| Δ | tail | open after lifts | after cubic | after rectangles | after flex | same as author |
|---:|---:|---:|---:|---:|---:|:---|
| 8 | 831 | 313 | 6 | 0 | 0 | identical files |
| 9 | 58 | 17 | 1 | 0 | 0 | identical files |
| 10 | 863 | 369 | 5 | 2 | 0 | identical files |
| 11 | 64 | 24 | 3 | 0 | 0 | identical files |

**Fix:** change the condition in the source before the engine is reused beyond Δ = 11. All PART4 counts, including the "without the twist restriction" sentence, stand as written.

**F2 (presentation).** The headline correctly calls (12a) the new input, which PART4 marks as unrefereed; it is refereed now. The README should still say that the Δ = 8, 10, 11 exclusions depend on it essentially (§1).

**No other issues.** The census is exact and reproducible, the two final exclusions are sound, and the scope statements in §5 are honest.

## 8. Statements safe to put in the README

**Paste-ready row:**

> | I | Rank 2, exact exclusion, fourth report. A positive semi-magic square of nine distinct rational cubes cannot have a torsion-free marked group of rank two with pair determinant `Δ ≤ 11` when every rank-two packet's primitive word has sup-norm ≤ 2. New inputs: the additive-rectangle exclusion (12a) of Programme B VI §5 (refereed separately; essential at `Δ = 8, 10, 11`), a transverse-direction exclusion, a mod-`p²` residue and torsion-Hensel test, cubic jets at order-six torsion and an equal-depth flex exclusion (all valid for every `Δ`). The last two `Δ = 10` arrays are also excluded by the identity `w(5V)w(4V)²w(2V)² = 1`, whose degree-48 numerator is irreducible. Also: a determinant-free unbounded integer family passes any fixed finite set of the current prime tests, so those tests alone cannot give a uniform exclusion | **Refereed** (computer-assisted; uses (12a), refereed in `reviews/programme-b/REVIEW-PART6.md`; Prior six-shape and scalene rank-one inputs, Lean `mark_ne_neg`, PARI 2-descent rank bounds; enumeration cross-checked independently for `Δ = 4–9`) | not used | [`classical/coupled-packets/PART4.md`](classical/coupled-packets/PART4.md), [`reviews/coupled-packets/REVIEW-PART4.md`](reviews/coupled-packets/REVIEW-PART4.md) |

**Statements safe to put in the README, with evidence level:**

1. For a positive semi-magic square of nine distinct rational cubes whose cell marks generate a torsion-free group of rank two, if every rank-two packet word has sup-norm ≤ 2, then `Δ ≥ 12`. **Computer-assisted, refereed.** It uses (12a) (Programme B VI §5, refereed separately), Prior, Lean `mark_ne_neg`, the PARI rank bounds and the Parts II–III screens.
2. Without (12a), the same conclusion holds for `Δ ≤ 7` and `Δ = 9`. At `Δ = 8, 10, 11` the other implemented tests leave 3, 2 and 1 arrays open. **Computer-assisted, refereed:** Part III, and this replay with the rectangle stage removed.
3. The two `Δ = 10` arrays of PART4 §4, and any lattice containing the packets `(R, R, −5V)` and `(R, 4V, 2V)` with nontorsion `V`, are impossible. **Written proof plus exact computation, refereed;** the degree-48 numerator was independently recomputed and is irreducible over ℚ.
4. On `K₃,₃` packet incidence, a nonzero character is supported on `S` exactly when `S` contains an edge cut. The minimal cuts have 3 edges (stars), 4 or 5 edges. With one repeated label, the only forced chord character is `±(2e₁ − e₅ − e₈)`, and it forces `B = −3r²`. **Written proof and exact check, refereed;** valid for every `Δ`.
5. The transverse exclusion, the good second-residue and torsion-Hensel test, and the equal-depth flex exclusion are valid local certificates for every `Δ`. **Written proof, refereed.**
6. There is an unbounded family of integer configurations, with no parallel pairs, rectangle equalities or forced Cayley characters, that passes any prescribed finite set of the current inert-prime tests and the real inequality tests. **Written proof, refereed;** the family satisfies no actual rational packet equation and has unbounded words.

## 9. What I did not check

- **The independent enumeration at Δ = 10 and 11.** The first runs died with an interrupted shell before writing output. The restarts were stopped at the attack's wind-down, after about 15 CPU-minutes each, with no output. My enumerator needed about 20 CPU-minutes at Δ = 9 and about 45 at Δ = 8, so these runs were well short of finishing.
  - They would have shown independently that `bounded.cpp` finds every orbit at these determinants (1,660,003 and 160,388) and that the rectangle counts are 169,469 and 14,972.
  - At Δ = 10, 11 the orbit sets therefore rest on `bounded.cpp`, refereed in Parts II–III and matched key for key at Δ = 4–9, prime and composite alike.
  - Everything downstream of the enumeration at Δ = 10, 11 was checked: the replay, the independent lift, cubic and rectangle stages, and the two final arrays.
- The inert stage at Δ = 8–11 with my own code. I used the refereed C++ screen, whose logic this commit leaves unchanged.
- The real elliptic-log, Cayley multiples and early order-three refinement stages at Δ = 8–11 beyond replaying them. Their code was refereed in Parts II–III.
- The cubic test at p ≥ 17. The census uses it only at 5 and 11, and my comparison covers those two primes.
- Programme B VI beyond reading the §5 proof of (12a); that part has its own referee report.
- The real-congruence part of the §5 family numerically. I checked it on paper.

## 10. Reproduction

From `reviews/coupled-packets`, with `$BIN` a scratch directory, `$C = ../../classical/coupled-packets`, and `PYTHON` with SymPy and cypari2. Peak resident memory was about 0.7 GB (the Δ = 8 enumeration); everything else stayed below 0.1 GB.

~~~sh
c++ -O2 -std=c++17 part4_enum.cpp -o $BIN/myenum
c++ -O3 -std=c++17 -DCUBEGRID_NO_OPPOSITES $C/bounded.cpp -o $BIN/bounded
for d in 4 5 6 7 8 9; do                                  # 10, 11 not completed here
  $BIN/myenum enum $d > $BIN/my-$d.txt                     # key | board | rect
  cut -d'|' -f1 $BIN/my-$d.txt | sed 's/ *$//' | sort > $BIN/mine-$d
  $BIN/bounded $d 2 $d | grep '^(' | $BIN/myenum key $d | sed 's/ *$//' | sort > $BIN/theirs-$d
  cmp $BIN/mine-$d $BIN/theirs-$d && awk -F'|' '$3+0>0' $BIN/my-$d.txt | wc -l
done
# census: the author's PART4 section 6 loop, unchanged, then for each d the tail again with
#   PYTHONPATH=$C $PYTHON -B part4_boundary_fixed.py ...   in place of part4_boundary.py
for d in 8 9 10 11; do for p in 5 11; do      # independent lift and cubic stages vs the author's outputs
  python3 -B part4_lifts_check.py $p < $BIN/F-lifts-$d
  python3 -B part4_lifts_check.py $p --cubic < $BIN/F-cubic-$d
done; done
python3 -B part4_incidence_check.py
$PYTHON -B part4_identity.py
python3 -B part4_final_two.py
PYTHONPATH=$C:. $PYTHON -B part4_family.py 1
~~~
