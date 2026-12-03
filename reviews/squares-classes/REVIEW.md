# Referee report: lattice search on congruent-number curves (`squares/classes`)

**Reviewed** (commit `9a5e3db`): [`squares/classes/REPORT.md`](../../squares/classes/REPORT.md), with `bases.gp`, `search.py`, `join.cpp`, `near.py`, `check_table.py`, `table.jsonl`, `search-512.out` and `checks.out`.

This is an adversarial review by a referee independent of the author. My files here:
- `ranks.gp`, `table_saturation.gp`, `ebound.gp` and `rank2_bases.gp` (PARI/GP);
- `direct_progressions.py`;
- outputs in [`checks.out`](checks.out) and [`checks-replay.out`](checks-replay.out).

I ran the author's programs from a private copy of the commit, so nothing was written into the author's folder.

## Verdict

**No significant issues found. All three claims hold as stated.** I tried to break each one and could not.

- **(i)** is a correct five-line deduction from the refereed one-axis inequalities (1) of `squares/THEOREM.md`, plus an elementary floor.
  - Rank one forces `|⟨P_x,P_y⟩| = √(xy)` for the two largest marks. This holds with torsion present and when two marks differ by torsion or sign, because the height pairing ignores torsion.
  - The margins are comfortable: `e > 6^{3/2}/2 ≈ 7.35` already suffices, against the floor `e ≥ 65`.
- **(ii)** I re-certified it independently, with no unresolved case:
  - ranks 247 / 308 / 53;
  - the 16 descent intervals `[0, 2]` are all closed by Tunnell's necessary direction;
  - torsion is `Z/2 × Z/2` everywhere;
  - every positive-rank basis is saturated: index² ≤ 104.1 in rank one and 76.7 in rank two, against 211² needed.

  The author's `bases.gp` and `check_table.py` reproduce `table.jsonl` byte for byte. The rank-two list equals OEIS A062695.
- **(iii)** The search is sound:
  - it uses only necessary conditions;
  - every symmetry and ordering cut is justified;
  - it covers both placements of the rank-two axis and every sign and torsion choice.

  I replayed the author's controls, the radius-128 run and the full radius-512 certificate: all 53 per-class lines and the totals of `search-512.out` are identical. My own enumeration from the definitions, with exact rationals and no shared code, gives **identical modular candidate sets** in all 301 comparisons I ran:
  - radius 4: all 53 classes, four prime sets;
  - radius 6: all 53 classes, two prime sets.

  It also finds no exact progression in those boxes.
- **What the box implies (new).** Suppose a board has an axis whose step lies in one of the 53 classes. That axis has a mark of half-label sup-norm at least 513. Its height `≥ 4·λ_min·513²` is then below `log e + ½ log 2`. Hence **`log e > 628,372`, so `e > 10^{272,898}`**; the weakest class is `n = 210`. The inputs are refereed or re-certified here. No input from the earlier attack is used.

| Claim | Verdict | Level |
|---|---|---|
| (i) both axial triples have marked rank ≥ 2; MW-rank 0, 1 step classes excluded at every height | **Correct** | Written deduction, checked, from refereed (1) and the elementary floor |
| (i′) consistency with sector 23 Part 2 §1 | **Consistent**: same inequalities, sharper cap `7L/12` (valid for `e > 64`) | — |
| (ii) ranks 0/1/2 = 247/308/53 for squarefree `n ≤ 1000` | **Correct** | Re-certified (2-descent, unconditional here; Tunnell's necessary direction) |
| (ii) saturated bases, torsion `Z/2 × Z/2` | **Correct** | Re-certified (saturation at `p ≤ 200` plus the Voutier–Yabuta index bound) |
| (ii) rank-two list | **Equals OEIS A062695** (53 terms, analytic ranks) | Unconditional here, versus BSD-conditional in OEIS |
| (iii) search soundness and coverage | **Correct** | Code read line by line |
| (iii) no progression with all half-labels in `[−512, 512]` | **Correct** | Exact certificate, replayed in full (53 of 53 per-class lines identical) |
| (iii) near-board search, `R = 16` | **Correct** | Replayed (57 modular survivors, none exact) |
| §5 open statement; modular conditions alone cannot cap | **Correct** | — |
| Lower bound on `e` (not in the report) | **Follows rigorously** | Derived here (§4) |

## 1. Claim (i)

**Inputs, checked against `THEOREM.md` §2 and its referee** (squares-22 Part 3 §1.1, every line "Correct"). On the `D`-axis the marks `P_i` on `E_D : y² = x³ − D²x` have abscissae `M_i = m + iS`. They are nonzero rational doubles with distinct abscissae (the steps are nonzero). The inequalities are:
- `h_i < L + ½ log 2`, from `M_i + D < 2m`;
- `Σ h_i > 2L + K_D`, using `M_− > D`, `M_0 = m`, `M_+ > m`;
- `|⟨P_i,P_j⟩| ≤ K_S/2 + ¼ log(6m/S) − (1/6) log 2` for `i ≠ j`, for every choice of ordinate signs.

Here `K_D ≥ 0` because the contents divide `D`, and `K_S = ½ log(S/Πg′_j) ≤ ½ log S`. The axis may be either one: `D` and `S` exchange.

**Deduction, checked.**
- **Pairing cap.** Substituting `K_S ≤ ½ log S` gives `|⟨P_i,P_j⟩| ≤ L/2 + c` with `c = ¼ log 6 − (1/6) log 2 = 0.33242`. And `L/2 + c < 2L/3` exactly when `e > e^{6c} = 6^{3/2}/2 = 7.348`.
- **Height cap.** `h_i < 4L/3` exactly when `e > 2^{3/2}`.
- **The two largest marks.** Let `x ≥ y` be the two largest heights. Then `x > (2L + K_D)/3 ≥ 2L/3`, `x < 4L/3` and `y > (2L − x)/2`, so `xy > x(2L − x)/2`. This concave function takes the value `4L²/9` at both ends of `[2L/3, 4L/3]`, so `√(xy) > 2L/3`.
- **Rank zero** contradicts positivity: a nonzero double has `h(X) ≥ log 2`.
- **Rank one.** In rank one the three marks are `k_i G + t_i` with `t_i` torsion. The pairing kills torsion, so `|⟨P_x,P_y⟩| = |k_x k_y| ĥ(G) = √(xy)`, contradicting the cap. This holds whatever the torsion parts and signs.
  - Two marks differing by torsion would give `|⟨,⟩| = x`, which is also excluded.
  - Two opposite marks are impossible: their abscissae are distinct.

So both axial triples have marked rank ≥ 2 in every magic square of nine distinct integer squares, at every height. A step class `n` with `rank E_n(Q) ≤ 1` is excluded, because `E_D ≅ E_n` over Q and the marked rank is at most the Mordell–Weil rank.

**Floor.** Only `e > 7.35` is used. `THEOREM.md` §1 proves `e ≥ 65`: four distinct offsets need two split primes. Even `e ≥ 25` follows from needing two representations of `e²` as `X² + Y²`.

**Comparison.** `sector23/PART2.md` §1 uses the same three inequalities with the sharper cap `7L/12`, valid because `6^3 < 2^8` and `6 log 2 < L` for `e ≥ 65`. It obtains the minor bound `4/9 − 49/144 = 5/48`. That is the same argument made quantitative, so the two are **consistent**.

## 2. Claim (ii)

**My certification** (`ranks.gp`, own code). For every squarefree `n ≤ 1000`:
- `ellrank` gives the descent interval. The cubic splits over Q, so no class-group input and no GRH is involved.
- My own Tunnell counts close every interval `[0, R]` with `R > 0`, by the necessary direction (if `n` is congruent the counts satisfy `A = 2B`).
- `elltors` gives torsion `Z/2 × Z/2`.
- Generators come from `ellrank` (`ellheegner` as a fallback for rank one), then `ellsaturation` at all primes up to 200.
- The index bound is `ĥ(G)/μ` in rank one and `4ĥ(A)ĥ(B)/(3μ²)` in rank two, with `μ = (log n)/8 + (5/16) log 2`. This is Voutier–Yabuta's floor in its weaker even-`n` form, a published input already checked by another referee (`reviews/general`). The bound must be `< 211²`.

**Result** (`ranks.out`):
- counts 247 / 308 / 53;
- no unresolved interval;
- torsion `Z/2 × Z/2` for all 608 values;
- index² bounds at most 104.1 (rank one) and 76.7 (rank two), far below 211².

The 16 intervals that needed Tunnell are `n = 113, 337, 409, 482, 521, 569, 577, 593, 706, 802, 809, 857, 881, 898, 939, 953`, all `[0, 2]`, as the report says.

`table_saturation.gp` also certifies **the table's own** 53 rank-two bases directly, since these are the bases the search box uses. `ellsaturation` up to 200 leaves the regulator unchanged, and the worst index² bound is 76.7.

**Normalisation check.** The smallest lattice minimum among the 53 rank-two classes is `1.00012` times the Voutier–Yabuta floor, at `n = 210`. That is consistent, and shows the floor is nearly sharp there; a normalisation error would show a factor 2.

**The author's replay.** `bases.gp` followed by `check_table.py` reproduces `table.jsonl` **byte for byte** (2,923 s). The checker's own index bound is also correct:
- the three-duplication upper bound `ĥ(P) ≤ 4^{-3}(½h(X([8]P)) + (log 4)/6)` follows from the `ξ ≤ (1/3) log 2` bound for doubles;
- `log n ≥ (bitlength − 1) log 2`.

**Literature.** OEIS [A062695](https://oeis.org/A062695) ("squarefree n such that n y² = x³ − x has rank 2") lists exactly 53 terms up to 1000. The list equals the author's rank-two list term by term. OEIS computes these by analytic rank, which depends on BSD. The certification here is unconditional. The 361 positive-rank classes (308 + 53) match OEIS A006991 as the author says; I did not re-download that file.

## 3. Claim (iii): the search

**What a board requires.** Take the axis whose step `D` lies in class `n`, with `D = nk²`. Its three marks scale to `E_n` by `x ↦ x/k²`, and stay a three-term progression. A rational point lies in `2E_n(Q)` exactly when `x, x − n, x + n` are squares, and every mark is a rational double.
- **Completeness.** With `E_n(Q) = ZA ⊕ ZB ⊕ E[2]` saturated (claim ii), every double is `2(aA + bB)`. The torsion part disappears.
- **Labels.** `(a, b)` and `(−a, −b)` give the same abscissa. Distinct representatives give distinct abscissae, since `2R = ±2R′` forces `R ∓ R′ ∈ E[2]`.
- **Radius.** The half-label `(a, b)` has marked free coordinates `(2a, 2b)`, so radius 512 for half-labels is radius 1024 for the marks.
- **Converse.** Three distinct double abscissae in progression give nine distinct squares (Fermat's four-squares theorem rules out coincidences). This direction is not needed for the exclusion.

**Coverage.**
- **Both placements of the axis.** The search looks for progressions on `E_n` itself, and the board is symmetric under transposition, so it covers a step of class `n` on either axis.
- **Signs, torsion, order.** Labels are taken up to sign. Torsion disappears under doubling. Every unordered pair of endpoints is joined with every possible midpoint, so the order within the progression is not restricted.

**Soundness of each test.**
- **The homogeneous progression congruence** `A_iB_jB_k − 2B_iA_jB_k + B_iB_jA_k ≡ 0`, at good odd primes `p ∤ 2n`. Reduction is a homomorphism there. A generator with `p` in its denominator correctly reduces to `O`. The pole cases follow from the equation: one pole fails, two or three pass.
- **The pole rule at `p ≡ 3 mod 8`** (59, 67, 83, 107). I re-derived it. Normalise to minimum valuation 0 by an even power of `p`:
  - a single unit cannot cancel;
  - two units force `−1` or `2` to be a square mod `p`, and both are nonsquares when `p ≡ 3 mod 8`.

  So all three abscissae are poles or none is.
- **The first-prime join is exact.** Both endpoints poles: any midpoint, or only poles when `p ≡ 3 mod 8`. One endpoint pole: only pole midpoints, or none when `p ≡ 3 mod 8`. Both finite: the `head` chain at `(x_i + x_k)/2`.
- **The bin skips are necessary conditions at the small primes.** A pole and a finite endpoint at `q ≡ 3 mod 8` fails. With both endpoints finite, no label having the midpoint residue means the midpoint must be a pole, which fails.
- **Bookkeeping.** Every unordered endpoint pair is visited once (`k > i` within a bin, `v ≥ u` across bins). Repeated labels are discarded.
- **Arithmetic.** It is 64-bit, with `p < 2³¹`, so products stay below `2⁶²`.
- **Survivors** are confirmed over Q by `search.py`.

**The author's replay** (`checks-replay.out`). Every recorded total is reproduced exactly:
- radius 3 at 1009: 673 candidates;
- radius 3 at 7, classes 34, 41, 65: 10,380;
- radius 4 at 59, 67: 10,363 and 1,132;
- radius 4 at five primes: 0;
- near-board radius 2: 10,494 choices and the Bremner seven-square control in class 154;
- near-board radius 16: 23,483,664 choices, 57 modular, 0 exact;
- radius 128: 910,184,160, then 2, then 0;
- radius 512: all 53 per-class stage lines **identical** to `search-512.out`, totals 6,728,763,945 / 1,302,917,351 / 151,770,145 / 26,031,793 / 2,653,567 / 0 / 0. That is about 35 minutes of wall time in three parallel batches.

**My direct enumeration** (`direct_progressions.py`, written from the definitions). It uses exact rational doubles from its own group law and checks that `x`, `x ± n` are squares for every label. It finds exact progressions by dictionary lookup on `(x_i + x_k)/2`, which is complete for the box. Its modular candidate sets use the homogeneous congruence and the pole rule.

Against the author's compiled join, on all 53 classes:
- radius 4, prime sets `{1013}`, `{1019, 43}`, `{7}`, `{11, 59}` (where admissible): **195 comparisons, all identical**, 824,561 candidates;
- radius 6, `{1013}` and `{1019, 43, 59}`: **106 comparisons, identical**, 22,051 candidates.

The sets `{1019, 43}` and `{1019, 43, 59}` exercise the `3 mod 8` pole rule at the first prime and the bin skips. No exact progression exists with all half-labels in `[−6, 6]`.

**Near-board search.** It is sound. An eight-square configuration has two complete rows, and each of their abscissae is a double. The third-row centre is `(x+y)/2`, `2x − y` or `2y − x`. Rational squares reduce to squares (including 0) at primes where the entries are integral. The true set of square positions must lie inside every prime's mask, so requiring at least two positions after intersection is necessary.

## 4. What the box implies for the centre `e`

Let a board have an axis whose step class `n` is one of the 53 (either axis, by symmetry). By claim (i) and rank two, its marks are `2(a_iA + b_iB)` in the saturated basis of the table. By (iii), some mark has `max(|a|, |b|) ≥ 513`. For the Gram matrix `G` of `A, B`:

```
ĥ(mark) = 4·ĥ(aA + bB) ≥ 4·λ_min(G)·(a² + b²) ≥ 4·λ_min(G)·513².
```

Canonical heights are invariant under the isomorphism `E_D ≅ E_n`. By (1), every mark has `ĥ < L + ½ log 2`. Hence

```
log e > 4·λ_min(G)·513² − ½ log 2.
```

`ebound.gp` computes `λ_min` per class from PARI heights, with a relative margin of `10⁻²⁰`:
- **the smallest bound** is `log e > 628,372` at `n = 210` (`λ_min = 0.5969`), i.e. **`e > 10^{272,898}`** for every such board;
- the largest per-class value is `e > 10^{1,542,945}` (`n = 985`).

**Inputs:**
- the one-axis inequality `h_i < L + ½ log 2` (refereed);
- the saturated bases (claim ii, re-certified);
- the radius-512 search (exact certificate, replayed);
- the elementary board-to-progression correspondence.

There is no input from the earlier attack.

## 5. The summary and the inputs

- **Claims (i)–(iii).** The opening summary claims exactly these. "Proved here, from refereed estimates" is accurate for (i).
- **Literature inputs:** 2-descent (`ellrank`), Tunnell's necessary direction, Voutier–Yabuta, Fermat's four-squares theorem, and Bremner's configuration as a control. All are published.
- **"Refereed elsewhere" (§5):** the opposite marked rank three, the depth `> 0.23 log e` and the coefficient `≥ 5`. These cite refereed reports and are not checked here; the exclusions do not use them.
- **Third-party comparisons** (OEIS, Cremona) are labelled "unverified". As noted, the rank-two list also agrees with A062695.
- **Nothing is unrefereed or Prior** in the inputs to (i)–(iii).

## Findings

**(a) Clear defects:** none.

**(b) Fixable gaps (wording):**
1. §3 display: `,qquad` is missing its backslash (`\qquad`).
2. §1 can say that only `e > 6^{3/2}/2` is needed, which makes clear how little of the floor is used.
3. Add the consequence of §4 of this report, `e > 10^{272,898}` for boards with an axis in the 53 classes. It is the strongest usable statement the box supports.

**(c) Weak concerns:** none of substance. Saturation relies on Voutier–Yabuta, a published theorem specialised in the author's weaker even-`n` form. The specialisation has been checked twice (another referee, and the near-sharpness at `n = 210` here).

## Paste-ready README row

| I | Magic squares of nine distinct integer squares, by step class on the congruent-number curves `E_n : y² = x³ − n²x`. (i) Both axial triples have marked rank at least two in every such square, at every height; hence every step class of Mordell–Weil rank zero or one is excluded. (ii) For squarefree `n ≤ 1000` the ranks 0, 1, 2 occur 247, 308, 53 times, all with certified intervals and saturated bases; the rank-two list equals OEIS A062695. (iii) In the 53 rank-two classes no axis progression exists with all three half-labels of sup-norm ≤ 512 (marked coordinates ≤ 1024). Consequently a square with an axis step in one of these classes has centre `e > 10^{272,898}`. No eight-square near-board through half-coordinate radius 16. Rank-two classes above 1000 and marked rank two in groups of higher rank are not covered | **Refereed** (adversarial; no significant issue). (i) written deduction from the refereed one-axis inequalities; (ii) re-certified independently (2-descent, Tunnell, saturation with Voutier–Yabuta); (iii) exact certificate, replayed in full and cross-checked by an independent direct enumeration (301 identical comparisons); the bound on `e` derived by the referee. No earlier-attack input | no hypothesis on any anomalous index | [`squares/classes/REPORT.md`](squares/classes/REPORT.md), [`reviews/squares-classes/REVIEW.md`](reviews/squares-classes/REVIEW.md) |

## Statements safe to put in the README

- **Refereed (written deduction from refereed inequalities).** In every 3×3 magic square of nine distinct integer squares, both axial triples of congruent-number marks have marked rank at least two. Every step class `n` with `rank E_n(Q) ≤ 1` is therefore excluded at every height.
- **Refereed (exact computation, independently re-certified).** For squarefree `n ≤ 1000`, `rank E_n(Q)` is 0, 1, 2 for 247, 308, 53 values of `n`. The certificates are 2-descent, Tunnell's necessary direction and the Voutier–Yabuta saturation bound. Torsion is `Z/2 × Z/2`, and the tabulated bases are saturated. The rank-two values are those of OEIS A062695.
- **Refereed (exact certificate, replayed and cross-checked).** In each of the 53 rank-two classes, no three distinct rational doubles `2(aA + bB)` with `max(|a|, |b|) ≤ 512` have abscissae in arithmetic progression. Hence no magic square of squares has an axis step in one of these classes with all three marks in that box.
- **Refereed (written deduction; inputs refereed or re-certified here; no earlier-attack input).** A magic square of nine distinct squares with an axis step in one of the 53 rank-two classes `n ≤ 1000` has centre `e > 10^{272,898}`.
- **Refereed (exact computation, replayed).** No eight-square near-board in those classes has its two complete rows at half-label sup-norm ≤ 16.
- **Must stay:** "not decided at every height"; "rank-two classes above 1000 and marked rank two in groups of higher rank are not covered".

## Not checked

- The §5 "refereed elsewhere" statements (opposite rank three, depth `0.23 log e`, coefficient `≥ 5`).
- The OEIS A006991 and Cremona comparisons, which I did not re-download.
- The author's later uncommitted files in the working tree (for example `higher_near.py`). This review covers `9a5e3db` only.

## Reproduction

PARI/GP 2.17 and a Python with NumPy are needed. `direct_progressions.py` needs a compiled copy of the author's `join.cpp`.

```sh
gp -q -s 200000000 ranks.gp          # about 50 min
gp -q -s 200000000 table_saturation.gp   # 1 s; reads rank2_bases.gp
gp -q -s 200000000 ebound.gp         # 1 s; reads rank2_bases.gp
python3 -B direct_progressions.py <table.jsonl> <compiled join> 4 1013 1019,43 7 11,59   # 21 s
python3 -B direct_progressions.py <table.jsonl> <compiled join> 6 1013 1019,43,59        # 44 s
```
