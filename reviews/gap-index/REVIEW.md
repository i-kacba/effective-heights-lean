# Referee report on the gap and joint anomalous indices (Stage 0)

Report under review: [`stage0/gap-index/REPORT.md`](../../stage0/gap-index/REPORT.md) with
`verify_wedges.py` and `verify_albanese.py`. This referee is a different agent from the author.

**Outcome.** No significant defects. All four claims hold as generic statements about the stated
covers and embeddings, and every number in the report's table was reproduced, partly by a
different method. The one point that needs care downstream is scope, which the report itself
states: the sharp index describes the generic point. Every physical square lies on a
frozen-label curve and is therefore excluded at every index `s ≤ s0 − 1`. Whether a physical
square lies in the open at `s0` is **not decided** by the report. The complement of that open is
a proper closed set that is not described, and it is not empty: it contains at least the
transpose-symmetric surface exhibited below, which has repeated entries and so is not physical.

## Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **Physical points at the sharp index (scope, Sections 2 and 4).** The report proves
   `W^{oa,[s0]} ≠ ∅` and `W^{oa,[s0−1]} = ∅`. It does not describe `Z_{s0} = W \ W^{oa,[s0]}`
   and does not show that physical squares avoid it. The report's own wording ("requires
   membership in the actual s0-open") is correct. Downstream statements must keep that
   condition and must not read "rank ≤ 8 gives bounded height" as a statement about all
   squares. `Z_{s0}` is not empty. On the transpose-symmetric surface `Q_j = c − P_j`, which is
   two-dimensional in the base, each Q-side gap mark is the image of a P-side gap mark under a
   fixed automorphism of the Fermat cubic. The coordinates permute as `(U,V,W) ↦ (W,−U,V)`
   up to roots of unity, which is checked symbolically in `check_identities.py`. The
   differentials on the surface's tangent plane are checked in `check_jacobian.py symmetric`,
   where the image of the surface has dimension 2. The surface therefore lies in a torsion coset of
   codimension 9 in `F^18` and is anomalous for `s ≤ 10`. In the 27-mark system the three
   transposed cell pairs give three more relations (`q = 12`), so the surface is anomalous there
   too. The same P/Q pairing should apply to the pencils and the mixed marks, but I did not check
   it separately. This surface forces `M_ij = M_ji`, so it carries no
   square of distinct entries. It shows that the exceptional set has components and that physical
   membership needs proof. **Repair:** either keep the conditional form everywhere, or classify the
   anomalous subvarieties at index `s0` that meet the locus of rational grids with distinct
   entries. The wedge method applies to each candidate stratum: restrict the differentials to the
   stratum's tangent space and certify the ranks.

### (c) Weak concerns

1. **The small prime of the wedge certificate.** At `p = 1009` and the report's point, 13
   quartet minors of the 33-mark system vanish accidentally. At my point modulo `1000003` there
   are 29,979 good quartets, against the report's 29,966. The same happens for 44 marks
   (112,554 against 112,510) and 50 marks (172,689 against 172,562). This only weakens the certificate, and
   the final layer is still empty, so validity is unaffected. The other systems agree exactly.
   A larger prime would make the certificate's layer counts robust.
2. **"Best threshold".** "Joint rank ≤ 34" is optimal only among maps from the full joint cover
   whose image keeps the four grid parameters (Section 4, correct). Caps of different embeddings
   do not compare: neither the 18-mark sector (rank ≤ 8) nor the 50-mark sector (rank ≤ 34)
   contains the other. A square with gap rank 9 can have 50-mark rank ≤ 34, and one with gap
   rank 8 can have 50-mark rank up to 40. The report says this ("does not order the arithmetic
   sectors"). Any summary that calls 34 "the best threshold" must keep the qualifier.

### (d) Optional remarks

1. The citation "[Habegger, pp. 406–407 and Corollary 2]" in Section 2 should drop Corollary 2.
   Its hypothesis `dim φ(X) = min(dim X, dim B)` fails for every `W` here: the frozen-label
   projection to `F^9` has a three-dimensional image. It is not used. The inputs actually used
   are the definition on p. 406, the Theorem on p. 407 with zero cone and Rémond's Zariski
   openness, recorded on p. 406.
2. `D ≠ 0` holds for every rational grid with nonzero entries, not only positive ones. If
   `b³c³ < 0` then `D > 0`. Otherwise `bc` is a rational square, and the same square-class
   argument gives `β³ ± γ³ = δ³`, which forces a zero cell.
3. Section 5's merge rule correctly uses classes in `K^×/K^{×6}`, not `Q^×/Q^{×6}`. The
   distinction matters: `d` and `−27d` are different rational classes but merge over `K`, because
   `−27 = (√−3)^6`.

## Verification

### Definitions (b)

Habegger, Invent. Math. 176 (2009), p. 406, defines `X^{oa,[s]}` as `X(C)` minus every
irreducible `Y ⊂ X` lying in a coset `H` with `dim Y ≥ max{1, s + dim H − dim S + 1}`. The
coset is a translate of an arbitrary algebraic subgroup. The report's convention
(`dim Y ≥ max(1, s − q + 1)` with `q = codim H`) is exactly this. With `s = dim X` it is the
Bombieri–Masser–Zannier anomaly condition `dim Y > max(0, dim X + dim H − n)`. The Theorem on
p. 407 holds for **any** abelian variety over `Q̄`; CM is used only in Corollaries 1 and 2. With
zero cone it bounds the height on `X^{oa,[s]} ∩ A^{[s]}`, and `A^{[s]}` is exactly the set of
tuples of rank `≤ n − s` (minimal torsion coset). Rémond's openness is the only structural
input. The report does not need the finiteness of directions from the structure theorem: for
each abelian subvariety the anomalous locus is the closed set where the fibre dimension of
`W → A/B` jumps, and Baire handles the countable union.

**All quotient directions.** Over `Q̄` the targets `F` and `E` are isomorphic to one
`j = 0` curve with `End = Z[ω]`. Every abelian subvariety `B ⊂ E^n` is the identity component
of the kernel of a matrix `M ∈ M_{q×n}(Z[ω])` of rank `q = n − dim B`. The pulled-back
differentials of `A/B` are `ι(M)Ω`, where `ι` is the action on invariant differentials and the
fixed isomorphisms rescale the columns of `Ω` by constants. The report's Cauchy–Binet argument
applies to an arbitrary such `M`, not only to coordinate projections:

- choose `s0` independent columns;
- take a witnessed quartet `J0` among them, so `det ι(M)_{I,J0} ≠ 0` for some rows `I`;
- the unique total character isolates `det ι(M)_{I,J0} · χ_{J0} det α_{J0}` in one Kummer
  eigenspace of the minor.

This is correct, and so is the extension step for `s0 − 3 ≤ q < s0`. The certificate therefore
proves non-emptiness at `s0`. Emptiness at `s0 − 1` comes from the frozen-label curves, not from
the certificate. That deduction is correct too: every point of the étale chart lies on such a
curve, which sits in a coordinate coset of codimension `s0 − 1`; the open would be dense if
nonempty.

### Reruns (c)

```
gaps18 18 10 2133 [1, 18, 153, 816, 927, 792, 504, 216, 54, 6, 0]
joint27 27 10 14940 [..., 54, 6, 0]     joint33 33 10 29966 [..., 141, 15, 0]
triangles20 20 11 3330 [..., 60, 6, 0]  pencils35 35 16 37905 [..., 105, 7, 0]
joint44 44 16 112510 [..., 105, 7, 0]   joint50 50 16 172562 [..., 105, 7, 0]
two_gaps6 6 5 12 [..., 3, 0]            axis13 13 10 352 [..., 27, 3, 0]
one gap 3, two gaps 6, one axis 13, six gaps 35;
defects (0,3,0,1,-1,1) x20, (0,6,0,4,1,1) x15, (5,4,0,8,3,1) x9, (5,7,0,15,5,1) x6
```

Both scripts reproduce the report's tables exactly.

### Independent check of the indices (`check_jacobian.py`)

This check uses a different method on all nine systems of the table and on the nine cells:

1. Find a point of the full joint cover over `F_p`, `p = 1000003 ≡ 1 (mod 3)`. All fourteen
   non-pivot differences are cubes and `D` is a sixth power; explicit roots are chosen.
2. Build every mark as an actual point and assert that it lies on its curve (Fermat cubic, or
   `Y² = X³ + 16` for cells and mixed marks).
3. Differentiate the coordinates with dual numbers. This uses no character bookkeeping.
4. Recover each Kummer character by applying deck transformations to the chosen roots. The
   characters agree with the report's supports and exponents: exponent 1 on the 3 or 6 pencil
   edges, on the four cell arms plus `t`, and on the six incident cells, the gap and `t`. All 50
   are distinct and all 50 differentials are nonzero.
5. **Coordinate projections, all of them:** every flat of rank ≤ 3 of the row matroid is
   checked against the anomaly inequality.
6. **Random Eisenstein quotients:** for every rank `q = 1..n`, twelve matrices (dense and
   sparse, entries `a + bω`, `|a|,|b| ≤ 3`) are tested against `rank(ι(M)Ω) ≥ 4 − max(0, s0 − q)`.
7. **Frozen-label curves:** the tangent of each one-label move (and the Möbius move fixing the
   15 cross-ratio quartets) kills the stated fixed coordinates and moves the curve (some moving
   coordinate has nonzero derivative). The maximum number of fixed coordinates, plus one,
   equals `s0`.
8. **Certificate:** the hypergraph statement is recomputed by a downward-closure (apriori)
   enumeration of quartet-free sets. This is a different algorithm from the report's recursion,
   run on my own characters and minors.

A rank over `F_p` at an `F_p`-point bounds the characteristic-zero generic rank from below: the
point lifts by Hensel because the cover is étale there. Items 5 and 6 therefore prove the rank
condition for the quotients they test: all coordinate projections, and the random matrices
drawn. Item 8, together with the report's Cauchy–Binet argument, covers every quotient.

Results (`check_jacobian.out`). Every assertion passed. Columns: lower bound from frozen
curves, largest quartet-free set (`s0 − 1` expected), largest flats of rank 1/2/3, good quartets
(report's count in brackets).

| System | `n` | `s0` | Frozen bound | Largest free set | Flats r1/r2/r3 | Good quartets |
|---|---:|---:|---:|---:|---|---:|
| two gaps | 6 | 5 | 5 | 4 | 1/2/4 | 12 (12) |
| one axis | 13 | 10 | 10 | 9 | 1/5/9 | 352 (352) |
| 18 gap marks | 18 | 10 | 10 | 9 | 1/4/9 | 2,133 (2,133) |
| 20 triangles | 20 | 11 | 11 | 10 | 1/4/10 | 3,330 (3,330) |
| 27 = gaps + cells | 27 | 10 | 10 | 9 | 1/4/9 | 14,940 (14,940) |
| 33 = 27 + mixed | 33 | 10 | 10 | 9 | 1/4/9 | 29,979 (29,966) |
| 35 pencils | 35 | 16 | 16 | 15 | 1/5/15 | 37,905 (37,905) |
| 44 = pencils + cells | 44 | 16 | 16 | 15 | 1/5/15 | 112,554 (112,510) |
| 50 = joint | 50 | 16 | 16 | 15 | 1/5/15 | 172,689 (172,562) |
| 9 cells (control) | 9 | 6 | — | 5 | 1/3/5 | 81 |

In every system except the 33-mark one, the maximal quartet-free sets of size `s0 − 1` are
exactly the frozen-label sets. These are the six labels, plus the Möbius move for the 35-, 44-
and 50-mark systems. The 33-mark system has nine further maximal 9-sets, for example
`{T(P0,P1,Q0), T(P2,Q1,Q2), H(0,1), H(0,2), H(1,1), H(1,2), H(2,0), M(P0,P1), M(Q1,Q2)}`. At my
point each has rank 3. That is numerical evidence, from one random `F_p`-point, of a second
family of anomalous curves at index 9, made of a 2×2 block of cells, the opposite cell, two gap
marks and the two corresponding mixed marks. This is consistent with `s0 = 10` and does not
affect the claims. The nine-cell control confirms the upper bound `s0 ≤ 6` for the cells by the
same certificate. Its lower bound (frozen crosses) is not part of this review.

### Albanese (d)

Count check. The refereed multiplicities are 35 for the cube-root cover of the six gaps,
taken from the characters with `m = 0`, and 9 for the sixth-root cover, from `m = 5` on cell
arms. The joint cover dominates both, and the two sets of characters are disjoint, so it has at
least `35 + 9 = 44`. The six mixed characters (`m = 5`, a gap plus its six incident cells) are
new: their differentials are nonzero and their characters distinct (checked above). Hence
`q ≥ 50`.

The upper bound `q ≤ 50` is the report's eigensheaf count. `check_albanese.py` replays it with
different data and a different implementation:

- a random plane and the prime 10007;
- smoothness of the plane quartic by a Gröbner basis;
- the arrangement of 20 triple points, all other crossings ordinary double points, every
  crossing off the quartic;
- each cell line's restriction of `D` equal to the square of a squarefree quadratic, and each
  gap restriction squarefree;
- contact points computed explicitly in `GF(p²)` and monomials evaluated there.

The output reproduces the report's four defect classes exactly (20, 15, 9, 6 characters, each
with defect 1), the per-cover totals 3, 6, 13, 35 and the joint total 50. It also asserts that the
`m = 5` supports are exactly the nine arm tetrads and the six sets (gap plus its six incident
cells). The local multiplier-ideal analysis of a heavy triple point, and of a line tangent to
the quartic, is the one refereed in `reviews/multiplicity/`. I re-derived it here:

- a tangency resolves with discrepancies 1 and 2 and weights `w_L + w_Q`, `2(w_L + w_Q)`. A
  condition arises only for `w_L + w_Q ≥ 3/2`, that is `(2/3, 5/6)`;
- gap lines meet the quartic transversally, and the quartic misses every crossing.

So **`Alb ~ E^50` is proved in both directions**, at the same evidence level as the refereed
multiplicities: written proof with literature inputs (Hamm–Lê for the plane section, Naie's
Theorem 3.9) and exact finite-field certificates. It is not a one-sided bound.

### Algebraic identities (a) (`check_identities.py`)

All the identities below are verified symbolically over `Q`:

- `h(T) = Π(T − Q_j) − Π(T − P_i) = ST² − E_2T + E_3` with `S = σ1(P) − σ1(Q)`,
  `E_2 = σ2(P) − σ2(Q)` and `E_3 = σ3(P) − σ3(Q)`.
- `h(P_i)` is the product of row `i` and `h(Q_j)` is the product of column `j`.
- **Claim 3** holds for an arbitrary quadratic: `(h(a) + h(b) − S(a − b)²)² − 4h(a)h(b) = (E_2² − 4SE_3)(a − b)²`.
- On opposite axes `L = M_ij L_ij` and `L_ij² − 4 b_ij e_ij = D`. On the six gaps
  `L² − 4h(a)h(b) = DG²`.
- The points `(4u/(t r)², 4L/(t r)³)` lie on `Y² = X³ + 16`. Before normalisation `(4u, 4L)`
  lies on `Y² = X³ + 16DG²`, and it is rational at a physical grid because `u` is a product of
  six cube roots of cubes.
- `D` equals the transversal discriminant `(a³ − b³ − c³)² − 4b³c³`, with `a³, b³, c³` products
  of two cells. There are 18 presentations: six transversals times three choices of `a`. This
  justifies the report's `D ≠ 0` argument.
- `D = Σ y_a⁴ − (Σ y_a²)²/4` in the trace-zero coordinates, and `D|_{M_ij=0} = (b_ij − e_ij)²`.
- The Plücker relation holds.
- The map `(−4xy, 4(x³ − y³))` sends the Fermat cubic to `Y² = X³ + 16` and pulls `dX/2Y` back
  to `½ dx/y²`. The rational pencil point is `(−4AB, 4AB(A − B))` on `Y² = X³ + 16(ABC)²`.
- The Heron-type pullback is `dX/2Y = uτ/(24UB) · (2B dL − L dB)`. This is the report's
  "direction `2B dL − L dB`" with character `uτ`.

### Physical points (e)

- At every index `s ≤ s0 − 1`, in every system, each physical square (indeed each point of the
  étale chart) lies on a frozen-label curve and so is in the anomalous locus. For the 35-, 44-
  and 50-mark systems the Möbius move gives a seventh such family. This parallels the frozen
  row–column cross of the nine-cell case.
- At `s0` no such family exists: the generic point is in the open. Membership of physical points
  is open, as explained in (b) 1.
- For a rank `r < n − s0` the relevant open `W^{oa,[n−r]}` is larger, and membership is again
  required.

## Verdicts

1. **Claim 1 — correct.** `s0 = 10` is sharp for the 18 gap marks and for the 27 marks. The
   bounded-height consequence holds for joint rank `≤ 8`, respectively `≤ 17`, *on*
   `W^{oa,[10]}`. The prior manuscript's value 10 is reproduced.
2. **Claim 2 — correct.** `s0 = 16` for the 35 pencils and for the 44 maps; the caps are 19
   and 28.
3. **Claim 3 — correct.** The identity holds for every quadratic `h`. The rational point on
   `y² = x³ + 16DG²` is correct. `Alb ~ E^50` is proved in both directions:
   - lower bound: 50 distinct characters with nonzero forms;
   - upper bound: the eigensheaf certificate, replayed on an independent plane and prime.

   This rests on the same literature inputs (Hamm–Lê, Naie) as the refereed multiplicity
   review. `s0 = 16` for the 50 maps, and 34 is optimal among maps on this cover only.
4. **Claim 4 — correct.** The rank is the `K`-dimension of the span in `E(Q̄) ⊗_R K`, which
   equals the dimension of the minimal torsion coset. Grouping by oriented character in
   `K^×/K^{×6}`, transporting each group to a common twist and summing the `R`-ranks computes it.
   For rational marks on one twist the `Z`-rank equals the `R`-rank.

**Level:** Refereed (written proof checked here), with exact finite-field certificates. The
literature inputs are Habegger's Theorem, Rémond's openness, Hamm–Lê and Naie's Theorem 3.9.

### Statements safe to use

- Let `W_n` be the closure of the image of the relevant Kummer cover under the `n` marks of the
  table. Then `W_n^{oa,[s0−1]} = ∅` and `W_n^{oa,[s0]}` is a nonempty Zariski open set, with
  `(n, s0)` equal to `(18,10)`, `(27,10)`, `(33,10)`, `(20,11)`, `(35,16)`, `(44,16)`,
  `(50,16)`, `(13,10)` and `(6,5)`. By Habegger, the Néron–Tate height is bounded on the points
  of `W_n^{oa,[s0]}` whose marks span Eisenstein rank `≤ n − s0` modulo torsion.
- Every physical square lies in the anomalous locus at each index `≤ s0 − 1`. Whether it lies in
  `W_n^{oa,[s0]}` is not known; the complement of that open contains the transpose-symmetric
  surface.
- The full joint Kummer cover has Albanese isogenous to `E^50`, induced by the 35 Fermat pencils,
  the 9 Heron cells and the 6 mixed Heron marks. Every map to an elliptic curve factors through
  these up to isogeny and translation.
- For every quadratic `h(T) = ST² − E_2T + E_3`:
  `(h(a) + h(b) − S(a − b)²)² − 4h(a)h(b) = (E_2² − 4SE_3)(a − b)²`.

## Reproduction

From this folder, with any Python that has passagemath (`sage -python`):

```sh
nice -n 19 sage -python -B check_identities.py
nice -n 19 sage -python -B check_jacobian.py > check_jacobian.out
nice -n 19 sage -python -B check_albanese.py > check_albanese.out
```
