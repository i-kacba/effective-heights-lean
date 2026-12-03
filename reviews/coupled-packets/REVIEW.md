# Referee report: coupled packets (`classical/coupled-packets`)

Independent referee of this attack. I refereed [`classical/coupled-packets/REPORT.md`](../../classical/coupled-packets/REPORT.md) as committed (the version with nine scripts). Background: [`classical/packet-rank2`](../../classical/packet-rank2/REPORT.md), [`barrier/programme-b`](../../barrier/programme-b/REPORT.md) and [its review](../programme-b/REVIEW.md), [`reviews/unboundedness`](../unboundedness/REVIEW.md), [`exotic/wildcard`](../../exotic/wildcard/REPORT.md) §3.1, [`docs/prior-work-cubes.md`](../../docs/prior-work-cubes.md) and [`reviews/prior-cubes`](../prior-cubes/REVIEW.md) §2.3. While I worked, a second document `PART2.md` ("Coupled packets II") and its scripts appeared in the report folder: `bounded.cpp`, `local_screen.cpp`, `real_log_screen.py`, `torsion_real.py`, `torsion_small.cpp`, `uniform_cayley.py`, `cayley_order.py`, `multiples_cayley.py`. They are **not** covered here.

Part II claims that Part I needs no correction. It extends the exclusion to Δ ≤ 5 at local bound two, to Δ ≤ 3 with arbitrary words, and to Δ = 1 with torsion, using further Cayley relations and modular screens. Those claims need their own referee. Remarks (b4), (c3) and (d4) below concern **Part I** as written.

Nothing outside this folder was modified. Every script named below is in this folder; their outputs are in [`out/`](out/).

## Outcome

| Claim | Verdict |
|---|---|
| **1.** Main exclusion (§§4–6): no positive rational square of nine distinct cubes whose marks generate a torsion-free group of rank two with Δ ≤ 3 and every packet word of sup-norm ≤ 2 | **Correct.** I checked every step. I reproduced the enumeration and also re-implemented it independently, with a different lattice normal form, board assembly and orbit invariant. Both give the same six survivors. I re-derived the Cayley step from the group law; the residual degree-24 factor is even irreducible over Q. The statement is unconditional within its hypotheses, apart from the inputs listed in (b1). Two small corrections are needed: the orbit count (c1) and a missing self-check (b2). |
| **2.** §4: two packets of one mixed-conic branch on opposite parities force equal shapes. Hence there is no rank-two square in which all packet relations are exact with coefficients of absolute value ≤ 1 | **Correct.** The closed forms and monotonicity for A and C are checked symbolically. Those for D and F are checked symbolically, with monotonicity checked on fine grids. The three-parallel argument (a decreasing map has no 3-cycle) is checked by hand. |
| **3.** §§2–3: components and generic ranks of parallel pairs, crossing pairs and mixed triples, and the Latin excess | **Reproduced; certificates sound.** All 84 Kummer certificates and the E/E split certificates reproduce. The 36 positive alignments, the crossing pair (rank 7) and the mixed triple (rank 6) reproduce, and so do the tangent counts. What "generic rank 7" certifies is stated in §1.5. |
| **4.** §6, scope | The bound Δ ≤ ⌊2h/(√3μ)⌋ = 112 in the sector h/μ < 97 is **correct**. The finite recipe is **correct as a finiteness prescription**, conditional on two inputs it does not name (b3). It is **not** a feasible computation: see the size estimate in §1.6. Also, Part I's mechanism for Δ ≤ 3 (forced coincidences collapse the product-one torus) stops at Δ = 4 (c3). |

No clear mathematical defect was found in claims 1–3.

## 1. What I checked, and how

### 1.1 The dictionary behind every cut ([`check_dictionary.py`](check_dictionary.py), [output](out/check_dictionary.txt))

The sieve's cuts rest on identities that the report quotes from earlier work. I re-derived them as exact polynomial identities.

Write the semi-magic cube values as `M_ij = e_{j−i} + o_{j+i}`; every 3×3 semi-magic matrix has this form. Attach to cell `(k,l)` the rectangle mark of the rectangle that omits row `k` and column `l`. The six packets are the row pairs and the column pairs. In the report's packet array these are the rows and columns, so the packet array is the semi-magic layout itself, and additive order is `(i,j) ↦ (i+j, i−j)`. Verified in `e, o`:

- The ordinate read in the row packet equals the one read in the column packet. Both equal `4(sum of the two arm products − S·M_kl)`, with the arms taken in additive order.
- `y² = x³ + 16D`, with one `D` common to all six packets.
- In every packet, `y_a y_b + y_a y_c + y_b y_c = −16D` and `y_a + y_b = −8c³`. Hence the Cayley readings `w = (y + 4√D)/(y − 4√D)` multiply to 1 along every packet.
- For two cells `A, B` on one additive axis with third cube value `T`, `y(A) − y(B) = 8T(B − A)`.
- Every pair of distinct cells shares either a packet or exactly one additive axis.

These identities give each sign/axis cut used by `short_boards.py`:

- At most one positive ordinate per packet.
- Exactly one positive ordinate per packet when `D > 0`.
- Positive ordinates form a partial matching and a lower set of the ordered additive grid.
- Opposite marks lie on a common additive axis.

The "one collision per additive family, on its smallest row or column" lemma (refereed in `exotic/wildcard`) also follows from them. Along an axis `x³ ∝ (A+x)(A+y)/A`, so a collision needs `AB = xy`. That is impossible on the middle and largest axes, and possible for at most one pair on the smallest.

### 1.2 Branch facts of §1 and §4 ([`check_branches.py`](check_branches.py), [output](out/check_branches.txt))

- **Relations.** For A–E, on three rational samples each, the relations of the §1 table hold exactly in PARI's group law. The order-three relation holds for E.
- **Signs and positive slots.** The sign of D and the positive-ordinate slot agree with the table: A (−, c), B (−, a), C (+, a), D (+, c), E (+, a).
- **§4 closed forms.** The closed forms are verified symbolically for A, C and F. The A off-slot derivative formula and its sign argument (`r(2r−1) < (1−p)(4−p)`) were checked by hand.
- **D.** The derivative of the distinguished invariant factors as stated, with sign that of `(r²+2r−2)(r⁴+r²−6r+1)`. The involution `r ↦ (2−r)/(1+r)` swaps `a, b`. The off-slot readings are monotone in opposite directions on `(1/2, 1)`.
- **Two opposite packets of one branch.** The argument is complete. A positive and a negative role cannot share one mark. Equal designated invariants force equal `p`. Equal off-slot invariants force `r` or `1−r`. The six-shape theorem then gives the contradiction.
- **Three parallel packets.** For `D < 0`, the angles `φ = arg(y + 4i√|D|) ∈ (0, π)` satisfy `Σφ ∈ {π, 2π}`, because `cot` of the sum has zero denominator by `Σ y_i y_j = −16D`. Since `y_a + y_b < 0`, at least two angles exceed `π/2`, so the sum is exactly `2π` in every packet. For `D > 0`, `|y| > 4√D` because `x > 0`, so the logs are real with sum 0. Row and column sums then give `v_{i+1} − u_i` constant. A strictly decreasing map has no 3-cycle that is not a fixed point. The argument is correct.

### 1.3 The lattice sieve: reproduced and re-implemented

**Reproduction.** `lattice_sieve.py` gives maxima 3, 5, 7 (and 9 at Δ = 4) and the four-cycle counts 8/0 and 152/0. `short_boards.py` gives 9,625 boards, 452 orbits and 6 survivors ([output](out/short-boards.txt), 87 s).

**Δ, the chart and completeness.** Δ is basis-independent. It is the largest index `[Γ : ⟨P_i, P_j⟩]` over independent pairs of marks in the group Γ they generate. The Cramer numerators `n_i` lie in an index-Δ sublattice containing `ΔZ²`. Their coordinates lie in `[−Δ, Δ]`, they satisfy `det(n_i, n_j) = Δ·det(v_i, v_j)`, and the gcd of these determinants is Δ. Every index-Δ sublattice is one of the enumerated Hermite normal forms. The script's lexicographic conventions are valid symmetry reductions: sort row 0 by a column permutation, take it as the minimal row, then order rows 1 and 2. I found no omission.

**Independent re-implementation** ([`independent_sieve.py`](independent_sieve.py), [output](out/independent_sieve.txt)). It differs from the report's code in four ways:

- labels are in actual lattice coordinates, in the GL₂(Z) frames `v₁ = (g, 0)`, `v₂ = (β, Δ/g)`;
- boards are built by row-pair completion, with no row conventions;
- the word classification is rewritten from the identity table of `packet-rank2` §2 by absolute values and sign pattern;
- orbits are identified by the 9×9 matrix of pairwise determinants, minimised over the 72 grid symmetries and a global sign. This is a complete invariant for configurations generating the same lattice.

Results: maxima 3, 5, 7 labels, no boards for Δ ≤ 2, and **228** orbits and **6** survivors at Δ = 3.

**The 452 versus 228** ([`compare_orbits.py`](compare_orbits.py), [output](out/compare_orbits.txt)). The report's 452 keys are 452 distinct orbits under my invariant, and they contain all of mine. The other 224 each have **three opposite cell pairs** of the form `v, v, −v`. Before the sign screen, the report counts opposite pairs by distinct signed labels, and that count sees only one pair there. Its own axis screen then removes all 224. The survivor sets are **identical**.

### 1.4 The Cayley step ([`check_cayley.py`](check_cayley.py), [output](out/check_cayley.txt))

- **Doubling map.** I derived it from the chord–tangent law on `y² = x³ + 16` and eliminated `x`: `w(2P) = (2w−1)³ / (w(2−w)³)`. It was also tested on a rational point of `y² = x³ + 48`. It applies to the raw model because `(x, y) ↦ (x/D^{1/3}, y/√D)` commutes with doubling.
- **Torus.** For each of the six survivors (both lists), the 6×6 packet/label exponent matrix has Smith form `1,1,1,1,1,0` (PARI `matsnf`). Its primitive kernel contains an exponent ±1. The only doubled pair `(v, 2v)` has exponents ±(7, −3).
- **Polynomial.** `(2q⁷−1)³ − q⁴(2−q⁷)³` factors over Q as `(q − 1)` times **one irreducible factor of degree 24** (PARI `factor`). The mod-2 argument of the report is also correct. The residual is monic and reduces to `Σ_{i≤24} qⁱ = (q²⁵−1)/(q−1)`. It has no root in F₄, because 25th roots of unity meet F₄ only in 1 and the residual at 1 is `25 ≡ 1`. A factor over Q of degree ≤ 2 of a monic integer polynomial would reduce to one of the same degree.
- **Why q is quadratic.** `q` is a mark reading or its inverse, so `q ∈ Q(√D)` with `D ∈ Q`.
- **Why q = 1 is excluded.** `q = 1` would give `w = 1` for some mark, which is the point O. `q = 0` would give `y = ±4√D` with `x = 0`, which is torsion.
- **Where torsion-freeness enters.** It is used exactly three times: label equality means point equality, `P_{2v} = 2P_v` holds exactly, and every relation is exact so only identity fibres matter.

The all-equal-packet input also holds: PARI `ellrank(y² = x³ − 48) = [1, 1]`, so the rank is exactly one, and the torsion is trivial.

### 1.5 Sections 2–3: certificates rerun ([outputs](out/))

All six scripts reproduce:

- `parallel_components.py`: 84 alignments with one component each; the E/E split gives one component per sign branch.
- `parallel_position.py`: exactly 36 affirmative alignments.
- `pair_certificate.py`, `cross_certificate.py`, `triple_certificate.py`: ranks 7, 7 and 6, each with a 7-torsion control prime.
- `latin_tangents.py`: tangent dimension 1 for every 3-, 4- and 6-word subset, and 2 for pairs, with 0 forced coincidences for parallel pairs and 3 for opposite pairs.

**What "generic rank 7" is certified by:**

- **Uniqueness of the component.** A Kummer valuation certificate (a simple, unshared divisor for the sextic step and for each of the three cube radicands in turn) proves that the cover of the product of the two shape curves has one geometric component, of degree 162; for E/E there is one component per sign branch.
- **Lower bound at a sample.** At one explicit positive distinct real point, rows over F₇ come from degree-one primes of the explicit real radical field. The sextic is irreducible by a valuation coprime to 6, and cube roots at primes `p ≡ 2 mod 3` are unique. Seven such rows, together with a degree-one prime at which `7 ∤ #E(F_p)` (so there is no 7-torsion), give rank ≥ 7 at the sample.
- **From the sample to the component.** Specialization cannot raise rank, so the generic rank of that component is ≥ 7. The two imposed relations have disjoint supports, so it is ≤ 7.

The mixed triple follows the same pattern on the curve cut from the cross surface, with the quintic's root as the specialization. That curve is the component that contains it; its absolute decomposition and genus are not claimed.

### 1.6 Section 6: size of the remaining search ([`count_growth.py`](count_growth.py), [`find_delta4.py`](find_delta4.py))

**The bound 112 and the open range.** `Δ ≤ ⌊2h/(√3μ)⌋` is the Hermite bound `A ≥ √3μ/2` applied to the generated lattice. A Lang-type `μ` bounds every non-torsion point, so the bound also holds when `μ` is taken over all of `E(Q)`. With `h/μ < 97` this gives `2·97/√3 = 112.006`, hence `Δ ≤ 112`. Local words are ±(signed pair determinants)/gcd, so their sup-norm is also ≤ Δ ≤ 112, and in that sector the words prune nothing. In the torsion-free case the report closes `Δ ≤ 2` outright and `Δ = 3` when all words have sup-norm ≤ 2. What remains is:

- `Δ = 3` with some word containing ±3;
- every `4 ≤ Δ ≤ 112`;
- every board whose marked group has torsion.

**Count of label configurations** ([output](out/count_growth.txt)). I counted only the generic case: nine pairwise distinct unoriented labels, with no equal or opposite marks. The sets counted have:

- all pairwise `|det| ≤ Δ`, and some pair with `|det| = Δ`;
- labels that generate Z².

They were counted in GL₂(Z) frames, so each orbit is counted between 1 and 72 times.

| Δ | ≤ 3 | 4 | 5 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|
| nine-label sets (frame-counted) | 0 | 16 | 446 | 7,194 | 152,244 | 1,265,902 | 9,267,662 | 25,329,736 |

The value 16 at Δ = 4 matches the report's own count of nine-label maximisers. There are `σ(Δ)` frames. Per frame, the count grows like `Δ^7.5`–`Δ^8` over Δ = 11–14. This is consistent with an asymptotic `c·Δ⁷`: seven free labels among about 3Δ candidates, with `c ≈ 0.01` at Δ = 14.

**Extrapolation (numerical, not a bound).**

- At Δ = 112 alone there are about `0.01·112⁷·σ(112) ≈ 5·10¹⁴` frame-counted sets, or about `4·10¹⁵` with the local exponent 8.
- Summed over Δ ≤ 112 there are about `10¹⁵–10¹⁶`, so at least `10¹³–10¹⁴` orbits.
- Each nine-label set carries `9!·2⁹/(72·2) = 1,290,240` labelled boards up to grid symmetry and global sign.
- For nine distinct labels the report's sign/axis screens bite only through A- or C-type packets. There are no equal or opposite pairs, and for `D < 0` the empty positive set is admissible.

So the screened search through 112 is of order `10¹⁹–10²²` boards, and every survivor still needs a characteristic-zero elimination. This is not a job for one slot, or for any batch of slot jobs.

**The Δ ≤ 3 mechanism stops at Δ = 4** ([output](out/find_delta4.txt)). Even keeping the local bound two, there are Δ = 4 boards that pass every cut of the report with nine distinct labels. An example in packet order is

`(0,1) (0,2) (1,0) | (1,3) (2,2) (1,1) | (2,4) (2,3) (1,2)`.

Its words are B, B, B, D/octic, D/octic and C, all of sup-norm ≤ 2. The labels generate Z² with largest determinant 4. The board passes the sign/axis screen. Its product-one torus has dimension **4**. Three Lattès relations from its doubled pairs leave at least a curve in the torus, so no contradiction follows from the report's mechanism alone.

## 2. Findings

### (a) Clear defects

None in claims 1–3.

### (b) Fixable gaps

- **(b1) Inputs of the exclusion are not listed in its statement.** The Results paragraph and §5 present the exclusion as self-contained. It also uses:
  1. the earlier attack's six-shape theorem: six pairwise distinct unordered shapes, at least five scalene. It is kernel-checked there, so its level is Prior. It gives at most one equal pair, and the A and C type rules.
  2. the earlier attack's rank-one classification of scalene packets (refereed there; Prior). It allows a rank-one packet only with a repeated mark.
  3. the identity classification for sup-norm ≤ 2 (`packet-rank2` §2; refereed here as correct in [`reviews/unboundedness`](../unboundedness/REVIEW.md)). It gives the list of allowed words and the A/C slots.
  4. the same-axis collision lemma (`exotic/wildcard` §3.1, refereed here).
  5. Fermat for exponent 3.
  6. `rank E(Q) = 1` for `y² = x³ − 48`.

  **Repair:** name these inputs in the theorem. Its level is then "refereed here, conditional on two Prior inputs (1, 2)".
- **(b2) The Lattès identity is used but not checked by any script.** The report lists it as Lean candidate 3. **Repair:** add the symbolic check of §1.4 to `cayley_sieve.py`. It holds.
- **(b3) Two unnamed inputs in the §6 recipe.** The step "a physical component cannot have dimension two" needs the classification of elliptic translates in the packet surface. Those translates must all lie on the boundary; this is written in `classical/geometry`, whose referee is still in progress. "Genus at least two" for the occupied curves uses the earlier attack's rank-two theorem under its scalar-stabilizer hypotheses (Prior). **Repair:** cite both, and keep the recipe at the level of a qualitative finiteness statement, as the report already does for Faltings.
- **(b4) The "Next computation" paragraph understates the size of the search.** It suggests running "one HNF/word family or a small batch at a time" up to 112. The count in §1.6 shows that the label sets alone are far beyond any slot. **Repair:** state the size, and that a structural reduction is needed beyond Δ = 3.

### (c) Weak concerns

- **(c1)** "452 orbits" is a pre-screen count under a weaker opposite-pair count. With opposite pairs counted per cell there are 228 orbits; the survivors are the same. It affects no conclusion. Suggest: "452 orbits (228 after counting opposite pairs per cell), of which 6 pass the sign and axis screens".
- **(c2)** Nits. §5 says "all six exact word possibilities", but the list `ALLOWED` has seven entries. `maximal_sets` in `short_boards.py` returns all compatible sets of size ≥ 6, not maximal ones; this is harmless.
- **(c3)** The Δ ≤ 3 argument works only because at most seven unoriented labels fit. This forces at least two coincidences, which collapse the product-one torus to dimension one. At Δ = 4 nine distinct labels fit (`lattice_sieve.py` prints 9). The packet incidence matrix of K₃,₃ has rank 5, so for nine distinct labels the product-one torus has dimension 4, the dimension of the fourfold. The six packet equations then impose nothing beyond the fourfold itself. The report says the argument "does not give an exhaustive list" for larger Δ. It should add that the specific mechanism disappears at Δ = 4. See §1.6 for an explicit board. Part II claims to reach Δ ≤ 5 at bound two with additional relations and screens. That claim is unrefereed and does not affect this remark about Part I's mechanism.

### (d) Optional remarks

- **(d1) When the torsion-free hypothesis is automatic.** It holds whenever `E_D(Q)` has trivial torsion, that is unless `D` is a square, `2D` is a cube, or `D = −27m⁶`. It also holds whenever all marks are formal at a common prime `p ≥ 5`, as the report notes; the formal group is torsion-free. Stating this makes clear how thin the excluded torsion case is.
- **(d2)** The residual factor is irreducible of degree 24 over Q, which is stronger than the mod-2 statement and costs one PARI call.
- **(d3)** The screen uses sign data only from A and C. B (`D < 0`, slot a) and D (`D > 0`, slot c) supply more, which could shrink larger searches.
- **(d4) Can Δ = 3 be closed without the local bound?** Not settled here. I started the Δ = 3 run with words containing ±3 admitted (`independent_sieve.py 3 3 --any-word`). I stopped it after 12 minutes at 1.2 GB, because this implementation keeps all boards in memory. A priori the Cayley mechanism closes only boards with **six** labels. With seven labels the torus has dimension ≥ 2, so one Lattès relation leaves a curve. Such boards must die in the sign/axis screens, and words containing ±3 supply no sign information. A memory-lean rerun, canonicalising on the fly, is the cheapest way to try to upgrade the result to "Δ ≥ 4 for every torsion-free rank-two square". Part II now claims exactly this upgrade, using other relations; it is unrefereed.

## 3. Verdicts and safe statements

Notation: a *square* is a 3×3 semi-magic square of nine distinct positive rational cubes. `Γ` is the subgroup of `E_D(Q)` generated by its nine rectangle marks. `Δ = max |det(P_i, P_j)|` in a basis of `Γ`; equivalently, the largest index `[Γ : ⟨P_i, P_j⟩]`.

**Claim 1: correct.** Safe statement:

> If `Γ` is torsion-free of rank two, then `Δ ≥ 3`. If `Δ = 3`, at least one of the six packets has a primitive relation word with a coefficient ±3.

The case `Δ ≤ 2` follows from counting alone. At most seven, five or three labels fit for Δ = 3, 2, 1. There is at most one equal pair and at most two opposite pairs.

**Level:** written proof plus exact computation, refereed here, conditional on the inputs (b1). Two of them have level Prior: the six-shape theorem and the rank-one classification of scalene packets.

The hypotheses are exactly:

- `Γ` torsion-free;
- rank exactly two;
- `Δ ≤ 3`;
- every rank-two packet word of sup-norm ≤ 2.

Torsion-freeness is automatic unless `D` is a square, `2D` a cube or `D = −27m⁶`.

**Claim 2: correct.** Safe statements:

> (i) Two packets of opposite parity in a square cannot both lie on the same branch among A, C, D, F (with the positive branch parameters of §4). Three parallel packets cannot all lie on one of these branches.
>
> (ii) If a square has marked rank two and all its packet relations are exact — in particular if `Γ` is torsion-free, for example when all marks are formal at a common prime `p ≥ 5` — then some packet's primitive word has a coefficient of absolute value ≥ 2.

**Level:** written proof, refereed here. It is conditional on the same Prior inputs: the six-shape theorem and the rank-one classification.

**Claim 3: correct and reproduced.** Safe statements:

> - The 36 same-sign parallel alignments among A–E with distinct designated positive slots each lie on a geometrically irreducible surface of generic marked rank exactly 7. For E/E this is the plus sign branch. Each surface has a positive distinct real point. Every other alignment of A–E misses the positive chamber by the sign of D or by coincident positive slots.
> - An A/B crossing surface of generic rank 7 meets the positive distinct real chamber.
> - An A/B/A mixed triple has a positive distinct real algebraic point, of degree 5 over Q in `j`. It lies on a one-dimensional component of generic rank 6. That component's absolute decomposition and genus are not determined.
> - At the six rational Latin points (repeated entries), any four of the six short words cut a curve that is locally the Latin curve: excess on the repeated-value locus.

**Level:** exact computation with written glue, refereed here.

**Claim 4: partly correct.** Safe statements:

> - In the Programme B sector `h/μ < 97`, `Δ ≤ 112` and every local word has sup-norm ≤ 112.
> - For each fixed bound on Δ there is a finite prescription by saturated relation lattices and torsion orders 1, 2, 3, which yields finitely many rational squares. This is qualitative and conditional on the packet-surface translate classification (referee in progress) and on the earlier rank-two genus theorem (Prior).
> - Open after Part I: `Δ = 3` with a ±3 word, `4 ≤ Δ ≤ 112`, the torsion case, and the decomposition of triple intersections. Part II claims parts of the first two and of the torsion case; it is unrefereed.

**Not safe:** any suggestion that the range up to 112 is reachable by enumeration in the slot. The generic nine-label sector alone is of order `10¹⁵` label sets and `10²⁰` boards (§1.6). Beyond Δ = 3 the product-one torus no longer collapses. Covering that sector needs a structural argument, for example a classification of relation lattices by their Cayley-torus dimension after all Lattès and addition-law relations, not a search.

## 4. Reproduction

Run from this folder with a Python that has SymPy and cypari2, using `nice -n 19` and one process at a time:

~~~sh
python3 -B check_dictionary.py           # identities of 1.1
python3 -B check_branches.py             # branch facts and section 4 (1.2)
python3 -B independent_sieve.py 3        # 1.3; writes out/independent_survivors_D3.txt (about 3 min)
python3 -B compare_orbits.py             # 452 vs 228 diagnosis (about 4 min; imports the report's short_boards.py read-only)
python3 -B check_cayley.py out/independent_survivors_D3.txt out/short-boards.txt
python3 -B count_growth.py 14           # 1.6 (about 1 min)
python3 -B find_delta4.py 2              # 1.6 / (c3)
# not completed here (memory): python3 -B independent_sieve.py 3 3 --any-word   # (d4)
~~~

The report's own scripts were rerun from its folder with `python3 -B`; their outputs are in `out/` under the script names.
