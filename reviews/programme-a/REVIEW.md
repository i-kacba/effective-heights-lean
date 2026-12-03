# Referee report on Programme A (relation loci on the cube fourfold)

Under review: [`barrier/programme-a/REPORT.md`](../../barrier/programme-a/REPORT.md), its
`Identities.lean`, scripts (`ranks.gp`, `packet_samples.gp`, `packet_signs.gp`, `cross_points.py`,
`modular_witness.py`, `scan.py`, `intersection.py`) and data tables. The referee is a different agent
from the author. Every check below was rerun here; the scripts in this folder are independent
implementations, not edits of the author's. The full log is [`checks.out`](checks.out).

## Outcome

- **Claims 1, 2, 3, 5 and 6 are correct as stated** in the report, at the levels it gives. The
  genus 82, the genus 4, the mod-23 witness and all 633 rank certificates were recomputed by
  methods that differ from the author's. Every author script reproduces its committed output byte for
  byte.
- **Claim 4 has one clear defect**: an index slip in the rank-five lattice. As printed, `R_5` cuts out
  a zero-dimensional locus. With `e_{2j} − e_{0,j+1}` in place of `e_{2j} − e_{0,j+2}`, the stated
  three repeated-value surfaces are correct.
- **Claim 7 (the Faltings condition for a fixed `R`) is correctly stated** in the report. The
  README's shorthand "finiteness for fixed `R` by Faltings" says more than that.
- Two tooling findings for the planned elimination jobs: `intersection.py` takes `sat(...)[1]`, which in
  current Singular is the first generator, not the saturated ideal; and the rank-three conic locus
  contains a rational curve of repeated-value grids.

| Claim | Verdict | Level after this review |
|---|---|---|
| 1. Frozen cross: genus 82 on the original variety; lattice = frozen lattice; rank ≤ 3 at physical rational seeds | Correct. The rank ≤ 3 step depends on prior results | Refereed (genus, lattice); conditional on Prior (rank ≤ 3) |
| 2. Six packet families: irreducible threefolds, generic rank 8, parallel/perpendicular packets, signs | Correct. Wording remark B2 | Refereed |
| 3. Three mixed conics: a curve with nine distinct cells and `D ≠ 0` in characteristic zero | Correct | Refereed (existence only) |
| 4. Sample rank-five lattice: three surface components with repeated values | **Defect A1** (index). Correct after the repair | Refereed for the repaired `R_5` |
| 5. Rank 9 over the real cubic field for 227 grids / 633 records | Correct | Exact, replayed independently |
| 6. `Identities.lean` | 12 small statements, no `sorry`, axioms ⊆ {`propext`, `Quot.sound`} | Lean (for exactly those statements) |
| 7. Exact Faltings condition for fixed `R`, open points | Correct as stated | Refereed |

## (a) Clear defects

**A1. The rank-five sample lattice has the wrong index (§4, "precise boundary example").** The report
defines `R_3 = ⟨e_{0j} − e_{1,j+1}⟩` and `R_5 = R_3 + ⟨e_{2j} − e_{0,j+2} : j = 0,1⟩`. It then says
that the column products "force `w_{2j} = w_{0,j+2}`" and that `Z_{2j} = [ρ_j]Z_{0,j+2}`. This
is wrong. Put row 0 of the Cayley matrix equal to `(u_0, u_1, u_2)` with `∏u_j = 1`. The relations
`Z_{0j} = Z_{1,j+1}` give row 1 `= (u_2, u_0, u_1)`, and unit column products then force row
2 `= (u_1, u_2, u_0)`. That is `w_{2j} = w_{0,j+1}`, not `w_{0,j+2}`.

- *Counterexample, exact.* On the cyclic Latin grid `g_rc = s_{c−r}` with `s = (2,3,7)`, which is the
  report's own "all phases one" component, the marks depend only on `c − r`. Hence
  `Z_{2j} = Z_{0,j+1}` holds for all `j`, while `Z_{20} ≠ Z_{02}` and `Z_{21} ≠ Z_{00}`
  (`latin_check.py`).
- *What the printed `R_5` actually gives.* Its two extra relations force `u_0 = u_1 = u_2`, hence
  `u_j ∈ μ_3`. The value `u = 1` is the origin and is excluded. So the printed `R_5` locus lies over
  finitely many Cayley points and is zero-dimensional (or empty), not three surfaces.
- *Repair.* Replace `j+2` by `j+1` in the definition of `R_5`, in "`w_{2j} = w_{0,j+2}`" and in
  "`Z_{2j} = [ρ_j]Z_{0,j+2}`". Equivalently, reverse the shift in `R_3`. Everything else in that
  paragraph is then correct (checked below, claim 4). Saturation is unaffected: the bases are still
  differences along a forest.

## (b) Fixable gaps and their repairs

**B1. `intersection.py` emits `ideal J=sat(G,ideal(nonzero))[1];`.** In Singular ≥ 4.3 `sat` returns
the saturated ideal, not the old list `[ideal, exponent]`. Verified here with Singular 4.4.1:
`typeof(sat(...))` is `ideal`. The emitted script would therefore keep only the first generator, and
it would print a meaningless "dimension on the chart". This is latent: the author's pilot stopped at
the first `std`. Repair: use `ideal J = sat(G, ideal(nonzero));`, or the version-robust `def`/`typeof`
pattern in [`pair_curve.sing`](pair_curve.sing).

**B2. Scope of "one coordinate constant, the other two on a genus-4 curve" (claim 2).** This holds on
each fixed-shape fibre (a surface). The report's §2 places it there correctly. On the threefold
`π^{-1}(B)`, the fixed-slot coordinate of a perpendicular packet moves along `B`, and the
perpendicular packets have generic rank 3, as the report states. Summaries of claim 2 should say "on
each fixed-shape fibre".

**B3. Prior inputs must stay visible.** Three conclusions rest on results of the same owner's earlier
attack that have not been re-refereed here:

- the rank ≤ 3 bound for the cross lattice at physical rational seeds uses "at least five scalene
  packets", "every positive scalene packet has rank ≥ 2", and non-torsion of all marks via the earlier
  packet-sum theorem;
- the bound "dimension ≤ 1 for `k ≥ 5`" uses the Heron pair-map surface exclusion;
- the packet no-elliptic-translate theorem is also used.

The report says this in prose. The status table and any public summary should label these statements
"conditional on Prior".

## (c) Weak concerns

**C1. README wording.** "Programme A: fix a saturated lattice `R` … (finiteness for fixed `R` by
Faltings)" says more than the report does. The report's §4 states it correctly. Faltings covers
zero-dimensional pieces, curve components of geometric genus ≥ 2 on the original variety, and (trivially)
curves not defined over `Q`. Genus-0 and genus-1 `Q`-curves and all components of dimension ≥ 2
(possible for `k ≤ 4`) are outside it.

**C2. What Lean does not cover.** `Identities.lean` is accurate but small (claim 6). The valuation
vectors behind `cross_characters` and the Jacobian entries behind `modular_minor` are not in Lean; only
the final 𝔽₃ linear algebra and the 3×3 determinant arithmetic are. The report's wording ("kernel-checks
… the rank-four valuation test") is fair, but Lean should not be cited for more than the arithmetic.

**C3. Real points of the claim-3 curve: a numerical probe, not evidence of absence.** The probe
(`real_search.py`) ran 3,000 Gauss–Newton starts in the additive parameters. Every real positive
solution it found lies on `x_1 = x_2 = 0`, which is the repeated-value curve of D2 below. With that
plane deflated, 20,000 starts found no real positive solution. This settles nothing: the question
stays open, as the report says.

## (d) Optional remarks

**D1. The cross-lattice statement does not need the prior off-axis inequality.** On the original
model, the four moving normalised abscissae are monomials in the cube roots `(ℓ, v, w, u)` of
`(L, j, h, z)`. Their exponent matrix `[[0,−1,−1,1],[0,−1,1,1],[0,1,−1,1],[−2,1,1,1]]` has
determinant `−8 ≢ 0 (mod 3)`. The five frozen normalised abscissae are constants, and all normalised
ordinates lie in `k(j)`, because `D = ℓ⁶D_0` and `ℓ³ = L` (`cross_check.py (a), (c)`). So for each
moving mark there is a deck transformation acting as `[ω]` on that mark alone. This holds under the
same hypotheses as the genus computation: nine distinct cells, `a_0 d_0 D_0 ≠ 0`. The sentence citing
"the earlier off-axis ordinate inequality" can be replaced by this exact check.

**D2. The rank-three locus of job 1 contains a repeated-value rational curve.** On both cyclic Latin
grids (`g_rc = s_{c−r}` and `g_rc = s_{r−c}`) the three diagonal-designated mixed conics coincide with
`s_0(s_1²+s_1s_2+s_2²) = s_1s_2(s_1+s_2)`. This curve has positive rational points, for example
`(s_0,s_1,s_2) = (6/7,1,2)` (`latin_conic.py`). Saturating by `D∏g_ij` does not remove it. Job 1 should
saturate by `∏(g_i³ − g_j³)` as well, or report this curve separately; otherwise it will dominate the
real-feasibility output.

**D3. The upstairs genera `7,7,4,7,4,7` were rechecked by hand.** They follow from the divisor of `D`
modulo 6 on each parametrisation, matching the report's "for comparison" values.

**D4. Claim 5 does not need injectivity of reduction on the mark subgroup.** It needs only
`E(K)[7] = 0`, certified at one degree-one prime with `7 ∤ #E(𝔽_p)`, plus nine homomorphisms to `ℤ/7`
whose rows have rank 9. The report's argument is exactly this; the word "injectivity" in the brief
applies only to torsion.

## Detailed checks

### Claim 1: the frozen cross (genus, lattice, rank ≤ 3)

- *Parametrisation* (`cross_check.py (a)`, symbolic over `Q(M,N,A)`). The cubed matrix is semi-magic.
  The row packet's products are `ℓ(a_0, 1, mn)` and the column packet's are `ℓ(d_0, m, n)`. Also
  `D = ℓ⁶D_0` identically, with `D_0 = (A−1−MN)² − 4MN`, so the twist is trivialised by the function
  `ℓ` and the curve on the cover is a disjoint union of copies of the original curve. The function
  field of the image in `X` is `k(j)(ℓ,v,w,u)`, because the roots are monomials in these over the
  constants.
- *Divisors.* Factoring `L, j, h, z` over `Q(M,N,A)` gives exactly the report's valuation vectors at
  `j = 0, N−1, A/(M−1), ∞` and at the two zeros of `z`. The discriminant of the `z`-quadratic equals
  `D_0`. The six vectors span `𝔽₃⁴`, giving 6 branch points of index 3 and degree 81. Riemann–Hurwitz
  gives **82**. The Kani–Rosen sum over the 40 cyclic cubic subcovers also gives 82.
- *Independent normalisation.* For seed 1 of `small.csv` reduced mod 32003, Singular's `genus`
  (normal.lib) on the 40 cyclic subcovers sums to **82** (`cross_singular.py`).
- *Hypotheses.* `M, N ∉ {0,1}`, `A ≠ 0`, `d_0 ≠ 0`, `d_0³ = A − (1−M)(1−N)`, `D_0 ≠ 0`, and the six
  branch values are distinct. All six seeds of `small.csv` satisfy them. In general they follow from
  nine distinct nonzero cells and `D ≠ 0`; the latter holds at rational points by Fermat's theorem
  for exponent three.
- *Lattice.* The report's deck argument is correct, and D1 gives an exact version on the original
  model. It works for `ℤ` and for `ℤ[ω]` coefficients.
- *Rank ≤ 3 and the consequence for ranks 4–6.* At a physical rational seed one frozen packet is
  scalene and has rank ≥ 2 (Prior, see B3). So the frozen lattice has rank ≤ 5 − 2 = 3, and a frozen
  cross through such a point lies in `W_R` only if `rank R ≤ 3`. The consequence drawn is correct but
  narrow. For `rank R ∈ {4,5,6}`, no frozen cross through a physical rational point is a component of
  `W_R`. This says nothing about other components of `W_R`.

### Claim 2: the six packet families

- *Irreducibility.* The argument is correct. On the 4-torus `T` of Cayley matrices, the nine
  functions `64w(w−1)` have simple zeros on distinct connected subtori `{w_rc = 1}`; all nine
  characters are primitive. So `W` is the full irreducible `(ℤ/3)⁹` Kummer preimage of `T`. Fixing row
  0 leaves six Kummer classes on the 2-torus with private divisors `{v_j = 1}` and `{u_j v_j = 1}`,
  distinct because `u_j ≠ 1`. Hence each fixed-shape fibre is irreducible. `X` is a complete
  intersection, so `π^{-1}(B) ∩ X°` is pure of dimension 3. Every component dominates `B`, and a
  geometrically irreducible generic fibre then gives irreducibility.
- *Genus 4.* The pair curve `x_1³ = 64v/(v−1)², x_2³ = 64uv/(1−uv)²` (with `u = 5`) is irreducible, and
  Singular's normalisation gives genus **4**. Its four cyclic subcovers have genera `1,1,2,0`
  (`pair_curve.sing`). The general argument: four branch points `0, 1, 1/u, ∞`, each with nonzero
  𝔽₃²-valuation vector.
- *Generic rank 8 ("not less").* The certification is twofold.
  - The Kummer deck argument kills every generic coefficient on the six moving marks. This is a
    written proof, and it is correct.
  - The packet's own generic lattice is shown to have rank exactly 1 by specialising to one rational
    positive sample per family. At that sample two exact mod-5 discrete-log rows (primes ≡ 2 mod 3
    with 5 ∣ p+1) have rank 2. A homomorphism to `ℤ/5` kills rational torsion, since its exponent
    divides 6. So the sample's relation lattice has rank ≤ 1, and a generic second relation would
    specialise to it.

  `packet_samples.gp` replays identically. The torsion-quartic sample lies on its quartic and is
  scalene.
- *Signs and discriminants.* Re-derived by hand.
  - `y_a + y_b = −8c³ < 0` gives at most one positive ordinate per packet.
  - If `D > 0`, the identity `e_2 = −16D` excludes three negative ordinates, and `y_a = 0` would force
    `D = −4b³c³ < 0`, so no ordinate vanishes. Hence the positive slots form a permutation matrix.
  - The per-family slots and signs match `packet_signs.txt`, which replays identically, including the
    second interval of the identity cubic: `D` has the sign of `3 − t³`; slot `b` is positive for
    `2 < t³ < 7/2`; slot `c` is positive for `t³ > 2+√3`.

### Claim 3: three compatible mixed conics, smooth point mod 23

- *Checked directly in root coordinates* (`witness_check.py`). The scheme is
  `Y_R = V(4 semi-magic cubics, 3 conic quartics) ⊂ A⁸_{ℤ_(23)}`, on the chart `g_00 = 1`; this is the
  right scheme. At the witness all seven equations vanish mod 23. The nine cube values
  `1,14,2,19,15,6,20,11,9` are nonzero and distinct, and `D ≡ 10`. The 4×8 chart Jacobian has rank
  4 and the 7×8 Jacobian has rank 7 mod 23. Therefore `Y_R → Spec ℤ_(23)` is smooth (in particular
  flat) of relative dimension 1 at the witness.
- *Lifting.* The chain-rule Jacobian in the additive parameters reproduces the author's matrix and the
  minor 16. A Newton lift to precision `23³⁰` exists explicitly, as Hensel guarantees. Nine distinct
  cells, nonzero cells and `D ≠ 0` are unit conditions at the witness, so they hold on the
  characteristic-zero component through the lift. That component has dimension exactly 1, being
  smooth of relative dimension 1 there. On it `a, b, c` are distinct, so each conic gives
  `P_a + P_b = P_c` exactly (checked also on 𝔽₂₃).
- *Not known:*
  - real or positive points (C3);
  - the geometric genus, on the original variety or upstairs;
  - the field of definition and the number of components;
  - whether the generic relation lattice is exactly `R` or larger;
  - rational points.

  `W_R` also contains the repeated-value curve of D2, a different component.

### Claim 4: rank-three and rank-five samples

For `R_3`, the exact identity locus upstairs consists of the row-0 packet surface, a shifted row 1,
and row 2 fixed up to the phase ratios `ρ_j = x_{2j}/x_{0,j+1} ∈ μ_3`. That gives 27 components, each
stable under diagonal `μ_6` (`ρ` is invariant). On the original chart they are 27 surfaces, birational
to the packet plane.

Root phases realise every mark-phase pattern, because `(J−I)⊗(J−I)` is invertible mod 3. So every
component is a Latin grid twisted by cube roots of unity, with repeated cube values. With the repaired
`R_5`, the conditions `ρ_0 = ρ_1 = 1` leave three components. With `R_5` as printed, see A1.

### Claim 5: rank certificates

- *Independent replay of all 633 records* (`ranks_check.py` with `ranks_cert.gp`). For each record:
  - `K = Q(t)`, `t³ = m`, with `nfinit`;
  - for each listed prime, the unique degree-one prime ideal is found with `idealprimedec`; there is
    exactly one, since `p ≡ 2 mod 3` and `p ∤ 3m`;
  - the marks are reduced through `nfmodpr`, not the author's cube-root shortcut;
  - `#E(𝔽_p) = p+1` with `7 ∣ p+1` is checked by `ellcard`;
  - the nine rows of discrete logs in the 7-part have rank 9, and the five rational columns rank 5;
  - at the listed torsion prime `p_0`: `p_0 ∤ 6Bm`, a degree-one prime exists, and
    `7 ∤ #E(𝔽_{p_0})` (`ellcard`).

  Result: **633/633 pass**. Negative controls behave as they should: dropping one prime gives rank 8,
  and a torsion prime with `7 ∣ p+1` is rejected.
- *Why rank 9 follows.* Every prime here has good reduction, and reduction is injective on prime-to-p
  torsion, so `E(K)[7] = 0`. Each row is a homomorphism `E(K) → ℤ/7` and kills all torsion. A relation
  modulo torsion can be divided by 7 until primitive, and then contradicts row rank 9. For `ℤ[ω]`,
  conjugation over the real field `K` splits `A + [ω]B` into `A` and `B`. The rational slots have rank
  5 as a sub-family.
- *Author's script and data.* The author's `ranks.gp` reproduces `ranks.csv` byte for byte in 3.5 s.
  The smallest Gram eigenvalue is 1.99627; that number is numerical only and plays no part in the
  certificate. On the data:
  `archive.csv` has 227 distinct grids up to rational cube scale, the 72 permutations and transpose.
  `archive400.csv` has 73 classes, all in the archive. `small.csv` has 6, all in the archive. Every
  record is semi-magic, positive, has nine distinct values, and has exactly one non-cube
  (`data_check.py`). `scan.py 1000` reproduces `small.csv`. Its search is exhaustive for grids with
  ≥ 8 cubes and all values ≤ 1000³: two rows are complete, and the third row is fixed by two of its
  cubes.

### Claim 6: `Identities.lean`

Ran `lake env lean barrier/programme-a/Identities.lean`: no errors, no `sorry`/`admit`/`axiom`. The
`#print axioms` audit gives `propext` for every theorem and `Quot.sound` for some; `Classical.choice` is
not used. What the file proves, and nothing more:

- eight ring identities over any commutative ring:
  - `cross_products`: `jk − hi = (1−M)(1−N)L` after substitution;
  - `cross_parameter`: elimination of `L`;
  - `cross_centre`: `z = L+N−j`;
  - `cross_centre_polynomial`;
  - `sum_secant` and `mixed_secant`: the secant factorisations;
  - `mixed_secant_ordinate`;
  - `torsion_quartic_discriminant`: `s²D = (p(s²−p))²`;
- `cross_characters`: the only `(a,b,c,d) ∈ 𝔽₃⁴` orthogonal to four of the six valuation rows is 0;
- `phase_inverse`: `−(J+I)` inverts `J−I` mod 3, on one axis;
- `modular_conics`: the three conics vanish at the products `(3,2,13), (4,11,9), (20,12,13)`, which
  match the witness roots (checked in `witness_check.py`);
- `modular_minor`: one 3×3 determinant equals 16 in `ℤ/23`.

### Claim 7: the Faltings condition for fixed `R`

The report states it correctly, with the following points.

- For an integer lattice, `W_R` is defined over `Q` on the original root variety `X` (the marks are
  `Q(X)`-points of `E_D`). For the torsion version over `Q`, `[6]`-multiples suffice, because rational
  torsion on Mordell curves has exponent dividing 6.
- Physical rational grids are finite on: every zero-dimensional piece; every curve component not
  defined over `Q`, since its `Q`-points lie in finite intersections with conjugates; and every
  `Q`-curve whose normalisation on `X` has genus ≥ 2.
- The relevant genus is the genus on `X`, not on the sextic cover. The report insists on this, and it
  is the point the torsion quartic illustrates (genus 1 below, 7 above).
- Genus-0 and genus-1 `Q`-curves need arithmetic, and components of dimension ≥ 2 need another input.
  The fixed-twist Mordell–Lang result does not help across varying twists, as the report notes.
- The open-points list (§4 "Physical dimension", §6) is consistent with this. Add D2 to job 1 and B1
  to its tooling.

## Statements safe to use

1. *(Refereed; exact computation.)* For every seed with nine distinct nonzero cells and `D ≠ 0` (in
   particular every physical rational seed), the frozen-cross curve on the original projective root
   variety is geometrically irreducible of degree 81 over the `j`-line, with six branch points of
   index 3. Its geometric genus is 82. Its twist is trivialised by `ℓ`, so it also has genus 82 on the
   cover.
2. *(Refereed.)* Under the same hypotheses, the generic `ℤ`- and `ℤ[ω]`-relation lattice of the cross
   is exactly the relation lattice of its five frozen values, extended by zero.
3. *(Conditional on Prior: five scalene packets, scalene rank ≥ 2, non-torsion marks.)* Through a
   physical rational point, a frozen cross lies in a homogeneous `W_R` only if `rank R ≤ 3`.
4. *(Refereed; exact samples.)* For each of the six listed packet components `B ⊂ {abcD ≠ 0}`,
   `π^{-1}(B) ∩ X°` is a geometrically irreducible threefold on which the nine marks have generic
   rank 8, with lattice spanned by the word modulo torsion. The other two parallel packets and the
   three perpendicular packets have generic rank 3. On each fixed-shape fibre, the other two parallel
   packets dominate the packet surface.
   Each perpendicular packet has one fixed mark, and its other two marks move on a curve of genus 4.
   Every curve in a fixed-shape fibre meeting the open has genus ≥ 4. The sign constraints: at most
   one positive ordinate per packet; a permutation matrix if `D > 0`; common sign of `D`; a square `D`
   for the torsion seeds.
5. *(Refereed; exact.)* The locus of the three diagonal-designated mixed conics has a one-dimensional
   component over `Q̄` whose generic point has nine nonzero pairwise distinct cube values and `D ≠ 0`.
   Real positivity, genus, field of definition and rational points are open. The locus also contains
   a rational curve of repeated-value grids.
6. *(Refereed, after repair A1.)* For `R_3 = ⟨e_{0j} − e_{1,j+1}⟩` and
   `R_5 = R_3 + ⟨e_{2j} − e_{0,j+1} : j=0,1⟩`, the exact identity locus on the nonzero chart has 27,
   resp. 3, surface components. Each is birational to the packet plane and has repeated cube values.
7. *(Exact, replayed independently.)* For each of the 227 archived eight-cube grids (633 records), the
   nine marks over `Q(m^{1/3})` have `ℤ`-rank and `ℤ[ω]`-rank 9; the five rational marks have rank 5.
   The exhaustive search through `1000³` finds six grids with ≥ 8 cubes, all in the archive.
8. *(Lean.)* Exactly the twelve statements listed under claim 6.
9. *(Conditional on Prior: Heron pair-map exclusion.)* For `rank R ≥ 5`, every component of `W_R`
   through a physical point has dimension ≤ 1.

## Files and reproduction

Run from this folder. Python scripts marked † need SymPy, and `ranks_check.py` needs cypari2. PARI/GP
2.17 and Singular 4.4 were used.

| File | Checks |
|---|---|
| `cross_check.py` † | claim 1: parametrisation, `D = ℓ⁶D_0`, divisors, genus by RH and Kani–Rosen, moving-mark exponent matrix, seed hypotheses |
| `cross_singular.py` | claim 1: emits the Singular script for the 40 cyclic subcovers (seed 1, char 32003) |
| `pair_curve.sing` | claim 2: the genus-4 pair curve, directly and by subcovers |
| `latin_conic.py` † | D2 (Latin curve in the rank-three locus); torsion-quartic sample |
| `witness_check.py` † | claim 3: equations, open conditions, 4×8 and 7×8 Jacobians, additive minor, Hensel lift to `23³⁰`, group law on 𝔽₂₃ |
| `real_search.py` | C3: numerical probe for real positive points (not a proof) |
| `latin_check.py` † | claim 4 / A1 |
| `ranks_check.py`, `ranks_cert.gp` | claim 5: number-field replay of all 633 certificates |
| `data_check.py` | claim 5: data-table counts |
| `checks.out` | log of all of the above plus the byte-for-byte replay of the author's scripts |

```sh
nice -n 19 python3 cross_check.py ../../barrier/programme-a/small.csv
nice -n 19 python3 cross_singular.py ../../barrier/programme-a/small.csv > cross40.sing && nice -n 19 Singular -q cross40.sing
nice -n 19 Singular -q pair_curve.sing
nice -n 19 python3 latin_conic.py
nice -n 19 python3 witness_check.py
nice -n 19 python3 real_search.py 3000 && nice -n 19 python3 real_search.py 20000 deflate
nice -n 19 python3 latin_check.py
nice -n 19 python3 ranks_check.py
nice -n 19 python3 data_check.py
# from the repository root:
nice -n 19 lake env lean barrier/programme-a/Identities.lean
```
