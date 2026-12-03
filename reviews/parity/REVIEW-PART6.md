# Referee report: `exotic/parity/PART6.md` (per-class saturation; small-class bound with no earlier-attack input)

Subject: commit `1d775d7` — `PART6.md`, `cube_part6.py`, `direct_quartic_check.cpp`, `cube-part6-saturation.csv`, the folder `README.md`, and the PART5 edits. The author's files were unchanged on `main` at review time.

## Verdict

**No significant issues found.** All four claims hold.

- **Replay.** The author's full certificate replays to a byte-identical CSV (3,741 classes, 7 s).
- **Independent floors.** My own PARI enumeration of the floors agrees on 292 sampled classes, including `d = 432` and `d = 5`. An enlarged box finds nothing more.
- **Saturation.** It reruns unchanged on that sample.
- **Class 2887.** The direct C++ cover check replays with zero points, and a positive control behaves as expected. The all-height arithmetic for 2887 is correct.

The headline `Z > 5·10¹³` for `0 < |d| ≤ 3000` now uses no input from the earlier attack. One wording fix is suggested.

## Per-claim table

Levels of evidence: **R** = replay of the author's code; **I** = independent recomputation; **H** = checked by hand.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Per-class floor for nontorsion points, from an exhaustive enumeration of a height box | Correct | H: constants and box, below. R: the full CSV is identical. I: `part6_floor.gp` on 292 classes, consisting of all 74 classes with floor < 1/2, both classes with floor < 37/500, the classes with the largest index bound in each rank, the three PART2 classes, 10 PART5 generators and 200 random classes. Box and nontorsion counts are identical in all 292. The author's floor is at most my true minimum and within 0.02 of it. A box enlarged to `b ≤ 6`, `|a| ≤ 2A + 10`, `H(t) ≤ 8192` contains no further point of height ≤ 1/2 |
| 2 | Saturation of all 3,741 searched bases (index bounds 11, 17, 24, 17 in ranks 1–4) | Correct | R: all 3,741 unchanged. I: on the 292 classes, my index bounds (PARI heights, my floors) are at most the author's, with equality at the maxima (−2861: 11, −2213: 24, 2917: 17). Saturation to `max(mine, author's) + 1` leaves every basis unchanged |
| 3 | `Z > 5·10¹³` for all `0 < |d| ≤ 3000` with no earlier-attack input | Correct | H: list of inputs below. Nothing from the earlier attack is used implicitly |
| 4 | Class 2887: any generator has `ĥ(G) > 64/9`; with the earlier Gram intervals, exclusion at every height | Correct, and correctly labelled | H: arithmetic below. R: the direct square test gives 0 affine points and no point above infinity for 2739 (bound 18,602, 8 s) and 2887 (bound 19,142, 10 s). Control on the `d = 5` cover: 5 abscissae within its cap, and the point above infinity detected |

## 1. Floors

**Constants.** PART6 uses `−log(72)/6 ≤ ĥ − h(t)/6 ≤ log(9)/6` with `t = x³/k`. This is Theorem 1 (5) of `general/gram-formula/REPORT.md` §2, refereed in `reviews/general/REVIEW.md` and checked again in `REVIEW.md` here. It holds uniformly in the twist, by base change to `Y² = X³ + 1` over `Q(k^{1/6})`, since heights are absolute.

**Box.**

- `ĥ ≤ 1/2` gives `H(t) ≤ 72e³ ≈ 1446 < 2048`.
- Write `x = a/b²` in lowest terms; every rational point of `y² = x³ + k` has this form.
- `t = a³/(k b⁶)`, and since `gcd(a, b) = 1`, the cancellation `g = gcd(a³, k b⁶) = gcd(a³, k)` divides `k`.
- So `den t = |k| b⁶ / g ≥ b⁶` and `|num t| = |a|³ / g ≥ |a|³/|k|`, which gives `b⁶ ≤ 2048` (`b ≤ 3`) and `|a|³ ≤ |k|·2048`.

**Exhaustiveness.** The enumerator visits every `(a, b)` in this box, tests `a³ + k b⁶` for an integer square, and tests the reduced height of `t`. The author's direct implementation over reduced `x = u/v` covers the same set. My PARI version agrees on all 292 sampled classes, and the enlarged box adds nothing.

**The two floors below 37/500 are certified lower endpoints, not heights.**

| `d` | Author's lower endpoint | True minimum (PARI) |
|---:|---:|---:|
| 432 | 0.07055 | 0.07505 |
| 5 | 0.07281 | 0.07682 |

Both true minima exceed 37/500, consistent with the earlier floor, and both classes still give index bound 1.

## 2. Saturation

The bound is `I ≤ ⌊√(γ_r^r U/μ^r)⌋`, where `U` is the certified upper Gram determinant (from the dominating upper form, as reviewed in PART3) and `μ` is the class floor. Hermite's inequality applied to the full lattice gives it. PARI's `ellsaturation` below `bound + 1` then removes every prime that could divide the index.

## 3. Inputs of the headline

| Input | Level |
|---|---|
| Height comparison, Theorem 1 (5), and `ĥ ≤ 2 log Z + log(36)/6` | Refereed here (`reviews/general`, `REVIEW.md` §3) |
| Packet identities and the marks dictionary | Lean (kernel-checked here); transversal identities re-derived symbolically by the wildcard referee |
| Finite-list grid search | Refereed here (`reviews/wildcard`) |
| Aligned scalene transversal; rank-zero torsion argument | Refereed here (`REVIEW-PART3`, `REVIEW-PART4`); elementary, using Fermat for exponent 3 |
| Ranks: 2-descent with certified class groups; 32 `L(E,1)` certificates plus Coates–Wiles | Refereed here (replayed and recomputed in PART3/PART4); Coates–Wiles is a published theorem |
| Height-ball, `|n| ≤ 74` and packet searches; the modular prefilter | Refereed here (PART2–PART5 reviews) |
| Per-class floors, Hermite, saturation | Refereed here (this report) |
| `d = 2887` at height 64: rank ≤ 1 by descent, 2-cover search | Refereed here (`REVIEW-PART5` and this report's direct check) |

**Trusted software:** PARI/GP's `ellrank`, `bnfcertify`, `elltors`, `ellsaturation`, `ell2cover`, `hyperellratpoints` (now also cross-checked by the direct C++ test) and `ellan`; Python big integers; C++ `__int128`.

**Nothing from the earlier attack is used,** explicitly or implicitly:

- **Saturation:** the uniform floor 37/500 is replaced by the per-class floors.
- **Rank-one cutoffs:** they use only the generator's certified height and the exact search, with no Gram interval.
- **Height comparison:** it is this attack's own Theorem 1.
- **Data:** the PART2 bases are input data only, re-verified on the curve and re-saturated.

The cube dictionary originated in the earlier attack, but the identities used are kernel-checked here.

## 4. Class 2887

**The generator lies in the nonzero class.** If the rank is 0, trivial torsion leaves no marks. If it is 1 (certified via `L'(E,1)` and Gross–Zagier), then `E(Q) = ZG` with trivial torsion, so `G ∉ 2E(Q)`. The unique nonzero element of `Sel₂` is therefore the class of `G`, and `G` lifts to that 2-cover. The cover search up to the cap, now confirmed by the direct homogeneous square test, then gives `ĥ(G) > 64/9`.

**The Gram step.** The PART4 inequalities are `g(n_j n_k − n_i²) ≤ 1.9345` and `g(−2n_j n_k − n_i²) ≤ 5.026`. With `g > 64/9`, both integer factors are below 0.28 and 0.71, hence ≤ 0.

- **Same signs:** take indices `a < b < c` (distinct, because torsion is trivial and the abscissae are distinct). Then `bc ≤ a²` is impossible.
- **Mixed signs:** write the indices `(a, b, −c)` with `1 ≤ a ≤ b`. Then `ab ≤ c²` and `2bc ≤ a² ≤ ab`, so `2c ≤ a`, which gives `ab ≤ a²/4` and contradicts `b ≥ a`.

The arithmetic is correct.

**Labelling.** "Uses the earlier Gram intervals but not the packet classification" is exact. Neither the uniform floor nor a generator is needed.

**PART5 additions (my earlier optional point).** The Heegner field `K = Q(√−23)` checks out. The primes 2, 3 and 2887 all split (`N = 2⁴·3³·2887²`). The twist has conductor 1,904,728,090,032 and root number +1. The author's 4,000,000-term certificate replays as nonzero (3 s, 86 MB), and PARI gives `L(E^K, 1) ≈ 0.1691`.

## Weak concerns

- **Wording, PART6 "Class 2887".** "using the earlier Gram intervals and this per-class floor" should read "and the cover bound `ĥ(G) > 64/9`". The enumeration floor plays no role in that step.
- **Wording, PART6 §1.** Call 0.07055 and 0.07281 "certified lower endpoints"; the true minima are 0.07505 and 0.07682.

## Paste-ready README row

> Class table, part 6: per-class height floors replace the earlier attack's uniform floor 37/500. Every nontorsion point of height ≤ 1/2 has `x = a/b²` with `b⁶ ≤ 2048` and `|a|³ ≤ 2048|k|`, and this box is enumerated exactly. With them, all 3,741 searched bases (2,857 rank-one generators, 884 bases of rank 2–4) are saturated, with index bounds at most 11 / 17 / 24 / 17 in ranks 1–4. Hence every primitive positive semi-magic square of nine distinct cubes with `0 < |d| ≤ 3000` has largest root `Z > exp((64 − log(36)/6)/2) > 5·10¹³`, with no input from the earlier attack. Class 2887 (rank one, no generator known): any generator has `ĥ > 64/9` by a complete 2-cover search, and with the earlier attack's transversal Gram intervals, but not its packet classification, this excludes the class at every height
>
> Level: **Refereed** (full saturation certificate replayed identically; floors and saturation recomputed independently in PARI on 292 classes; direct cover check replayed with a positive control; 2887 arithmetic checked)

## Statements safe to put in the README

1. For every signed sixth-power-free `0 < |d| ≤ 3000`, every primitive positive semi-magic square of nine distinct cubes has `Z > 5·10¹³` (exactly `> 5.86·10¹³`). It uses no input from the earlier attack: not its floor, its Gram intervals or its classification. — **Refereed**, using published theorems (Coates–Wiles, Fermat for exponent 3, Hermite) and PARI as trusted software.
2. The least canonical height of a nontorsion point on `y² = x³ + 16d`, for `0 < |d| ≤ 3000`, is certified class by class. It is below 37/500 in no class; its smallest values are about 0.0751 (`d = 432`) and 0.0768 (`d = 5`). — **Refereed** (certified lower endpoints 0.0706 and 0.0728; true values from PARI's floating-point heights).
3. In class 2887 any generator has `ĥ > 64/9`, and the class is excluded at every height using the earlier attack's transversal Gram intervals (Prior, refereed there, constants re-certified here) but not its packet classification. — **Refereed**, conditional on those Prior intervals.

## Reproduction

From the repository root (PARI/GP 2.17.4; peak memory per step below 330 MB):

    python3 -B exotic/parity/cube_part6.py --gp gp > reviews/parity/part6_saturation_replay.csv   # identical to the CSV
    (cd reviews/parity && gp -q part6_floor.gp)            # own floors and saturation, sample in part6_sample.gp
    c++ -O3 -std=c++17 exotic/parity/direct_quartic_check.cpp -o reviews/parity/.venv/bin/direct-quartic
    reviews/parity/.venv/bin/direct-quartic 19142 -1 124 6 0 3   # 2887; also 18602 -36 100 36 0 3 (2739), 513 4 4 0 4 1 (control d = 5)
    (cd reviews/parity && gp -q part6_twist.gp)

Outputs: `part6_floor.out`, `part6_floor_compare.out`, `part6_saturation_replay.{csv,log}`, `part6_direct_{2739,2887,control5}.out`, `part6_twist.out`, `part6_twist_certificate.out`.

## Not checked

- The extended 10⁷-bound generator search for 2887. It is discovery only and nothing rests on it.
- PARI internals, used as trusted software throughout this attack.
