# Referee report: the two norm-five triangles (`squares/profile-curves/PART3.md`)

Subject: [`squares/profile-curves/PART3.md`](../../squares/profile-curves/PART3.md) with its twelve `part3_*`
scripts, as committed at `e645709` (the folder is unchanged since). My reviews of the earlier reports are
[`REVIEW.md`](REVIEW.md) and [`REVIEW-PART2.md`](REVIEW-PART2.md). This report is a structural negative result:
both triangles stay open. I checked what its strongest sentence actually proves. I re-derived the sextic model, the
Hasse–Witt certificates for the two 25-dimensional constituents, the 43-adic discs and the two-support invariants
with my own code, and I replayed all nine author commands.

## Verdict

**No clear defect. Claims (ii), (iv), (v) and (vi) hold as stated. Claim (i) holds once it says that the curve
and the map are defined over the field. Claim (iii) is a correct written argument that I checked for structure,
not line by line.**

- **(i) and (ii).** "Any curve receiving a map" follows from a genuine statement about the Jacobian:
  - Over each of `Q`, `Q(i)`, `Q(√2)`, `J(X)` (genus 853) is isogenous to 14 pairwise non-isogenous simple factors,
    all of dimension at least 25.
  - The certification method is sound and unconditional. It uses Hasse–Witt matrices at split primes of good
    reduction, Manin's congruence, ordinarity and subset sums of factor degrees.
  - "Any curve" follows only for **curves and maps defined over that field**. Over `Q̄` only the degree bounds of
    §2 are proved.
  - I reproduced independently the model `F_b`, which is identical to the author's, and the certificates for both
    25-dimensional constituents of each triangle (`J(U)` and the character `011`).
  - The other twelve constituents per triangle rest on the author's two implementations, which use different curve
    models and agree. I replayed both, and I re-derived their radicals by hand.
- **(iii).** The order 32 follows from the logic chain in §2 below: a unique minimal pencil, an image of order 8 on
  the base, a kernel of order 4. The 106 quotient genera replay.
- **(iv).** Genuine 43-adic boards in the physical discs map to `(t,u) = (0,13)` and `(21,9)`. They lie on the
  sextic model, and both points are smooth.
- **(v).** `(1,6,5)` is the unique residual profile of norm six in the refereed list. It is also a survivor of the
  refereed full-support test.
- **(vi).** All seven listed two-support profiles reproduce: the private branch data, the automorphism invariants
  `c` and `P(1)/P(0)`, and the genera 17, 11, 53, 83.

## 1. Claims (i)–(ii): what exactly is proved

**The decomposition.** All 32 automorphisms are defined over `Q`: translations by rational 2-torsion, and the
simultaneous complex multiplication `τ`. So the rational group algebra splits `J(X)` over `Q` into pieces. The
abelianisation of `G` has order 8, giving `J(U)` and seven Pryms of the quadratic covers
`√(t^a(1−t)^b u^c)` of `U`. The six `τ`-orbits of non-fixed translation characters give the 2-dimensional
representations, hence Pryms of quadratic covers of `B`, each with multiplicity two.

I re-derived by hand:

- the halving identity `f_e(L)² = x(2L) − e` with `f_e = ((x−e)² − (3e²−1))/(2y)`;
- the generators `u = (f_0(W)/f_0(V))²` and `1 − t = (f_+(V)f_−(V)/x(Q))²`;
- the radicals `(u − e s_Q)(1 − s_Q²)` and `(1 − f s_Q)(1 − s_Q²)`, obtained by multiplying `f_e` by `y(Q)`.

The dimensions `25 | 27×4, 27, 26, 25 | 2×(53, 54, 52, 54, 54, 54)` sum to 853. The main-mode certificates also
assert that the retained degrees sum exactly to each dimension. With the total fixed at 853, this confirms every
piece's dimension.

**The simplicity test.**

- **Unit-root part.** At a prime of good reduction, Manin's congruence identifies the nonzero eigenvalues of the
  Hasse–Witt matrix with the unit roots of Frobenius reduced mod `p`.
- **Subset sums.** At a split prime of `k` (residue field `F_p`) with ordinary reduction, a `k`-subvariety `B` of a
  constituent `A` has unit-root polynomial dividing that of `A`, of degree `dim B`. So `dim B` is a subset sum of
  the `F_p`-irreducible factor degrees, and two primes whose subset sums meet only in `{0, dim A}` prove `A` simple
  over `k`.
- **Singular models.** On the singular plane and bidegree models, the extra eigenvalues are 0 or roots of unity of
  order at most `2g_a`. Discarding such factors is conservative: missing dimensions are allowed for by the
  "`0…j`" term.
- **Inert primes.** At 11 and 31, splitting a degree `n` into `gcd(n,4)` equal parts covers every way the
  `F_{p²}`-factors of the squared Frobenius can split.
- **Good reduction.** The Galois closure over the `t`-line has order divisible only by 2, 3, 5. Its branch divisor
  (`D_b`, `0`, `1`, `∞`) stays étale at every certificate prime, which `part3_check.py` checks. So the tame-cover
  argument (purity and Abhyankar, equivalently Beckmann's theorem) applies.

All of this is unconditional.

**Independent reproduction** ([`part3_hw.py`](part3_hw.py), [`part3_hw.out`](part3_hw.out); peak 1.5 GiB):

- **Model.** `F_b(t,u)` derived from the definition in §1 with my own chord-and-tangent law. For both `b` it is
  identical to the author's 88-term polynomial up to sign.
- **Implementation check.** The Hasse–Witt formula on `P¹×P¹` is computed with flint multivariate powers, a
  different code path from the author's packed univariate powers. It was validated against brute-force point counts
  on twelve random bidegree-`(3,2)` curves mod 11 and 13: `L(T) ≡ det(1 − T·H) mod p`.
- **`J(U)`.** For 235: `[2,8,15]` at 193 and `[4,21]` at 241. For 253: `[25]` at 257. No proper subfactor.
  193, 241 and 257 are `1 mod 8`, so they split in `Q(i)` and `Q(√2)`.
- **Character `011`** (radical `(1−t)u`, the second 25-dimensional piece, as the odd–odd block of
  `F_b(1−Z², w²)`). For 235: `[25]` at 73. For 253: `[3,8,14]` at 17 and `[5,20]` at 41. No proper subfactor.
- **Status.** Thus for both triangles, both minimal-dimensional constituents are simple over all three fields, and
  the bound 25 is attained by a simple 25-dimensional factor. Everything here equals the author's output.

**Replay** ([`part3_author_replay.out`](part3_author_replay.out)):

- `part3_certificates.py`: all 13 non-trivial constituents per triangle, no proper dimensions left.
- `part3_certificates.py --check`: the same with the alternative models and odd-block presentations.
- `part3_distinct.py`: 14 distinct isogeny classes per triangle from the Frobenius signatures at 17 and 41.
- `part3_check.py`: all 66 characteristic-polynomial coefficients from the independent resultant model agree.

**From factors to curves.** If `C` is a curve of genus `g ≥ 1` over `k` and `φ: X → C` a nonconstant
`k`-morphism, then `φ*` embeds `J(C)` into `J(X)` up to a finite kernel. So every `k`-simple factor of `J(C)` is one
of the 14, and `g ≥ 25`. This is correct for `k ∈ {Q, Q(i), Q(√2)}` with `C` and `φ` defined over `k`. It says
nothing about maps defined only over a larger field, such as elliptic quotients over some number field. The report
says so in §4, but the opening sentence does not.

**The theorem I would sign.** For `c ∈ {(2,3,5),(2,5,3)}`, let `X` be a root component (genus 853, defined over `Q`;
the 16 are isomorphic over `Q`), and let `k ∈ {Q, Q(i), Q(√2)}`.

- `J(X)_k` is isogenous to a product of 14 pairwise non-isogenous `k`-simple abelian varieties: dimensions 25, 25,
  26 and 27 (five times) with multiplicity one, and 52, 53 and 54 (four times) with multiplicity two.
- Every nonconstant `k`-morphism from `X` to a curve of positive genus has target genus at least 25. The quotient
  `X → U`, `U: F_b(t,u) = 0` of genus 25, attains this.

Level: exact finite-field certificates with written proofs. Independently reproduced by the referee: the model and
the two 25-dimensional constituents. The remaining twelve constituents: two author implementations, replayed.

## 2. Claim (iii): why there are no further automorphisms

The argument has four steps.

1. **The pencil `x(V)` of degree 24 is the unique pencil of minimal degree.**
   - Frobenius cycle types `(6)` and `(5,1)` at unramified specialisations mod 17 make the arithmetic monodromy of
     the sextic primitive.
   - The simple branch points give a transposition in the normal geometric monodromy group. A primitive group's
     conjugate transpositions generate `S_6`, so the geometric monodromy is `S_6`.
   - The private inertia acts on the 24 sheets as four transpositions swapping 4-point packets.
   - So every intermediate cover either dominates `Y` (degree 6, 12 or 24) or meets every packet. The latter has
     degree dividing 4, and degree 2 or 4 is excluded by the homology argument.
   - Riemann–Hurwitz then gives `g(Z) ≥ 1 + 35h`, against Castelnuovo–Severi's `g(Z) ≤ (h−1)²` for the compositum
     with any other pencil of degree at most 24.
2. **The image on the base has order 8.** Any automorphism therefore induces a Möbius map of the `x(V)`-line. That
   map must preserve the four points `0, ±1, ∞`, distinguished by six transpositions against four at private
   values. The projective stabiliser of this harmonic set is dihedral of order 8, and translations of `V` together
   with `τ` realise it.
3. **The kernel has order 4.** It consists of deck transformations of `X → P¹`. They preserve the unique degree-6
   intermediate `Y`, and act trivially on it because the centraliser of `S_6` is trivial. So they lie in
   `Aut(X/Y) = E[2]_W`, of order 4.
4. **Total.** `4·8 = 32`.

Each step is a correct deduction from the stated branch data. The arithmetic inputs are replayed: the cycle types,
the transposition from the simple factor `D_b`, the 432 private branch values. I did not re-derive the packet
description of inertia or the homology argument against `h = 2, 4` beyond reading them. The subgroup table (106
literal subgroups) replays with two enumerations and two genus computations. The minimum 25 also follows simply
from `X/H → X/G = U`.

## 3. Claims (iv)–(vi)

**(iv)** [`part3_discs_ref.py`](part3_discs_ref.py) uses genuine 43-adic boards, not residues, from my own plane
equations. Three lifts in each physical disc:

- 235: `d = 43, 215, 301`, with `s` lifted near 3.
- 253: `s` fixed and `d` lifted near 20 and near 23.

It computes the cell roots and tests every sign pattern exactly. With `Q = S + T' − 2R`, `t = D²/x(Q)²`,
`u = x(R)/x(Q)`, every case gives `(t,u) ≡ (0,13)` for 235 and `(21,9)` for 253 (both 253 discs, merged by
`d ↦ −d`). In every case `F_b(t,u)` vanishes 43-adically. The gradients of `F_b` there are `(2,4)` and `(14,35)`
mod 43, so the points are smooth, as tabulated. Since the board discs are exactly those of my first review, "one
smooth residue disc per triangle" holds.

**(v)** In the refereed residual list (`squares/profiles/residual-74.csv.gz`), the profiles of norm at most six are
exactly `(0,5,1), (2,3,5), (2,5,3), (1,6,5)`. With `(0,5,1)` excluded (PART2, refereed), excluding both triangles
leaves `(1,6,5)` alone at norm six. It is also a survivor in `squares/full-support/residual-descent-251.csv`
(refereed full-support descent, 38 tested primes).

**(vi)** [`part3_two_ref.py`](part3_two_ref.py) uses my own rational-function group law mod 65537. For all seven
listed profiles:

- each private block `(F + jG)/(x + j)` has degree `N = a² + b² − 2`, is squarefree and nonzero at `0, ±1`;
- the blocks are pairwise coprime;
- `block_0` is even;
- `c` and `P(1)/P(0)` equal the table exactly, with `c ≠ 0` and `P(1)/P(0) ≠ 2^n`.

So `H` has `N/2` simple roots in `T` and genus `N/4 − 1`: 17, 11, 53, 83 (and 113, 83, 83). Because these finite
checks verify the private branch data of the listed profiles directly, the minimality there does not need the
unrefereed general branch theorem of `sector23/PART3.md`. It still uses the written finite-subgroup argument.

## 4. Opening summary

The opening paragraph's bold sentence needs the field qualifier: "any curve **over that field** admitting a
nonconstant map **defined over that field**". The rest is accurate. The second paragraph's "(1,6,5) … implication
uses the Part 2 exclusion" is now backed by a refereed Part 2.

## Findings

**Clear defects.** None.

**Fixable gaps (wording).**
1. Opening paragraph, and any README or announcement: "25 is the minimum positive genus of any curve admitting a
   nonconstant map from the root component over each of those fields" must say that the curve and the map are
   defined over the field. Over `Q̄` only the degree bounds of §2 hold: an elliptic map would have degree at least
   37, a genus-two map at least 36.
2. §6, label "using the general private-branch result": for the seven listed profiles the branch data are certified
   directly (by the author and by me). The dependence on the unrefereed general theorem can be dropped for them.
3. Opening label: it says "awaiting review" for the whole report. After this review only the written chain of §2
   keeps the status "checked for structure".

**Weak concerns.**
- Twelve of the fourteen constituents per triangle were not recomputed by me. They rest on two author
  implementations with different models (replayed) and on radicals I re-derived. A failure there could only lower
  the bound if one of those Pryms had a proper factor of dimension below 25; nothing in the replay suggests this.
- §2's automorphism argument is long. Its weakest-documented steps are the packet description of private inertia
  and the homology exclusion of intermediates of degree 2 and 4.

**Optional remarks.**
- The CM quotient genus 25, which my first review could confirm only modularly at small norm, is now backed in a
  new way: the explicit model `F_b` of bidegree `(14,6)` has `g_a = 65`, and the Hasse–Witt computation at 193,
  241, 257 finds exactly 25 unit-root dimensions. Given good reduction and the bound on singular contributions,
  this proves `g(U) ≥ 25`, since the unit roots cannot exceed the genus of the normalisation. The upper bound still
  rests on the written count, but the earlier concern is now much weaker.
- Over `k`, `J(U)` simple means no smaller abelian target for Chabauty-type methods on `U` itself over these fields.

## What I did not check

- The certificates of the five other characters and the six `B`-Pryms per triangle (replayed only).
- The packet and homology steps of §2, and the Castelnuovo–Severi degree bounds over `Q̄` (read, not re-derived).
- The `S_6` specialisation primes beyond the replay.
- The `43²` second digits and the CRT remarks (PART2, already reviewed).

## Reproduction

From `reviews/squares-profile-curves/`, with Python 3 (cypari2, python-flint, SymPy). Check `free -g` first:
`part3_hw.py` peaks at about 1.5 GiB.

~~~sh
nice -n 19 python3 -B part3_hw.py --compare     # model, HW validation, J(U) and character 011 certificates (~12 min)
nice -n 19 python3 -B part3_discs_ref.py        # genuine 43-adic boards -> (t,u) mod 43
nice -n 19 python3 -B part3_two_ref.py          # section 6 invariants and genera
cd ../../squares/profile-curves
for s in part3_sextic part3_check part3_groups part3_certificates "part3_certificates --check" part3_distinct part3_discs part3_two part3_two_check; do set -- $s; nice -n 19 python3 -B $1.py $2; done
~~~

Outputs: [`part3_hw.out`](part3_hw.out), [`part3_discs_ref.out`](part3_discs_ref.out),
[`part3_two_ref.out`](part3_two_ref.out), [`part3_author_replay.out`](part3_author_replay.out). All nine author
commands pass, with a peak of 780 MiB.

## Statements safe to put in the README

Paste-ready row (replaces the current "unrefereed" row for PART3):

| II | Magic squares of squares, the two norm-five triangles `(2,3,5)` and `(2,5,3)`: a structural negative result; both remain open. (i) Over each of `Q`, `Q(i)`, `Q(√2)` the Jacobian of a root component (genus 853) is isogenous to 14 pairwise non-isogenous simple factors, of dimensions 25 (two), 26, 27 (five), and 52, 53, 54 (four) each twice; hence every non-constant map **defined over one of these fields** from a root component to a curve of positive genus has target genus at least 25, attained by an explicit genus-25 sextic quotient (no statement over larger fields). (ii) The full geometric automorphism group has order 32 and is defined over `Q`; all 106 subgroup quotients have genus at least 25. (iii) At 43 all physical boards of each triangle land in one smooth residue disc of that quotient. (iv) If both triangles were excluded, the next residual profile would be `(1,6,5)`, of norm six. (v) The least positive genera of automorphism quotients for the two-support profiles `(0,5,7)`, `(1,0,7)`, `(0,13,7)`, `(0,7,17)` are 17, 11, 53, 83 | **Refereed** (no defect; model, both 25-dimensional constituents, 43-adic discs and two-support invariants reproduced by independent code; the other twelve constituent certificates replayed from two author implementations; the automorphism argument checked for structure) | index 2 (refereed); not a height argument | [`squares/profile-curves/PART3.md`](squares/profile-curves/PART3.md), [`reviews/squares-profile-curves/REVIEW-PART3.md`](reviews/squares-profile-curves/REVIEW-PART3.md) |

Safe statements with evidence levels:

- **Exact certificates, partly independently reproduced (refereed).** Over `Q`, `Q(i)`, `Q(√2)`, every simple
  isogeny factor of the Jacobian of a `(2,3,5)` or `(2,5,3)` root component has dimension at least 25. So no curve
  of genus 1 to 24 over one of these fields receives a nonconstant map, defined over that field, from a root
  component.
- **Exact certificate, independently reproduced.** For both triangles, `J(U)` and the 25-dimensional character
  Prym are simple over each of the three fields.
- **Written proof, checked for structure.** `Aut_{Q̄}(X)` has order 32, is defined over `Q`, and `X/Aut = U`.
- **Exact computation, independently reproduced.** The physical discs at 43 map to `(0,13)` (235) and `(21,9)`
  (253), smooth points of `U`.
- **Exact computation on refereed data.** The unique residual profile of norm six is `(1,6,5)`.
- **Exact computation, independently reproduced, with a written argument.** The minimal positive
  automorphism-quotient genera 17, 11, 53, 83 for `(0,5,7)`, `(1,0,7)`, `(0,13,7)`, `(0,7,17)`.

Must not be said:

- That no curve of genus below 25 receives a map from a root component over `Q̄` or over another number field.
- Anything about ranks or rational points of `U` or of the 14 factors.
- That either triangle is excluded.
