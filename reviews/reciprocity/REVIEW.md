# Referee report: tropical and reciprocity tracks (exotic)

Reports refereed: [`exotic/tropical/REPORT.md`](../../exotic/tropical/REPORT.md) and
[`exotic/reciprocity/REPORT.md`](../../exotic/reciprocity/REPORT.md), with their scripts.
Background used: [`classical/gram-spec/SPEC.md`](../../classical/gram-spec/SPEC.md),
[`reviews/sameaxis/REVIEW.md`](../sameaxis/REVIEW.md).

## Outcome

**No clear defects found.** Every proof I checked is complete or needs only a wording repair.
All published numbers reproduce exactly. My own code reproduces the 20 / 61 / 45 example, the
p = 19 minor and the discriminant atlas on real grids. It decides phases from the group law
(contacts of `Z_i ± [ζ]Z_j`), not from the reports' arm-product congruence.

Both reports are honest about their negative conclusions. Each one says "this calculation gives
no constraint", not "no constraint exists". The excluded class is narrower than the phrase "this
direction is closed" suggests. §5 states exactly what is excluded. In short:

- **Excluded:**
  - every constraint built from cubic Hilbert symbols with *rational* arguments;
  - every local identification of the phase type through a *fixed finite family* of cubic
    Hilbert symbols of rational functions on the root variety over `Q(ω)`;
  - on Eisenstein grids, every mod-2 or mod-3 law for the per-place phase count that depends only
    on data unchanged by rephasing a root.
- **Not excluded:** any law for **positive rational** grids, root numbers, Selmer parities,
  full 3-descent images of individual marks, and symbols of functions on covers of the root
  variety.

## 1. Reproduction

All commands were run from the repository root with `nice -n 19` and PARI/GP 2.17.

| Item | Report claim | Rerun |
|---|---|---|
| Tropical `check.py` (default) | 10,385 line/prime records; 16 prescribed profiles; 2,214 + 8,856 full-grid place checks | identical |
| Tropical `check.py --grids` on the 227-grid archive | 1,958 grid/prime records; 9 double-active positions; 105 ω-incidences; 55 odd grids | identical (archive converted to JSON by me) |
| Reciprocity `check.py --grids` (227 grids) | 231 audits, 3,726 reciprocity products, 1,524 nonzero active-only sums, 18,099 off-support and 630 wild nontrivial factors, 6 axis and 2 transversal arc primes, unit-chart census 0/0/0/0/432/1,008/31,104 (+576 smooth zero-D), atlas 1,919 records (824 with V > m) | identical |
| `fan.py --prime 31 --generic-certificate` | cones 1, 201, 1,865, 4,245, 2,700; 11,184 regions, 1,710 liftable; contents {3, 4} | identical. The regenerated atlas is byte-identical to `fan-31.jsonl`, and the records at p = 5, 7, 37 equal those at p = 31 |

## 2. Independent checks (scripts in this folder)

- **`indep.gp`.**
  - *Example.* Builds the conic-family grid at `t = 2` from its roots. It recomputes `D` from the
    elementary symmetric functions and checks it against the Heron form. It builds the nine marks
    and checks that they lie on `E_D`.
  - *Phase decision.* For every pair it adds `Z_i + s[ζ]Z_j` with a hand-written chord formula
    (`s = −1` on an axis, `+1` on a transversal). At every place of `K = Q(ω)` above `p ≥ 5`
    dividing `D` or a denominator, it reads the three contacts. A place-pair is active when the
    contacts are not all equal. The preferred phase is the unique argmax.
  - *Result.* 84 active incidences. Nontrivial-phase counts for the base grid and for each root
    times ω: `[20, 61, 59, 59, 49, 49, 45, 50, 44, 48]`. This is exactly the vector of the
    reciprocity script. Base 20; `C_00` gives 61; `C_12` gives 45. Parities (0, 1, 1); residues
    mod 3 (2, 1, 0). The cube values are unchanged in every rephasing.
  - *p = 19 packets.* For `(20,1,19)` the local matrix `H_19` (CM-contrast splitting, as in
    SPEC `H`) is `[[0,1/3,0],[1/3,0,0],[0,0,1/3]]`. Its upper-left minor is `−1/9`, at both places
    above 19. Cubic characters at 19 are trivial for both `a = 20` and `a = 7`. The local
    coefficients are `2/3` and `−1/3`, as claimed. Extra: the type-ω packet `(7,1,19)` also has a
    negative minor (`−1/36`). The naive splitting `ĥ(P+Q)−ĥ(P)−ĥ(Q)` gives `−4/9`.
- **`atlas_check.py`.**
  - *Method.* Reads the published `fan-31.jsonl` directly and does not import `fan.py`. For every
    archived grid and every prime `p ≥ 5` dividing `D`, any of the 15 potential differences, or
    the control set, it:
    - finds the chain record from the pairwise valuation ranks;
    - expands the discriminant quartic in gap coordinates with its own code and checks that it
      evaluates to `D`;
    - computes `m` and the minimizing monomials;
    - checks `V ≥ m`, and that `V > m` holds exactly when the initial form vanishes at the actual
      residues;
    - checks that the matching atlas region is unique and is flagged liftable whenever `V > m`.
  - *Result.* 7,035 records, 824 with `V > m`, all flagged; 316 distinct regions met; no failure.
    This is a wider prime set than the report's 1,919 records, with the same 824.
- **`small_checks.py`.**
  - *Chain counts.* Chains of the partition lattice Π₆: `1, 201, 1865, 4245, 2700`. This is
    independent confirmation of the cone counts.
  - *Block rule.* Exhaustive check of the two-diagonal rule (tropical §2) and its phase statement
    over `F_p`, p = 5, 7, 13, 19: all residue grids with nonzero exterior and all exterior root
    choices. No counterexample.
- **`rootno.gp`.** Along the CRT packet construction with support {7, 13} and each fixed type
  profile, the root number of `E_D` takes both signs within the profiles (1, ω) and (ω, ω).
  Numerical; a data point for the sibling root-number track (§6).

## 3. Tropical report, claim by claim

**1a. Prime-by-prime cancellation.** The statement is precise and the proof complete. Conjugation
fixes rational arguments and inverts `μ₃`. Split primes therefore give inverse pairs, and a fixed
place gives a symbol equal to its own inverse, hence 1. This holds at 3 too. Verdict: **correct.**

**1b. p ≡ 1 mod 9.** For `r ≡ ζ ∈ μ₃` one has `χ(r) = ζ^{(p−1)/3}`. This is 1 for all `ζ` when
`9 | p−1`, and it separates `ζ = 1` from `ζ ≠ 1` when `p ≡ 4, 7 mod 9`. The witness pair
`(20,1,19)`, `(7,1,19)` is checked independently. Verdict: **correct.**

**1c. CRT/Dirichlet profiles.** I checked the construction line by line.
- At `p ∈ S`, `v_p(D) = 2`, because `v_p(a³−1) = 1` and `v_p(c) = 1`. This gives depths
  `(0,0,1/3)`.
- At the prime `a`, `D ≡ (c³−1)² ≢ 0`, because `a > c³+1`.
- At every other prime, including 2 and 3, all coefficients are units and the depths agree.
- The constant-row grid realizes the packet on all six transversals. Its six opposite triples
  are `abc·(a,b,c)` up to order.

Verdict: **correct**, with one scope note (weak concern C1).

**1d. Exact integer factors `G₁, G_ω`.** The three cases `2m <, >, = 3γ` and the primitivity
case are complete, and the script checks `6μ = 2v(G₁) − v(G_ω)` on 10,385 records. Verdict:
**correct.**

**1e. Two diagonals of a block.** The "if and only if" is complete: two zeros share a line, then
additivity, then `X³ = Y³` and `Z³ = W³`, so the block vanishes. The phase rule follows from the
products `ηθ`, `η/θ`, and I enumerated all cases. Exhaustive residue checks at four primes agree.
The p = 19 local example uses a grid with repeated cells and phases that need not be rational,
and the report says so. Verdict: **correct.**

**1f. Tropical description.**
- The packet equation, the recovery of every torus point, and the reduction to the condition
  "minimum of `v(4)` and the three quadratic monomials attained twice" are correct. The linear
  monomials are midpoints with coefficient `2`.
- The packet image is the pull-back of the shifted tropical hyperplane `min(v(4), y₁, y₂, y₃)`
  under the invertible linear map `y_c = Σw − 2w_c`.
- The sentence "either the two largest tie or …" is only a *necessary* condition; see gap B1.
- The clipping conclusion (branches `(k,k,k+x)`) is still right.
- The grid fan statements are standard and correctly argued: Bergman fan of `K₃,₃`, or of `K₆`
  with the same-part gaps; image under `A_arm`; eigenvalues 4, 1, −2; `(A_arm+I)/2` inverse
  modulo constants. The script checks the inverse and the 4- and 6-cycle conditions on 1,958
  grid/prime records.

Verdict: **correct after the wording repair B1.**

**1g. Reduction tree at p ≥ 5.** The contact/tree identification is correct: good model after
adjoining a sixth root of `16D`, with `t = X³`. The signed CM contrast
`(s/3)(2d₁ − d_ω − d_{ω²})` follows from polarization, with sign `−` on axes and `+` on
transversals. The transversal case analysis (`V <, =, > 3γ`) is complete. I re-derived the
residue `−b r²/3`. For axes the report invokes the same-axis formula, which is refereed in
`reviews/sameaxis/`. Exact numerical agreement holds on 2,214 diagonal and 8,856 off-diagonal
place comparisons for one full grid over a cubic field. Verdict: **correct**, at the level
"written proof plus refereed same-axis input".

**1h. p = 19 minor.** The value `−1/9` is confirmed independently. A graph Laplacian and its
pseudo-inverse are both positive semidefinite, so a negative principal minor excludes literal
equality. Verdict: **correct as worded**, with a scope remark (weak concern C2).

## 4. Reciprocity report, claim by claim

**2a. No universal parity / mod-3 law on Eisenstein grids.** The 20 / 61 / 45 example is
reproduced exactly by independent group-law code. Rephasing one root multiplies the marks on its
arms by `[ω]`. This leaves `D`, `E_D`, the cube values and the `Z[ω]`-span unchanged. Verdict:
**correct**, for the count *over places of K* on *Eisenstein* grids. See gap B2: over Q this
count is automatically even.

**2b. Local obstruction (no-go for fixed symbol families).** The statement is precise:
- the family `f_ν, g_ν ∈ K(W)^×` is fixed first;
- infinitely many split primes, which may be taken ≡ 1 mod 9, are then produced;
- at each such prime there are two integral local full grids with the same cube values, all the
  symbols trivial, and different types on an active edge.

I checked the proof.
- **Charts.** Both are smooth charts of the root cover. The axis chart has `D = 4352` and all
  roots `±1, ±2`, so the selected pair has `U`-ratio 1 at `T = 0`. In the transversal chart the
  opposite triple is `(6, 6, 0)`.
- **Leading terms.** On a weighted arc, every nonzero function has a nonzero leading term
  `cT^m`. A nonzero weighted-homogeneous initial part cannot vanish identically at `(1, s)`.
- **Specialization.** At `T = p³` every function has valuation in `3Z`, with unit leading
  coefficient at almost all split primes. The tame symbols at a place above `p ≥ 5` are
  therefore trivial.
- **Infinitely many primes.** Chebotarev applies in a field containing the constants and `μ₉`.

Verdict: **correct.** One phrase needs tightening: "flip the selected type by a suitable arm
root". A single multiplication by ω changes type 1 to ω. From type ω one may need ω or ω², so
choose the power. The proof is otherwise complete.

**2c. Correction terms off the support and at 3.**
- The tame formula is standard.
- The wild pairing matrix `B` over `Q₃(ω)` is antisymmetric with zero diagonal, as required by
  `(a,a) = (a,−1) = 1`.
- The cube-class coordinates are right: `U₄ = U₂³` because `e/(p−1) = 1`, and there are 54 unit
  classes mod 9.
- The basis values come from global reciprocity with tame terms at 2 and 7.
- The projection formula handles the cubic-field controls.

This is strong evidence: 3,726 independent reciprocity sums close to zero, and the tame parts are
computed without the wild table. The conclusion, that the product formula relates symbols
including off-support terms and not types, is correct. In 1,524 cases the active-only sum is
nonzero. Verdict: **correct, at the level of a computation with exact global checks.**

**2d. `12H_𝔭` integral and phase-blind mod 3.**
- *Transversal:* the scaled entries are `2(6x)` and `−6x`, and they differ by `3·6x`.
- *Axis:* the scaled entries are `−4b` and `2b`, and they differ by `3·2b`. Here
  `2b = 2v(G) − 3r` is an integer.
- *Diagonal:* `12e = 2(V−3r)⁺`, which carries no phase.

The report itself says that the real regulator does not follow. Verdict: **correct, and
deliberately weak.**

**2e. Atlas (12,894 strata: 11,184 regions at `V = m`, 1,710 also admitting every `V > m`).**
- The counts reproduce, and the cone counts agree with my enumeration of chains in Π₆.
- The lifting test is correct over `Q̄_p`. If the initial form is a unit in the localization by
  the interval forms, it has no zero on the allowed residue set. Otherwise it has an irreducible
  factor that is not an interval form, so it vanishes at an allowed point.
- From such a point, a generic line plus the one-variable Newton polygon gives every rational
  `V > m`.
- The characteristic-independence argument (contents 3 and 4 only) holds, and the regenerated
  atlas is identical at 5, 7, 31 and 37.
- On real grids the atlas passed 7,035 independent checks.
- The arithmetic gate over `K_𝔭` is correct as stated: valuations below `N` are determined mod
  `π^N`, and Hensel applies to cube roots at `p ≥ 5`. It was only run on the all-unit chart, and
  the report says the arithmetic census is not computed.

Verdict: **correct**, with wording note D1.

## 5. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

- **B1 (tropical §3).** "Sorting the `w_i`, either the two largest tie or the unique largest
  satisfies `w₃ = w₁+w₂−v(4)`" is presented right after "the exact tropical condition", but it
  is only necessary. In the tie case one also needs `w₁ ≤ v(4)`; for example
  `w = (v(4)+1, v(4)+5, v(4)+5)` has a unique minimum `v(4)`.
  - *Repair:* "the tropical locus is
    `{w₂ = w₃, w₁ ≤ v(4)} ∪ {w₃ = w₁ + w₂ − v(4) ≥ w₂}` after sorting."
  - The clipping conclusion is unaffected. The extra condition holds automatically for the
    lifts `w = −6e`, and the second branch has all depths 0.
- **B2 (reciprocity §3).** State explicitly what the counts count.
  - The counts are per place of `K`. For a grid with rational roots the two places above a split
    prime carry the same type, because conjugation fixes `U_i, U_j` and sends `ω^k` to `ω^{−k}`.
    At an inert prime only type 1 occurs, since `U_i/U_j ∈ F_p^×` contains no nontrivial cube
    root of unity.
  - So on rational grids the `K`-place count is automatically twice the count of rational
    primes, hence even. Any parity question over Q concerns the rational-prime count, which the
    Eisenstein example does not touch.
  - The report's sentence "they provide no counterexample over the positive rational locus" is
    right. Adding this explanation prevents misreading.
- **B3 (reciprocity §1).** "Replacing a suitable arm root by its multiple by ω": write "by ω or
  ω², as needed", or start from type 1 as both charts do.

### (c) Weak concerns

- **C1 (tropical §1, scope of the CRT result).** It excludes a parity or type law for a *single
  packet* that depends only on support and excess weights. The full-grid version needs a
  constant-row grid: `P₀ = P₁ = P₂`, all same-part gaps zero. That grid lies outside the SPEC
  bundle, and all axis data there are degenerate. It says nothing about distinct grids, and the
  report's own wording ("when repeated cells are allowed") already limits it. Downstream users
  should not cite it as a statement about squares.
- **C2 (tropical §4, scope of the minor).** The "local Gram matrix" depends on how the global
  pairing is split into local terms.
  - The minor is negative for both natural splittings: `−1/9` for the CM contrast used in SPEC
    and `−4/9` for the naive one. It is also negative for a type-ω packet (`−1/36`).
  - This excludes reading `H_p` as a positive semidefinite matrix: a Laplacian, its Green
    operator, or a Gram matrix of vectors.
  - It does *not* exclude a Green-function description in the sense of §4 itself. There the
    entries are signed CM contrasts of path lengths in the reduction tree, which is in fact
    established.
- **C3 (reciprocity §1, scope of the no-go).** The family must be fixed in `K(W)`. The
  following are not covered:
  - symbols whose arguments depend on `p`;
  - higher power-residue symbols, for example 9th powers, which do see `μ₃` at `p ≡ 1 mod 9`;
  - archimedean data;
  - functions on finite covers of `W`, such as `y − 4√D` on the double cover (the λ-descent map)
    or Kummer classes in the hole's cubic field.

  The same `T = p^{3k}` argument very likely extends to any fixed cover after enlarging the
  specialization exponent and the splitting field, but the report does not prove this. The
  tropical report's "next calculation 1" (Eisenstein factors `a − ωb`) *is* inside `K(W)`, so
  the no-go already covers it as a local identification.

### (d) Optional remarks

- **D1 (atlas wording).** Write "11,184 regions; each attains `V = m`, and 1,710 of them also
  attain every `V > m` (12,894 strata in total)". The current wording reads as if the two sets
  were disjoint.
- **D2.** The structural reason behind 1b and part of 2b deserves one sentence. At a place with
  `N𝔭 ≡ 1 mod 9`, `μ₃` lies in the cubes of the residue field. Every invariant factoring through
  residue units modulo cubes is therefore blind to multiplication by ω.
- **D3.** The rephasing-invariance argument in 2a covers more than the report says. Because
  `[ω]Z − Z = −λZ`, the image of each mark in `E(K)/λE(K)` is unchanged by rephasing, and so is
  its λ-descent image. In coordinates, `y` is fixed by `[ω]`, so `y − 4√D` is unchanged.

## 6. What is excluded, and what is not

Excluded (proved; for the eighth item, proved on an example):

1. Every global constraint obtained by summing cubic Hilbert symbols `(r,s)` with `r, s ∈ Q^×`
   over the places of `Q(ω)`, including every pair of rational grid functions. These cancel at
   each rational prime separately.
2. Every rule that reads the type at a place from the ordinary cubic residue character of
   rational data. It is blind at every prime `≡ 1 mod 9`.
3. A law for one rational packet that depends only on the support and the excess weights. Every
   admissible type assignment occurs.
4. Every rule "type at 𝔭 = Φ(values at 𝔭 of a fixed finite family of cubic Hilbert symbols of
   functions in `K(W)`)", even if allowed to fail at finitely many primes. It fails at
   infinitely many split primes. Hence every reciprocity argument that needs such a local
   identification fails.
5. Reading `12H_𝔭 mod 3`, or any of its minors, as phase information.
6. On Eisenstein full grids: every congruence mod 2 or mod 3 for the per-place count of
   nontrivial phases whose right-hand side is invariant under rephasing roots. Such invariants
   include:
   - the cube values, `D` and `E_D`;
   - the root number and the Selmer, Sha and Tamagawa data of `E_D` over Q or `K`;
   - the `Z[ω]`-span, its rank and its regulator;
   - by D3, the λ-descent images of the individual marks.
7. Interpretation of the local Gram matrix as a positive semidefinite (Laplacian, Green-operator
   or Gram) matrix.
8. Numerical only: the type profile of a single packet does not determine the root number of
   `E_D` (`rootno.gp`).

Not excluded:

- Any parity or congruence law for **positive distinct rational** grids, counted over rational
  primes. The rephasings leave the rational locus, and the CRT realizations are single packets or
  degenerate grids.
- Root-number or Selmer-parity laws for rational grids. The sibling track is untouched by these
  reports, except that by item 6 any such law must use rationality. On Eisenstein grids it is
  false.
- Laws using full 3-descent (`E(K)/3E(K)`) images of individual marks, real Gram entries of
  specific generators, or Cassels–Tate pairings between specific classes. None of these is
  rephasing-invariant.
- Symbols on covers of `W` or with `p`-dependent arguments (C3).

## 7. Verdicts and safe statements

| Claim | Verdict | Level |
|---|---|---|
| Tropical 1a, 1b, 1d, 1e | Correct | Refereed (written proof) + numerical |
| Tropical 1c | Correct; single-packet scope (C1) | Refereed |
| Tropical 1f | Correct after B1 | Refereed |
| Tropical 1g | Correct; axis case uses the refereed same-axis formula | Refereed + numerical (one full grid) |
| Tropical 1h | Correct as worded; scope C2 | Refereed + independently recomputed |
| Reciprocity 2a | Correct for K-place counts on Eisenstein grids; add B2 | Numerical, independently recomputed |
| Reciprocity 2b | Correct; B3 wording | Refereed |
| Reciprocity 2c | Correct | Computation with exact global checks |
| Reciprocity 2d | Correct (and weak by design) | Refereed |
| Reciprocity 2e | Correct; D1 wording | Refereed + numerical (atlas, 7,035 real records) |

Safe to use verbatim (with the repairs above):

- S1. For `r, s ∈ Q^×` and every rational prime `p`, `∏_{𝔭|p} (r,s)_{𝔭,3} = 1` in `Q(ω)`.
- S2. At `p ≡ 1 mod 9` the cubic residue character of a rational unit ratio is trivial on
  `μ₃`; at `p ≡ 4, 7 mod 9` it separates type 1 from type ω.
- S3. For every finite set `S` of primes `≥ 5` and every admissible type assignment, there is a
  primitive positive rational packet whose finite excess primes are exactly `S`, all at one mark,
  with `x_p = 1/3`. For a primitive line the `p ≥ 5` main term of twice the pairing is
  `(1/6) log(G₁²/G_ω)`.
- S4. Two-diagonal rule (tropical §2) as stated, for `p ≥ 5`, integral roots, unit exterior and
  `D ≠ 0`.
- S5. At `p ≥ 5`, twice the local Gram entry is `(s/3)(2d₁ − d_ω − d_{ω²})` with tree contacts
  `d_ζ`, and it agrees with the SPEC transversal and same-axis main terms. The local matrix
  `H_19` of the packet `(20,1,19)` has a principal minor `−1/9`. Hence `H_p` is not positive
  semidefinite in general, so it is not a Laplacian or Green operator.
- S6. Fixed finite families of cubic Hilbert symbols of functions in `Q(ω)(W)` cannot determine
  the type at all but finitely many primes (reciprocity §1).
- S7. On Eisenstein full grids with fixed cube values and a fixed `Z[ω]`-span, the per-place
  count of nontrivial phases is not constant mod 2 or mod 3 (20 / 61 / 45 at `t = 2`). On
  rational grids that count is twice the rational-prime count.
- S8. `12H_𝔭` is integral at good places, and its reduction mod 3 is independent of the phases.
- S9. The geometric discriminant atlas: 9,012 chain cones and 11,184 regions, of which 1,710
  admit every `V > m`. It is the same for every residue characteristic `p ≥ 5`.

## 8. Files and reproduction

| File | Purpose |
|---|---|
| `indep.gp` | Group-law phase counts (20 / 61 / 45 and all nine rephasings); p = 19 local matrices |
| `atlas_check.py` | Atlas file versus 7,035 archive prime records (own quartic expansion) |
| `small_checks.py` | Chain counts of Π₆; exhaustive block rule over `F_p`, p = 5, 7, 13, 19 |
| `rootno.gp` | Root numbers along the CRT packet family |
| `grids.json` | The 227 archived grids as `M` matrices, input for the reports' `--grids` option |

~~~sh
nice -n 19 gp -q reviews/reciprocity/indep.gp < /dev/null
nice -n 19 python3 -B reviews/reciprocity/atlas_check.py --gp gp
nice -n 19 python3 -B reviews/reciprocity/small_checks.py
nice -n 19 gp -q reviews/reciprocity/rootno.gp < /dev/null
nice -n 19 python3 -B exotic/tropical/check.py --gp gp --grids reviews/reciprocity/grids.json
nice -n 19 python3 -B exotic/reciprocity/check.py --gp gp --grids reviews/reciprocity/grids.json
nice -n 19 python3 -B exotic/reciprocity/fan.py --prime 31 --generic-certificate
~~~

Total run time is under one minute.
