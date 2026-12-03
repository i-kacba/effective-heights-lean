# Referee report: PART5, "The Ramanujan line has no affine rational point"

Object: `exotic/fibrations/PART5.md` with its certificates `ramanujan_disk.gp` and
`ramanujan_quotients.gp` (commit 328bfae on main, files unchanged in the checkout).
Scope: the line theorem itself. Its consequence for the threefold rests on PART4,
which is outside this report.

## Verdict

**I could not break it.** No clear defect was found. Every step of the proof was
re-derived or recomputed independently, and the two computations that carry the
theorem (the rank bound for E over K and the 61-adic determinant) were confirmed by
routes that share no code and little theory with the author's certificate.

- **The theorem** (no rational s with s, s + 999, 47385 − s, 46657 − s all cubes; the
  genus-55 curve has exactly one rational point): **written proof with unconditional
  computational certificates, independently refereed here; all decisive computations
  reproduced by independent code.** No GRH, no conjecture on Tate–Shafarevich groups.
- **Rank of E(K) = 2**: confirmed three ways: the author's 3-isogeny descent (replayed),
  my recomputation of that descent with the local images found by exhaustive local
  solubility instead of Tamagawa numbers and minimal models, and my own full 2-descent
  over K (a different descent, class group of the degree-9 field certified).
- **The 61-adic matrix M and det M ≡ 57 (mod 61)**: reproduced exactly by an independent
  Python implementation (different model, different coordinates, precision 61⁹).
- **Section 4** is not used by the theorem. What I spot-checked there is correct.
- PART5 states the dependence of the threefold corollary on PART4 (theorem paragraph:
  "Its application to the whole threefold uses the genus-four determination in Part IV").

What remains are presentation suggestions (below); none affects correctness.

## Per-claim table

Evidence levels: **P** = written proof, refereed here; **C** = finite exact computation,
reproduced by independent code; **C′** = exact computation, author's certificate replayed
and spot-checked only; **N** = numerical. "Own" means code in this folder written from the
definitions.

| # | Claim in PART5 | Verdict | Level | How checked |
|---|---|---|---|---|
| 1 | No residue s₀ mod 61 makes all four s₀ − a cubes, zero allowed | correct | C | Own Python from the definition, twice (set of cubes; direct solvability of t³ = s − a). `referee_checks.py` A1, A3. Same at 211 (A2). 61 and 211 are the only such primes below 1000 |
| 2 | Hence v₆₁(s) = −3n < 0 for every affine solution | correct | P | If v₆₁(s) ≥ 0 all four s − a are 61-integral, so are their rational cube roots, and reduction contradicts 1. If v₆₁(s) < 0 all four s − a have the valuation of s; there is no mixed case. s = u₀³ gives 3 ∣ v |
| 3 | Smooth model, genus 55, 27 points above ∞, one rational | correct | P | Jacobian criterion by hand on both charts; genus from the complete intersection (3,3,3) in P⁴ and again from Riemann–Hurwitz for the (Z/3)⁴ cover with five branch points; the 27 points are [1 : ζⁱ : ζʲ : ζᵏ : 0] |
| 4 | Quotient C : h² = w⁶ − 7094w³ + 1369, squarefree | correct | C | sympy, B1–B2. Bad primes of C: 2, 3, 5, 7, 13, 37; good reduction at 61 |
| 5 | Every affine solution lies in the disc of I₊; τ = 1/w has valuation n | correct | P + C | (2s+999)/(27w³) − 2 = (−95769s − 999·47385)/(s(s+999)) (B3′), of valuation 3n; so h/w³ ≡ 1 mod 61³ⁿ. v(w³) = −3n |
| 6 | Only three conditions are used after step 1 | legitimate | P | The fourth condition enters only through 1. Each three-condition subset has rational solutions (s = 729, 1, 46656, 45657) and each survives the residue test, as it must (A4). (w,h) = (−1,92), (0,±37), I₋ lie outside the disc |
| 7 | Map C → E over K, I₊ ↦ T = (0,B), points P and R on E | correct | C | sympy modulo g³ = 37, B5–B12, C4 |
| 8 | Cl(K) ≅ Z/3 certified; K(S,3) has dimension 5 | correct | C | PARI `bnfcertify` (replayed). The five S-unit generators are S-units by their norms and independent modulo cubes by cube characters at split primes (own), which with Dirichlet's rank 5 gives O_S*/cubes without trusting `bnfunits` |
| 9 | Local images of the ψ-descent and log₃ c_v(ψ) at the nine bad places; total 0 | correct | C | Own: every class of K_v*/K_v*³ decided by exhaustive local solubility of its 3-covering (no Tate algorithm, no Tamagawa numbers, no differential scaling). Agrees with the certificate at all nine places, with PARI's reduction data over Q and over K, and with a Tate-curve analysis by hand |
| 10 | dim Sel_ψ ≤ 1 | correct | C | Own linear algebra over F₃ with my local images: rank 4 on the five S-units, with the author's five places and with all nine. The surviving line is the class of f(T) = −1/(2B) |
| 11 | s_ψ − s_φ = −1, rank E(K) ≤ s_ψ + s_φ − 1 ≤ 2 | correct | P + C | Greenberg–Wiles/Cassels formula re-derived with M = E′[ψ] ≅ μ₃; exact sequence for ψ∘φ = [3] with E(K)[3] = Z/3, E′[ψ](K) = 0 |
| 12 | rank E(K) ≤ 2, independent route | correct | C | Own full 2-descent over K: dim Sel²(E/K) = 2, E(K)[2] = 0, degree-9 field certified (`twodescent_referee.gp`) |
| 13 | rank E(K) ≥ 2 | correct | C (+N) | Unit 2×2 minor of the 61-adic logarithms of R, P (own, D5); classes of R, P independent in Sel² (own); height regulator 403.86 (N) |
| 14 | rank E(Q) = 1 | correct | C′ | PARI `ellrank` = [1,1] (unconditional 2-descent). Not needed for the theorem |
| 15 | 61 splits completely, good reduction, #E(F₆₁) = 54 | correct | C | Own, D1–D2 |
| 16 | M = [[34,27,18],[34,6,51],[34,28,53]], det ≡ 57 | correct | C | Own Python: model with a₂ kept, homogeneous coordinates, full formal logarithm series, precision 61⁹ (D3–D4). ℓ(R) also from exact rational arithmetic for 6R (D7). Trace relation Σᵢ ℓᵢ(P) = 0 holds to full precision (D6) |
| 17 | dx/(2y) = (−g/(2q) + O(τ))dτ with 61-integral coefficients; I₊ ↦ T | correct | P + C | sympy C1–C4; closed form φ*(dx/2y) = (w − g)dw/(2g²h) (E1) |
| 18 | log(54Q(τ))/61ⁿ ≡ −(54/2q)(τ/61ⁿ)(18,51,53)ᵀ mod 61 | correct | P + C | Proof checked; tested with my elliptic arithmetic at depths n = 1, 2, 3, five τ each, all three embeddings (D8). The certificate does not test this column |
| 19 | The disc of I₊ contains only I₊, at every depth | correct | P | Strassmann argument written out below |
| 20 | The Chabauty step and the index of ⟨R,P⟩; saturation | correct | P | The argument does not depend on the index (below). 61-saturation follows from the unit minor; 3-saturation is not needed |
| 21 | rank J(C)(Q) = 1 | correct given 11–13 | P | Argument read; the three pullbacks span the holomorphic differentials and sum to zero (E1). Not needed for the theorem |
| 22 | §4: ten elliptic classes, all of positive rank | correct where checked | C′ | Certificate replayed for all ten; own spot-check of d = 5957, 28, 125615 (rank bounds, independence by height regulator) |
| 23 | §4: images in 244·E₅₉₅₇(Q) and 35·E₂₈(Q) | correct | C | Reduction orders 4, 183 and 21, 15 recomputed by repeated addition; logic checked |
| 24 | §4: no further elliptic class (fifteen genus-2 and five genus-3 factors Q-simple) | not broken | C′ | Character count 10 + 30 + 15 = 55 checked by hand; certificate replayed; three sextics re-tested at other primes. The five Picard point counts were not recomputed independently |
| 25 | Dependence of the threefold corollary on PART4 is stated | yes | – | Read |

## The points of the brief, in order

### 1. Step (1)

Recomputed from the definition: the set of s₀ ∈ F₆₁ with all four s₀ − a in the image
of t ↦ t³ (which contains 0) is empty. The deduction v₆₁(s) < 0 is complete: the case
"61 in the denominator of only some radicals" cannot occur, because for v₆₁(s) ≥ 0 all
four radicands are 61-integral and for v₆₁(s) < 0 all four have the valuation of s.
The description of the fibre above s = ∞ and smoothness are correct.

### 2. Step (2)

w³ = s(s+999)/(27(s−47385)) and h = (2s+999−27w³)/27 give h² = w⁶ − 7094w³ + 1369
identically. For v₆₁(s) = −3n the quantity h/w³ − 1 has valuation exactly 3n, so the
point lies in the residue disc of I₊ (η = h/w³ ≡ +1, τ = 1/w ≡ 0), never in that of I₋.
C has good reduction at 61 and τ is a local parameter at I₊. Using three conditions is
legitimate: the fourth is used only to force v₆₁(s) < 0. The known rational points of C,
namely I₋, (0, ±37) and (−1, ±92), have v₆₁(τ) ≤ 0 and are outside the disc.

### 3. Step (3)

**(a) Map.** Verified symbolically, including the closed forms
x = q²λ·X/(X−1)², y = q³λ·H/(X−1)³ used in §3 and
φ*(dx/2y) = (w − g)dw/(2g²h).

**(b) Rank.** *Upper bound, the author's route.* The certificate takes local data from
PARI's `elllocalred` over K and the formula c_v(ψ) = c_v(E)/c_v(E′)·Nv^{v(3u_E/u_E′)}.
I did not want to rest the theorem on that function at the wildly ramified place above 3,
so `local_images.py` recomputes every local image from the definition: a class c lies in
the image at v exactly when the cubic

    C_c :  s³ − c²t³ − 2Ac·tsz − 2Bc·z³ = 0

has a K_v-point, and this is decided for all 3^d classes at each place by an exhaustive
search (Hensel for "soluble", exhaustion of residue discs for "insoluble"). Result, with
d = dim K_v*/K_v*³:

| place [p,e,f] | K_v | d | dim image | log₃ c_v(ψ) | reduction of E, E′ (PARI, for comparison) |
|---|---|---:|---:|---:|---|
| [2,1,1] | Q₂ | 1 | 1 | 1 | I₂₄, I₈ split |
| [2,1,2] | Q₄ | 2 | 2 | 1 | I₂₄, I₈ |
| [3,2,1] | Q₃(√−3) | 4 | 1 | 0 | good, good; v(u) = 1, 3 |
| [3,1,1] | Q₃ | 2 | 0 | 0 | I₀*, I₀*; v(u) = 0, 1 |
| [5,1,1] | Q₅ | 1 | 0 | 0 | I₁, I₃ non-split |
| [5,1,2] | Q₂₅ | 2 | 0 | −1 | I₁, I₃ split |
| [7,1,3] | Q₃₄₃ | 2 | 2 | 1 | I₃, I₁ |
| [13,1,3] | Q₂₁₉₇ | 2 | 0 | −1 | I₁, I₃ split |
| [37,3,1] | Q₃₇(g) | 2 | 1 | 0 | good, good |

All nine agree with the certificate. The sum over finite places is 1, the complex place
contributes −1 and the real place 0, so the global exponent is 0. At the multiplicative
places the values also follow by hand from Tate uniformisation (E → E′ is G_m/q^Z →
G_m/q′^Z with q = q′³ above 2 and 7, where T is not in the identity component, and ψ is
the natural projection above 5 and 13), and above 37 from good reduction over K_v.
At [3,2,1] the image is the line spanned by the deepest unit class 1 + π³; the author's
generator J = Y − 2A − B, Y = −6 − 3g, lies on it, the Hensel inputs (3, 9, 0) are right,
and the two genuine local points with x = 2 have classes J^{±1}.

At infinity: for the complex place the cokernel is trivial and the kernel has order 3;
for the real place both are trivial since μ₃(R) = 1 and E(R) is connected. The "global
dual ratio" is used in the right direction: with M = E′[ψ] ≅ μ₃ and M* = E[φ] ≅ Z/3 the
formula reads #Sel_ψ/#Sel_φ = (#μ₃(K)/#E[φ](K))·∏_v c_v(ψ) = 1/3. A wrong sign would
contradict the two independent points.

The Selmer bound is unconditional. K is certified by `bnfcertify`, no auxiliary field is
used (the φ-Selmer group is obtained from the product formula, not computed), and the
S-units need not be trusted: five S-units that are independent modulo cubes span
O_S*/cubes. Sel_ψ is exactly the line through f(T) = −1/(2B) ~ 2·7²; f(P) is in the same
class and f(R) is a cube.

*Upper bound, independent route.* `twodescent_referee.gp` is a full 2-descent over K
written for this review. L = K[θ]/(x³ + (Ax+B)²) has degree 9, class group Z/36 and
trivial S-class group, certified. The norm-square part of L(S,2) has dimension 13; the
local images (found by sampling until the theoretical dimension is reached) cut it down
to 2. Since the cubic is irreducible over K, rank E(K) ≤ 2. The classes of R and P are
independent in it. I first tried Denis Simon's `ell.gp`; it stalled in conic solving and
was abandoned.

*Lower bound.* Three independent witnesses, see row 13.

**(c) Index and saturation.** The Chabauty step is insensitive to the index. Write
ℓ(Q) = log(54Q)/61 ∈ Z₆₁³. For every Q ∈ E(K) some multiple mQ lies in ⟨R,P⟩ + torsion,
so ℓ(Q) lies in the Q₆₁-span V of ℓ(R), ℓ(P); it is integral; and V ∩ Z₆₁³ is the
Z₆₁-span of ℓ(R), ℓ(P) because a 2×2 minor is a unit. Only rank E(K) ≤ 2 is used.
The same remark proves 61-saturation of ⟨R,P⟩ modulo torsion. Saturation at 3 plays no
role. For the record: the index of ⟨R,P,T⟩ in E(K) is odd (my 2-descent) and prime to 61.

**(d) Logarithms and the all-depth statement.** Precision: the certificate works modulo
61², which is exactly what the first digit of log(54Q)/61 needs, since log z ≡ z mod 61²
for z ∈ 61Z₆₁. My computation at precision 61⁹ with the full series gives the same
matrix. Convergence: x(τ), y(τ) ∈ Z₆₁[[τ]] with y(0) = B a unit, so
φᵢ*(dx/2y) = Σ_k a_{i,k}τᵏdτ with a_{i,k} ∈ Z₆₁ and a_{i,0} = −gᵢ/74, and
log(Q(τ) − T) is the term-by-term integral, convergent for v(τ) ≥ 1.

Strassmann form of the argument. Let c ∈ Z₆₁³ be primitive with c·ℓ(R) = c·ℓ(P) = 0, so
c·ℓ(Q) = 0 for all Q ∈ E(K) and c·(g₁,g₂,g₃) = det M up to a unit. Put

    F(τ) = Σᵢ cᵢ ∫₀^τ φᵢ*(dx/2y) = Σ_{j≥1} b_j τʲ,   b_j = (1/j) Σᵢ cᵢ a_{i,j−1}.

A rational point of C in the disc with parameter τ gives 54F(τ) = 61·c·ℓ(Q(τ)) = 0.
Now b₁ = −(c·g)/74 is a unit exactly when det M ≢ 0, and v(b_j) ≥ −v₆₁(j). In
F(61t) = Σ b_j 61ʲ tʲ the coefficient of t has valuation 1 and the coefficient of tʲ
has valuation at least j − v₆₁(j) ≥ 2 for j ≥ 2 (checked for j ≤ 10⁵; clear beyond).
Strassmann's bound is therefore 1 and t = 0 is the only zero in Z₆₁. This is the
statement "for all n ≥ 1", not only its first-order shadow; PART5's formulation (divide
by 61ⁿ and reduce) is the same inequality jn − v₆₁(j) ≥ n + 1.

Equivalent classical reading: J(C)(Q) has rank 1 < 2, and the annihilating differential
is ω = (αw − β)dw/(2h) with (α, β) ≡ (51, 20) mod 61 up to a unit. det M ≢ 0 says α ≢ 0:
ω does not vanish at infinity. Its only zeros mod 61 lie above w = 59.

**(e) The image of the disc in the three embeddings.** For a rational point of C, the
i-th embedding of φ(point) is φᵢ(point) with X = −w/gᵢ, gᵢ ≡ 18, 51, 53; the certificate
orders the rows of ℓ(P) and of the third column by the same gᵢ. Verified numerically (D8).

### 4. Section 4

Not needed for the theorem: §§1–3 never use it. Spot-checks passed: ranks of E₅₉₅₇, E₂₈
(both 1) and E₁₂₅₆₁₅ (4); the identification of the pair quotient with y² = x³ − 432n²;
the reduction orders behind 244 and 35. The logic of the restriction is right: a
completion would reduce to a flex at 61 and at 211, so 3m·G reduces to O, and the order
of the generator's reduction is a multiple of the witness's order.

### 5. Replays and independence

Both certificates run in under a second and reproduce the printed data
(`author_disk.out`, `author_quotients.out`). They could have failed: every assertion
raises an error, and five mutations of `ramanujan_disk.gp` (a modified fourth constant,
R replaced by −R, a wrong P, one local constraint dropped, a wrong quotient map) each
stop it. Independent implementations written for this review: the residue test, all
symbolic identities, the matrix M and its determinant, the tangent congruence, the local
images, the Selmer rank, and a second descent.

### 6. Sanity test on a line with a rational point

Replace 46657 by 728. The line {−999, 0, 728, 47385} has the solution s = 729
(12³, 9³, 1³, (−36)³). The genus-2 quotient, E, the rank and M are unchanged, so the
whole difference is in step (1), and that is where the method stops applying: the
residue set at 61 is {58} = {729 mod 61}, and no prime below 3000 has an empty residue
set. The surviving discs of C are (w,h) ≡ (60,31), (14,31), (48,31); the first is the
disc of the genuine point (−1, 92). The annihilating differential does not vanish on
any of them, so the method bounds each by one rational point and does not exclude the
solution.

## Findings by class

**Clear defects.** None.

**Fixable gaps** (presentation; the mathematics is right).

1. The third column of M is entered by hand in the certificate (`L[i,3]=Mod(gs[i],p)`).
   That the disc tangent is a unit multiple of (g₁,g₂,g₃), in the same row order as
   ℓ(P), is proved only in the text. A two-line symbolic check of
   φ*(dx/2y) = (w − g)dw/(2g²h), or the numerical test D8, would close this in the
   certificate.
2. The local data rest on PARI's `elllocalred` over a number field, including one wildly
   ramified place, with no second source in the text. They are correct. Citing the
   exhaustive check in this folder, or printing the reduction types, would make §2
   self-supporting.
3. §2 says the columns "certify 61-saturation"; it would help to say in one sentence
   that the Chabauty step needs only rank ≤ 2 and the unit minor, not the index.
4. The status line of PART5 says "pending independent review"; this report can be cited.

**Weak concerns.** None that I could substantiate. Two remarks on robustness: the
certificate compares M with hard-coded values, which is a regression check but does make
it falsifiable; and the theorem as certified depends on PARI's `bnfinit`/`bnfcertify`
for K and on `elllocalred`, both now cross-checked (the latter replaced entirely in my
recomputation, the former used by me as well, with h(K) = 3).

**Optional remarks.**

- det M factors as 3·ℓ(R) times a 2×2 determinant in the trace-zero plane, because R is
  rational and P and (gᵢ) have trace zero. The proof is classical Chabauty–Coleman on C
  in disguise; saying so would shorten §3.
- The prime above 37 could be removed from S: E has good reduction over K_v there and
  the local image is the group of unit classes.
- f(R) = (12991/93)³ is a cube, so R lies in ψ(E′(K)); f(P) and f(T) have the same class.
- 61 and 211 are the only primes below 1000 at which the four-condition residue set is
  empty.

## What I did not check

- PART4 and the passage from the line to the threefold.
- The five Picard-curve point counts and twelve of the fifteen sextic factors of §4,
  beyond replaying the author's certificate. Seven of the ten rank computations of §4
  likewise only by replay.
- The internals of PARI's `bnfinit`, `bnfcertify` and `ellrank`. The class group and
  regulator of K, and of the degree-9 field in my 2-descent, are trusted as certified.
- The proof of the isogeny J(C) ~ trace-zero part of Res E beyond reading it; it is not
  used by the theorem.
- Nothing here is Lean-verified.

## Reproduction

In `reviews/ramanujan-line/`, with PARI/GP 2.17 and Python 3 with sympy and numpy:

```sh
nice -n 19 gp -fq ../../exotic/fibrations/ramanujan_disk.gp </dev/null        # author, < 1 s
nice -n 19 gp -fq ../../exotic/fibrations/ramanujan_quotients.gp </dev/null   # author, < 1 s
nice -n 19 python3 referee_checks.py          # residue tests, symbolic maps, 61-adic matrix, sanity test; 3 s
nice -n 19 gp -fq selmer_data.gp > selmer_data.out </dev/null                 # certified field data; < 1 s
nice -n 19 python3 local_images.py            # local images by exhaustive solubility, Selmer rank; 5 s
nice -n 19 gp -fq -D parisize=2G twodescent_referee.gp </dev/null             # 2-descent over K; 1 min + certification, a few minutes
nice -n 19 gp -fq quotients_spot.gp </dev/null                                # section 4 spot-checks; < 1 s
```

Outputs of my runs are the `*.out` files beside the scripts. Peak memory was about
400 MB (`local_images.py`, the numpy count over F₂₁₉₇²) and far less for the other jobs.

## Statements safe to put in the README

1. **There is no rational s for which s, s + 999, 47385 − s and 46657 − s are all
   rational cubes (signs, zeros and coincidences allowed); the smooth projective
   genus-55 curve has exactly one rational point, above infinity.**
   Level: written proof with unconditional computational certificates, independently
   refereed; decisive computations reproduced by independent code. Not Lean-verified.
2. **For E : y² = x³ + (111x + 9812992)² and K = Q(∛37), rank E(K) = 2 and
   rank E(Q) = 1.** Level: exact computation; the bound over K obtained by two different
   descents (3-isogeny and full 2-descent), both unconditional; over Q by PARI's 2-descent.
3. **The genus-2 curve h² = w⁶ − 7094w³ + 1369 has exactly one rational point in the
   61-adic residue disc of the point at infinity with h/w³ → 1.** Level: as 1.
   (This does not determine all rational points of that curve; nothing of the kind is
   claimed.)
4. **The proof uses the fourth cube condition only modulo 61; the same line with 46657
   replaced by 728 has the rational point s = 729 and the method correctly fails to
   apply there.** Level: checked computation.
5. **All ten elliptic quotient classes of the genus-55 curve over Q have positive rank,
   so no elliptic quotient alone can prove the theorem.** Level: author's exact
   certificate replayed; three of ten classes re-checked independently. Not needed for 1.
6. **The consequence for the threefold ("no positive grid of nine distinct rational
   cubes on Y") holds only together with PART4.** Level: as stated in PART4 and its own
   review; not examined here.
