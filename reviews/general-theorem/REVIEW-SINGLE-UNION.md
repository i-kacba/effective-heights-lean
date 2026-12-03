# Referee report: one finite union for the nine cube cells (`general/theorem/SINGLE-UNION.md`, commit 362d595)

**Reviewed:** `general/theorem/SINGLE-UNION.md` at commit `362d595`, together with the wording repairs of the same commit in `SUMMARY.md`, `THEOREM.md`, `INSTANCES.md` and `general/gram-formula/REPORT.md`. The referee is an agent of this attack, independent of the author; it wrote nothing in the author's folder.

**Files written:**
- this report;
- [`su_check.gp`](su_check.gp) and its output [`su_check.out`](su_check.out).

## Verdict

**No clear defect and no fixable gap.**

**(A) The conditional theorem is correct.** It is conditional on Vojta's height–discriminant conjecture for algebraic points of bounded degree, which it applies:
- in degree at most six;
- on a smooth model of the packet surface `S ⊂ E₀³`;
- on the normalizations of finitely many curves of `S`.

**How the deduction works.** It is the standard untwisting argument:
1. All twists become points of one fixed surface, over fields of degree at most six whose discriminant is `O(1+log|d|)`.
2. On a surface of general type the conjecture bounds height linearly by discriminant.
3. The refereed lattice lemma and the refereed rational floor then turn that height bound into one coefficient box.

**What the deduction delivers.** It gives an **empty** complement, not merely a finite one:
- every point of the exceptional set is covered, either by the curve case of the same conjecture or by a fixed finite set of points;
- "dependent" is used only at the last step, as marked rank at most eight in Theorem 1.

I found no hidden uniformity in `d`, in the rank or in the field. The file labels the conjecture as a conjecture at every point where it is used.

**(B) is exactly the refereed statement.** It is the statement of [REVIEW-EXTENSIONS](REVIEW-EXTENSIONS.md) with the same box, the same cutoff and the same constant `2^{780}Z^{1/100}`.

**(C) is correct.** This covers the obstruction criterion, the general-type statement on the marked cover, the necessary height growth and the alternative Bombieri–Lang route. The "open" label is defensible.

**Comparison with the pair surfaces: one weak concern (c1).** The file explains why a pair-surface obstruction would have to violate (2). It does not say why no such obstruction arises on the cube side, or why the pair surfaces have no analogue of (2). One sentence fixes this (§6).

**Rewordings from the synthesis report.** All four are applied correctly:
- the asymptotic caveat on the gap statements (SUMMARY and INSTANCES);
- the size of the error term in Theorem 5c, with the uncomputed constant;
- the credit for the slope `1/8`, now in SUMMARY, THEOREM and the gram-formula report, with Silverman (1984) cited.

My optional (d3), that the squares paragraph depends on the Gram formula and is not formalised, was also adopted.

| Claim | Verdict | Level after this review |
|---|---|---|
| (A) one finite union contains every dependent primitive board of nine distinct positive cubes; empty complement; no numerical bound | Correct | **Conditional** on Vojta's conjecture (stated below); deduction refereed here |
| (B) one explicit union for every `η ≥ 1/100`, at most `2^{780}Z^{1/100}` dependent boards outside | Correct; identical to the refereed statement | Refereed (REVIEW-EXTENSIONS, REVIEW-INSTANCES) |
| §1 untwisting to `E₀` over `L=Q(θ)`, fixed `S`, all six transversals on `S°` | Correct | Proved here from the refereed dictionary; refereed here |
| §1 genus ≥ 2 for every curve of `S` meeting `S°`; `S` of general type | Correct | Refereed geometry (nine-cell-index review) plus Vojta II, Theorem 5.16, checked at the source |
| §2 discriminant bound `6log6+5log|d|` | Correct (sharp for the full sextic field up to the factor 1/6) | Refereed here; checked numerically on 340 subfields |
| §2 packet height inequality (2) | Correct deduction | Conditional; refereed here |
| §2 single relation box `B` and union `Z_*` | Correct | Conditional; refereed here |
| §3 obstruction criterion | Correct | Refereed here |
| §3 general type on the marked cover `W ⊂ E₀⁹` | Correct | Refereed here |
| §3 Bombieri–Lang route | Correct as a conditional implication | Conditional on weak Bombieri–Lang and an open geometric hypothesis |
| §3 necessary height growth | Correct | Refereed here |
| §3 "unconditionally open" | Defensible | Open (see §5) |
| §3 known loci (three bullets) | Match the cited reviews | Refereed elsewhere / Lean-verified as stated |

## 1. The conjecture at the source (item 1)

### 1.1 The statement at the source

I read the LaTeX source of arXiv:0709.3322. It is the only version, v1, of Vojta's note *Multiplier ideal sheaves, Nevanlinna theory, and Diophantine approximation*.

- **Conjecture 3.2.** Let:
  - `k` be a global field of characteristic zero and `S` a finite set of places containing the archimedean ones;
  - `r` a positive integer;
  - `X` a nonsingular complete variety over `k`, with canonical class `K`;
  - `𝔞 ≠ (0)` an ideal sheaf and `A` a big divisor;
  - `ε > 0`.

  Then there is a proper Zariski-closed `Z ⊂ X`, "depending only on `k, S, X, 𝔞, r, A, ε`", such that
  `h_K(P) + m(𝔞,P) − m(𝓘⁻(𝔞),P) ≤ ε h_A(P) + d(P) + O(1)`
  for all `P ∈ (X∖Z)(k̄)` with `[k(P):k] ≤ r`.
- **Conjecture 4.2.** Same data, with truncated counting functions:
  `N_S^{(1)}(𝔞,P) + d_k(P) ≥ h_K(P) + h_𝔞(P) − h_{𝓘⁻(𝔞)}(P) − ε h_A(P) − O(1)`
  for the same `P`.
  - Vojta adds: "It is not clear that the dependence of `Z` on … `r` … is necessary."
  - **Proposition 4.3** states that 4.2 is equivalent to its special case with `𝔞 = 𝒪(−D)`, `D` a reduced normal-crossings divisor. The case `D = 0` is Conjecture 2.3 of Vojta's *A more general abc conjecture* (1998).

### 1.2 Does the file use exactly this statement?

**Yes.**
- With the unit ideal `𝔞 = 𝒪_X`, the counting, proximity and ideal-height terms are `O(1)`, and the multiplier ideal is again the unit ideal. Both conjectures then reduce to
  `h_K(P) ≤ d_k(P) + ε h_A(P) + O(1)` for `[k(P):k] ≤ r`, off `Z`.
- This is the file's (1) with `r = 6`, `X` smooth projective and `A` ample (a special case of big).
- The exceptional set and the implied constant are fixed once `X, A, ε, r` and the base field are fixed, exactly as the file says.

**Normalization.** The note does not restate the definition of `d(P)` or `d_k(P)`. In Vojta's usual normalization relative to `k`, `d_k(P)=[k(P):k]^{-1}log|D_{k(P)}|−log|D_k|`, and heights are also relative to `k`. Dividing by `[k:Q]` then gives absolute heights and exactly the file's `d_F(q)=[F(q):Q]^{-1}log N_{F/Q}𝔡_{F(q)/F}`. In any other normalization the difference is a fixed factor and an additive constant depending only on `k`, which the argument absorbs.

**Robustness.** The deduction uses only that the discriminant enters **linearly**. Any fixed constant in front of `d_F(q)` would give the same conclusion with a different `C`.

**Citation.** The file cites "Conjecture 4.2 and Proposition 4.3":
- Conjecture 4.2 is the truncated-counting-function form. In the empty-boundary case it coincides with Conjecture 3.2, which is the plain form and the more direct citation.
- Proposition 4.3 is not needed when the ideal is trivial.

The citation is accurate, only roundabout (optional (d1)).

### 1.3 The exceptional set and the curve step

**How the file handles the exceptional set.** The exceptional set `Z ⊂ X`, `Supp D'` and the non-isomorphism locus of `π` together map onto finitely many curves and points of `S`.
- **Curves meeting `S°`.** Each has normalization of genus at least two. The file applies (1) again on each normalization `C̃₀`, over a fixed field of definition `F'`, with `A = K` and `ε = 1/2`. This gives `h_K ≤ 2d_{F'}(q) + O(1)` off a finite set.
- **Points at which the lift to `C̃₀` is not defined.** These are the singular points of `C₀` and the finite exceptional sets. They form a fixed finite set of points of `S(Q̄)`, so their heights are bounded once and for all.
- **Base field.** Enlarging `F` to `F'` keeps the degree at most six and the discriminant bound, by the tower formula.

The handling is complete.

**Is the curve step a known theorem?** No, and the file correctly treats it as conjectural ("we use (1) only in dimensions one and two").
- **Faltings's theorem** is finiteness over one fixed field. The fields `Q(θ)` vary with `d`, as the file's second known-loci bullet also says.
- **Vojta's 1992 theorem for curves** (*A generalization of theorems of Faltings and Thue–Siegel–Roth–Wirsing*) has, in Levin's restatement (arXiv:math/0601686, Theorem 1 and (6)), the **arithmetic discriminant** `d_a(P)` in place of `d(P)`.
  - The finite part of `d_a(P)` is the discriminant of the order that the model cuts out at `P`. It is at least the field discriminant, and its excess is controlled only through heights: Song–Tucker give `d_a(P) ≤ h_K(P)+(2ν+ε)h_A(P)+O(ν)`.
  - So it cannot give `h ≪ 1+log|d|`.

The curve step therefore needs the same conjecture in dimension one, as stated (optional (d2): say this in one clause).

## 2. §1: one surface for all six transversals (item 2)

**Untwisting.** `(x,y) ↦ (x/θ²,y/θ³)` with `θ⁶ = d`:
- takes `y² = x³+16d` to `Y² = X³+16`;
- takes `Σ_{i<j}y_iy_j = −16d` to `Σ_{i<j}Y_iY_j = −16`.

Both scalings are by `θ⁶ = d`, checked symbolically in `su_check.gp` §3. The same `θ` serves all nine marks, because `d` is common to the board. Hence all six transversal packets are `L`-points of the one surface `S`.

**Canonical heights.** Absolute canonical heights are invariant under an isomorphism over `Q̄`: the abscissae differ by the fixed factor `θ²`, which disappears in the limit `h(x(2ⁿP))/4ⁿ`.

**The chart `S°`.**
- The abscissa is `4u_ij/(s²θ²)` with `u_ij` a product of four positive roots, so it is nonzero.
- The marks of a rational board are affine.

**Discriminant of `L`.** The bound is correct and is exactly what the argument needs.
- `θ` is integral, and its minimal polynomial over `F` divides `t⁶−d` in `𝒪_F[t]`.
- Its discriminant divides `disc(t⁶−d) = 6⁶d⁵`. Over `Q` this is checked symbolically; the sign in the file's "(6⁶d⁵)" is immaterial because it is an ideal.
- For a subfield `K`, the tower formula gives `N𝔡_{K/F}^{[F(θ):K]} ≤ N𝔡_{F(θ)/F}`, so the normalized discriminant does not increase on subfields.
- Normalized by `[F(θ):Q] = e[F:Q]`, the quantity is at most `(6log6+5log|d|)/e`. The file's bound `6log6+5log|d|` therefore holds with room.
- `su_check.gp` §1 computes `log|D_K|/[K:Q]` for all 340 nontrivial subfields of `Q(d^{1/6})`, `|d| ≤ 60` sixth-power-free. All are at most `(6log6+5log|d|)/6`. Equality holds for some full sextic fields: for example `D = 2¹¹3⁶ = 6⁶·2⁵` for `Q(2^{1/6})`.

**Height on `S` against the height of the board.** (A) does not use this comparison. It compares mark heights with the class floor `M_d`, not with the board height. The comparison enters only (B), through the refereed `h ≤ 2log z + 0.635`.

**Geometry of `S`.** Every input is refereed, and I read the case analysis in [the packet referee's §§4–5](../nine-cell-index/REVIEW.md):
- `S` is an irreducible divisor of class `3L` with trivial stabilizer;
- its elliptic translates are exactly the 15 curves, all off `S°`.

The two deductions the file draws from this are correct:
- **Genus.** A genus-zero curve maps to an abelian variety only as a constant, and a genus-one curve only as an elliptic translate. So every curve meeting `S°` has normalization of genus at least two.
- **General type.** Vojta, *Integral points on subvarieties of semiabelian varieties II*, Theorem 5.16, read in the source: (b) `κ̄(X∖D)+dim B(X∖D)=dim X`; (c) `B=0` if and only if log general type. Here `B(Y)` is the identity component of the translation stabilizer. With `D = 0` this is the formula the file uses.

## 3. §2: from the conjecture to one box (item 3)

**Height step.** I re-derived it line by line:
1. `cA−π^*H` is ample for large `c`, so `h_{π^*H} ≤ c h_A + O(1)`.
2. Kodaira's lemma gives `mK_X ∼ A + D'` with `D'` effective, so `h_A ≤ m h_{K_X} + O(1)` off `Supp D'`.
3. (1) with `ε = 1/(2m)` gives `h_A ≤ 2m d_F(q) + O(1)` off `Z ∪ Supp D'`.
4. On the isomorphism locus the lift has residue field inside `F(θ)` and degree at most six.
5. Functoriality and `|h_H − ĥ_H| = O(1)` on the fixed `E₀³` give `Σ_i ĥ(P_i) ≤ C'(1+log|d|)`.
6. Every cell lies in some transversal.

Together with §1.3 this proves (2) on **every** packet of every admitted board, with one constant `C`.

**Is there a hidden uniformity?**
- **In `d`:** no. `d` enters only through the residue field, whose degree is at most six and whose normalized discriminant is `O(1+log|d|)`. The conjecture is uniform over all such points by its statement.
- **In the field:** no. The base field is fixed (`F`, then finitely many `F'`), and only the point's own field varies, which the conjecture allows.
- **In the rank:** no. The rank enters only through Theorem 1, where `r ≤ 8` is bounded.

**Box step.**
- **Floor.** The floor `M_d = max{0.074, log|d|/36 − 0.265}` is the refereed one on `E_d(Q)`, `d` sixth-power-free. It applies to every nonzero element of the mark lattice modulo torsion.
- **Comparison with `(1+log|d|)/200`.** `su_check.gp` §2 confirms `M_d ≥ (1+log|d|)/200`: the crossover is `x* = 12.204`, and the margin there is `0.008`.
- **Ratio.** It is at most `200C`, so Theorem 1 (refereed in [REVIEW.md](REVIEW.md)) gives a word of sup norm at most `⌊(200Cγ_r)^{r/2}⌋` at rank `1 ≤ r ≤ 8`. Rank 0 is covered by unit words.
- **Exactness.** Torsion divides 6, so `[6]Σλ_ijP_ij = O` holds exactly.
- **Properness.** Each `W_λ` is proper by the refereed generic independence.

**Where "dependent" enters.** Only here, as `r ≤ 8`. (2) itself holds for all boards; the file does not claim this extra consequence and need not.

**Empty, finite, or bounded off curves?** Empty. The two places where a weaker conclusion could have slipped in are both handled:
- the exceptional curves, by the curve case of (1);
- the leftover finite sets, by fixed heights.

There is no residual set of boards. The price is ineffectivity: `C` and therefore `B` are not computable from the argument. The file says so ("no numerical coefficient bound"; "neither computable equations … nor a decision on existence").

**Plausibility.** (2) predicts that each class `d` carries only boards with `ĥ ≤ C(1+log|d|)`, hence finitely many. This is consistent with Faltings's finiteness of `S°(L)` for each fixed `L`, which holds unconditionally because every abelian translate in `S` misses `S°`.

Along a hypothetical rational curve of boards, `ĥ(P(t))` and `log|d(t)|` both grow like a multiple of `h(t)`. (2) then asks that the sixth-power-free part of `D(t)` not collapse, which is an abc-type prediction. I see no conflict with anything refereed in this attack.

## 4. (B) (item 4)

The paragraph matches what earlier reports refereed:

| Point | Where it agrees |
|---|---|
| Union: words of sup norm at most `B_r = ⌊(339·65536·γ_r)^{r/2}⌋`, `1 ≤ r ≤ 8` | (C3) of `INSTANCES.md` at `η = 1/100`, `δ = 1/65536` |
| Constant `2^{780}Z^{1/100}` for every `Z ≥ 2` | Reproduced by exact computation in [REVIEW-EXTENSIONS](REVIEW-EXTENSIONS.md) (§2 and its table) |
| Positive chamber | Repair already in [REVIEW-INSTANCES](REVIEW-INSTANCES.md) |
| Every `η ≥ 1/100` | Trivial, since `Z^{1/100} ≤ Z^η` |
| "Smaller prescribed exponents also have explicit unions by Theorem 5a" | Correct |
| "Labelled" | Matches the four-point inverse, which recovers the ordered array |

The paragraph omits "positive" and "nine distinct" for the counted boards. These are implicit from the first paragraph; optional (d3).

## 5. §3 and the comparison with the pair surfaces (items 5 and C)

**Obstruction criterion.** It is correct.
- With generic marked rank eight, the generic relation module modulo torsion has rank one. Any word not proportional to the curve's own word is generically nontorsion, so it cuts the curve in finitely many points.
- A rational parametrization of projective degree `b` gives `≫ Z^{2/b}` parameters in a real interval, with bounded multiplicity. Each yields a dependent board outside the proposed union.
- Every finite box misses all but finitely many of infinitely many distinct primitive words, so no fixed union survives all `η`.
- The two limiting remarks are right:
  - a shared lower-rank locus does not by itself give escape;
  - an elliptic fibre alone gives only polylogarithmic growth, as in THEOREM.md §5.1.

**General type on the marked cover.** It is correct.
- Let `B` be the connected stabilizer of a subvariety `V ⊂ W` through a physical point `p`. Then `pr_T(p)+pr_T(B) ⊂ S` for each transversal `T`.
- A one-dimensional `pr_T(B)` would be an elliptic translate through `S°`, which is excluded.
- A two-dimensional `pr_T(B)` would force `S` to be a translate, contradicting its trivial stabilizer.
- The six transversals cover the nine coordinates, so `B = 0`, and Theorem 5.16(c) applies.
- The caveat that general type need not descend to the root fourfold is correct and necessary.

**Bombieri–Lang route.** It is a correct conditional implication.
- Non-density is applied per word with Noetherian recursion, the at most `|(C3)|` words are counted individually, and (C2) covers the rest.
- It is labelled conditional on weak Bombieri–Lang and an open geometric hypothesis.
- "No uniform Bombieri–Lang estimate across words" is right, because only finitely many words matter at each `η`.

**Necessary height growth.** Correct. It uses `N ≤ (γ_r H/M)^{r/2}`, `M ≥ M_d ≥ (1+log|d|)/200`, and a subsequence of fixed rank `1 ≤ r ≤ 8`.

**Why §5.1 does not contradict (A).** The mechanism on the pair surfaces is the following:
- After untwisting, a pair of marks is a point of the **abelian surface** `E₀²`. There is no packet equation.
- The graphs of `[m]` are elliptic curves in `E₀²`. Their quotients by the twisting automorphisms (`±1`, resp. `μ₃`) are rational curves of base degree at most `1+m²`.
- On them `ĥ([m]P) = m²ĥ(P)`, so the ratio of the larger height to the floor grows like `m²`. Vojta's inequality is empty on `E₀²`, because `K = 0` is not big.

On the cube fourfold:
- the untwisted packet lies on `S`, a divisor of general type in `E₀³`, whose only elliptic curves miss `S°`;
- the would-be analogues of the multiplication graphs are curves of genus at least two in `S`, all but finitely many of them outside the exceptional set of (1), so their points obey (2) uniformly;
- by the necessary-height-growth paragraph, an escaping family would force the ratio to infinity, which (2) forbids.

**The file's explanation.** It contains the second half: an obstruction must violate (2). The first half is only implicit, in §1's list of elliptic translates: that the pair surfaces escape because their ambient is abelian, and that `S` has no elliptic curve through `S°`. A reader comparing SUMMARY's "Limits" row, "in general the union must vary with `η`", with (A) needs that sentence (weak concern (c1); text in §6).

**"Open".** Defensible.
- An unconditional proof would need:
  - either (2), or any bound `ĥ ≪ 1+log|d|`, on dependent boards, which is effective Mordell-type information over varying sextic fields and not available even for curves;
  - or the open geometric hypothesis together with Bombieri–Lang.
- Uniform counting results do not bound heights. Rémond's bound, used in §3.2 of THEOREM.md, and the uniform Mordell–Lang count of Dimitrov–Gao–Habegger and Kühne both count points; neither gives a height bound.
- The file states precisely what is missing. I know of no published result that settles the question.

**Known-loci bullets.** Each statement matches its source:

| Bullet | Source checked | Agreement |
|---|---|---|
| Packet line and conic words | Lean file `EffectiveHeights/PacketRelations.lean` | `packet_line_relation` and `packet_conic_relation` exist; not re-run here |
| Physical span-two curves, degree | [exceptional REVIEW-PART4](../exceptional/REVIEW-PART4.md) | "every physical span-two curve … degree at least 27" |
| Genus at least two on the marked chart | Packet referee §5 | Matches |
| Index-six trimming | [exceptional REVIEW-PART3](../exceptional/REVIEW-PART3.md) | "every index-6 anomaly is a curve of span two or three" |
| Nine-line planes | [fibrations REVIEW-PART3](../fibrations/REVIEW-PART3.md), 1b | Matches |

The caveats attached to these bullets are also right:
- genus on the marked cover gives no Faltings bound across varying sextic fields;
- the index-six classification leaves ordinary one-word threefolds untreated.

## 6. Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None.

**(c) Weak concerns**

*(c1) The pair-surface contrast is only half stated.* Add after the necessary-height-growth paragraph:

> *Why the pair surfaces behave differently.* There an untwisted pair is a point of the abelian surface \(E_0^2\), where (1) is empty (\(K=0\) is not big), and the graphs of \([m]\) are elliptic curves whose quotients by the twisting automorphisms are rational curves with \(\widehat h([m]P)=m^2\widehat h(P)\). Here an untwisted packet lies on the general-type divisor \(S\), whose only elliptic curves miss \(S^\circ\); every curve of packets through \(S^\circ\) has genus at least two and, outside finitely many, obeys (2) uniformly.

*(c2) The status line in the file and the README row still say "awaiting independent review" / "not yet refereed".* Update them after this report.

**(d) Optional**

*(d1) Citation.* Cite Vojta's Conjecture 3.2 (the plain form), or "Conjectures 3.2 and 4.2, which coincide for the unit ideal". Proposition 4.3 is not needed when the boundary is empty.

*(d2) The curve step.* Add a clause saying it is not a known theorem:
- Faltings is for a fixed field;
- Vojta's 1992 theorem for curves has the arithmetic discriminant, whose excess over `d(P)` is controlled only through heights.

The current text is correct; this only pre-empts the question.

*(d3) Paragraph (B).* Write "primitive positive labelled board of nine distinct cubes", matching INSTANCES.

*(d4) Robustness.* Note that only a linear dependence on the discriminant is used, so any constant in front of `d_F(q)` gives the same conclusion.

*(d5) SUMMARY.* The nine-cube bullet ("A single union for all exponents is **open**") remains true unconditionally. A pointer to the conditional theorem would help: "conditionally on Vojta's conjecture, one union contains every dependent board ([SINGLE-UNION](SINGLE-UNION.md))".

## 7. What I did not check

- **Geometry of `S`.** I relied on the packet referee for irreducibility, the stabilizer and the classification of the 15 elliptic translates. I read their case analysis but did not recompute it. `su_check.gp` only confirms that the coordinate curves and the graphs satisfy the equation of `S` and its closure at infinity.
- **Inputs refereed elsewhere.** I did not re-derive:
  - the grid dictionary;
  - the nonvanishing of `D` through Fermat's exponent-three theorem;
  - generic independence of the nine marks;
  - the rational floor;
  - Theorem 1. I refereed it earlier in [REVIEW.md](REVIEW.md).
- **Vojta 1992.** I did not open it at the source. Its statement is taken from Levin's restatement (arXiv:math/0601686, Theorem 1 and (6)).
- **Vojta's 1987 and 1998 forms.** I did not open them. The deduction is insensitive to the constant in front of the discriminant.
- **Lean.** `PacketRelations.lean` was not re-run.
- **The other files of commit `362d595`.** I did not referee Programme A Part 3, the gap-index review or the fibrations parts.

## 8. Statements safe to put in the README

1. **Conditional.** Conditional on Vojta's height–discriminant conjecture for algebraic points of bounded degree (Vojta, arXiv:0709.3322, Conjectures 3.2/4.2 with trivial ideal: on a smooth projective variety, off a proper closed set depending on the degree bound, `h_K ≤ d + ε h_A + O(1)`), used in degree at most six on a smooth model of the packet surface `S ⊂ E₀³` and on the normalizations of finitely many curves of `S`: one finite union of proper cell-relation loci contains **every** dependent primitive board of nine distinct positive cubes. The dependent complement is empty at every height, so the same union serves every exponent `η > 0`. The argument gives neither the coefficient bound nor the equations of the union. *Conditional; deduction refereed (no defect).*
2. **Refereed.** One explicit union, all nine-cell words in the boxes `⌊(339·65536·γ_r)^{r/2}⌋`, `1 ≤ r ≤ 8`, serves every `η ≥ 1/100`, with at most `2^780·Z^{1/100}` primitive positive dependent boards outside it for every largest-root cutoff `Z ≥ 2`. *Refereed (constants reproduced by exact computation).*
3. **Refereed.** Every positive-dimensional subvariety of the nine-mark image in `E₀⁹` through a physical point is of general type, from the packet surface's trivial stabilizer, the absence of elliptic curves through `S°`, and Ueno's stabilizer theorem in Vojta's form. Whether this descends to the root fourfold is open. *Refereed.*
4. **Refereed.** A fixed union fails for some `η > 0` if infinitely many rational curves on the root fourfold carry pairwise distinct primitive kernel words, have generic marked rank eight, and reach the positive distinct chart along a real interval. Any dependent board missed by every fixed box forces `max ĥ/(1+log|d|) → ∞`. *Refereed.*
5. **Why the pair surfaces differ.** On the pair surfaces the untwisted marks live on an abelian surface whose multiplication graphs are elliptic, so the union must vary with `η`. On the cube fourfold the untwisted packets live on a surface of general type with no elliptic curve through the physical chart. This is why the two results do not conflict. *Refereed (explanation; the cube side is conditional on the conjecture above).*
6. **Open.** Whether one union serves arbitrarily small `η` unconditionally is open. It would follow from the height inequality `ĥ ≪ 1+log|d|` on dependent boards alone, or from weak Bombieri–Lang together with general type of the relation loci on the root fourfold. *Open.*

**Suggested status cell for the README row.** "The conditional deduction is refereed (no defect; Vojta's conjecture checked at the source and used exactly as stated, including on the exceptional curves, where it is again needed in dimension one); the unconditional statement is refereed."

## Reproduction

`nice -n 19 gp -q -s 64M su_check.gp` (PARI/GP 2.17), about one second. It checks:
- the discriminant of `t⁶−d` and the normalized-discriminant bound on all subfields of `Q(d^{1/6})`, `|d| ≤ 60`;
- the floor comparison;
- the untwisting identities;
- the 15 curves against the equation of `S`.

The output is [`su_check.out`](su_check.out) and ends with `PASS`.
