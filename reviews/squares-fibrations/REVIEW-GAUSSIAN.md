# Review: Gaussian factors of the four edge cells (`squares/fibrations/GAUSSIAN.md`)

Adversarial referee from a different model family. Under review:
[`squares/fibrations/GAUSSIAN.md`](../../squares/fibrations/GAUSSIAN.md) with
[`gaussian_check.py`](../../squares/fibrations/gaussian_check.py), as committed in 03f4018 (unchanged at HEAD). The
report continues [`UNTRIED.md`](../../squares/fibrations/UNTRIED.md), reviewed in
[`REVIEW-UNTRIED.md`](REVIEW-UNTRIED.md).

## Verdict

**No significant issue in the mathematics. Two paragraphs have lost their formula delimiters and must be
repaired.**

1. **Edge factorisation.** Correct. The norm forms re-derive, and so do the exact contents
   `C_{D,η} = gcd(U, W − ηZ)·gcd(V, W + ηZ)` and `C_{D,η}² = gcd(m + ηD, S)`, which is the column content `g'_η`.
   I checked them symbolically and on all coprime synthetic pairs. They hold at 2 and at primes of `D` and `S` as
   well. The coprimality of `N(A)` and `N(B)` is needed only for the same-axis allocation and for the
   parametrisation, which comes from `UNTRIED.md`, now refereed.
2. **The negative statement is a statement about local methods, and is worded so.** The §4 families are exact
   local points at a single prime. My own exact p-adic solutions (made for the `UNTRIED.md` review) reproduce the
   phenomenon at 17, with genuine local boards: all cells squares, inside-edge content of valuation 2, 4, 6.
3. **`gcd(m² − D², m² − S²) = 1` for both triangles: the proof is complete.** Its inputs:
   - refereed primitivity;
   - the exact axial relation reduced at a good prime;
   - three rational torsion values;
   - the Gaussian torus model from the refereed primitive-diagonal lemma;
   - the test at 97.

   I recomputed the torsion values with my own chords. An independent brute force over all primes up to 200,000,
   with all four sign cases, finds only 97 for `(2,3,5)` and nothing for `(2,5,3)`. Every chart at 97 fails the
   torus test, including the `D ≡ −m` chart that the report removes by reflection.
4. **Genus 1705: the deduction is right.** The double cover `√(ρσ)` of a root component is unramified: `ρ` and `σ`
   are torus units off `e = 0`, and their orders at `e = 0` have equal parity. The 13-adic specialisation argument
   shows it does not split geometrically. Riemann–Hurwitz gives `2·853 − 1 = 1705`. The genus 853 is refereed
   twice: in `reviews/squares-profile-curves/REVIEW-PART3.md` (Jacobian constituents summing to 853, and
   `g(U) ≥ 25` by Hasse–Witt) and in my review of `FULL-SUPPORT.md` (the formula re-derived).

## Per-claim table

| Claim | Verdict | How checked |
|---|---|---|
| 1. Edge cells are norms; Gaussian factor square after dividing the content; the content formulas | correct | symbolic identities; all coprime synthetic pairs with coordinates ≤ 6; derivation below |
| 1'. Uses of `Z[√2]` and `Z[ζ₈]`; absolute irreducibility of the factors | correct as stated | read; the line-unit identity is the refereed one |
| 2. Contents not confinable to finitely many primes by these local tools | correct; scoped to local data | read; reproduced at 17 by independent exact p-adic points |
| 3. `gcd(m² − D², m² − S²) = 1` for `(2,3,5)`, `(2,5,3)` | correct, complete | case analysis re-derived; torsion values by own chords; brute force over all primes ≤ 200,000 ([`gaussian_crossing.py`](gaussian_crossing.py)) |
| 4. Gaussian profile curves geometrically integral of genus 1705 | correct deduction | argument re-derived; inputs refereed |
| Local solubility of both twists at 13, 3, 43, 2, 5, `∞` | plausible | read; the 13 hub recomputed; the 5-adic paragraph is unreadable as printed |

## 1. Edge factorisation and contents

**Norm forms.** Write `A² = U + iV`, `B² = W + iZ`, `u = N(A)`, `v = N(B)`, `m = (uv)²`,
`D = (U² − V²)·2WZ` and `S = 2UV(W² − Z²)`. Then

```
N(WA² + ηZĀ²) = (W² + Z²)u² + 2ηWZ Re(A⁴) = m + ηD.
```

Equivalently, `m + ηD = X² + Y²` with `X = U(W + ηZ)` and `Y = V(W − ηZ)`. The transposed formulas hold for
`m ± S`. The two corners on that line are `(X ± Y)²` and differ by `4XY = 2S`. So the line is the column `j = η`,
and `C_{D,η}² = gcd(m + ηD, S)` is the refereed column content `g'_η`.

**Contents.**

- `A` and `B` are primitive with odd norms. Hence `U, W` are odd, `V, Z` even, `gcd(U, V) = 1`, and
  `gcd(W + Z, W − Z) = 1`.
- This gives `C = gcd(U, W − ηZ)·gcd(V, W + ηZ)`.
- With `X/C`, `Y/C` coprime and `X` odd, `gcd(X² + Y², 2XY) = C²`, since no prime divides both `X'` and
  `X'² + Y'²`.
- The content sees only primes of `S`. A prime of `D` dividing `m + D` divides `m`, so it lies in a row content and
  never in `C`.
- At 2: `X` is odd, so `C` is odd. The primitive pair has odd real part and even imaginary part, which rules out the
  units `±i`. So the stripped Gaussian factor is `±γ²`: **one square class per edge**.

**Coprimality of `u` and `v`.** It enters only through the parametrisation (`UNTRIED.md` §1) and the same-axis
statement that each common divisor of `F_{D,+}` and `F_{D,−}` is allocated to one centre block. That statement
re-derives from the sum and difference, and the determinant `W² + Z² = v²`.

## 2. The negative statement

**What §4 proves.** At every odd prime with `√2 ∈ Q_p` there are exact local points, on the profile and on the
Gaussian torus, whose inside-edge content `C_{D,−}` has prescribed valuation `v_p(z)`. The family data recompute:

- `c·v = 0` and `v₋² − 2v₀² + v₊² = 0` for `v = (−41, 29, 1)` and `(−7, −13, −17)`;
- the differences `−840` and `120`;
- the Jacobians `−14` and `−34`.

**Independent confirmation.** My exact p-adic solutions of the `(2,3,5)` and `(2,5,3)` relations, made for the
`UNTRIED.md` review ([`untried_local.gp`](untried_local.gp)), include at 17 points near `T = (1,0)` at depths 1–3.
There all cells are local squares, because `x − 1 ≈ 2t²` and 2 is a square mod 17. The content of the column
`j = −1` (that is `C_{D,−}²`) has valuation 2, 4, 6.

**Wording.** The report says "the witnesses are local at each prime separately". It concludes that a
fixed-exceptional-prime descent on the raw Gaussian factors fails. Both are statements about this method, not
about global boards. The README row ("cannot be confined to finitely many primes using the Gaussian parameters and
the local profile relation") is accurate.

## 3. The cross-axis gcd

**The argument, re-derived.** Let `p` divide an edge on each axis.

1. Primitivity gives `p ∤ m`. Also `p ≠ 2, 3`: `24 | D, S` makes every edge `≡ m` modulo 2 and 3.
2. Normalise `m = 1`, so `D, S ≡ ±1`. The nonzero cells `−1, 1, 2, 3` must be squares, so `p ≡ 1 (mod 24)`.
   The report says `1 (mod 12)`, which is true but weaker.
3. A column reflection (`j ↦ −j`) keeps the D-axis relation, because the marks depend only on `D²`. So `D ≡ m`.
4. The marks reduce to `(0,0)`, `(1,0)` and `Q = (2, √6)` (for `S ≡ m`), or in the reverse order. The row at
   `x = 0` carries the even coefficient. So the reduced relation is:
   - `[5]Q = (1,0)` for `(2,3,5)` and `[3]Q = (1,0)` for `(2,5,3)`, when `S ≡ m`;
   - `[2]Q = (−1,0)` for both, when `S ≡ −m`.
5. `p` must divide the numerator of `x([5]Q) − 1 = (97·239)²/52487²`, of `x([3]Q) − 1 = 47²/23²`, or of
   `x([2]Q) + 1 = 7²/24`. A prime of the denominator sends `[n]Q` to `O`. My chord computation gives exactly these
   values.
6. Only 97 is `1 (mod 24)`. There, on an actual board, `ρσ = α²` with `α` a unit of the split torus (from the
   primitive-diagonal parametrisation). But `ρσ` is a non-square for every choice of corner signs and both
   embeddings of `i`. Since `i` is a square mod 97, the `i`-twist gives the same test.

**Inputs.**

| input | status |
|---|---|
| primitivity, `gcd(e, 6) = 1`, `24 \| D, S` | refereed |
| the exact axial relation (`(2,3,5)` or `(2,5,3)`) and its reduction at a good prime | definition and good reduction |
| the torus model `α² = ρσ` | follows from `UNTRIED.md` §1, refereed |
| three torsion values and the test at 97 | exact computation, reproduced |

**Synthetic local boards** ([`gaussian_crossing.py`](gaussian_crossing.py)). For every prime `5 ≤ p ≤ 200,000`
and every sign case of `(D, S) ≡ (±m, ±m)`, the script tests:

1. the nonzero cells are squares;
2. the reduced relation holds for some signs, by the group law in `E(F_p)`;
3. the survivors pass the torus test.

Only `(2,3,5)` at `p = 97` with `S ≡ m` (either sign of `D`) passes steps 1 and 2. Both charts fail step 3.
`(2,5,3)` has no crossing chart at all. The rational computation makes the candidate list finite; the brute force is
an independent consistency check of it.

## 4. Genus 1705 and geometric integrality

- **Birationality.** The four corner roots generate the root component's function field: the sign group of order
  16 acts on the corner ratios with trivial kernel, by the half-point sign characters. So the corner-root curve is
  birational to a root component `R` of genus 853.
- **The cover is unramified.** The Gaussian curve is `R(√(ρσ))` (or the `i`-twist).
  - Off `e = 0`, `ρ`, `σ` and their inverses are regular, because they have norm one.
  - At `e = 0`, neither diagonal has both corners zero. Otherwise `m = 0` and `S = ±D`, and the relation would
    reduce to three different two-torsion points with exactly two odd coefficients, which is impossible.
  - So `ord ρ = ±ord e` and `ord σ = ±ord e`, and `ord(ρσ)` is even.
  - Hence the double cover is unramified.
- **No geometric splitting.** A relation `ρσ = c·g²` with `c` constant (after descending `g` up to a constant)
  would give one square class at all `Q₁₃`-points of a component. The hub gives `ρσ ≡ 1`, a square, and an
  even-row sign flip on the same component gives `i` times a square, a non-square. I recomputed `ρσ ≡ 1` at
  `i = 5`; the flip's effect re-derives.
- **Genus.** Riemann–Hurwitz for an étale double cover gives `2·853 − 1 = 1705`. Both twists have this genus.
- **Status of 853.** Proved in `FULL-SUPPORT.md` (my review re-derived it). `REVIEW-PART3.md` independently
  certifies the Jacobian constituents summing to 853 and `g(U) ≥ 25`.

## Fixable gaps

1. **Broken formula rendering.**
   - In §2 the five-adic paragraph reads "At five choose (0 e din25mathbb Z_5), (m=1), …". Presumably it should read
     `0 ≠ d ∈ 25Z₅`, `m = 1`, …; the formulas must be restored.
   - In §4 the end of the first paragraph reads "(p) varies. For (pequiv7mod8) …".

   As printed, the five-adic local claim cannot be checked.
2. **Precision.** "On a primitive board `p ≠ 2, 3` and `p ≡ 1 (mod 12)`" can read `p ≡ 1 (mod 24)`: the cell 2 is
   also a square. §3 already uses this.
3. **Remove the reflection step.** §3 handles `D ≡ −m` by reflection. That is valid, but the brute force shows the
   reflected chart also fails the test directly, so the reflection step can be dropped.

## What I did not check

- The local-solubility claims of §2 at 3, 43, 2, 5 and `∞` (read; the five-adic one is unreadable as printed).
- The absolute irreducibility of the Gaussian factors over `Q̄` (read).
- The precedents (Buell; Pierrat–Thiriet–Zimmermann; arXiv 2310.12164): the classical parametrisation is confirmed
  in the `UNTRIED.md` review (MathPages); these three were not opened.
- Ranks and smaller quotients of the 852-dimensional Prym, which the report leaves open.

## Reproduction

From the repository root:

```sh
nice -n 19 python3 -B squares/fibrations/gaussian_check.py                  # author's replay, < 1 s
nice -n 19 python3 -I reviews/squares-fibrations/gaussian_crossing.py       # crossing brute force, about 1 s
nice -n 19 python3 -I reviews/squares-fibrations/untried_gaussian_spot.py   # identities, torsion values, 97 test (sympy)
nice -n 19 gp -q reviews/squares-fibrations/untried_local.gp                 # exact p-adic local points
```

Outputs:

- [`author_replay_untried_gaussian.out`](author_replay_untried_gaussian.out)
- [`gaussian_crossing.out`](gaussian_crossing.out)
- [`untried_gaussian_spot.out`](untried_gaussian_spot.out)
- [`untried_local.out`](untried_local.out)

## Statements safe to put in the README

Paste-ready row:

| II | Magic squares of squares, Gaussian factors of the four edge cells. On a deficient primitive board each edge cell `m ± D`, `m ± S` is the norm of an explicit Gaussian integer in the parameters `A, B` of the centre root; after dividing out the line content `C` (with `C² = gcd(m ± D, S)`, the column content, respectively `gcd(m ± S, D)`) it is a Gaussian square, one square class per edge. Exact local points show that these contents can involve arbitrarily large primes, so no argument using only the Gaussian parameters and the local profile relation confines them to a finite set. For `(2,3,5)` and `(2,5,3)`, `gcd(m² − D², m² − S²) = 1` at every height (the only candidate crossing prime, 97, fails the Gaussian torus test). The two Gaussian profile curves are unramified, geometrically integral double covers of the genus-853 root components, of genus 1705. Both profiles remain open | **Refereed** (adversarial review by an agent of another model family: no significant issue; the edge identities checked symbolically and on synthetic pairs; the cross-axis gcd proof complete, its torsion values recomputed and a brute force over all primes up to 200,000 finding only 97; the genus deduction re-derived, with the root genus refereed twice). Two paragraphs need their formulas restored | index 2: refereed | [`squares/fibrations/GAUSSIAN.md`](squares/fibrations/GAUSSIAN.md), [`reviews/squares-fibrations/REVIEW-GAUSSIAN.md`](reviews/squares-fibrations/REVIEW-GAUSSIAN.md) |

Safe statements, with levels:

1. **Edge factorisation:** `m + ηD = N(WA² + ηZĀ²)`, with content `C_{D,η} = gcd(U, W−ηZ)·gcd(V, W+ηZ)` and
   `C_{D,η}² = gcd(m+ηD, S)`; after stripping, the Gaussian factor is a square (one class per edge). Transposed
   formulas for `m ± S`. *Written proof, independently refereed; identities checked exactly.*
2. **The edge contents can involve arbitrarily large primes on exact local points**, so local arguments with these
   parameters cannot confine them. *Written proof, refereed; reproduced on independent p-adic points.*
3. **For `(2,3,5)` and `(2,5,3)`: `gcd(m² − D², m² − S²) = 1` on every deficient primitive board.** *Written proof,
   independently refereed; torsion values and the test at 97 recomputed; brute force to 200,000 consistent.*
4. **The two Gaussian profile curves are geometrically integral, unramified double covers of the root components,
   of genus 1705.** *Written proof, refereed; conditional only on the refereed root genus 853.*
5. **Open:** both triangle profiles; ranks and quotients of the new 852-dimensional Prym; local solubility at the
   places not checked here.
