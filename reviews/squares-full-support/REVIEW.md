# Referee report: global descent for full-support axial relations (`squares/full-support`)

**Reviewed** (commit `98d58aa`, files unchanged since): [`squares/full-support/REPORT.md`](../../squares/full-support/REPORT.md),
with `descent.py`, `direct_check.py`, `overlap.gp`, `overlap_check.py`, `residual-descent-251.csv`, `direct.out`,
`overlap.out` and `overlap-check.out`.

This is an adversarial review by a referee independent of the author. My files here share no code with the author's:
- [`replay.py`](replay.py), output [`replay.out`](replay.out). It recomputes the test schedule for all 14,560 profiles and the surviving sign choices on a seeded sample of 232 profiles. It also cross-checks my chart enumeration against a literal one and replays the `(6,1,7)` residue.
- [`witnesses.gp`](witnesses.gp), output [`witnesses.out`](witnesses.out): the two denominator witnesses over `F_p`, plus explicit `p`-adic boards lifting them.
- [`finite_overlap.gp`](finite_overlap.gp), output [`finite_overlap.out`](finite_overlap.out): the resultants that confine such witnesses to finitely many good primes.
- [`lemmas.gp`](lemmas.gp), output [`lemmas.out`](lemmas.out): the local lemmas behind (i) and (iv), tested on local data.

## Verdict

**No clear defect. Claims (i), (ii) and (iv) hold as stated. Claim (iii) is correct but understates how far a repair can reach.** I tried to break each claim and could not break any of them.

- **(i) Holds.** I re-derived:
  - the signed unit identities and the canonical half relation (§2);
  - the depth and splitting lemmas (§3);
  - the conic character and its exceptional set (§4).

  I found no gap. Each local lemma passes every test on local data (§1 below).
- **(ii) Holds, as a statement about the tests actually run.** My independent code reproduces the author's schedule on all 14,560 rows with no mismatch: 5,695 tested, 8,865 with no test, 197 all-column and 175 centre-column. It also reproduces "all four sign choices survive" on a seeded sample of 232 profiles. Of these, 209 have a scheduled test, for 1,501 single-prime tests in all. The report's own wording ("these restrictions") is accurate. The README row should name the schedule, because "quadratic-unit descents exclude no profile" reads as a general claim.
- **(iii) Correct but understated; this is the one finding with consequences.** Both witnesses are correct. I built 7321-adic and 521041-adic boards, with all nine cells nonzero squares, on which both odd division denominators have valuation exactly one. So exact coprimality fails, and the two-support proof does not carry over **unchanged**.

  But the failure is limited. At a good prime a shared factor forces all three marks to reduce to torsion with abscissae in progression. Such a prime must divide one of three explicit **nonzero** resultants:
  - `(2,3,5)`: `{13, 59, 349, 1021, 7321, 9349, 190979, 1310999}`;
  - `(2,5,3)`: `{37, 151, 479, 1021, 1789, 3433, 107339, 521041}`.

  The author's `overlap.gp` already searches only these primes. Nothing in the report rules out a descent with these finitely many primes added to the twist set. §6's "common-factor control … remains open" overstates what is open for this pair.
- **(iv) Holds.** I re-derived every all-height restriction of §6. The congruences hold on all local data up to 3000, but they are not sharp. The same argument gives more: every content prime of the coefficient-3 row is a prime at which `3X⁴ − 6X² − 1` has a root. This removes 52 of the 99 primes `≡ 1 mod 12` below 3000 for `(2,3,5)`, and 26 of the 101 primes `≡ ±1 mod 24` for `(2,5,3)`. Closed forms are in §4 below.

| Claim | Verdict | Level |
|---|---|---|
| (i) `|c_i| = 1` forces `g_i = 1` | **Correct as stated** | Written proof, re-derived |
| (i) `|c_i| = ℓ^k`, `ℓ ≡ 3 mod 4`: content primes `p ≠ ℓ` split in `Q(√ℓ)`; the residue consequence at `ℓ ≡ 7 mod 8` | **Correct as stated** | Written proof, re-derived. Lemma tested on 1,712 curves (922 with `ℓ`-torsion), no violation |
| (i) conic discriminant: column contents square mod `q` under the stated exceptional-prime hypothesis | **Correct as stated** | Written proof, re-derived. Conic–line lemma tested on 8,918 cases, no violation |
| (i) signed unit identities; canonical half relation `Σ c_i H_i = O` | **Correct as stated** | Written proof, re-derived |
| (ii) through 251, the 5,695 tested profiles all survive with all four signs; the other 8,865 are untested | **Correct as stated, for the scheduled tests** | Exact computation. Schedule recomputed for all rows; survival reproduced on 232 profiles by independent code |
| (ii) `(6,1,7)` at 73, chart `(3,15,6)`, excluded | **Correct** | Reproduced |
| (iii) witnesses at 7321 and 521041; local lifts with valuation one | **Correct** | Verified directly; five `p`-adic boards per witness |
| (iii) "the two-support coprimality proof does not carry over" | **Correct with repairs**: true for the unchanged proof, but at good primes the common primes form an explicit finite set | Derived here, with resultants |
| (iv) `g_-² ∣ y(P_-)`; `ĥ(P_-) ≥ (log M_-)/8`; content primes `1 mod 12` / `±1 mod 24`; signed gcd a norm from `Z[√3]` | **Correct as stated** (necessary conditions; sharper form below) | Written proof, re-derived; tested on local data |
| (iv) both profiles remain open | **Correct** | — |

## 1. Claim (i): the positive restrictions

**§2, signed unit identities: re-derived, correct.** Strip a line by its signed gcd `G ≡ 1 mod 4`. The stripped roots `l, b, r` are odd, `≡ 1 mod 4` and pairwise coprime.

- **Over `Z[√2]`.** Take an endpoint `u` and the centre `v`. A common factor of the conjugates of `u + √2 v` divides `2u` and `2v`, and the norm `u² − 2v² = −w²` is odd, so the conjugates are coprime. The negative norm forces an odd power of `1 + √2`. Write `(u + √2 v)/(1 + √2) = (2v − u) + √2 (u − v)`. Its real part is `≡ 1 mod 4` and its irrational part `≡ 0 mod 4`. Now take `±(x + √2 y)²` with `x` odd. Its irrational part `2xy` is `0 mod 4` exactly when `y` is even, and then its real part is `±1 mod 4`. This forces the sign `+`.
- **Over `Z[i]`.** `(l + ir)/(1 + i)` has odd real part `(l + r)/2` and even imaginary part. `i` times a Gaussian square has the opposite parity pattern. So the element is `±w² = (w or iw)²`.

**The halving formula.** For `1, 5, 7` and `D = 24`, `H = (72, 576)` doubles to `(25, 35) = (b², lbr)`. The identity is polynomial, so it holds for every choice of signs.

**The canonical half relation.** The halves are odd on `E_{D/4}` and reduce to `(1,1)`, a smooth point of `y² = x³` over `F_2`. All three nontrivial 2-torsion points reduce to the cusp. So `Σ c_i H_i ∈ E[2] ∩ E_0 = {O}`. This holds for any integral Weierstrass equation, as in `THEOREM.md`, Local group facts.

**§3, depth: re-derived, correct.**
- At `p | D`, at most one `M_i` is divisible by `p`. For odd `p`, two of them would give `p | S`. For `p = 2`, all `M_i` are odd.
- The other marks sit at formal depth `d_p/2` on `Y² = X³ − X` over `Q_p(√D)`. The depth subgroup is closed under the relation, so every `[c_i]P_i` has depth at least `d_p/2`.
- If `|c_i| = 1`, then `v(X(P_i)) ≤ −d_p` forces `p ∤ M_i`, so `g_i = gcd(M_i, D) = 1`.
- If `p | g_i` and `p ∤ c_i`, a unit multiple keeps the depth `(d_p − l)/2`, so `l ≥ d_p`. Then `v_p(g_i) = d_p` is even.
- The rescaled mark is integral on `E_{D'}`, which has good reduction, and its reduction is a nonidentity point of order dividing `|c_i|`. For odd `c_i` this forces `l = d_p`, since `l > d_p` gives `(0,0)`.

**The splitting argument**, for `|c_i| = ℓ^k`:
- `p = ℓ` cannot occur, since `p ∤ c_i`.
- Inert `p ≡ 3 mod 4`: `#E(F_p) = p + 1`, so `p ≡ −1 mod ℓ`, and `(ℓ/p) = −(p/ℓ) = −(−1/ℓ) = 1`.
- Split `p ≡ 1 mod 4`: `[i]` is defined over `F_p`, and `E(F_p)[ℓ]` is a nonzero `Z[i]/ℓ = F_{ℓ²}`-subspace of a one-dimensional space. So all of `E[ℓ]` is rational. The Weil pairing then gives `p ≡ 1 mod ℓ`, hence `(ℓ/p) = 1`.

**The residue consequence at `p = ℓ ≡ 7 mod 8`.**
- For each `q | G_i`, `(q/p) = (−1/q)`.
- Since `G_i ≡ 1 mod 4`, its sign equals `χ_4(|G_i|)`, and `(−1/p) = −1`. Hence `(G_i/p) = 1`.

**Tested on local data** ([`lemmas.out`](lemmas.out), part 1). The test covers `ℓ ∈ {3, 7, 11, 19, 23, 31, 43, 47}`, the 428 primes `5 ≤ p ≤ 3000` and four twists `D'` each. 922 curves have an `ℓ`-torsion point. All 922 satisfy `(ℓ/p) = 1`, and also `p ≡ −1 mod ℓ` when inert, and `ℓ² | #E` with `p ≡ 1 mod ℓ` when split. **0 violations.**

**§4, column character: re-derived, correct.** Setting: `p | G'_j` and `p ∤ D`, and the marks reduce to `T = (−jD, 0)`. The coefficient sum is even, so `Σ c_i (P_i − T) = O`. The cells are integer squares, so `l` and `s` are even.

**Case `l < s`.**
- After alignment, the log of `P_i − T` is `κ u_i (1 + O(p))`, with `u_± = u_0 ± S/(2u_0) + O(S²/u_0³)`.
- The relation then has leading terms `C κ u_0` at valuation `l/2` and `κ (c'_+ − c'_-) S/(2u_0)` at valuation `s − l/2 > l/2`.
- The higher log terms add only `O(p)` relative to the first differences, since `n − 1 − v_p(n) ≥ 1` for `p ≥ 3`.
- So either `p | C ≠ 0`, or `C = 0` and `p | c'_+ − c'_-`.

**Case `l ≥ s`.** Dividing by `p^{s/2}` gives a nonzero point on `u_-² + u_+² = 2u_0²` that also lies on a signed line. Eliminating `u_0` gives the binary discriminant `4c_0²Δ`, and eliminating `u_-` gives `4c_-²Δ`; I recomputed both.

**The scheduled test, `+q` with `q ≡ 1 mod 4`.** Every prime `p | G'_j` has `(q/p) = 1`:
- if `p` is not exceptional, this comes from `Δ`;
- if `p` is exceptional, it comes from the hypothesis;
- `p ∈ {2, 3}` and `p ≡ 3 mod 8` cannot divide a root;
- `p = q` means the column vanishes mod `q`.

Hence `(G'_j/q) = (±1/q) = 1`.

**The scheduled test, `−q` with `q ≡ 7 mod 8` (centre column).** Its content primes are `1 mod 4`, because `±D` are both unit squares there. So `G'_0 > 0` and `(−q/p) = (q/p) = (p/q)`.

**Tested on local data** ([`lemmas.out`](lemmas.out)).
- **Part 3, the conic–line lemma**, run exhaustively over `5 ≤ p ≤ 53` and all coprime magnitudes up to 9: 8,918 cases. A solution exists exactly when `Δ` is a square or zero, so the lemma is also sharp there. **0 violations.**
- **Part 4, the translation mechanism**, on 72 `p`-adic points: `depth(P − T) = v(u)`, and the vanishing cell has valuation `2·depth`. **0 failures.**

## 2. Claim (ii): the negative statement

**What exactly was tested.** I recomputed the schedule from the definitions, using only the menu and the coefficients. "Excludes no whole profile" refers to these tests and no others:
1. rows with `|c_i| = 1`, at every prime `5 ≤ p ≤ 251` with `p ≢ 3 mod 8`;
2. rows with `|c_i| = ℓ^k` and `ℓ ≡ 7 mod 8`, at `ℓ` only (through norm 74: `7, 49, 23, 31, 47, 71`);
3. one column prime `q ≤ 251`, when the signed squarefree part of `Δ` is `q ≡ 1 mod 4` (all three columns) or `−q` with `q ≡ 7 mod 8` (centre column), and the exceptional primes pass.

At each scheduled prime the test asks for one chart `(m, D, S)` mod `p` such that:
- all nine cells are squares (zero allowed);
- the signed roots satisfy the unit identities of the fixed lines;
- the relation holds: the exact half relation on good reduction, the mark relation on the cusp, and the first-digit rule on coincident unit-ordinate discs.

**Every concession is sound.**
- Zero counts as a square. This is correct, since the quantity being tested may vanish at the prime above `p`.
- Cusp charts with a singular mark are kept.
- On the cusp, the mark relation is twice the half relation whenever the halves are smooth, so nothing is lost there.
- Different primes are linked only through the global sign.

So this is an honest negative result about these tests, not about quadratic-unit descents in general. The report says "these restrictions"; the README row should say the same.

**Reproduction** ([`replay.out`](replay.out), 106 s, peak 36 MB):
- **A. Schedule, all 14,560 rows.** My schedule agrees with the author's table on every row: the number of scheduled primes, the column prime and the column type. Totals: 5,695 tested, 8,865 untested, 197 all-column, 175 centre-column; 21 of the 29 rows of norm ≤ 10 are tested. The author's table has no first-obstruction entry and four signs on every row.
- **B. Survival.** The seeded sample has 232 profiles: all 29 of norm ≤ 10, 40 all-column, 40 centre-column, 110 row-only and 15 untested, with 209 tested. Every profile keeps all four signs, with **0 disagreements** with the author's table.
- **B′. The tests are not vacuous.** For example:
  - `(1,4,±59)` at 193: of 594 charts, 54 pass the bare relation and 5 survive the unit tests;
  - `(6,1,7)` at 73: 22 pass the bare relation and 10 survive.
- **C. My chart reduction.** I compared projective points times `F_p^*/F_p^{*4}` against all of `F_p³` at `5, 7, 13, 17, 23`. All **820 comparisons agree**.
- **D. The residue.** At `(3,15,6)` the bare relation holds for all four signs, and the unit test on the coefficient-one row removes all four. This reproduces the report's exclusion of this chart. The report's root-sign argument is correct: `−1` and `2` are squares mod 73, and the norm is minus a square.

**Weak concern.** The author's "independent" `direct_check.py` shares the test design with the screened code: the half formula, the phase rule and the cusp convention. It also imports the screened code for the comparison. Agreement there, and with my code, confirms the implementation. The design itself is confirmed by the derivations in §1, not by these comparisons.

**Remark.** The input is the 14,560 full-support rows of `residual-74.csv.gz`. The current list, after the sieve referee's deeper cusp tests, has 14,531 (`squares/OBSTRUCTION.md`). Statements "of the 14,560" therefore concern a superset. This does not affect the negative result.

## 3. Claim (iii): the denominator witnesses

**Direct verification** ([`witnesses.out`](witnesses.out)). I used PARI's group law, not the author's addition code. Each displayed triple:
- lies on `E_1`, with distinct abscissae in progression;
- has exact orders `(2,3,5)`, resp. `(2,5,3)`;
- consists of doubles. I found a half from the 2-division quartic `(x² + 1)² − 4x_P(x³ − x)`, independently of the cell-root formula;
- has all nine cells square;
- has the two odd abscissae as simple zeros of `ψ_3` and `ψ_5`, away from the branch values.

**The local claim, made explicit.** For each witness I built five `p`-adic points on `{2P_- + aP_0 + bP_+ = O, X_- + X_+ = 2X_0}`. I put `P_- = T + C` with `C` of depth one, then solved for `X_0` in the residue disc by a secant iteration. In every case:
- the relation holds to depth at least 34 at precision `p^40`;
- all nine cells are nonzero `p`-adic squares;
- `v_p(ψ_a(X_0)) = v_p(ψ_b(X_+)) = 1`;
- `[2]P_-`, `[a]P_0` and `[b]P_+` all have depth one.

This confirms the paragraph "Proved here, local scope". In fact all **three** denominators share `p`. My solvability condition, `a·y_+ + 2b·y_0 ≢ 0 mod p`, is the same quantity the author checks as the order-two tangent slot.

**What the witnesses show.** They refute exact coprimality of the two odd evaluations, which is the property the two-support proof uses.

**What they do not show.** They do not show that no descent exists, and the report does not claim that. Nor do they show that coprimality fails at infinitely many primes. At good primes it cannot:
- Let `p` be odd with `p ∤ D` and `p ∤ abc`, and suppose `p` divides both odd denominators.
- Then `P_0` and `P_+` reduce to torsion of orders dividing `a` and `b`, and the relation forces `P_-` into `E[2]`.
- The normalised abscissae are independent of the twist and in progression mod `p`. So `p | Res_x(ψ_a(x), ψ_b(2x − e))` for some `e ∈ {0, ±1}`.

All six resultants are **nonzero** ([`finite_overlap.out`](finite_overlap.out)). Their odd prime factors are:
- `(2,3,5)`: `13, 59, 349, 1021, 7321, 9349, 190979, 1310999`;
- `(2,5,3)`: `37, 151, 479, 1021, 1789, 3433, 107339, 521041`.

The author's `overlap.gp` computes exactly these resultants and reports the first prime that carries a witness. For `(2,5,3)` this is the largest prime in the list. So the coprimality argument fails only on an explicit finite set of good primes, together with `2, 3, 5`. At `p | D`, the homogenized forms are units unless `p | M_i`, which is the content case handled by §3.

**Repair.** The report and the README row should say two things: exact coprimality fails, and at good primes the common factors of these two evaluations lie in the finite sets above. §6's sentence "a common-factor control linking the two independent evaluations … remains open" should be narrowed. What remains open is whether a descent with these extra twist primes excludes the profiles, together with the analogous numerator–denominator pairs. For those pairs the same argument applies: a common prime forces a torsion triple in progression, of orders dividing `2c_i`. I did not compute their resultants.

## 4. Claim (iv): restrictions for `(2,3,5)` and `(2,5,3)`

**Re-derived, all correct.**
- **The coefficient-2 row.** Take `p | g_-`. The rescaled mark reduces to a 2-torsion point `T`. `Q = P'_- − T` has `[2]Q = [2]P'_-`, of depth at least `d_p/2`, so `Q` has the same depth.
- **Its cells.** `x(Q + T) − e = (e − e')(e − e'')/(x(Q) − e)` gives `v_p(x(P'_-) − e) ≥ d_p`. So one left cell has valuation at least `2d_p`, and the other two exactly `d_p`. Hence `v_p(y²) ≥ 4v_p(g_-)`, i.e. `g_-² ∣ y(P_-)`.
- **The height bound.** `g_-² ≤ |y| < M_-^{3/2}` gives `M_-/g_- > M_-^{1/4}`, and with `h_- ≥ ½ log(M_-/g_-)` (`THEOREM.md`) this is `ĥ(P_-) > (log M_-)/8`.
- **The coefficient-3 row.** Its content primes split in `Q(√3)`: this is §3, and `3 ≡ 3 mod 8` cannot divide a root.
  - In 235, the outer rows force `(−1/p) = 1`, which gives `1 mod 12`.
  - In 253, the other rows `≡ −S, −2S` force `(2/p) = 1`, which gives `1, 23 mod 24`.
- **The norm.** `Z[√3]` has class number one, and its fundamental unit `2 + √3` has norm `+1`. The norm of a generator above split `p` is `+p` if `p ≡ 1 mod 3` and `−p` otherwise. On both residue lists this sign is `χ_4(p)`, so the signed gcd `G ≡ 1 mod 4` is a norm from `Z[√3]`.
- **No further characters.** `Δ = 49` and `1`, so §4 gives no character. The coefficients `2, 3, 5` give no fixed row character usable by the unit tests: none is `±1`, and none is `ℓ^k` with `ℓ ≡ 7 mod 8`.

**A sharper all-height form.** I derived this here; the report does not state it. For `p | g_i` with `|c_i| = 3`, the reduction of the rescaled mark has exact order 3. So its normalised abscissa is a root of `ψ_3 = 3X⁴ − 6X² − 1` mod `p`. Being of odd order, it is automatically a double, so its three cells have one quadratic character; this was checked on all 406 roots up to 3000, [`lemmas.out`](lemmas.out) part 5. Hence:

> every content prime `p` of the coefficient-3 row has a root of `3X⁴ − 6X² − 1` modulo `p`.

The roots satisfy `X² = (3 ± 2√3)/3`, and `2 + √3 = (1 + √3)²/2`, so a root exists exactly when `2√3` is a square mod `p`. Combined with the conditions from the other rows, this gives closed forms:
- **`(2,3,5)`:** `p ≡ 1 mod 12` and `(2/p) = (√3/p)`, where `(√3/p) = 3^{(p−1)/4} mod p`.
- **`(2,5,3)`:** `p ≡ 23 mod 24`; or `p ≡ 1 mod 24` with `3` a quartic residue.

**Tested on local data** ([`lemmas.out`](lemmas.out), parts 2 and 6). At each prime `5 ≤ p ≤ 3000` I tested for local data. This means a 3-torsion double with three nonzero square cells on some twist `E_{D'}(F_p)`, plus the residue condition on the other rows.

| Profile | Primes with local data | Outside the report's classes | In the classes but without local data | Local data ⇔ `ψ_3` root ∧ row condition | Closed form agrees |
|---|---:|---:|---:|---|---|
| `(2,3,5)` | 47 | 0 | 52 (first: 13, 73, 97, 109) | yes | yes, for every `p ≤ 3000` |
| `(2,5,3)` | 75 | 0 | 26 (first: 73, 97, 241, 337) | yes | yes, for every `p ≤ 3000` |

The report's congruences are therefore correct necessary conditions, and the `ψ_3` form is strictly stronger. The witnesses' `p`-adic points also show the 2-row mechanism: the left cell near the 2-torsion abscissa has valuation exactly `2 × depth`.

**Both profiles remain open.** Correct. The genus argument behind Faltings is a written proof that the profile-curves referee checked for consistency, as the report says.

## 5. Findings by category

**(a) Clear defects.** None.

**(b) Fixable gaps.**
1. **Claim (iii) is understated.** At good primes, the common primes of the two odd denominators lie in an explicit finite set of resultant primes (§3 above). The report and the README row should say so. §6's open statement should be narrowed to the descent with these extra primes and to the numerator–denominator pairs.
2. **The README row's wording.** "They … exclude no whole profile" should become "the scheduled single-prime tests through 251 exclude no profile", with the schedule named: coefficient-one rows; `ℓ^k` rows with `ℓ ≡ 7 mod 8`, at `ℓ`; one conic column prime. The row should also state that 8,865 profiles have no test.

**(c) Weak concerns.**
- The author's direct check shares the test design with the screened code. My re-derivation and independent re-implementation mitigate this.

**(d) Optional remarks.**
- **A sharper form of (iv).** The `ψ_3`-root form of §4 above is a strictly stronger all-height restriction on the 3-row content primes. It comes from the same argument, at no extra cost. The same holds in §3 generally: `(ℓ/p) = 1` is the quadratic shadow of "`ψ_ℓ` has a root mod `p`", and of full rational `ℓ`-torsion on a twist at split `p`.
- The input (14,560) is a superset of the current full-support list (14,531).
- These tests rarely separate the four global sign choices: in most sampled cases the chart counts are identical across signs (B′). "All four signs survive" therefore adds little beyond "the profile survives".

## Safe statements

1. **Restrictions from the relation.** Take any primitive board and any full-support axial relation `Σ c_i P_i = O`.
   - If `|c_i| = 1`, then `g_i = 1`.
   - If `|c_i| = ℓ^k` with `ℓ ≡ 3 mod 4` prime, every prime `p | g_i` with `p ≠ ℓ` has `(ℓ/p) = 1`. If moreover `ℓ ≡ 7 mod 8` and the row is nonzero mod `ℓ`, then `(G_i/ℓ) = 1`.
   - Suppose the signed squarefree part of `2(c_-² + c_+²) − c_0²` is a prime `q ≡ 1 mod 4`, or `−q` with `q ≡ 7 mod 8`. Suppose also that every exceptional prime `p ∉ {2, 3, q}` with `p ≢ 3 mod 8` has `(±q/p) = 1`. Then every column content nonzero mod `q` is a nonzero square mod `q`; in the `−q` case this holds for the centre column.

   **Written proofs, refereed.**
2. **The negative result.** The scheduled single-prime unit tests through 251 remove residue charts, but exclude no profile and no global sign choice. 5,695 of the 14,560 full-support residual profiles have a scheduled test; the other 8,865 have none. **Exact computation. The schedule is reproduced on all rows, and survival on 232 profiles (209 tested), by independent code.**
3. **Coprimality in `(2,3,5)` and `(2,5,3)`.** Exact coprimality of the two odd division denominators fails locally at 7321, resp. 521041, on boards whose nine cells are nonzero `p`-adic squares. At good primes such common primes lie among the odd prime factors of three explicit nonzero resultants per profile (listed in §3). **Verified directly; the finiteness is derived here.**
4. **Restrictions in `(2,3,5)` and `(2,5,3)`, at every height.**
   - `g_-² ∣ y(P_-)` and `ĥ(P_-) > (log M_-)/8`.
   - Every content prime of the coefficient-3 row is `≡ 1 mod 12`, resp. `≡ ±1 mod 24`, and its signed gcd is a norm from `Z[√3]`.

   **Written proofs, refereed.** Sharper, **derived here and checked on local data**: `3X⁴ − 6X² − 1` has a root modulo every such prime. In closed form this is `(2/p) = (√3/p)` for `(2,3,5)`; for `(2,5,3)` it is `p ≡ 23 mod 24`, or `p ≡ 1 mod 24` with `3` a quartic residue. Both profiles remain open.

## Paste-ready README row

```
| II | Magic squares of squares, a global descent for full-support relations: a mostly negative result. At every height: a row whose relation coefficient has magnitude one has content one; for a coefficient `±ℓ^k` (`ℓ ≡ 3 mod 4` prime) every content prime `p ≠ ℓ` of its row splits in `Q(√ℓ)`; when the conic discriminant `2(c₋²+c₊²)−c₀²` has squarefree part a suitable prime `±q`, the column contents (all columns, resp. the centre column) are squares modulo `q`. The scheduled single-prime unit tests built on these (coefficient-one rows at every split prime `≤ 251`, `ℓ^k` rows with `ℓ ≡ 7 mod 8` at `ℓ`, one conic column prime) remove residue charts, for example `(6,1,7)` at 73, but exclude no profile: 5,695 of the 14,560 full-support residual profiles have such a test and all survive under all four global sign choices; the other 8,865 have none. For `(2,3,5)` and `(2,5,3)` exact coprimality of the two odd division denominators fails (7321-adic, resp. 521041-adic boards with both of valuation one), so the two-support proof does not carry over unchanged; at good primes such common primes lie in an explicit finite set of eight resultant primes per profile. New all-height restrictions there: `g₋² ∣ y(P₋)`, hence `ĥ(P₋) > (log M₋)/8`; every content prime of the coefficient-3 row is `1 mod 12` (resp. `±1 mod 24`), `3X⁴−6X²−1` has a root modulo it, and the row's signed gcd is a norm from `Z[√3]`. Both profiles remain open | Written proofs and exact computation; **refereed** (no clear defect; §2–§4 and §6 re-derived and their lemmas tested on local data; schedule recomputed for all 14,560 rows and survival reproduced on 232 profiles by independent code; both witnesses verified and lifted `p`-adically). The finite set of common primes and the `3X⁴−6X²−1` condition were added by the referee | index 2: refereed | [`squares/full-support/REPORT.md`](squares/full-support/REPORT.md), [`review`](reviews/squares-full-support/REVIEW.md) |
```

## Replay

From the repository root, with Python 3 and PARI/GP:

```bash
scratch="$(mktemp -d)"
nice -n 19 python3 -B reviews/squares-full-support/replay.py --sample 110 > "$scratch/replay.out"
nice -n 19 gp -fq < reviews/squares-full-support/witnesses.gp > "$scratch/witnesses.out"
nice -n 19 gp -fq < reviews/squares-full-support/finite_overlap.gp > "$scratch/finite_overlap.out"
nice -n 19 gp -fq < reviews/squares-full-support/lemmas.gp > "$scratch/lemmas.out"
```

The committed `replay.out` also records the elapsed time and peak memory, through a resource wrapper. A plain run omits that last line. The `.out` files of the PARI scripts omit PARI's stack-size warning.
