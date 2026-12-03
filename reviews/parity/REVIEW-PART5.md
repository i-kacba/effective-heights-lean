# Referee report: `exotic/parity/PART5.md` (rank one on the 79 undecided curves; small-class bound without the earlier classification)

Subject: commit `4c16f03` — `PART5.md`, `cube_part5.py`, `cube-part5-derivatives.jsonl`, `cube-part5-generators.jsonl`, `cube-part5-finite.jsonl`, and the re-flagged tables. The author's files were unchanged on `main` at review time.

## Verdict

**No significant issues found.** All six claims hold. Every certificate replays identically, and every claim was also recomputed by an independent route:

- PARI's `lfun` for the derivatives;
- my own saturation of all 78 generators;
- my own packet search on all 78 classes;
- my own rebuild of the cover bound for 2739 and 2887, with positive controls.

Three points of wording are worth tightening. None changes a result.

1. **The rank-one lower bound needs much less than stated.** For 78 curves the exact generator already proves rank ≥ 1. Only `d = 2887` needs `L'(E,1) ≠ 0`, and there only Gross–Zagier plus modularity and a nonvanishing quadratic twist is needed. Kolyvagin is needed only for finiteness of Sha.
2. **The headline needs none of this.** Rank ≤ 1 is already certified. If the rank is 0, torsion excludes the class; if it is 1, the cover argument does.
3. **The 79 flagged CSV rows are now historical.** PART5's certificate files supersede them.

## Per-claim table

Levels of evidence: **R** = replay of the author's code; **I** = independent recomputation; **H** = checked by hand; **S** = source checked.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | All 79 curves have analytic rank 1, so rank exactly 1 | Correct | H: formula, sign, tail and precision, below. R: all 79 enclosures identical (`part5_derivative_replay.out`, 22 s). I: for all 79, PARI gives `w = −1`, the same conductor, `L(E,1) = 0`, analytic rank 1 (`ellanalyticrank`), and `lfun(E,1,1)` inside the certified interval. The smallest value is 20.0249, against the certified lower end 20.0234 (`part5_lfun_compare.out`, 40 s) |
| 2 | 78 saturated generators: on the curve, nontorsion, not divisible | Correct | I, all 78 (`part5_saturation.out`). Checked: on the curve; `ellorder = 0`; PARI height inside the certified interval (largest `ĥ = 61.76`); my index bound `⌊√(1.01 ĥ/0.074)⌋` is 17–29 and at least the author's in every row; saturation to that bound + 1 and to 200 leaves `G` unchanged; every found point was already a generator |
| 3 | Exact search over `nG`, `|n| ≤ 74`, on the 78 classes: no positive scalene packet; cutoffs `⌈75²g₋⌉ − 1 ≥ 132,725` | Correct | R: 18 certificates replayed from the recorded points (the 5 largest heights plus a random 15, with overlap) are identical. I: my own search on all 78 (two primes below 2³¹, exact packet identity) finds no packet of any kind. The cutoff formula holds in every row; the minimum is 132,725 at `d = −1497` |
| 4 | `d = 2887` (and 2739): no square with all nine marks `ĥ ≤ 64`, by a complete search of the unique 2-cover | Correct and exhaustive; the remaining dependence is stated correctly | H: below. R: both certificates identical. I: my rebuild gives the same common denominator, the same `B` and the same caps (18,602 and 19,142). Searching to about twice each cap finds no point. Positive control on `d = 5`: the search within the cap finds the cover points over `±G` |
| 5 | Headline `Z > 5·10¹³` for every class with `0 < |d| ≤ 3000`, without the earlier classification or the Gram intervals | Correct | H: list of remaining inputs below. The minimum finite cutoff is 64 (34 rank-three rows); `e^{(64 − log(36)/6)/2} = 5.86·10¹³` |
| 6 | PART4 repairs applied as worded | Yes | Both tables carry `rank_status = certified_at_most_one` (79 rows and 5 rows), and PART3/PART4 say "unconditional rank at most one". The PART4 theorem now reads "using the earlier attack's diagonal and transversal Gram intervals (refereed there, constants re-certified here) and the floor 0.074 (replayed here)" |

## 1. `L'(E,1)`: formula, tail, precision, theorem

**Formula.** Write `Λ(s) = α^{−s} Γ(s) L(E,s)` with `α = 2π/√N`.

- Then `Λ(s) = ∫₀^∞ f(iu/√N) u^{s−1} du`.
- Splitting at `u = 1` with the Fricke involution gives `Λ(s) = ∫₁^∞ f(iu/√N)(u^{s−1} + w u^{1−s}) du`, consistent with `Λ(s) = w Λ(2−s)`.
- For `w = −1`: `L(E,1) = 0` and `Λ'(1) = 2 ∫₁^∞ f(iu/√N) log u du`.
- Integration by parts gives `∫₁^∞ e^{−cu} log u du = E₁(c)/c`.
- With `L'(1) = α Λ'(1)`, this yields `L'(E,1) = 2 Σ_{n≥1} (a_n/n) E₁(αn)`, as in PART5 and in Cremona's standard formula. PARI's independent values fall inside all 79 intervals, which also checks the formula numerically.

**Tail bound.** `|a_n| ≤ τ(n)√n ≤ 2n` holds for every `n`.

- At good primes, `|a_{p^k}| ≤ (k+1)p^{k/2}` by Hasse.
- At bad primes, `a_{p^k} = a_p^k` with `a_p ∈ {0, ±1}`, so `|a_{p^k}| ≤ 1`.
- The bound is multiplicative, and `τ(n) ≤ 2√n`.

With `E₁(x) ≤ e^{−x}/x`, the tail of `2Σ` beyond `M` is at most `4e^{−α(M+1)}/(α(M+1)(1 − e^{−α}))`, which is what the code adds.

**Precision.** The computation uses Arb balls at 96 bits. The code calls `arb.expint(s)` as `E_s(self)`, and I checked `arb(2).expint(1) = E₁(2) = 0.04890…`. Endpoints are rounded outwards to `10⁻⁹`. The largest interval width is 0.022, and the smallest lower end is 20.023.

**Theorem.** The rank upper bound 1 is already certified by 2-descent with certified class groups, so only rank ≥ 1 is needed.

- **78 curves:** the exact nontorsion generator gives rank ≥ 1 unconditionally.
- **`d = 2887`:** the statement needed is Gross–Zagier. `E` is modular (CM, Deuring–Shimura). By Bump–Friedberg–Hoffstein or Murty–Murty there is an imaginary quadratic `K` satisfying the Heegner hypothesis for `N` with `L(E^K, 1) ≠ 0`, so `L'(E/K, 1) = L'(E,1) L(E^K,1) ≠ 0`. Gross–Zagier then gives a Heegner point of infinite order whose trace lies in `E(Q)` because `w = −1`. Hence rank ≥ 1. Kolyvagin adds finiteness of Sha, which is true but not needed.
- **Citations:** PART5 cites Gross–Zagier and names Kolyvagin; adding the nonvanishing-twist reference would complete it.

## 2. Saturation

The index of `⟨P⟩` in the free part is at most `√(ĥ(P)/μ)` with `μ = 37/500`. Only primes up to `√(61.76/0.074) < 29` therefore need checking. The author saturates below `bound + 1` (largest bound 28); I saturated to 200. All 27 points found on the 3-isogenous curve were mapped back and verified on `E` exactly, so the isogeny formula needs no separate check.

## 3. The cover certificate for 2887 (and 2739)

**Argument.** Both curves have trivial torsion and rank ≤ 1, and rank 0 would leave no marks at all.

- **The generator is small.** If the rank is 1 and `E(Q) = ZG`, the aligned packet's three marks are `n_i G` with three distinct values of `|n_i|`. All nine marks of height ≤ 64 then force `max|n_i| ≥ 3`, hence `ĥ(G) ≤ 64/9`.
- **The cover is the right one.** `G ∉ 2E(Q)`, and `Sel₂` is `{0, c}`: one locally soluble cover from `ell2cover` on the state whose cubic field is certified with `bnfcertify`. So `G` lifts to a rational point `(u, b)` of `b² = R(u)`. The leading coefficient 3 is not a square, so there is no rational point above infinity.
- **The height bound.** The comparison `h(t)/6 − ĥ ≤ log(72)/6` gives `H(x(G)) ≤ (72|k|)^{1/3} e^{128/9}`. With one common clearing denominator `C` for the Bézout identities of both charts, `gcd(N(a,v), R(a,v))` divides `C` at primitive `(a, v)`, so `H(u)⁴ ≤ B·H(x(G))`. The caps are 18,602 and 19,142.
- **The search.** `hyperellratpoints`, which is exhaustive in its box, finds nothing to the cap, nor to twice the cap in my run.

**Checks.**

- **Cover map:** verified numerically at real points, with residual below `10⁻³⁶`.
- **My first rebuild was wrong, and the author's is right.** I first used a separate denominator per chart, which is not rigorous: `gcd(N, R)` need not divide a single chart's denominator. With a common `C` I reproduce the author's numbers exactly.
- **Positive controls on `d = 3, −3, 5`:**
  - On 3 and −3 the generator is the image of the points at infinity (`x(G) = lead(F)/lead(R)`). This shows why the non-square leading coefficient must be checked.
  - On 5 the finite preimages of `±G` are found within the cap.

**What remains.** For 2887 only the all-height exclusion uses the Prior classification. PART5 and the table say so.

## 4. Inputs of the headline `Z > 5·10¹³`

| Class type (count) | Exclusion up to height ≥ 64 uses | Level |
|---|---|---|
| Rank 0 (2,158) | 2-descent with certified class groups, or `L(E,1) ≠ 0` plus Coates–Wiles (32 classes); torsion argument; Fermat for exponent 3 | Refereed (PART3/PART4 reviews); Coates–Wiles is a published theorem |
| Rank 1 with generator (2,857 = 2,779 + 78) | Saturation via the floor 37/500; exact search `|n| ≤ 74`; aligned-packet lemma; packet identity | Refereed here; the floor is **Prior (refereed there), finite check replayed here**; the packet identity is Lean |
| `d = 2887` | Rank ≤ 1 by descent; 2-cover search with the height comparison | Refereed here (this report) |
| Ranks 2–4 (884) | Certified height ellipses, saturation (class floor or 37/500), modular screen, refereed grid search | Refereed (PART2/PART3/PART4 reviews) |
| All classes | Height comparison `ĥ ≤ 2 log Z + log(36)/6` | Refereed here |

**What remains.** The only input from the earlier attack is the uniform floor 37/500. It is refereed there, and its finite verification was replayed here. The other inputs are trusted software:

- PARI's `ellrank` and `bnfcertify`;
- `ellsaturation`;
- `ell2cover` and `hyperellratpoints`;
- `ellan`, used for the 32 central values.

Neither the earlier classification nor the Gram intervals is used, and neither is Gross–Zagier–Kolyvagin.

## Weak concerns and optional remarks

- **Theorem citation.** State that only the lower bound needs Gross–Zagier, and only for 2887, and cite a nonvanishing-twist result (Bump–Friedberg–Hoffstein or Murty–Murty).
- **The CSV flags are historical.** Both tables still carry `certified_at_most_one` for the 79 rows (5 in the PART3 table), while PART5 shows rank exactly one in all of them. A README or table note should point to the PART5 certificates.
- **Optional.** The floor 37/500 is used only to bound saturation indices. A class-specific enumeration floor, as in PART3's `lower_floor`, would remove it for the 78 new generators too.

## Paste-ready README row

> Class table, part 5: on all 79 curves with `|d| ≤ 3000` where descent gave only rank ≤ 1, the rank is exactly one. For 78 classes this follows from explicit generators found on 2-covers (27 via the 3-isogenous curve) and saturated with the index bound from the floor 37/500. For `d = 2887` it follows from a rigorous enclosure of `L'(E,1)` (root number −1; all 79 certified values lie between 20.02 and 50.2) plus Gross–Zagier. On the 78 classes the exact search over `nG`, `|n| ≤ 74`, finds no positive scalene packet, so no square has all nine marks of height at most `h₀(d) = ⌈75²g₋⌉ − 1`, where every `h₀(d) ≥ 132,725`. For `d = 2887` (and 2739) a complete search of the unique 2-cover excludes every square with all nine marks of height ≤ 64. Consequently every primitive positive square of nine distinct cubes with `0 < |d| ≤ 3000` has `Z > 5·10¹³`, without the earlier attack's packet classification or Gram intervals. The only earlier input is the height floor 37/500 (Prior, refereed there, finite check replayed here). At every height, `d = 2887` still uses the earlier classification
>
> Level: **Refereed** (all certificates replayed; `L'(E,1)` recomputed with PARI; saturation and packet search redone independently on all 78 classes; the 2887 cover bound rebuilt with positive controls)

## Statements safe to put in the README

1. All 79 curves with `|d| ≤ 3000` flagged "rank ≤ 1" have rank exactly one: 78 by explicit saturated generators, and `d = 2887` by `L'(E,1) ≠ 0` and Gross–Zagier. — **Refereed** (78 unconditional; 2887 via the published Gross–Zagier theorem with modularity and a nonvanishing twist).
2. On those 78 classes no positive square of nine distinct cubes has all nine marks of height ≤ 132,725 (`⌈75²g₋⌉ − 1` per class); at every height via the earlier Gram intervals. — **Refereed** (finite part); the all-height part uses Prior Gram intervals, refereed there.
3. In classes 2739 and 2887 no such square has all nine marks of height ≤ 64. — **Refereed** (2-cover search, exhaustive, checked independently).
4. Every primitive positive square of nine distinct cubes with `0 < |d| ≤ 3000` has largest root `Z > 5·10¹³` (exactly, `> 5.86·10¹³`), using neither the earlier attack's packet classification nor its Gram intervals. — **Refereed**, with one Prior input: the floor 37/500, refereed there, finite check replayed here.

## Reproduction

From `reviews/parity/` (PARI/GP 2.17.4; python-flint 0.9.0 in the git-ignored venv). Each step is one small process; the peak resident memory of the cover check was 16 MB.

    .venv/bin/python -B part5_derivative_replay.py gp        # 22 s
    gp -q part5_lfun.gp                                     # 40 s, then the comparison in part5_lfun_compare.out
    gp -q part5_saturation.gp                               # reads part5_generators.gp
    .venv/bin/python -B part5_rankone.py                    # own search, all 78
    .venv/bin/python -B part5_certificate_replay.py gp      # 18 author certificates
    .venv/bin/python -B part5_finite_replay.py gp
    gp -q part5_finite.gp                                   # independent cover bound and controls

Outputs:

- derivatives: `part5_derivative_replay.out`, `part5_lfun.out`, `part5_lfun_compare.out`;
- generators and search: `part5_saturation.out`, `part5_rankone.out`, `part5_certificate_replay.out`;
- covers: `part5_finite_replay.out`, `part5_finite.out`;
- consistency checks: `part5_checks.out`.

## Not checked

- The discovery searches (2-cover parameter bounds of 2·10⁶ and 10⁷, the reciprocal and shifted variants, and the `ellheegner` attempt). They are not needed: the resulting points are verified directly.
- The 3-isogeny back-map formula. Its outputs are checked on `E`.
- PARI's internal correctness of `ellsaturation`, `ell2cover` and `hyperellratpoints`, which are used as trusted software, as throughout this attack.
