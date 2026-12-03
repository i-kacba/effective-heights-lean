# Referee report: no `GL_2`-type or CM structure on the four Jacobians (`squares/profile-curves/PART5.md`)

Subject: [`PART5.md`](../../squares/profile-curves/PART5.md) with `part5_five.py`, `part5_pell.py` and
`part5_triangles.py`, as committed at `7fa2f2c` and unchanged since. It is a negative result. Light pass: one
verification process at a time, each started with at least 4 GB available, peak 153 MiB.

## Verdict

**No significant issues. Every claim holds as stated, and every finite input was reproduced with my own code.**

- **Simple, `End^0_Q = Q`.** Each of the four Jacobians is simple over `Q` with `End^0_Q = Q`:
  - `J(H_5)`, dimension 5;
  - `J(H_29)`, dimension 209;
  - `J(U_235)` and `J(U_253)`, dimension 25 each.
- **No `GL_2`-type factor.** Each Jacobian is its own only simple factor over `Q`, and its dimension exceeds one,
  so none has a simple factor of `GL_2`-type over `Q`.
- **Not of CM type.** No Jacobian is of CM type.
- **`H_5` is absolutely simple.** For `H_5` the stronger `End^0_{Q̄} = Q` also holds.
- **Rank consequence.** It is worded as a statement about the `GL_2`-modularity route only, and is correct.
- **Optional addition.** The same node argument also gives `End^0_K = Q` for the triangles over `Q(i)` and
  `Q(√2)`. It is not claimed and not needed.

## 1. `H_5`: Frobenius fields at 5 and 11

[`part5_ref.py`](part5_ref.py) recomputes everything by brute-force counts on the even-degree model, two points at
infinity included when `−23` is a square:

- **Point counts.** Over `F_{5^k}`: `8, 32, 104, 660, 3108`. Over `F_{11^k}`: `20, 148, 1358, 14680, 161450`.
- **Weil coefficients.** By Newton's identities, `c_1…c_5 = (2, 5, 0, 5, −10)` at 5 and `(8, 45, 198, 750, 2604)` at
  11, both equal to PARI's `hyperellcharpoly`.
- **Subfields.** Both polynomials are irreducible. Neither `Q(π)` has a quadratic subfield, and each has exactly one
  quintic subfield, the real-trace field `Q[y]/R` with `P(x) = x^5 R(x + p/x)`, checked as a polynomial identity.
- **Discriminants.** The quintic field discriminants are `1,068,692,000` and `4,790,737,088,336`. They differ, so
  the quintic fields are not isomorphic.

**The invariant.** The argument compares subfields, which is the right invariant.

- **Over `F̄_p`.** The proper subfields of `Q(π)` are `Q` and the totally real quintic `Q(π + p/π)`. If `π^n`
  were real it would be `±p^{n/2}`. Every conjugate of `π` would then have valuation `1/2` at every prime above `p`,
  forcing `p | c_1`, which is false at both primes. So `Q(π^n) = Q(π)` for all `n ≥ 1`. By Tate,
  `End^0_{F_{p^n}} = Q(π^n) = Q(π)` for every `n`, hence `End^0_{F̄_p} = Q(π)`. This is the care about powers of
  Frobenius needed for the geometric statement.
- **Specialisation.** Over a number field `K` where all endomorphisms are defined, reduction at a prime above `p`
  embeds `E = End^0_{Q̄}` into both `Q(π_5)` and `Q(π_{11})`. So `E` is a field, of degree 1, 2, 5 or 10.
  - Degree 2 is excluded: there is no quadratic subfield.
  - Degree 5 would identify the unique quintics, which have different discriminants.
  - Degree 10 would identify the two degree-10 fields, hence again their unique quintics.

  So `E = Q`.

**The shorter rational argument** is also correct. `End^0_Q` embeds into the field `Q(π_5)`, so it is a field of
degree `d`. The tangent space (dimension 5) and `J(Q) ⊗ Q` (dimension 4, refereed) are both vector spaces over it,
so `d | gcd(5, 4)`, which forces `d = 1`.

## 2. The reduction criterion, its hypotheses, and `H_29`

**The criterion.** It combines three standard facts:

- the Néron mapping property;
- functoriality of the maximal torus of the identity component of the special fibre;
- for a semistable model, toric rank = first Betti number of the dual graph (Raynaud; BLR Ch. 9).

**What it gives.** Let `J/Q` be simple, so `D = End^0_Q J` is a division algebra. Suppose `J` has semistable
reduction at `p` with toric rank one. Every `Q`-endomorphism extends to the Néron model and preserves that torus,
giving a unital ring map `D → End^0(G_m) = Q`. Its kernel is a two-sided ideal of a division algebra, hence zero,
so `D = Q`.

**Hypotheses to check.** Four:

1. a proper flat model whose special fibre is reduced with ordinary double points only (semistable);
2. that special fibre geometrically irreducible with exactly one node (Betti number one);
3. `J` simple over the base field;
4. `p` odd. CM is then excluded because positive toric rank persists over every finite extension, while CM
   abelian varieties have potentially good reduction (Serre–Tate).

**`H_29`, simplicity.** Recomputed with `f` read from `x([29]P) = 2x(P)` (no square roots), normalised by
`f(0) = 2q² − 1`; the leading coefficient then comes out as `2 − q²`, a consistency check.

- At 3, 5 and 7, `f` is squarefree of degree 420.
- The Hasse–Witt matrices `([T^{pj−i}] f^{(p−1)/2})`, `1 ≤ i, j ≤ 209`, have nonzero factor degrees exactly those
  of the table, each summing to 209, so the reduction is ordinary.
- The subset sums leave 87, then 36, then 0 candidate dimensions in `1…104`. So `J` is simple over `Q`.

**`H_29`, the node.** I recomputed the integer `M = gcd(f*(a,b), f'*(a,b))/839` with `a = 3362`, `b = 839`. It has
2560 bits and is coprime to `6q(2q²−1)(q²−2)`, so an odd prime `p | M` with `p ∤ ab` exists. Trial division up to
`2·10^6` finds no factor, which is fine: existence suffices.

I re-derived the argument that `T_* = a/b` is the only repeated root mod `p`, of multiplicity exactly two:

- `f/B² = 2 − R(x)/x` with `T = 1/x²`, which is étale at finite nonzero `x`.
- Multiplication by `q` has good reduction and coprime numerator and denominator, so every root of `f mod p` lifts
  to `R(x) = 2x` at a finite nonzero `x ≠ ±1`.
- At a repeated root `R' = 2`. The differential identity `R'²(x³−x) = q²(R³−R)` gives `−2x(ax² − b) = 0`, so
  `T = a/b`; I verified this polynomial identity symbolically.
- Multiplicity three would make the left side vanish doubly at a simple root, which is impossible.

With the leading and constant coefficients units, the model `Y² = f(T)` over `Z_p` has special fibre with one
ordinary node and is smooth elsewhere, including at infinity. Its normalisation is `Y'² = f/(T − T_*)²`, with 418
simple roots and genus 208, so the fibre is geometrically irreducible. All four hypotheses hold, and
`End^0_Q J(H_29) = Q`.

## 3. The triangles at 179 and 109

With my own sextic model `F_b` (derived in my PART3 review, [`part3_hw.py`](part3_hw.py)) and my own
discriminant:

- **The colliding branch points.**
  - `D_b mod p` has degree 54, is nonzero at `0` and `1`, and has exactly one double root.
  - `v_p(disc D_b) = 1`, so the two colliding branch points form a ramified pair.
  - Every repeated (non-branching) discriminant factor is nonzero at `t_0`, so no characteristic-0 singular point
    specialises over `t_0`.
- **The fibre over `t_0`.** The leading `u`-coefficient is a unit there. The sextic has exactly one double root
  `u_0`; `F = F_t = F_u = 0` at `(t_0, u_0)`. The Hessian discriminant is `121` (235) and `20` (253), and
  `F(t_0,u_0)/p ≡ 143`, `42`. The quantity `F(t_0,u_0)/p mod p` does not depend on the integer lifts, because both
  first derivatives vanish mod `p`.
- **Cycle types.** Unramified fibres of type `(6)` and `(5,1)` occur at `t = 4, 2` (235) and `t = 3, 2` (253).

These are the author's values.

**Why this gives one node on the projective normalisation.**

- `F/p` a unit means `F ∉ m²` at the point, so the arithmetic surface is regular there: a node of thickness one.
- Regular local rings localise to regular rings, so no singular point of the generic fibre lies over `t_0`.
- The chart is therefore normal near the fibre over `t_0`. Away from `t_0` the tame argument of PART3 applies
  unchanged: the branch divisor `0, 1, ∞, D_b` stays étale, and `p > 5` does not divide the order of the Galois
  closure.
- The special fibre is irreducible by the unramified `(6)` fibre: `F mod p` is irreducible over `F_p(t)` and the
  local ring at the generic point of the special fibre is a DVR. The smooth rational point of the `(5,1)` fibre then
  makes it geometrically irreducible.
- This is the local model `y² = (t − t_1)(t − t_2)` of two colliding branch points with equal transpositions, as
  the ordinary node requires.

So the toric rank is one. With the refereed `Q`-simplicity of `J(U)` (PART3), `End^0_Q J(U) = Q` for both triangles.
The same argument works over `Q(i)` and `Q(√2)`, where `J(U)` is also simple by PART3: the toric rank is unchanged
by extension. So `End^0_K J(U) = Q` there too; this is not claimed.

## 4. The rank consequence

The section is worded as a statement about the `GL_2` route, and it is right:

- the heading reads "rank through `GL_2`-modularity is unavailable";
- the closing sentence: "classical modularity and analytic-rank-zero/one arguments for weight-two newform factors
  … do not provide the rank bounds".

A simple `Q`-factor of `GL_2`-type would need `End^0_Q` to contain a field of degree equal to its dimension, and
each Jacobian here is `Q`-simple of dimension above one with `End^0_Q = Q`. So none is a `Q`-quotient of `J_1(N)`,
and Gross–Zagier–Kolyvagin type rank results do not apply.

What is **not** shown, and not claimed:

- **Larger fields for `H_29` and `U`.** For these curves (unlike `H_5`) nothing excludes `GL_2`-type factors over
  number fields (Hilbert-modular routes), or CM factors after base change. Only "the whole Jacobian is not of CM
  type" and the `Q`-statements are proved.
- **Other automorphic routes.** Nothing is said about modularity in a wider automorphic sense. No rank theorems
  exist there for these dimensions anyway.

## Findings

**Clear defects.** None.

**Fixable gaps.** None.

**Weak concerns.** None. The node prime for `H_29` is not exhibited; its existence is proved, which is all the
argument needs.

**Optional remarks.**
- State `End^0_K J(U) = Q` for `K = Q(i), Q(√2)` (§3 above); it costs one sentence.
- In the criterion paragraph, cite the toric-rank-equals-Betti-number statement precisely, BLR §9.2, Example 8.

## What I did not check

- The cost estimate for a full good-prime comparison on `U` (informational only).
- The integer `M` beyond its size and coprimality; its prime factors are not needed.

## Reproduction

From `reviews/squares-profile-curves/`, with Python 3 (cypari2, python-flint, SymPy). Check `free -g` first: at least
4 GB available. Peak 153 MiB, about 35 s.

~~~sh
nice -n 19 python3 -B part5_ref.py                # H_5 counts and fields; H_29 Hasse-Witt and M; triangle nodes
nice -n 19 python3 -B part5_ref.py --explicit     # optional: search for a small prime factor of M (none below 2e6)
cd ../../squares/profile-curves
for s in part5_five part5_pell part5_triangles; do nice -n 19 python3 -B $s.py; done
~~~

Outputs: [`part5_ref.out`](part5_ref.out), [`part5_author_replay.out`](part5_author_replay.out).

## Statements safe to quote

- **Refereed, all finite inputs independently reproduced.**
  - The Jacobians of `H_5` (dimension 5), `H_29` (dimension 209) and the two triangle quotients `U` (dimension 25)
    are each simple over `Q` with `End^0_Q = Q`.
  - None has a simple factor of `GL_2`-type over `Q`, and none is of CM type.
  - `J(H_5)` is absolutely simple with `End^0_{Q̄} = Q`.
- **Consequence for the method.** Ranks of these Jacobians cannot be obtained through `GL_2`-modularity
  (weight-two newforms, Gross–Zagier–Kolyvagin).
- **Not to be said.**
  - That `J(H_29)` or `J(U)` is absolutely simple.
  - That they have no `GL_2`-type or CM factors over a number field.
  - Anything about their ranks.

README row (replaces the current "unrefereed" PART5 row):

| II | Magic squares of squares: can modularity give the missing ranks? A negative result. The Jacobians of `H_5` (profile `(0,5,1)`, dimension 5), `H_29` (`(0,29,1)`, dimension 209) and the two triangle quotients `U` (dimension 25) are each simple over `Q` with `End^0_Q = Q`; none has a simple factor of `GL_2`-type over `Q` and none is of CM type (`J(H_5)` is even absolutely simple, by incompatible Frobenius fields at 5 and 11). The endomorphism statements for the large curves come from one semistable fibre with a single ordinary node (toric rank one): at any prime of an explicit 2560-bit integer for `H_29`, at 179 and 109 for the triangles. Hence ranks cannot be reached through `GL_2`-modularity; no statement over larger fields for `H_29` and `U`, and no rank is asserted | **Refereed** (no significant issues; point counts, Frobenius fields, Hasse–Witt factors, the node integer and both triangle nodes reproduced by independent code; the reduction criterion checked against its hypotheses) | index 2 (refereed); not a height argument | [`squares/profile-curves/PART5.md`](squares/profile-curves/PART5.md), [`reviews/squares-profile-curves/REVIEW-PART5.md`](reviews/squares-profile-curves/REVIEW-PART5.md) |
