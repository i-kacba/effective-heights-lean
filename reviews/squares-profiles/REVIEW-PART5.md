# Referee report: split-prime elliptic Chabauty for endpoint profiles

Under review: [`squares/profiles/PART5.md`](../../squares/profiles/PART5.md) as committed on `main` at `1f9430d`. The review covers the
scripts `elliptic_chabauty.py`, `elliptic_chabauty_pari.py`, `elliptic_chabauty_scan.py` and `chabauty_survivor_table.py`, the table
`chabauty-survivors-500.csv`, and their `.out` files. None of these files has changed since `1f9430d`. Background: my reviews of
parts 1–4 in this folder, in particular [`REVIEW-PART4.md`](REVIEW-PART4.md), which left the rank of the direct norm-13 curve
conditional on an unreplayed dyadic computation.

**State of the checks.** Every computation named here finished before this report was written, and nothing is left running.
Two short `gp` runs started while less than the 4 GB required by the machine rules was available: 0.6 s and 52 s, each with a
1 GB stack. Every other run was started only after the available memory had been checked.

## Verdict

**I could not break it. No clear defect.** The rank-one input that review 4 left open is now settled unconditionally.

1. **The direct norm-13 curve has rank exactly 1 over `K = Q(i)`.** I computed its full 2-Selmer group myself, with all local
   conditions (§1). It has 2 elements, so the rank is at most 1, and the known point gives rank at least 1. The known point is
   divisible by 2: `G₁₃ = (0, π²) = [2]H` with `H = (−5+12i, 96+40i)`. The procedure was validated on 13 curves of certified
   rank. Its own square tests agreed with PARI's `nfislocalpower` in 38,015 cases.
2. **Claims (i) and (ii), the complete rational-parameter lists, are correct.** I recomputed every residue class: 5 on `E₁₃` and
   8 on `E₁₇`. For each class I took the full 5-adic expansion of the parameter difference to `k²³`, from exact formal groups
   over `K`, and checked it against exact `K`-arithmetic at `k = 1, 2, −1`.
   - The classes with equal residues are exactly `O, G, −G` on `E₁₃` and `O, Q` on `E₁₇`.
   - Their Strassmann bounds are `2, 1, 1` and `1, 1`, with leading residues `k², 4k, k` and `k, 4k`, as the report's table
     says.
   - Every bound is used up by the known zero `k = 0`.
3. **The saturation argument is right and needs no global index** away from 5 for `E₁₃`, and away from 2 and 5 for `E₁₇`
   (§3).
4. **Claim (iii), the families, follows**, from Part 4's factor supports and the forced boundary twist `W² = f(T)/f(0)`. Review 4
   did not referee that forcing step as an exclusion argument, so I checked it here step by step (§5). It is simpler than the
   report says: `f(d²)` has no residue root at the conjugate of the Eisenstein prime, for both `f₁₃` and `f₁₇`, so the étale
   argument is not needed there. Through norm 500 the eight tabulated profiles are exactly the members of the two families.
5. **Claim (iv) is exact.** 29 of 33 profiles remain through norm 74, and 204 of 233 through norm 500.

| Claim | Verdict | Level after this report |
|---|---|---|
| (i) `E₁₃` has exactly the rational-parameter points `O, (0, ±(3−2i)²)` | Correct | **Written proof plus exact computation, refereed.** Rank 1 unconditional (my 2-Selmer computation); Chabauty recomputed |
| (ii) `E₁₇` has exactly the two points above `T = 0`; neither curve admits `T = d² ≠ 0` | Correct | **Written proof plus exact computation, refereed.** Rank 1 from my descent in review 4 |
| (iii) every endpoint `(a,0,b)` with `c = 13^r17^s29^t` (`r ≥ 1`) or `c = 17^r` (`r ≥ 1`) is impossible at every height; eight entries through norm 500 | Correct | **Written proof, refereed;** the forcing step checked here |
| (iv) 29 of 33 (norm 74) and 204 of 233 (norm 500) remain | Correct | Exact, reproduced independently |

This is the first referee pass. A statement announced outside the repository needs the second, slower pass required by the
rules of this project.

## 1. Rank one of the direct norm-13 curve

Review 4 reproduced the bound `rank ≤ 2`. The sharpening to 1 came from the author's dyadic residue computation
(`norm13_local.py`), which I had not replayed. Instead of replaying that script I computed the 2-Selmer group directly:
[`part5_selmer13.gp`](part5_selmer13.gp), output in [`part5_selmer13.out`](part5_selmer13.out).

**Setup.** The curve is `y² = g(x)` with `g = x³ + π(−11−10i)x² + π²(7+4i)x + π⁴` and `π = 3 − 2i`. This is the report's model,
and it equals `π³ f₁₃(x/π)`. The cubic `g` has no root in `K`. The descent uses `L = K[u]/g`, a sextic field. `bnfcertify`
certifies its class number as 1, its unit rank is 2, and its roots of unity have order 4.

| Step | Result |
|---|---|
| Bad primes `S_K` (primes dividing `2·disc g`) | `1+i` and `π = 3−2i` only |
| `L(S,2)` | dimension 5: a torsion unit, two fundamental units, the prime over 2 (`e = 2, f = 3`), the prime over `π` (`e = 3`) |
| Classes with square norm to `K` | 4 classes (dimension 2), all units, as Part 4 says |
| Local image at `π` | `L ⊗ K_π` is a cubic field, so `E(K_π)[2] = 0` and the image is trivial. All 4 classes are local squares there, so nothing is cut |
| Local image at `1+i` | `E(K_v)[2] = 0`, so the image has dimension `0 + [K_v:Q₂] = 2`. It is spanned by sampled local points, and the class of the global point lies in it |
| Classes in every local image | **2**: the trivial class and one other |
| The known point | `(0, π²) = [2]H` (`ellisdivisible`), so its class is trivial; `H` gives the other class |

So `Sel₂(E₁₃/K)` has dimension 1 and `E₁₃(K)[2] = 0`, hence `rank ≤ 1`. Since `G₁₃` has infinite order, **the rank is exactly 1**.
This is the result the author's residue method found: "two survive on the direct quotient".

**Control: the reciprocal norm-13 curve.** The same code finds all four classes at both primes, so `Sel₂` has dimension 2 and
the rank lies in `[1,2]`. This agrees with Part 4 and with the root number `+1`.

**Validation.** On 13 base changes `y² = x³ + a₂x² + a₄x + a₆` from `Q`, the computed 2-Selmer dimension over `K` equals the
certified rank over `K` in every case. That rank is `rank E(Q) + rank E^{(−1)}(Q)`, with both terms exact by `ellrank` over `Q`.
The local square tests are my own:
- at odd primes, Euler's criterion in the residue field;
- over 2, Hensel's criterion, with the unit squares enumerated modulo `𝔓^{2e+1}`.

They agreed with `nfislocalpower` in all 38,015 tests. In 395 dyadic tests, in validation fields with several primes over 2, I
used `nfislocalpower` alone.

The first version of this script had two bugs, which the validation exposed: one curve came out with a Selmer dimension below
its certified rank.
- `nfeltreduce` does not return canonical residues.
- A GP closure captured a growing list by value.

Both are fixed. The output now also checks that each known global point's class lies in every computed local image.

## 2. Models, maps and points

From [`part5_chabauty.gp`](part5_chabauty.gp), output in [`part5_chabauty.out`](part5_chabauty.out). All arithmetic is exact
over `K`.

| Statement in the report | Check | Result |
|---|---|---|
| `E₁₃` is `W² = f₁₃(T)/π` with `X = πT`, `Y = π²W` | identity `X³ + a₂X² + a₄X + a₆ = π³ f₁₃(X/π)` | ✓ |
| `E₁₇` and the map to `T` | `s = −2+4i+16X/ρ²`, `q = 64Y/ρ³` maps `E₁₇` onto Part 4's cubic `q² = s³ + c₂s² + (c₁c₃−4c₄)s + c₃² + c₁²c₄ − 4c₂c₄` of `f₁₇/ρ` | ✓ identically |
| `T = (2q + a₁s + 2a₃)/(s² − 4a₄)` is the parameter of the quartic | cubic → quartic with `W = (sT² − a₁T − 2)/2` lands on `W² = f₁₇(T)/ρ`; quartic → cubic lands on the cubic; both maps are defined over `K`, so the map is birational over `K` | ✓ symbolically |
| `G₁₃`, `G₁₇` have infinite order; torsion `1` and `Z/2 = ⟨τ⟩` | `ellorder`, `elltors` | ✓ |
| `T(±G₁₃) = 0`; `T₁₇(O) = T₁₇(Q) = 0` with `Q = τ − G₁₇`; `(s,q)(Q) = (−6−12i, −32−8i)` | exact | ✓ |
| The involution of the degree-two map is `P ↦ Q − P` | `T₁₇(Q − P) = T₁₇(P)` on four points | ✓ |

## 3. The saturation argument

Let `Γ = E(Q₅) × E(Q₅)` be the product over the two embeddings, `i ↦ 2` and `i ↦ 3` mod 5. Both curves have good reduction at
both places (`v₅(Δ) = 0`). My own point counts and orders of reduction agree with the report's table:

| | `#Ẽ(F₅)` | order of `G̃` | `M` | `z([M]G) mod 25` | `log z([M]G)/5 mod 5` |
|---|---|---|---|---|---|
| `E₁₃` | `5, 5` | `5, 5` | 5 | `20, 10` | `4, 2` |
| `E₁₇` | `8, 4` | `4, 4` | 4 | `5, 10` | `1, 2` |

The argument, re-derived:
- **`E₁₃`.** `Γ` is pro-5, being an extension of a group of order 25 by `(5Z₅)²`. If `G = [m]P_gen` with `5 ∤ m`, then `[m]` is
  an automorphism of `Γ`. So `P_gen ∈ Z₅·G`, and every point of `E(K)` lies in `⋃_{j mod 5} ([j]G + Z₅·[5]G)`. And `5 ∤ m`
  holds: otherwise `G̃ ∈ 5Ẽ(F₅) = {O}`, but `G̃` has order 5. The report phrases this through `z([5]G)`, which is equally valid.
- **`E₁₇`.** `Γ` is the product of a 2-group of order 32 and `(5Z₅)²`. So `[m]` is an automorphism of `Γ` as soon as
  `gcd(m, 10) = 1`.
  - `5 ∤ m`: otherwise `[4]G = [20]H`, and at the place where `Ẽ(F₅)` has order 4 this would have `v(z) ≥ 2`. But `z([4]G)`
    has valuation 1 there.
  - `2 ∤ m`: at that place `Ẽ(F₅) ≅ Z/4`, and `G̃`, `G̃ + τ̃` both have order 4, so neither is a double. I checked these orders
    by exact multiplication over `K`.

  Hence `E(K) ⊂ {[j]G + ετ + [k][4]G : j mod 4, ε ∈ {0,1}, k ∈ Z₅}`. Writing `a ∈ Z/4 × Z₅` as `j + 4k` is possible because 4
  is a unit in `Z₅`.

**The global index at other primes does not enter**, as the report says. One fact the report leaves open: `G₁₃` is in fact
twice a point (§1). This is harmless here.

## 4. Residue classes and Strassmann bounds

For each class `P₀ + [k]H₀`, with `H₀ = [M]G`, I worked from the exact formal group over `K`:
- `w(z)`, `x = z/w`, `y = −1/w`, the invariant differential, `log`, and `exp = log⁻¹`, to `O(z²⁸)`;
- the parameter on `P₀ + Q(z)` as an exact series in `z`, using `T` (or `1/T` when `T(P₀)` is `∞` or non-integral);
- its embedding into `Q₅` (precision `5⁴⁰`) at both places, composed with `z(k) = exp(k·log z(H₀))`;
- `F(k)` = first place minus second, to `k²³`.

The series agrees with exact `K`-arithmetic at `k = 1, 2, −1` to `5¹⁹` or better in every class.

| Curve, class | Residues (`i↦2`, `i↦3`) | Valuations of the coefficients of `F`, `k⁰…k⁸` | Strassmann bound `N` | `F/5^e mod 5` |
|---|---|---|---|---|
| `E₁₃`, `O` (chart `1/T`) | `∞, ∞` | `∞, ∞, 2, ≥43, 4, ≥45, 5, ≥46, 7` | 2 (`e = 2`) | `k²` |
| `E₁₃`, `G` | `0, 0` | `∞, 1, 2, 3, 4, 4, 5, 6, 7` | 1 (`e = 1`) | `4k` |
| `E₁₃`, `−G` | `0, 0` | `∞, 1, 2, 3, 4, 4, 5, 6, 7` | 1 | `k` |
| `E₁₃`, `±[2]G` | `1, 3` | residues differ | — | — |
| `E₁₇`, `O` | `0, 0` | `∞, 1, 2, 3, 4, 6, 5, 6, 7` | 1 | `k` |
| `E₁₇`, `τ − G = Q` | `0, 0` | `∞, 1, 2, 3, 4, 6, 5, 6, 7` | 1 | `4k` |
| `E₁₇`, the other six classes `[j]G + ετ` | `(1,0), (3,4), (∞,4), (∞,4), (3,4), (1,0)` | residues differ | — | — |

The coefficients beyond `k²³` have valuation at least `3n/4`. Two facts give this: the chart series is integral in `z`, and
`z(k)` has coefficients of valuation at least `n − (n−1)/4`. Each bound `N` is therefore exact. Each is used up by `k = 0`,
which has multiplicity 2 for `E₁₃, O` because `1/T` is even there. **The only `K`-points with rational parameter are `O, ±G₁₃`
(`T = ∞, 0, 0`) and `O, Q` (`T = 0, 0`).**

## 5. The families (§3 of the report)

The chain for `c = 13^r 17^s 29^t` (`r ≥ 1`), with `f = f₁₃`, `π = 3 − 2i`. The case `c = 17^r` with `f₁₇`, `ρ = 1 + 4i` is
the same.

| Step | Source | Checked |
|---|---|---|
| One of the two conjugate first-descent equations contains `f` as a monic factor, for every `c` with `13 ∣ c` | Part 4 §2 (CM; refereed in review 4) | — |
| Outside `2c`, `v(f(d²))` is even | Part 4 §2 resultant supports (refereed) | — |
| At `π`, `f` is Eisenstein, so odd valuation is possible only here | `f₁₃` and `f₁₇` are Eisenstein at `3−2i` and `1+4i` | ✓ `part5_families.py` |
| At the conjugate prime, `f(d²)` is a unit | no residue root of `f(d²)` at `3+2i` (`f₁₃`) or at `1−4i` (`f₁₇`); stronger than the report's étale argument | ✓ |
| At the primes over 17 and 29 (`f₁₃`) and over 13 (`f₁₇`), `f(d²)` is a unit | no residue root in either embedding; at a pole the monic form gives a unit | ✓ (matches the report's table) |
| At `1+i`, the class is that of `f(0)` | `d ∈ 8Z₂`, so `f(d²) ≡ f(0) mod 64`; of the classes `1, i, f(0), i·f(0)`, only `f(0)` passes the square test mod 64 | ✓ |
| So `W² = f(d²)/f(0)`, a `K`-point with rational `T = d²` | — | — |
| `T ∈ {0, ∞}`, hence `d = 0`, a degenerate board | §§1–4 | ✓ |

**Finite table.** Through norm 500 there are 62 square-boundary endpoint pairs. My own enumeration puts exactly eight of them in
the two families, the report's eight:

| Profile | `c` |
|---|---|
| `(7,0,17)` | 13 |
| `(7,0,23)` | 17 |
| `(1,0,239)` | 13² |
| `(199,0,241)`, `(31,0,311)` | 13·17 |
| `(79,0,401)` | 17² |
| `(217,0,487)`, `(193,0,497)` | 13·29 |

The other six pairs with `13 ∣ c` or `17 ∣ c` all have `5 ∣ c` (`c = 65, 85, 325`), so Part 4 already excludes them. The CSV
columns `factor_norm` and `extra_primes_checked` agree with the factorisation of `c`. [`part5_families.py`](part5_families.py),
output in [`part5_families.out`](part5_families.out).

**§4 of the report, the reciprocal curves.** `f₁₃(1) = −8i = (2−2i)²` and `f₁₇(1) = −16 = (4i)²`, so `T = 1` lies on both
reciprocal curves. `d = ±1` violates the base squares. The remark is correct and excludes nothing.

## 6. Counts

`chabauty-survivors-500.csv` keeps all 233 rows and every Part 4 column of `second-descent-500.csv` unchanged. It marks exactly
the eight family rows as excluded in Part 5, all of them retained by Part 4.

| Through norm | Remaining | Excluded in Part 4 | Excluded in Part 5 |
|---|---|---|---|
| 74 | 29 of 33 | 2 | 2 |
| 500 | 204 of 233 | 21 | 8 |

## 7. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **The rank-one citation.** At `1f9430d`, §1 cites Part 4 for "rank one" of `E₁₃`, which then rested on the unrefereed dyadic
   computation. It is now refereed by §1 of this report. The Part 4 status line that says "not replayed" can be updated
   accordingly.
2. **State the forcing of the twist in Part 5 itself.** §3 says "by the dyadic and Gaussian ideal argument in Part 4". The
   family claim rests on three local facts, which I verified. They should appear explicitly in the report:
   - `f(0)` is Eisenstein;
   - `f(d²)` has no residue root at the conjugate prime, which is simpler than the étale argument;
   - the dyadic class is `f(0)`.

### (c) Weak concerns

1. `G₁₃ = [2]H`. The report correctly asserts no primitivity, and nothing depends on it.
2. The `E₁₃` saturation sentence ("`[5]H` is formal…") is roundabout but correct. The contradiction is already that `G̃ ≠ O`.
3. Part 5 uses `π = 3−2i`, while Part 4 §3 uses `π = 1+2i`. Worth a footnote.
4. `chabauty_survivor_table.py` hardcodes the eight exclusions rather than deriving them. My enumeration confirms the list.

### (d) Optional

1. `f₁₇(d²)` also has no residue root at either prime over 29, or over 13, or at `1−4i`. The norm-17 argument therefore extends
   verbatim to `c = 13^r 17^s 29^t` with `s ≥ 1`, which adds `c = 17^s 29^t`. That case is not in the report, and no pair
   through norm 500 needs it.
2. Through norm 500, every endpoint pair with `13 ∣ c` or `17 ∣ c` is now excluded, by Part 4 or Part 5.

## 8. What I did not check

- The author's scripts were not executed: `cypari2` is not installed here. I read them in full and reproduced their claims with
  independent code.
- PARI was trusted for `bnfinit`/`bnfcertify`, `rnfeltnorm`, `ellisdivisible`, `elltors`, `ellorder` and `ellrank` over `Q`.
  `nfislocalpower` served only as a cross-check, except in the 395 validation tests noted in §1.
- Part 4 §2 (CM factor patterns and supports) and the first descent are inputs refereed in earlier reviews, not re-derived here.
- The rank-two remarks of §4 beyond the identities above.
- The second referee pass.

## 9. Reproduction

From this folder (PARI/GP 2.17, Python 3 standard library). Each command finishes within a minute.

```sh
nice -n 19 gp -q -s 1G part5_selmer13.gp < /dev/null
nice -n 19 gp -q -s 1G part5_chabauty.gp < /dev/null
nice -n 19 python3 -B part5_families.py
```

## The statement I would sign

> **Theorem.** Let `a < b` be coprime odd integers with `a² + b² = 2c²`, where either `c = 13^r 17^s 29^t` with `r ≥ 1` and
> `s, t ≥ 0`, or `c = 17^s` with `s ≥ 1`. In a 3×3 magic square of nine distinct integer squares, no axis has outer marks
> satisfying a relation of magnitudes `(a,0,b)`, with the endpoints in either order, at any height. Through norm 500 these are
> exactly the eight profiles `(7,0,17)`, `(7,0,23)`, `(1,0,239)`, `(199,0,241)`, `(31,0,311)`, `(79,0,401)`, `(217,0,487)` and
> `(193,0,497)`.
>
> *Inputs.*
> 1. The refereed theorem (`24 ∣ D`; the smooth-cusp class at 2).
> 2. The refereed reduction to the two-support curve, with `d ∈ 8Z₂` (sector-23 Part 2 §7).
> 3. The refereed first descent (Part 2 §3).
> 4. The CM factor patterns and supports of Part 4 §2 (refereed in review 4).
> 5. The local facts forcing `W² = f(d²)/f(0)` (§5 here).
> 6. `rank E₁₃(K) = 1` with trivial torsion (2-Selmer computation, §1 here). `rank E₁₇(K) = 1` with torsion `Z/2`
>    (2-isogeny descent, review 4).
> 7. The 5-adic Chabauty computation of §§3–4 here, Strassmann's theorem, and the standard formal-group facts at a prime of
>    good reduction with `p = 5 > e + 1`.
>
> No unrefereed report, conjecture or third-party result enters. *Level:* written proof plus exact computation, refereed once
> (this report). The second, slower pass is needed before outside announcement.

**What must not be said on its strength.**
- That every endpoint profile with `13 ∣ c` or `17 ∣ c` is impossible. Only the shapes above are proved. `c = 13·37`,
  `c = 17·37` and similar are not covered, and the `5 ∣ c` cases rest on Part 4.
- That the reciprocal norm-13 rank is known. Its 2-Selmer rank is 2, so the rank is in `[1,2]`.
- That `G₁₃` or `G₁₇` generates the Mordell–Weil group. `G₁₃` is twice a point.
- That the computations are independent of PARI. Class groups and units, torsion and divisibility come from PARI; the local
  square tests and the Chabauty series are mine.
- That anything adjacent is excluded, or that the two-support sector is closed. 29 of 33 profiles remain through norm 74, and
  204 of 233 through norm 500.

## Statements safe to put in the README

Paste-ready status-table row (new row for `squares/profiles/PART5.md`):

| II | Magic squares of squares, elliptic Chabauty for endpoint profiles. (i) **No magic square of nine distinct integer squares has, on either axis, outer marks with a relation of magnitudes `(a,0,b)` where `a² + b² = 2c²` and `c = 13^r 17^s 29^t` (`r ≥ 1`) or `c = 17^s` (`s ≥ 1`), at any height.** Through norm 500 these are the eight profiles `(7,0,17), (7,0,23), (1,0,239), (199,0,241), (31,0,311), (79,0,401), (217,0,487), (193,0,497)`. Proof: the second descent forces `W² = f(d²)/f(0)` on the norm-13 or norm-17 Gaussian factor. Both quotient curves have rank 1 over `Q(i)`, and Chabauty at the split prime 5 shows that their only points with rational parameter have `T ∈ {0, ∞}`. (ii) After parts 4 and 5, 29 of the 33 two-support profiles of norm at most 74 remain, and 204 of 233 of norm at most 500 | (i) written proof plus exact computation, **refereed**. The norm-13 rank is exactly 1 by the referee's 2-Selmer computation, validated on 13 curves of certified rank; the norm-17 rank by the referee's 2-isogeny descent. The residue classes and Strassmann bounds were recomputed from exact formal groups to `k²³`, and the forcing of the twist checked step by step. A second referee pass is needed before outside announcement. (ii) exact, reproduced | index 2: refereed (not used: the proof is a descent and a Chabauty bound) | [`squares/profiles/PART5.md`](squares/profiles/PART5.md), [`review`](reviews/squares-profiles/REVIEW-PART5.md) |

Safe statements with evidence levels:

1. The family theorem, in the form signed above. **Written proof plus exact computation, refereed once; unconditional.**
2. The direct norm-13 boundary quotient `y² = x³ + π(−11−10i)x² + π²(7+4i)x + π⁴` (`π = 3−2i`) has rank exactly 1 over `Q(i)`,
   with trivial torsion. Its 2-Selmer group has order 2, and `(0, π²)` is twice a point. **Unconditional, referee's
   computation.**
3. The reciprocal norm-13 quotient has 2-Selmer rank 2 and rank in `[1,2]`. **Unconditional bound.**
4. On these two rank-one curves the points with rational parameter are `O, (0, ±π²)` and `O, τ − G₁₇`. **Refereed
   computation.**
5. With parts 4 and 5, 29 two-support profiles of norm at most 74 remain open. **Refereed.**
