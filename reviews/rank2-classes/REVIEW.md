# Referee report: the three positive rank-two classes 68, 181, 199

**Reviewed** (commit `f494f94`): [`classical/rank2-classes/REPORT.md`](../../classical/rank2-classes/REPORT.md), with `sieve.cpp`, `run_sieve.py`, `lattice_data.py` and the three outputs `d68/d181/d199-radius1728.out`.

The referee is independent of the author. My files here:
- `lattices.gp` and `signed.gp` (PARI/GP), with outputs in `lattices.out` and `signed.out`;
- `direct_enumeration.py` and `z_bound.py`;
- all outputs in [`checks.out`](checks.out); the replay of the author's programs and my fresh-prime full-radius runs in [`checks-replay.out`](checks-replay.out).

I ran the author's programs from a private copy of the commit, so nothing was written into the author's folder.

## Verdict

**No significant issues found.** The exclusion is correct as stated:
- conditional on the earlier attack's modulo-72 row congruences (Prior);
- in the box `|a|, |b| ≤ 1728` for both basis coordinates of all nine marks.

The search is sound:
- the reduction maps are homomorphisms at primes of good reduction;
- degenerate Cayley readings stop a run, and none did;
- the `Y < Z` cut loses nothing.

My independent implementation is written from the definitions and shares no code: homogeneous ordinate equation, every ordered triple, no symmetry or ordering cut. It agrees exactly with the author's sieve at 15 primes (five per class) at radius 144. At the full radius, the author's three runs reproduce the recorded outputs exactly. A fresh pair of primes (`p ≈ 2⁵⁹`, `q ≈ 2⁵⁸`) gives the same result for 68 (only `(−2B, −2A, −A−B)`) and for 199 (no hit).

The box also gives a rigorous lower bound for the largest root that the report does not state. Under the same Prior input plus a refereed height bound, a board in these classes has `Z > 10^110,200` (68), `10^454,917` (181) or `10^1,378,227` (199). These are far beyond the Prior table's `10^413`, `10^2453`, `10^4850`.

| Item | Verdict | Level |
|---|---|---|
| §1 generators, rank 2, trivial torsion | **Correct** | Recomputed: `ellrank` upper bound 2 with `bnfcertify` on the cubic fields; `elltors` |
| §1 index one (saturation) | **Correct** | Recomputed two ways (§1) |
| §1 Gauss-reduced bases, minima, regulators | **Correct** | Author's exact interval certificate replayed; PARI values agree to the printed digits |
| §2 board equations; "enough to rule out one transversal" | **Correct use** | Refereed dictionary; the logic is checked here |
| §3 import of the Prior row residues | **Accurately stated; the reduction to the families is complete** | Prior (refereed in the earlier attack) |
| §3 index, minor and tame-congruence statements | **Correct** | Written; checked |
| §3 unbounded families for the projected scalar tests | Plausible; not used by the exclusion | Written argument, not re-derived |
| §4 search soundness, `Y < Z` cut, opposite-mark exclusion | **Correct** | Code read; exact counts recomputed |
| §4 class-68 survivor `(−2B, −2A, −A−B)` | **Correct**; an exact packet with two negative abscissae | Exact rational check, by hand and by the author's script |
| §4 radius-144 cross-check | **Agrees**, and so does mine at 15 further primes | Independent implementation |
| §4 full-radius runs | **Reproduced**; a fresh prime pair agrees for 68 and 199 | Replayed |
| §5 open statement and the `100q ≤ ĥ(A)·1729²/2` sentence | **Correct** | Inputs refereed |
| Z lower bound (not in the report) | **Follows rigorously**, with the conditions of §6 | Derived here |

## 1. The lattices

`lattices.gp` (PARI/GP 2.17, single-threaded):
- **Generators.** Every generator lies on `E_d : y² = x³ + 16d`.
- **Torsion.** `elltors` gives order 1. Indeed `16d` is neither a square nor a cube, and is not `−432`.
- **Rank.** `ellrank` returns the bounds `[2, 2]`. The cubic fields `x³ + 16d` have class numbers 1, 12, 6, and `bnfcertify` certifies each class group unconditionally (no GRH).
- **Heights.** With the report's normalisation `ĥ = ellheight/2`, both `ĥ(A) ≤ ĥ(B)` and `2|⟨A,B⟩| ≤ ĥ(A)` hold, so the bases are Gauss-reduced. `ĥ(A)` = 0.2273084, 0.9354224, 2.8321397 and the regulators 0.0876386, 1.8689412, 10.5139094 match the table. The author's `lattice_data.py` reproduces its exact rational intervals and the additive functionals `(6,13)`, `(85,59)`, `(4,58)`.

**Saturation, first route (the author's idea, my implementation).** Every coset of `ZA + ZB` in `E(Q)` has a representative `sA + tB` with `|s|, |t| ≤ 1/2`, of height at most `U = (ĥ(A)+ĥ(B))/4 + |⟨A,B⟩|/2`. Silverman's bound for `j = 0, b₂ = 0` gives `½h(x) ≤ ĥ + log|Δ|/12 + 0.973`. `ellratpoints` lists every point with naive height up to `exp(2(U+C))`. Results:

| Class | `U` | Points with `ĥ ≤ U` | All in `ZA + ZB` |
|---|---:|---|---|
| 68 | 0.178 | none | — |
| 181 | 0.994 | `±A` only | yes |
| 199 | 2.444 | none | — |

**Saturation, second route (robust to a factor 2 in Silverman's constant).** `ellsaturation` finds no index at the primes up to 1000, so a nontrivial index `n` has every prime factor above 1000, hence `n ≥ 1009`. Hermite in rank two then gives a nonzero point with `ĥ ≤ √(4·Reg/3)/1009`, that is at most 0.00034, 0.0016, 0.0037. A search with **doubled** Silverman constant finds no such point. Index one in all three classes.

## 2. Board equations

A board in class `d` requires:
- nine nonzero lattice points `P_ij = a_ij A + b_ij B` with `x_ij > 0`;
- on each of the six transversals, ordinates with pairwise product sum `−16d`;
- the exact reconstruction of §2 (rational square root ratios, the cubic equations, `D/d` a sixth power).

The arm-matrix inverse `(𝒜 + I)/2 − J/4` follows from `𝒜² + 𝒜 − 2I = 2J`. The packet equation is equivalent to `r₁r₂r₃ = 1` for `r = (y + s₀)/(y − s₀)`, since `Π(y+s) − Π(y−s) = 2s(e₂ + s²)`.

"It is enough to rule out even one transversal" is used correctly. The search shows that no triple in the box satisfies both the residue pattern of a transversal and the packet equation. A board with all nine marks in the box would contain such a triple. The search uses only:
- one packet equation;
- the residues;
- marks nonzero;
- no opposite marks within a packet;
- for the single 68 survivor, positivity of abscissae.

All of these are necessary conditions.

## 3. The congruence families

**What is imported.** From the earlier attack's digest (Prior; refereed there; finite certificates assuming its certified descent inputs): for every positive distinct integral grid in these classes, after transposition and row permutation, the three additive rows have constant residues in `Λ/72Λ`:
- `0, R, −R` with `R = iA + jB`, where `(i,j) ≡ (1,2) mod 3` for 68 and `i − j ≡ 1 mod 3` for 181 and 199;
- or, in class 68 without a zero axis, `(−2B, −2A, −A−B)` or its negative.

The digest uses **the same bases `A, B`** as §1. I compared them entry by entry. This statement is **not re-refereed here**; its level is Prior.

**Completeness of the reduction.** The search covers the whole Prior statement:
- The sets `{R, −R}` are represented once each: the class condition on `(i,j)` picks one of `±R`. The cosets enumerated are all `(a, b) mod 72` with `(a,b) ≡ (1,2) mod 3` (576) or `a − b ≡ 1 mod 3` (1,728).
- The second 68 family is joined over all three prescribed cosets with no cut. Its negative is the board negation, which preserves positivity and the packet equation.
- A transversal takes one mark from each row.

So a board inside the box, in any of the Prior families, has a transversal among the enumerated triples. No board can lie in the box outside the enumerated families, given the Prior input.

**The other §3 statements are correct:**
- **Index.** `m ≡ 0 mod 72·gcd(72,i,j)` in the zero-axis case.
- **Minors in the second 68 family.** Their residues are `0, ±2, ±4 mod 72` (I recomputed `−4, −2, 2` for the three residue pairs), so `gcd(m,72) = 2`.
- **Row diameter.** `q_row ≥ 5184·ĥ(A)`.
- **Tame condition.** The additive reduction at `p ‖ 16d` gives a homomorphism `θ_p`, because no rational point meets the cusp. Then `t³ ≡ −1/y`, and `Σθ_p³ ≡ 0` is the leading term of `log Πr = 0`. As the report says, this condition removes no residue family.

The construction of unbounded families for the projected scalar tests is plausible but not re-derived. The exclusion does not use it.

## 4. The search

**Soundness.**
- **Primes.** All primes are verified prime (BPSW, deterministic below 2⁶⁴), with `16d` a square. They are far above `6d` and do not divide the generator denominators; the code checks this.
- **Reduction.** Reduction `E(Q) → E(F_p)` is a homomorphism. A rational packet with `r₁r₂r₃ = 1` reduces to the modular equation unless some reading is 0 or ∞.
  - A reading of 0 or ∞ means `ỹ ≡ ∓√(16d)`, and the batch inversion then **throws**, stopping the run.
  - A mark reducing to `O` gets reading 1, which agrees with the homogeneous equation.

  The three recorded outputs, and my replays, end with the normal summary line, so **no run stopped**.
- **Arithmetic.** Multiplication uses 128-bit products. Additions stay below `2⁶³`, and the second-prime sum below `2⁶⁴`. The group law never inverts zero: doubling a 2-torsion point returns `O` first. Hash lookups use exact keys.
- **Second prime.** The filter uses the homogeneous ordinate equation and is sound at any good prime.

**The `Y < Z` cut.** Suppose a packet has `X ≡ 0`, `Y ≡ R`, `Z := −W ≡ R`.
- If `Y` precedes `Z` in the coset order, the packet is found directly.
- If `Z` precedes `Y`, the negated packet `(−X, Z, −Y)` is found, and it is again a packet of the negated board.
- If `Y = Z`, then `W = −Y`: two opposite marks in one packet. The refereed no-opposites theorem (Programme B V; the Lean opposition theorem) excludes this.

Nothing is lost.

**Counts.** I recomputed `1,533,692,160` and `4,589,843,328` exactly from the coset sizes (48 or 49 values per coordinate class).

**False hits.** Each pair test hashes against the 2,400 zero-row labels, so about `1.1·10¹³` triples are tested per class at `p ≈ 1.15·10¹⁸`. The expected number of false hits is about `10⁻⁵`, matching the observed zeros. The single 68 hit is a genuine identity.

**The 68 survivor.** `2A = (32, −184)`, `2B = (−32/9, 872/27)`, `A + B = (−4, −32)`. Hence `(−2B, −2A, −A−B)` has ordinates `(−872/27, 184, 32)` with `e₂ = −1088 = −16·68` exactly. Its abscissae are `(−32/9, 32, −4)`, two negative, and negation does not change abscissae. So it lies on no positive board. It is the residue representative of the second family itself.

**Cross-checks.**
- **The author's**, at radius 144: Cayley readings, near `10⁶`, `--cross-check`. Replayed: 4, 10 and 6 triples agree, as stated.
- **Mine**, `direct_enumeration.py`, at radius 144, written from the definitions with no shared code. It enumerates every ordered triple `(X, Y, W)` from the zero, `R` and `−R` rows, for all admissible `R`, plus both signs of the second 68 family. It uses its own group law and the homogeneous equation `Y₁Y₂Z₃ + Y₁Y₃Z₂ + Y₂Y₃Z₁ + 16dZ₁Z₂Z₃ ≡ 0`, which has no square root and no degenerate case. At **five primes per class**, starting near `0.7, 1.5, 2.3, 3.1, 4.7 ·10⁶` (all different from the author's), its solution set equals the output of the author's binary up to negation and order **in all 15 cases**, with 2–18 solutions per prime. No opposite-mark solution occurred.
- **Full radius 1728.** The author's three runs, replayed at the author's primes, reproduce the recorded outputs exactly: pair counts, one hit and one survivor for 68, zero for 181 and 199. They take 89, 243 and 247 s. With a **fresh pair of primes** of my own (`p = 576460752303522263`, `q = 288230376151755157` for 68; `p = 576460752303522761`, `q = 288230376151754957` for 199), class 68 again leaves exactly `(−2B, −2A, −A−B)` and class 199 has no hit. No run stopped. ([`checks-replay.out`](checks-replay.out))

## 5. The open statement

§5 describes the residual set accurately: the Prior residue lattices minus the box, subject to the listed tests and the exact reconstruction. It correctly says no reduction to a finite search is known.

**The threshold sentence is correct.** The input is `h < 100·q` on either axis for boards of marked rank ≤ 2. It is refereed in the Gram-route reviews, part 4 claim 3, and Prior-free at marked rank exactly two (part 5). Gauss reduction gives `ĥ(aA+bB) ≥ ĥ(A)(a²+b²)/2 ≥ ĥ(A)·max(|a|,|b|)²/2`. So `100q ≤ ĥ(A)·1729²/2` gives `max(|a|, |b|) < 1729` for every mark. The thresholds are `q ≤ 3383`, `13,966`, `42,313` (`z_bound.py`).

The sharper reduced-form bound `ĥ ≥ (3/4)ĥ(A)·max²` would allow the weaker hypothesis `100q ≤ (3/4)ĥ(A)·1729²`. This is optional.

## 6. What the box means for Z

**A rigorous lower bound follows.** If a board in class `d` exists, some mark has `max(|a|,|b|) ≥ 1729`, by the box exclusion. For the Gauss-reduced basis, `ĥ(aA + bB) ≥ ĥ(A)(a² − |ab| + b²) ≥ (3/4)ĥ(A)·max(|a|,|b|)²`. Every mark satisfies `ĥ ≤ log H_L + 0.635` (Programme B I, refereed), where `H_L` is the largest coefficient of a primitive packet through it. The packet coefficients are products of two roots (grid dictionary), so `H_L ≤ Z²` for the largest root `Z` of the primitive board. Hence

```
2 log Z + 0.635 ≥ (3/4)·ĥ(A)·1729².
```

With the certified lower endpoints of `ĥ(A)` (`z_bound.py`):

| Class | `log Z ≥` | `Z >` | Prior table |
|---:|---:|---:|---:|
| 68 | 253,746 | `10^110,200` | `10^413` (zero axis `10^438`) |
| 181 | 1,047,486 | `10^454,917` | `10^2453` |
| 199 | 3,173,486 | `10^1,378,227` | `10^4850` |

**Conditions:**
- the Prior row residues;
- the exact search, with its modular certificates;
- Programme B's refereed upper bound, whose local inputs `Ξ₂ ≤ (1/3)log 2`, `Ξ₃ ≤ 0`, `Ξ_∞ ≤ (1/3)log(3/2)` are Prior, refereed there;
- the refereed grid dictionary.

A Prior-free cross-check of the leading term: Silverman's upper bound and the abscissa formula `x = 4Π_{j∼i}c_j/s²` with `s ≲ Z²` give `ĥ ≤ 2 log Z + O(1)` as well. I did not fix that constant.

## Findings

**(a) Clear defects:** none.

**(b) Fixable gaps (wording):**
1. **Coordinate count.** "all nine basis coordinates have absolute value at most 1,728" should read "both basis coordinates of all nine marks", or "all eighteen coordinates".
2. **Primality wording.** The report says the primes were certified by PARI, but `run_sieve.py` uses a deterministic Miller–Rabin valid below `2⁶⁴`. Both are fine; say which one the replay uses.

**(c) Optional:**
1. **Z bound.** State the lower bound of §6; it is the most usable consequence of the box.
2. **Threshold constant.** The §5 threshold can use `(3/4)ĥ(A)·1729²`.

## Paste-ready README row

| I | The three positive rank-two classes `d = 68, 181, 199` of semi-magic squares of nine distinct positive cubes: exact search in the Mordell–Weil lattice `E_d(Q) = ZA ⊕ ZB` (rank two, trivial torsion, index one, all re-certified by the referee). Using the earlier attack's row congruences modulo 72 (Prior), no board has both basis coordinates of all nine marks in `[−1728, 1728]`: for 181 and 199 not even one required transversal packet exists there (4,589,843,328 pair tests each, no hit); for 68 the only surviving packet `(−2B, −2A, −A−B)` is an exact packet with two negative abscissae. Consequently a board in these classes has largest root `Z > 10^110,200`, `10^454,917`, `10^1,378,227` respectively (from `2 log Z + 0.635 ≥ (3/4)ĥ(A)·1729²`). No class is decided at every height; bounding one axial diameter by `ĥ(A)·1729²/200` would close it | **Refereed** (no significant issue; the search replayed, re-run at the full radius with a fresh pair of primes for 68 and 199, and cross-checked by an independent direct enumeration at 15 primes). Inputs: the modulo-72 row residues (Prior); Programme B's mark-height bound (refereed, Prior local inputs) for the Z bound | not used | [`classical/rank2-classes/REPORT.md`](classical/rank2-classes/REPORT.md), [`reviews/rank2-classes/REVIEW.md`](reviews/rank2-classes/REVIEW.md) |

## Statements safe to put in the README

- **Refereed (exact computation, independently re-certified).** For `d = 68, 181, 199`:
  - `E_d : y² = x³ + 16d` has `E_d(Q) = ZA ⊕ ZB` with the stated generators;
  - rank exactly two, with the 2-descent upper bound computed using unconditionally certified class groups;
  - trivial torsion;
  - index one;
  - `A, B` Gauss-reduced.
- **Refereed (exact computation with modular certificates; Prior input: the earlier attack's row congruences modulo 72).** No positive board of nine distinct cubes in these classes has all eighteen basis coordinates of its marks in `[−1728, 1728]`. For 181 and 199 no required transversal packet exists in that box. For 68 the only one is `(−2B, −2A, −A−B)`, whose abscissae are not all positive.
- **Refereed (written deduction; Prior inputs: the row congruences and Programme B's local height bounds).** A board in class 68, 181 or 199 has largest root `Z > 10^110,200`, `10^454,917` or `10^1,378,227`.
- **Refereed (written deduction).** At marked rank two, a bound `q ≤ ĥ(A)·1729²/200` on either axial diameter places a board inside the excluded box.
- **Must stay:** "no class is decided at every height".

## Not checked

- The Prior row-residue proof itself (the earlier attack's).
- The §3 construction of unbounded families for the projected scalar tests.
- The §2 reconstruction test beyond its algebra; it is not used by the exclusion.
- The earlier forced-axis exclusion of `−199`. Its rank and torsion are checked: `signed.gp` gives rank 0, 0, 2 and trivial torsion for `−68, −181, −199`, with certified class groups, as §1 says.

## Reproduction

`lattices.gp` needs PARI/GP 2.17 or later (`gp -q -s 200000000 lattices.gp`); it takes 1 s. The two Python scripts need NumPy and SymPy. `direct_enumeration.py d 144 START SIEVE` compares against a compiled copy of the author's `sieve.cpp`; it takes seconds. The author's full-radius runs take 1.5 min (68) and about 4 min (181, 199) each.

```sh
gp -q -s 200000000 lattices.gp
gp -q -s 200000000 signed.gp
python3 -B z_bound.py
for d in 68 181 199; do python3 -B direct_enumeration.py $d 144 1500000 <path-to-compiled-sieve>; done
```
