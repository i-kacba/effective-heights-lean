# Referee report: exact one-axis profile restrictions in the mixed-rank sector

Under review: [`squares/profiles/REPORT.md`](../../squares/profiles/REPORT.md) as committed on `main` at `b6f2543`,
with `profile_sieve.py`, `crosscheck.py`, the three data files and the two logs in that folder (unchanged since).
Neighbouring reports read for consistency only (both under separate review):
[`squares/sector23/PART2.md`](../../squares/sector23/PART2.md) and
[`squares/profile-curves/REPORT.md`](../../squares/profile-curves/REPORT.md).

**State of the checks.** Every computation named here had finished before this report was written. Nothing is left
running.

## Verdict

**Claims (i) and (iii) hold, and so does claim (ii) in the form the report states it: at one designated prime
per profile. The README's reading of (ii), "no test at a single prime, of any depth, excludes a residual
profile", is false. The same 2-adic and 3-adic tests, run with one or two more digits, exclude 29 of the
14,663 residual profiles.**

1. **Claim (i), the census, is right as an exact computation at the stated precision** (2-adic logarithm modulo
   `2^9` on charts modulo `2^10`, 3-adic modulo `3^5`, odd primes up to 947). I wrote my own direct
   implementation from the definitions. It shares no code with `profile_sieve.py`, `crosscheck.py` or
   `check_certificate.py`, and it computes the cusp logarithms from the group law, not from the author's
   series. I ran it on **all** 176,161 primitive profiles of norm 5 to 74 at every prime up to 947. The survivor
   set is **identical** to `residual-74.csv.gz`: 14,663 profiles, every per-norm count equal, the same three
   profiles at norm five. These counts were recomputed and agree: the 177 removals by the zero-sum digit at 3,
   including `(1,4,5)`, and none by the analogous digit at 2; the 18,941 left after the small primes; every
   number in §1; all 14,663 values of `A`; and the centre floors (1525 at norm five; `1.54·10^49` to
   `2.03·10^56` at norm 74). I re-derived every new predicate of §§2–3 (the higher cusp digits, the zero-sum
   digit at 3 and at 2, the valuation gate, the rigid signs for 9 and 27, the critical extra digit and the
   torsion cone). Each is a necessary condition for a genuine board, and none assumes a sign, orientation or
   primitivity property that a genuine board might fail.
2. **Claim (ii) is correct as stated in the report.** Each residual profile has a certified good prime (31
   distinct certificates, primes from 11 to 3067), and the local construction and the jet argument are right. I
   verified all 14,663 certificates with my own `F_p` arithmetic. I also built the `p`-adic families numerically
   for 74 sampled certificates (65 profiles, all three of norm five, every certificate prime above 500): the
   relation holds to `p^32`, all nine cells are squares and `D'(0) = D(0)Δ/C mod p`. The step to "no
   single-prime test excludes a residual profile" holds only at the designated prime (§2 (a) below).
3. **Claim (iii) is correct.** I verified symbolically, for `n = 5` and `n = 29`, the Pell boundary board, the
   expansion `S(D) = S_0 + (n² − n^{-2})D²/5 + O(D⁴)`, the displayed second-order coefficient and the
   opposite-axis conditions. The countable-exceptional-word step is routine but only sketched (§2 (b) 3).
4. **The two neighbouring reports agree with this one** on every overlapping statement (§5).

| Claim | Verdict | Level after this report |
|---|---|---|
| (i) 14,663 residual profiles of norm ≤ 74; three at norm five; 177 removed by the zero-sum digit at 3, including `(1,4,5)` | Correct, at the stated precision | **Exact computation, reproduced in full by an independent direct implementation** (referee). Predicates: **written proofs, refereed** |
| (i′) The count is minimal for local tests at 2 and 3 | **Not claimed by the report, and false**: 29 more profiles fall at `2^11` / `3^6` | Exact computation (referee; reproduced with the author's own code) |
| (ii) For each residual profile, at a certified good prime, exact local families realise ranks (2,3) at every large opposite depth | Correct | **Written proof, refereed**; all certificates replayed; 74 families constructed numerically |
| (ii′) Hence no single-prime test of any depth excludes a residual profile | **False** as a statement about arbitrary primes; true at the designated prime | — |
| (iii) Pell profiles `(0,n,1)`: exact mixed-rank local points at every completion, for each fixed profile | Correct | **Written proof, refereed** (one routine step sketched); expansions checked symbolically |
| §4 size floors (`A`, `R`, centre floor) | Correct | Certified lower bounds, recomputed |
| §4 opposite content split | Plausible | Read, not checked line by line; it enters only the CSV floors, not the census |

## 0. What was done

All scripts are in this folder; outputs are in the `.out` files of the same name.

| Script | Content | Output |
|---|---|---|
| [`direct_sieve.py`](direct_sieve.py) | Independent direct implementation, from the definitions, of the old and the strengthened one-axis sieve (stdlib Python; imports nothing from `squares/`). Cusp logarithms are `t([p^r]P)/p^r`, computed with exact rational chord-and-tangent arithmetic; `r` and `r+1` must agree. Odd-prime charts are re-enumerated from the nine square conditions. The torsion cone is tested by brute force over the `p+1` points of the coefficient line, not by the report's discriminant formula. The general charts are evaluated either by explicit point additions (`--slow`) or through an explicit isomorphism `E(F_p) ≅ Z²/L` | [`direct_sieve_74.out`](direct_sieve_74.out), [`direct_sieve_74_shards.out`](direct_sieve_74_shards.out), [`direct_sieve_small.out`](direct_sieve_small.out) |
| [`combine_shards.py`](combine_shards.py), [`stage_counts.py`](stage_counts.py) | Exact set comparison with `residual-74.csv.gz`; the §3 stage counts and the table of cumulative counts | [`direct_sieve_74.out`](direct_sieve_74.out), [`stage_counts.out`](stage_counts.out) |
| [`report_numbers.py`](report_numbers.py) | §1 counts; §3: the 177 (and 0 at 2) on the original tables; §4: `A` for all residual rows (own charts and parities), `R`, and centre floors by integer bisection on 205 rows | [`report_numbers.out`](report_numbers.out) |
| [`precision_probe.py`](precision_probe.py), [`precision_detail.py`](precision_detail.py) | The same cusp tests at `2^11` (charts mod `2^12`) and `3^6` (charts mod `3^6`) on the residual list. Checks: which single place excludes; a second log method (the series of `dx/2y`, summed here); independence of the chart lift | [`precision_probe.out`](precision_probe.out), [`precision_detail.out`](precision_detail.out) |
| [`author_code_high_precision.py`](author_code_high_precision.py) | The author's own `small_tables` (imported read-only) with its precision constants raised | [`author_code_high_precision.out`](author_code_high_precision.out) |
| [`hub_check.py`](hub_check.py), [`family.gp`](family.gp) | All 14,663 good-prime certificates; `p`-adic Newton construction of 74 sampled families | [`hub_check.out`](hub_check.out) |
| [`jets.gp`](jets.gp) | Elliptic-logarithm expansion; the opposite jet determinant as a polynomial identity; the jets themselves; the Pell family for `n = 5, 29`; the §6 abscissa relation | [`jets.out`](jets.out) |
| [`sharp.gp`](sharp.gp) | The "sharp local comparisons" of §2, solved `p`-adically (`p = 5, …, 31` and 2) | [`sharp.out`](sharp.out) |
| [`lemma_checks.py`](lemma_checks.py) | Random `p`-adic tests of the valuation lemmas (`v(O)`, `v(V)` at 2, 3 and good primes, the critical case), the leading-parameter step of the torsion cone, and the line/conic criterion | [`lemma_checks.out`](lemma_checks.out) |

## 1. Claim (i): the predicates and the census

### 1.1 The new predicates, re-derived

Notation as in the report: `m = 1` after square scaling, marks `P_i = (1 + iS, y_i)` on `E_D`, word
`(a′,b′,c′)` aligned at the place, `C = a′+b′+c′`, `Δ = c′−a′`, `s = v_p(S)`, `L` the logarithm on the
integral cusp chart (cusp places) or `log(P(x) − P(m))` (good primes), and
`O = (L(m+S) − L(m−S))/2`, `V = (L(m+S) + L(m−S) − 2L(m))/2`.

| Predicate (report §) | Derivation checked | Hidden assumption? | Verdict |
|---|---|---|---|
| Additivity of `Λ_D` on the whole integral cusp chart (§2) | `t = D^{-1/2}τ′` identifies the chart with the formal group of `y² = x³ − x` over `Q_p(√D)` at depth `≥ v(D)/2 > 0`; the formal logarithm is a homomorphism wherever it converges. Truncation `2k − v_p(4k+1) ≥ k`: correct | No | Correct |
| `C·L(m) + Δ·O + (a′+c′)·V = 0` | Identity of the three Taylor values | No | Correct |
| `v_3(O) = s`, `v_3(V) = 2s+1`; `v_2(O) = s−1`, `v_2(V) = 2s−3` | `L′ = −1/(2y)`, `L″/2 = f′(m)/(8y³)`; `v_3(f′(m)) = 1` because `3 ∤ m`, `9 ∣ D²`. The dyadic tail bound `n(s−2) + 2 − v_2(n)` follows from `v_2(binom(−1/2,k)) = −2k + popcount(k)`. It beats the leading terms for `s ≥ 3`, which every board has. Also checked on 84 random cases | Uses `s ≥ 3` at 2 and `s ≥ 1` at 3, both forced by `24 ∣ S` | Correct |
| Minimum attained twice (3), exactly twice (2) | Sum of three odd numbers is odd | No | Correct |
| Zero-sum digit at 3: `C = 0 ⇒ v_3(Δ) = s + 1` | `v(Δ) = s + 1 + v(b′)`; `3 ∣ Δ, b′` would give `3 ∣ a′, c′` (primitivity of the **relation**, which holds); `b′ = 0, C = 0` is the two-point equality. The code tests only `3^{s+1} ∣ Δ`, which is weaker and sound | Uses primitivity of the word only | Correct |
| Zero-sum digit at 2: `C = 0 ⇒ v_2(b′) = 1, v_2(Δ) = s − 1` | Parity (refereed) gives exactly two odd coefficients; an odd `b′` makes `Δ` odd, a contradiction; then one of `v(a′ ± c′)` is 1 | No | Correct |
| Alignment and orientations | The 2-aligned word is the 3-aligned word times `χ_12(y_i)` coordinatewise. `χ_12(−1) = 1`, so this does not depend on the global ordinate signs. Reversal is covered by charts with `s ↦ −s`, since all residues of `s` are enumerated at 2 and 3. My implementation fixes the same assignment, and the full replay agrees | No | Correct |
| Rigid signs for coefficients 9 and 27 (§2) | At a prime of the row content the scaled mark has smooth reduction of order dividing `c_i`. Additive reduction would force order `p ≥ 5`, impossible. A 3-power order `> 1` has a multiple of order 3, so `(3/p) = 1` and `χ_12(p) = 1`. `{1,3,9,27}` is complete below 81 | No | Correct |
| Critical extra digit at good `p` (§3) | `v_p(V) ≥ 2s+1` when `f′(m) ≡ 0`, so `C = 0 ⇒ p^{s+1} ∣ Δ`. The code uses `p² ∣ Δ` (sound). Checked on 340 random cases, 71 of them critical | No | Correct |
| Torsion cone (§3) | `P_i − T` has leading parameter `u_i/w`, with `w` common modulo one digit (checked on 491 random cases); `C` even (refereed parity) makes the translation by `T` harmless; line ∩ conic `v_−² − 2v_0² + v_+² = 0` ⟺ `2(a²+c²) − b²` a square (zero allowed) | Uses only parity | Correct; formula checked against brute force on 19,762 lines |
| "Shortcut" primes | A torsion chart exists exactly when `p ≢ 3 (mod 8)`; cone-compatible profiles are accepted there | No | Correct |
| Sharp local comparisons (§2) | Solved `p`-adically: at shared `p = 5, …, 31` there is a solution with `v_p(S) = v_p(Δ) = 1` and nine local squares; at 2, `v_2(S) = 3`, `v_2(Δ) = 2` | — | Confirmed |

In addition, the inputs labelled as refereed are refereed: `24 ∣ D, S`, `e ≥ 65`, parity, the norm-five lemma (the
norm floor), the cusp chart, the depth tests, `μ ≥ K_D`, `μ ≥ f(n)` and the area bounds (squares-theorem review,
items 2, 6, 19, 22, 26, 29, 30, 32, 33). So are the original local predicates (squares-effective and squares-22 reviews).

### 1.2 The independent replay

`direct_sieve.py --mode new` starts from **all** primitive profiles of norm 5 to 74, not from the author's input
table. It applies the 2/3-adic stage with the rigid signs and then every prime from 5 to 947. Both
evaluation paths agree at norm ≤ 20 (283 each). The old mode reproduces the refereed table exactly at norm ≤ 30
(1,277), which validates my reading of the original predicates.

| | Referee | Author |
|---|---:|---:|
| Profiles examined | 176,161 (all of norm 5–74) | 20,349 (refereed table) |
| Survivors, norm ≤ 12 / 20 / 40 / 56 / 74 | 56 / 283 / 2,256 / 6,241 / 14,663 | same |
| Same set at norm ≤ 74 | **yes** | |
| Norm five | `(0,5,1)`, `(2,3,5)`, `(2,5,3)` | same |
| After norm floor and new 2/3 tests (cumulative at 5, 8, 12, 23, 40, 56, 74) | 3, 20, 69, 560, 2,863, 8,030, 18,941 | same |
| Zero-sum digit at 3 alone on the original mod-9 table | 177, including `(1,4,5)` | same |
| Zero-sum digit at 2 alone on the original dyadic table | 0 | same |

I also checked a latent fragility I suspected in `unit_hubs(p, 3·max norm)`: hubs of larger order are ignored,
including on the `C = 0` path. That path needs `p ∣ Δ ≠ 0`, so `p ≤ 2N`, and then every point order is at most
`p + 1 + 2√p ≤ 3N`. The cutoff never bites, and the full replay agrees.

### 1.3 Is `crosscheck.py` independent in the sense of the rules?

**It is separate code, but it is not an independent direct implementation of the census.** It imports
nothing from the generator, which is good, but:

- it does not enumerate profiles: it takes the author's residual and removed lists at norm ≤ 12, that is, the
  refereed original survivors;
- at the odd primes it tests only 7 of the 156 primes (5, 7, 13, 17, 31, 79, 149). It asserts that the
  author's recorded removals at those primes are reproduced. Survival at the other 149 primes is never tested,
  so a defect that wrongly *retains* a profile there would pass unnoticed;
- its cusp logarithms come from the same series `Λ_D`, with the coefficients regenerated from an ODE: a
  separate code path, but the same method.

The replay rule needs a direct implementation from the definitions over a range. `direct_sieve.py` here meets
it for the whole range. The author should put a direct implementation into the replay, either by citing this
one or with an equivalent of their own. Related: `profile_sieve.py` imports
`squares/effective/check_certificate.py`, which was the *independent checker* of the earlier certificate. That
file can no longer serve as an independent replay of anything this pipeline produces.

## 2. Findings

### (a) Clear defects

1. **The README's reading of claim (ii) is false.** The README says "every residual profile has … a certified
   good prime …, so no test at a single prime, of any depth, excludes a residual profile". The brief of this
   review summarises it the same way. But **29 residual profiles are excluded by single-place tests of greater
   depth**, namely the report's own tests at one or two more digits:
   - at 2 (`2^11`, charts modulo `2^12`), 21 profiles. For each of them **no** signed word passes at 2:
     `(11,26,27), (13,2,27), (35,18,37), (23,38,33), (23,2,39), (27,46,35), (1,18,47), (7,6,49), (11,50,45),
     (33,50,47), (35,34,53), (17,54,23), (49,54,55), (9,58,31), (49,58,57), (43,38,59), (53,58,59), (3,62,53),
     (47,46,63), (19,22,67), (29,14,69)`;
   - at 3 (`3^6`), 8 profiles, again with no passing word at 3:
     `(23,1,32), (19,47,26), (52,5,61), (1,43,64), (2,13,65), (53,65,64), (22,19,67), (26,61,73)`.

   Each test is the report's own necessary condition, unchanged except for precision. Several checks support
   the result: the two logarithm methods agree on every chart representative; the logarithm modulo `p^K`
   depends only on the chart residues (600 random lifts); the **author's own `small_tables`, with its constants
   raised, removes exactly the same 29**; and none of the 11,072 profiles with a certified exact cusp pair is
   removed, as it must not be. So the argument holds only at the designated prime. The README sentence must
   say "at that prime", and the census should be stated with its precision (2.(b) 2). The report itself words
   (ii) correctly: "at which", and "this witness by itself concerns one prime per profile".

### (b) Fixable gaps

1. **`crosscheck.py` falls short of the replay rule** (§1.3). Add a direct implementation over a range, or cite
   this one.
2. **State the precision of the census.** "14,663" is the count of survivors of these finite tests at `2^9`,
   `3^5` and first digits at the odd primes, not a locally minimal list. At `2^11` and `3^6` the same tests
   leave 14,634. Further digits, and deeper tests at the odd primes, may remove more. Within the residual list, the limit at 2
   and 3 is the set of profiles with rigid-compatible exact local points at both places. It contains the 11,072
   profiles with certified pairs and has at most 14,634 members.
3. **The countable-exceptional-word step in (ii) and (iii) needs one sentence.**
   - **(iii), opposite axis, words with non-zero sum.** At a `p`-adic place, multiply by the index `M` of the
     formal subgroup, so that every `log([M]Q_j(D))` is analytic on one fixed disc. A word that is not
     identically zero then has finitely many zeros there. At the real place, use the period lattice: each
     condition "sum of logs `= kω`" is a non-constant real-analytic equation.
   - **(iii), deficient axis.** The relation condition `Σ n_i λ_i/√D = 0` is analytic in `D` even though
     `Q_p(√D)` varies with `D`.

   Everything is routine and true; the text says only "the countable exceptional-word argument".
4. **§3 overstates in one sentence.** "These are residue classes, with exact local families proved separately in
   §5" reads as if §5 gave exact families at the torsion-shortcut primes. It gives them at one designated good
   prime per profile, and at 2 and 3 for the 11,072 certified pairs.
5. **§5 wording.** "The designated-prime families … *force* arbitrarily large depth" should read "realise" or
   "admit".

### (c) Weak concerns

1. **Heard's working paper.** It is cited to make rank two "the deficient case". That is framing only: the
   predicates of §§2–3 are necessary for *any* exact primitive relation among the three marks, whatever the
   rank. Rank two is used only in the §4 size floors (covolume, `‖c‖_∞ < 2ρ/√3`). The sector-23 report's own
   rank-one exclusion is unrefereed.
2. **The §4 opposite content split** (`F_nonunit ≤ 4∏…`), and with it the CSV columns
   `opposite_content_floor`, `unit_ordinate_content_floor` and `nonunit_depth_product_cap`. I read it and the
   shared-prime and torsion-prime budgets are consistent with the refereed depth tests; the good finite-torsion
   step ("the first secant term modulo `p^{2s−3β}`") is only sketched. It removes nothing.
3. **The "Open global step" paragraph** is a heuristic illustration (CRT representatives need not be squares),
   and it is labelled as such. Fine.

### (d) Optional

1. Raising the cusp precision is cheap: the author's own code at `2^11` takes a few minutes. It is the simplest
   way to shrink the list.
2. The certificates use only 31 distinct hubs. The hub at 11 (`d = 3`, `y = 5`, order 3) serves 6,373 of the
   14,663 profiles and the hub at 13 another 1,890; the largest prime is 3067.

## 3. Claim (ii): the designated-prime families

**Precise meaning** (my formulation, consistent with the report):

- An **exact local nine-square family** at `p` is a `p`-adic analytic curve `S ↦ (1, D(S), S)` on a punctured
  disc with the following properties: all nine `1 + iS + jD(S)` are non-zero squares in `Q_p` and pairwise
  distinct; the three deficient-axis marks, on fixed ordinate branches, satisfy `Σ c′_i P_i(S) = O` identically
  in `E_{D(S)}(Q_p)`.
- It **realises ranks (2,3)** at `S` if two conditions hold. First, the integer relations among the three
  `P_i(S)` in `E_{D(S)}(Q_p)` are exactly `Z·c′`. Second, the three opposite marks `Q_j(S) ∈ E_S(Q_p)` are
  `Z`-independent. For rational points these local `Z`-ranks equal the global ranks, because
  `E(Q) → E(Q_p)` is injective.
- The **common opposite depth** at `p` is the `p`-part of `K_S`, `½ v_p(S) log p`; the `N_j = 1 + jD` are units.
  It is **arbitrarily large** if for every `k ≥ k_0` some `S` with `v_p(S) = k` realises (2,3).

**Construction.** The certificate gives `(p, d, y, ord, word)`. At `S = 0` all three marks coincide, so the
relation reads `C·P(D) = O`. The torsion hub `(1, y)` on `E_d(F_p)` has order dividing `C`, and `p ∤ C`. The
`D`-derivative of the relation parameter is a unit multiple of `C/D²` through the invariant differential (I
checked that it is a unit numerically in all 74 constructions). The implicit function theorem gives `D(S)` over
`Q_p` with `D′(0) = D(0)Δ/C` (checked mod `p`). The opposite logarithms divided by `√S` are
`M_j^{−1/2} + S²M_j^{−5/2}/10 + O(S⁴)`, which follows from `x = λ^{−2} + λ²/5 + O(λ⁶)` (checked with `ellwp`).
Their value, first and second jets have determinant `−d_1(d_0²/5 + 3d_1²/4)`, checked as a polynomial identity
with symbolic `d_0, d_1, D″(0)`. That determinant is non-zero because `(Δ/C)² ≠ −4/15`.

On the deficient axis, `P̃_i − τ` sit in the formal group, where `τ` is the torsion lift. Their first-derivative
row is affine in `i`; their second-derivative row has `i²`-coefficient `ℓ″(X_τ)/d_0²`, non-zero iff
`d_0² ≠ 3`, which `3 − d² ≢ 0 (mod p)` certifies. So the annihilator of the jets is exactly `Q_p c′`. A relation
forces the vanishing of an analytic function of `S` that is non-zero unless the word is a multiple of `c′`, and
it has finitely many zeros on a closed disc. A countable union of finite sets cannot cover an annulus
`v_p(S) = k`. The argument is correct.

**The logical step.** Any necessary condition that depends only on the `Q_p`-point of the root surface with its
nine root choices, the exact word, the local ranks and `v_p(S)` is passed at the designated prime. **Nothing
follows for other primes**, and §2 (a) shows that tests at 2 and 3 do remove residual profiles. Note too that
the construction never uses that a profile is residual. Every word with a full-support orientation (`C ≠ 0`,
`Δ ≠ 0`) and a hub has such a family, `(1,4,5)` included, and `(1,4,5)` is excluded at 3. That alone shows the
universal reading cannot be meant.

## 4. Claim (iii): the Pell family

Verified in `jets.gp` for `n = 5` (`k = 7`) and `n = 29` (`k = 41`), from the division polynomials, not from the
formal group:

- `S(D) = D·R_n(1/D) − 1` is even, `S(0) = n^{−2} − 1`, and its `D²` coefficient is `(n² − n^{−2})/5`;
- the boundary rows are `k², n², 1` after scaling by `n²`;
- the ratio of the deficient-axis logs `λ_−/λ_0` has constant term `n/k = l^{−1/2}` and `D²` coefficient
  `l^{−5/2}(n² + n^{−2} − 2)/5 ≠ 0`;
- `3 − S_0² ≠ 0`.

At a small rational `D` the nine cells are positive and distinct. The opposite-axis argument checks out: the sum
is zero by continuity at the non-torsion boundary mark; the endpoint difference is zero from the first derivative
because `S′(0) = 0`; the endpoint sum is zero from the second derivative, because the `X_j″` terms cancel and
`f′(1/S_0) ≠ 0`. "At every completion" means separately at each place: real boards near the boundary arc, and
`p`-adic boards near `D = 0` for every `p`, including `p ∣ 2nk`. The scope "for each fixed profile" is accurate.
The underlying reason is that the relation curve of `(0,n,1)` passes through a smooth rational boundary point,
so no local condition can ever exclude these profiles. The rank refinement adds the exact (2,3) ranks. Both Pell
profiles of norm at most 74, `(0,5,1)` and `(0,29,1)`, are in the residual list.

## 5. Consistency with the neighbouring reports

| Point | `profiles` | `profile-curves` | `sector23/PART2` | Agreement |
|---|---|---|---|---|
| `(1,4,5)` and the 177 | Zero-sum digit at 3: `v_3(Δ) = s+1`; 177 removed | `3^{h+1} ∣ Δ`; 177 "relative to the table"; second proof by `F_c ≡ 6 (mod 9)` | — | Yes |
| Norm-five survivors | `(0,5,1)`, `(2,3,5)`, `(2,5,3)` | The same three remain | Norm ≥ 5 (refereed) | Yes |
| 2- and 3-adic points of 235 and 253 | Exact cusp pairs: `v_2(S) = 3`, `v_3(S) = 1` | Hensel points with `v_2(s) = 3`, `v_3(s) = 1` | — | Yes |
| Pell family | Mixed ranks (2,3) at every completion | Local boards at every place (no rank claim) | — | Yes; `profiles` adds the ranks |
| Fixed-twist family | Described as varying `q` to pass a prescribed finite set of primes | Same description | Six genuine squares, the other three local at a prescribed finite set | Yes |
| Relation bound | `N < 8(log e + ½ log 2)/(√3 log 1201)` from `b_n ≥ 24` | — | (1), the same constant | Yes |
| Rank one | Heard cited for the framing | — | Proves rank ≥ 2 on each axis (unrefereed) | No conflict |

No disagreement found. Two remarks. The 23-adic disc removal for `051` in `profile-curves` uses a global square
class, so it is not a local test and does not conflict with (iii). The README rows for `PART2` (iv) and this
report (ii) both use the phrase "no … set of primes eliminates"; for `PART2` it is stated about a varying
family of profiles and is fine there.

## 6. Inputs that are not refereed or come from earlier attacks

| Input | Where used | Effect |
|---|---|---|
| Heard, Theorem 1.1 (third-party working paper) | §1, the "rank two is the deficient case" framing | None on the census; the predicates hold for any exact relation |
| `reviews/prior-squares/REVIEW.md` §4.3 (earlier attack, good-prime secant depths) | §4 content split | Only the CSV floors |
| Sector-23 count review | §1 framing, "Open global step" | None on the claims |
| `sector23/PART2.md`, `profile-curves/REPORT.md` (unrefereed) | §5 "Related", §6 | Cited as outside the certificate; correctly labelled |

The opening summary does not claim more than is proved, with the one exception of the README wording above. Its
sentence "The census is exact with the replay and independent sample below" overstates the independence of
`crosscheck.py` (§1.3).

## 7. What I did not check

- Deeper tests at the odd primes (second digits at good or shared primes). They may remove more profiles; only
  the first-digit tests of the report were replayed.
- The opposite content split of §4 line by line (§2 (c) 2).
- The precision limit at 2 and 3 beyond `2^11` and `3^6`.
- Any Lean file (none is claimed for this report). The neighbouring reports were checked for consistency only.
- The rank claims of (ii) and (iii) numerically. They rest on the jet argument, which I checked symbolically. No
  numerical rank test is possible for a local object beyond the jets.

## 8. Reproduction

From the repository root (Python 3 standard library; PARI/GP 2.17). Total run time about 35 minutes: the four
shards take about 10 minutes each in parallel, `report_numbers.py` about 12 minutes, everything else a few
minutes. Peak memory is far below 1 GB per process.

```sh
scratch="$(mktemp -d)"
cd reviews/squares-profiles
nice -n 19 python3 -B direct_sieve.py --bound 20 --mode new --repo ../.. --cache "$scratch"          # fills the pattern cache
nice -n 19 python3 -B direct_sieve.py --bound 20 --mode new --repo ../.. --cache "$scratch" --slow
nice -n 19 python3 -B direct_sieve.py --bound 30 --mode old --repo ../.. --cache "$scratch"
for i in 0 1 2 3; do
  nice -n 19 python3 -B direct_sieve.py --bound 74 --mode new --repo ../.. --cache "$scratch" \
    --shard "$i/4" --out "$scratch/new74-$i.json" &
done; wait
python3 -B combine_shards.py ../.. "$scratch"/new74-?.json
nice -n 19 python3 -B stage_counts.py ../.. "$scratch" "$scratch"/new74-?.json
nice -n 19 python3 -B report_numbers.py --repo ../..
nice -n 19 python3 -B precision_probe.py --repo ../.. --k2 11 --k3 6 --cache "$scratch"
nice -n 19 python3 -B precision_probe.py --repo ../.. --k2 11 --k3 5 --cache "$scratch"
nice -n 19 python3 -B precision_probe.py --repo ../.. --k2 9 --k3 6 --cache "$scratch"
nice -n 19 python3 -B precision_detail.py --cache "$scratch"
nice -n 19 python3 -B author_code_high_precision.py --repo ../..
nice -n 19 python3 -B hub_check.py --repo ../.. --sample-out "$scratch/sample.gp"
nice -n 19 gp -q "$scratch/sample.gp" family.gp < /dev/null
nice -n 19 gp -q jets.gp < /dev/null
nice -n 19 gp -q sharp.gp < /dev/null
nice -n 19 python3 -B lemma_checks.py
```

## Statements safe to put in the README

Paste-ready status-table row (replaces the current `squares/profiles` row):

| II | Magic squares of squares, exact one-axis profile restrictions in the sector (2,3). (i) The strengthened single-axis sieve leaves 14,663 relation profiles of norm at most 74 (of the 20,349 left by the earlier sieve), exactly three at norm five: `(0,5,1)`, `(2,3,5)`, `(2,5,3)`. Its tests are the 2-adic logarithm modulo `2^9`, the 3-adic modulo `3^5`, whole-board residues, the odd-prime tightening up to 947 and rigid cross-place signs. The extra zero-sum digit at 3 alone removes 177 profiles, including `(1,4,5)`. The count depends on the precision: the same tests at `2^11` and `3^6` remove 29 more (14,634 remain). (ii) For each residual profile there is a certified good prime `p` (31 certificates, `11 ≤ p ≤ 3067`) at which exact `p`-adic nine-square families realise the local ranks (2,3) at arbitrarily large common opposite depth. So no test at **that** prime, of any depth, excludes the profile; tests at other primes can. (iii) For each Pell profile `(0,n,1)` with `k²−2n²=−1`, `n>1`, there are local boards with marked ranks exactly (2,3) at every completion of `Q`, near a rational boundary board. The independence theorem remains open | (i) exact computation, reproduced in full by an independent direct implementation (referee, all primitive profiles of norm ≤ 74, all primes ≤ 947); predicates: written proofs, **refereed**. (ii), (iii) written proofs, **refereed** (no defect; all certificates replayed, 74 families constructed `p`-adically, expansions checked symbolically). Not checked: the §4 opposite content split | index 2: refereed | [`squares/profiles/REPORT.md`](squares/profiles/REPORT.md), [`review`](reviews/squares-profiles/REVIEW.md) |

Safe statements with evidence levels:

1. Every predicate of §§2–3 of the report is a necessary condition for an exact primitive relation on one axis of
   a primitive magic square of nine distinct integer squares: the higher cusp digits, the zero-sum digits, the
   valuation gate, the rigid signs for 1, 3, 9, 27, the critical extra digit and the torsion cone. **Written
   proofs, refereed.**
2. At 2-adic precision `2^9`, 3-adic precision `3^5` and first digits at the odd primes up to 947, exactly 14,663
   primitive profiles of norm at most 74 survive, three of them at norm five. **Exact computation, reproduced in
   full by an independent implementation.**
3. No primitive board has the relation profile `(1,4,5)` on either axis, at any height. The zero-sum digit at 3
   alone removes 177 of the 20,349 earlier survivors. **Written proof, refereed; count reproduced.**
4. The same tests at `2^11` and `3^6` exclude 29 further profiles; each exclusion takes place at a single place.
   **Exact computation (referee), reproduced with the author's code.**
5. For each residual profile, at its certified good prime, exact local families realise ranks (2,3) at
   arbitrarily large opposite depth, so no test at that prime excludes it. **Written proof, refereed.**
6. For every Pell number `n > 1`, the profile `(0,n,1)` has local boards of exact marked ranks (2,3) at every
   completion of `Q`; no local test at any place excludes it. **Written proof, refereed**, one routine step
   sketched in the source.
7. For every residual profile, a board carrying it has a centre root `e` at least the recorded floor. The floor
   is 1525 at norm five and lies between `1.5·10^49` and `2.1·10^56` at norm 74. **Certified integer bounds from
   refereed inputs; recomputed.**

Not safe: "no test at a single prime, of any depth, excludes a residual profile" without "at its designated
prime".
