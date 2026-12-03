# Review: multiple fibres of the division covers (`squares/fibrations/REPORT.md` at b0dcd7f)

Adversarial referee from a different model family. Under review: [`squares/fibrations/REPORT.md`](../../squares/fibrations/REPORT.md)
and [`pencils.py`](../../squares/fibrations/pencils.py) as committed at b0dcd7f, read against the refereed cover report
[`squares/covers/REPORT.md`](../../squares/covers/REPORT.md) and its review
[`reviews/squares-covers/REVIEW.md`](../squares-covers/REVIEW.md), and the imported material of the same owner's
separate attack on low-genus curves.

## Verdict

**I could not break claims (i)–(iv). No clear defect.**

- **(ii)**, the load-bearing claim, is correct. Every step of the fundamental-group computation re-derives. The
  argument shows that the group is trivial, not merely finite: every lift `z ↦ −z + γ`, `γ ∈ Λ'`, has a fixed
  point, because every two-torsion point of `A'` lies over a triple pole, whose exceptional quartic is fixed
  pointwise.
- **(iii)** is correct, both for the nine-root surface and its sign quotients and for the natural pencils.
  - My own census uses valuations along arcs, with no labels and no blow-up recipe. On the nine-root surface it
    reproduces the 2,776 conic pencils, the split `1042 / 1500 / 234 / 0`, and **exactly 1,500 classical double
    fibres**, at most one per pencil, as simple connectivity requires.
  - Every orbifold canonical degree is negative, for gcd and for min multiplicities alike: 2,776 conic pencils,
    48 line pencils, and 400 random sign-quotient/pencil pairs of each kind.
  - The report's example quotient has a fibre with minimum 2 and gcd 1.
  - Beyond the computation, the report's structural argument holds for **every** sign quotient: at most three
    candidates, multiplicities at most 2, and a Stein base of rank at most 2 ramified only at candidates.
- **(i)** is correct. Colliot-Thélène–Skorobogatov–Swinnerton-Dyer prove the double-fibre case: "double" means the
  fibre divisor is `2Δ` (gcd type), and Corollary 2.4 gives finitely many fibres once there are at least five
  geometric double fibres. The general hyperbolic gcd orbifold is the same Chevalley–Weil plus Faltings argument,
  which the report writes out correctly. With minimum multiplicities this becomes Campana's conjecture, which is
  open.
- **(iv)** is correct in its conclusions:
  - over each fixed point of the half-point base there is a fixed exceptional quartic of multiplicity one, so
    every marking is trivial;
  - the inherited pencils keep the minimum and gcd of the nine-root surface.
- **Scope.** Nothing is claimed about minimum-multiplicity (Campana) orbifolds beyond the natural pencils, and the
  `(2,3)` sector is stated as open (§6 and the README row).

The defects are of wording, attribution and replay scope (§ Fixable gaps). None changes a conclusion.

## Per-claim table

| Claim | Verdict | How checked |
|---|---|---|
| (i) gcd orbifold gives finiteness in fibres; min orbifold is Campana's conjecture | correct; attribution to CTSSD covers multiplicity two | CTSSD read (definition of a double fibre, Thm 2.1, Cor. 2.4); the base-change and purity argument re-derived |
| (ii) division covers and inversion descents of isogeny pullbacks simply connected; hence no hyperbolic or Euclidean classical base, no étale covers | correct | each step of §2 re-derived, see below; consistency with the refereed `q = 3` and Albanese isomorphism; census consistency (no pencil with two multiple points) |
| (iii) nine-root surface and sign quotients have no such base; natural pencils have negative degree even with min multiplicities; 2,776 / 1,500; a quotient fibre with min 2 and gcd 1 | correct | independent arc census ([`census.py`](census.py)); structural argument re-derived for all quotients; imports traced to their evidence level |
| (iv) natural pencils on the division covers | conclusions correct; counts not checked | fixed-quartic argument and inertia argument re-derived |
| Scope statements | accurate | — |

## Clear defects

None.

## Fixable gaps

1. **One sentence of §4 states the wrong mechanism.** "For the full root cover all line candidates are absorbed by
   the Stein base" is true only for centres at crossings. For a centre on exactly one cell line `L` (not a
   crossing), the Stein base is trivial: the only even subset of the lines through the centre is empty. The
   candidate `L` is not absorbed. It nevertheless has a reduced component, the extra blow-up at `E_q ∩ L̃` where the
   labels are equal and nonzero, with order `1 + 0` and label 0. The report's own recipe, and `pencils.py`'s
   `fibre_labels`, handle this correctly; only the summary sentence is wrong. My census confirms that the 27 such
   centres tested have no multiple fibre. Repair: "at crossings the line candidates are absorbed by the Stein base;
   at a centre on a single cell line the base-point blow-up contributes a reduced component."
2. **Attribution of §1 in the README.** The README row attributes "the unconditional finiteness-in-fibres argument"
   to Colliot-Thélène–Skorobogatov–Swinnerton-Dyer. Their theorem is the multiplicity-two case: a fibre over `P` is
   "double" if `[X_P] = 2Δ_P` (gcd type, `Δ_P` neither irreducible nor reduced in general), and Cor. 2.4 gives that
   at least five geometric double fibres force the rational points into finitely many fibres. The general hyperbolic
   gcd orbifold is the standard extension (orbifold base change, Abhyankar and purity, Chevalley–Weil, Faltings).
   §1 writes it out correctly and also cites Darmon–Granville for it. Repair: "(CTSSD for double fibres; the general
   classical-orbifold version by the same argument)".
3. **Evidence level of the imports.** The imported results are refereed **in the separate attack**, not here:
   - simple connectivity of the resolved nine-root surface (its `surfaces/invariants/REPORT.md`, "Further
     properties": written proof, independently refereed there);
   - the local lemmas for multiquadratic covers (its `surfaces/quotients/REPORT.md`, refereed there "with stated
     caveats"). That report is about the **seven**-square surfaces; only its local lemmas transfer;
   - the nine-line boundary data (its `carlson/REPORT.md`, refereed twice there).

   None of them is load-bearing here. The nine-root case is the case `A' = A` of the report's own §2, and the
   pencil multiplicities are reproduced by my census without the imported lemmas. The report and the README should
   say "refereed in the separate attack".
4. **Replay scope.** `pencils.py` checks the arrangement, the split `1042 / 1500 / 234` (against a second
   enumeration) and the multiplicities of **one** example fibre. "Exactly the 1,500 conic pencils with one such
   degenerate member have a double fibre" rests in the replay on the written recipe. It is now checked for all 2,776
   pencils by my census. The §5 counts (`16`, `8ℓ²+8`, `12ℓ²+4`, `16`) are checked only as consistency of the orbit
   formulas. They are not needed for any conclusion.

## Weak concerns

- **§2 is correct but very condensed.** Steps a reader must supply:
  - why the meridian images are determined by their three projections (the product identification of the open
    group);
  - why conjugating factorwise gives compatible representatives (a normal-closure argument in a product, written
    out below);
  - that the λ-family is resolved in the total space over a disc, so that Ehresmann applies to the exteriors of
    the Milnor balls.

  None is a gap in substance.
- **"Generic λ".** It should be stated once that the Oka–Sakamoto condition (no triple point) and the smoothness of
  the finite part are the same condition, `λ ∉ {Σ c_i e_i : e_i ∈ {−1,0,1}}`, and that it holds for all small
  `λ ≠ 0`.

## Optional remarks

- **Simple connectivity gives more** than "no hyperbolic or Euclidean classical base": the classical orbifold base
  must have **trivial** orbifold fundamental group, so there are at most two multiple fibres, and their
  multiplicities are coprime. The census is consistent with this: on the nine-root surface no natural pencil has two
  multiple points on its Stein base. The 234 pencils with two cell-line members have both absorbed by a rank-one
  Stein base.
- **On the question "which theorem".** The report does not use Lefschetz. Lefschetz for the ample divisor
  `Z_0 ∈ |2D_− + 2D_0 + 2D_+|` gives `π₁(Z_0) ≅ Z⁶` for the singular divisor itself. But `Z_0` is non-normal along
  the pair-pole curves (two transverse branches), and normalisation can change the fundamental group, as a nodal
  curve shows. So Lefschetz does not transfer to the resolution. The report's route (Oka–Sakamoto on the affine part,
  covering theory, filling the boundary by meridians, deformation in `λ`) is the one that computes the group of the
  smooth model.
- **§3's "abelian fundamental group" case.** That case (inversion exchanging two ambient components) correctly
  claims only "no hyperbolic base". Elliptic (Euclidean) bases do exist there: the half-point projections.

## Details

### (ii) The fundamental group

1. **Affine part.**
   - For `λ ∉ {Σ c_i e_i}`, the plane `Σ c_i X_i = λ` meets the nine lines `X_i = e` in three parallel triples with
     no triple point.
   - Oka–Sakamoto (two affine curves of degrees `d₁, d₂` meeting in `d₁d₂` distinct points: the complement group is
     the product) applies with `3·3 = 9` and `3·6 = 18` intersections, giving `F₃³`.
   - The inclusion into `V³` is onto: each projection is onto, and the meridians give, in each factor, a subgroup
     normal in that factor's image, hence the normal closure of the free generators. A surjection between
     isomorphic finitely generated residually free groups is an isomorphism (Hopfian).
   - The covering `(f,f,f)`, with `f = x∘[2]` Galois of group `(Z/2)³` and unbranched over `V`, pulls back to a
     connected cover with group `π₁(E∖E[4])³`.
   - Filling the curves `{H_i = p}`, `p ∈ E[4]∖E[2]`, kills exactly the normal closures of those puncture loops in
     each factor. The surface is smooth there for such `λ`, because only triple-critical points are singular.
   - Result: `∏ π₁(E∖E[2])`.
2. **Boundary.** The only boundary points have two or three poles (one pole is impossible). After the two blow-ups:
   - a pair-pole branch has transverse parameter `s` with `u ~ s`, `v ~ κs`, so its meridian is `(μ_p, μ_{p'}, 1)`;
   - a triple quartic has radial parameter `r` with all `u_i ~ r`, so its meridian is `(μ_−, μ_0, μ_+)`.

   Killing `(a,b,1)` and a factorwise conjugate of `(a,b,c)`, which is conjugate to `(a,b,c)` itself by
   `(g,h,1)`, kills `(1,1,c)`. All pole loops die, so the compact group is a quotient of `Z⁶` that surjects onto
   `π₁(A)`, hence equals it. This is consistent with the refereed `q = 3` and the Albanese isomorphism.
3. **`λ → 0`.**
   - The blow-up loci (triple points, pair-pole curves) do not depend on `λ`, and the displayed strict equations are
     smooth uniformly in `λ`.
   - The only singularities at `λ = 0` are the ordinary double points at critical progressions. Milnor fibre and
     `(−2)`-curve neighbourhood are both simply connected with link `RP³`, so they kill the same subgroup.
4. **Isogeny pullback and descent.**
   - Since `π₁(Z^res) → π₁(A)` is an isomorphism, every isogeny pullback is connected with group `Λ'`.
   - The fixed locus of inversion on the smooth pullback is exactly the strict transforms of the quartics over
     `A'[2]`. Every `T ∈ A'[2]` maps into `A[2] = E[2]³`, the set of triple poles, all of which lie on the surface.
     I checked this at the second blow-up: the fixed locus of the threefold there is the strict transform of the
     point exceptional plane, a smooth surface, and the surface meets it in the quartic. So there are no isolated
     fixed points; the involution is a reflection and the quotient is smooth. The ordinary double points lie over
     `E[4]∖E[2]` and are moved.
   - Armstrong: the lifts form `Λ' ⋊ ⟨−1⟩` acting by `z ↦ ±z + γ`. The lift fixing a point above `T̃` is
     `z ↦ −z + 2T̃`, and `2T̃` runs over **all** of `Λ'`. So the elements with fixed points generate the whole group,
     and the quotient is simply connected.
   - The fundamental group is a birational invariant of smooth projective varieties.
   - The odd division cover is the case `A' = A_{ℓ,a}` (kernel `E[ℓ]`, refereed). The nine-root surface is
     `A' = A`.
5. **From simple connectivity to the fibration statement.** For a fibration with connected fibres,
   `π₁(X) → π₁^orb(P¹, m_gcd)` is onto: the meridian of `C_{b,j}` maps to `γ_b^{m_{b,j}}`, and these generate
   `⟨γ_b^{gcd}⟩`. Hyperbolic and Euclidean orbifold groups are infinite. A pencil with base points is treated on
   its blow-up, which has the same group. Finite étale covers are trivial over `C`, hence over `Q̄` (Riemann
   existence).

### (iii) The census, recomputed independently

**Method** ([`census.py`](census.py), pure Python, exact).

- **Multiplicities from arcs.**
  - The cover is the multiquadratic cover of `P²` defined by a subspace `W` of the even subsets of the nine cell
    lines; `W` = all even subsets is the nine-root surface.
  - For a plane arc `φ(s) = P + s^a U + s^b V` (directions along every relevant line through `P`, plus generic
    ones), the lifted arc has order `e·ord_s(t∘φ − t₀)`, with `e = 2` iff some character of `W` has odd order
    along `φ`.
  - The lifted exponent vector is primitive in the cover's cocharacter lattice. Hence every component of the toric
    resolution is met transversally at a generic point by some arc, and every arc value is a positive combination
    of component multiplicities. So gcd and min over arcs are those of the fibre.
- **Stein base.** The Stein characters are the characters whose restriction to a smooth random member is a
  constant times a square, by an exact divisor-parity computation on a rational parametrisation; I took the
  intersection over two random members. The ramification index is 2 at a candidate iff a Stein character is odd
  along its component.
- **What the method does not use:** labels, the blow-up recipe, component counts, or the author's claim that the
  Stein characters are four-cycles. The census confirms that claim: Stein degree 2 exactly for the 234 pencils.

**Results.**

| check | result |
|---|---|
| crossings | 12 double, 8 triple |
| four-point conic pencils, no three bases collinear | 2,776; with 0/1/2/3 cell-line degenerate members: 1042 / 1500 / 234 / 0 |
| nine-root surface, Stein degree | 1 for 2,542 pencils, 2 for the 234 |
| nine-root surface, classical double fibres | **1,500**, exactly one per pencil with one cell-line member; no pencil has two multiple points |
| nine-root surface, largest orbifold canonical degree over all conic pencils (gcd or min) | `−3/2` |
| nine-root surface, 48 line pencils (all 20 crossings, 27 points on single cell lines, one generic point) | no multiple fibre; degree `−2` |
| the example `t = m(m+D)/((2m+S)(2m+S+D))`, rank-two quotient with labels `0,0,0,2,1,2,2,2,1` | Stein degree 1; fibre `t = 0` has **gcd 1, min 2**; arc values include 3 and 4 |
| the same fibre on the nine-root surface | gcd 2, min 2 |
| 400 random sign quotients (ranks 1–7) × random conic pencil, and as many line pencils | largest degree `−1`; two more fibres with gcd 1 and min 2 met |

**Structural argument for all sign quotients**, re-derived:

- Candidates are the cell lines through the centre (at most three) or the cell-line degenerate conics (at most
  three).
- At a candidate the strict cell line has coefficient 2 or 1, so gcd and min are at most 2 before Stein division.
- Stein characters are even subsets of the lines through the centre, or four-cycles; rank at most 2, ramified only
  at candidates. A ramified candidate becomes reduced after division, because a Stein character odd along `L₁`
  forces `L₁` to be branched.
- So the degree is `d(−2 + (n_r + n_u)/2) ≤ −d/2 < 0` for both multiplicities. With three collinear or four
  collinear bases the pencil reduces to lines.

**Imports.** These are used only as background (see Fixable gap 3):

- the nodal complete-intersection model and `π₁ = 1` of the nine-root surface, refereed in the separate attack and
  re-derived here as `A' = A`;
- the local quotient lemmas, refereed there for the seven-square quotients;
- Carlson's boundary data, refereed twice there.

### (i) Literature

Colliot-Thélène–Skorobogatov–Swinnerton-Dyer, Acta Arith. 79 (1997), 113–135. A double fibre is `[X_P] = 2Δ_P`.
Their Theorem 2.1 is a descent statement through `Z/2`-torsors. Corollary 2.4 states that at least five geometric
double fibres force the rational points into finitely many fibres, over any field finitely generated over `Q`.

The general gcd version needs three things:

- a finite Galois orbifold uniformisation `C → P¹` with exact ramification `m_gcd`, which exists because hyperbolic
  orbifolds are good, and gives genus at least 2;
- Abhyankar's lemma, since `m_gcd(b)` divides every component multiplicity, followed by Zariski–Nagata purity, to
  make the normalised base change étale;
- Chevalley–Weil and Faltings.

All three are stated in §1. With `m_inf` the first step fails, because the base change does not become étale along
components of multiplicity not divisible by `m_inf`. The statement then is Campana's orbifold Mordell conjecture,
which is open over number fields, as the report says.

### (iv) Pencils on the division covers

**Half-point pencils.**

- `A' → E_i'` has connected kernel, so every fixed point `b` of `E_i'` has some `T ∈ A'[2]` above it.
- The quartic over `T` has order one in the fibre: a linear parameter at `b` vanishes to order one on the
  exceptional plane, and the strict transform meets that plane transversally along the reduced tangent cone.
- The quartic is fixed, so its image on the quotient has multiplicity `2·1/2 = 1`. Hence min = gcd = 1 over all four
  branch points, and the base has no orbifold points.

**Inherited plane pencils.** At a valuation where the twist ratio has odd order, the inertia of the Galois closure
`E[ℓ] ⋊ ⟨−1⟩` acts on the `ℓ²` labels with one fixed label. That gives lifts of order `ν` and `2ν`, so min and gcd
are unchanged. The Stein extension is odd and unramified over a rational base, hence trivial. So each of the 1,500
pencils keeps exactly one double fibre (degree `−3/2`).

I re-derived the argument; I did not check the counts.

## What I did not check

- Oka–Sakamoto, Armstrong and Milnor were used as published, in their standard statements.
- Campana's conjecture was not traced further than its statement.
- The §5 component counts were not checked.
- The full list of sign quotients (about 4·10⁵ subspaces) was not enumerated. The structural argument covers them;
  400 random quotients were computed.
- Pencils other than the natural line and four-crossing conic pencils (the report claims nothing about them under
  minimum multiplicities).
- Mixed-axis fibre products, which the report excludes from scope.
- The imported reports were read for their statements and evidence levels, not re-refereed.

## Reproduction

Run from the repository root with Python 3; no dependencies:

```sh
nice -n 19 python3 -I squares/fibrations/pencils.py --sample   # author's replay, about 2 s
nice -n 19 python3 -I squares/fibrations/pencils.py            # about 3 s
nice -n 19 python3 -I reviews/squares-fibrations/census.py     # about 2.5 min, ends "ALL PASS"
```

Memory is negligible. Outputs: [`author_replay.out`](author_replay.out), [`census.out`](census.out).

## Statements safe to put in the README

Paste-ready row:

| II | Magic squares of squares, multiple fibres: a negative result. Every smooth projective model of the one-axis odd division cover is geometrically simply connected, and so is every descent by inversion of an isogeny pullback of the twist-trivialised progression surface (the nine-root surface is the trivial isogeny). Hence on these surfaces every fibration has a classical orbifold base (multiplicity = gcd of the component multiplicities) with trivial orbifold fundamental group, in particular never hyperbolic or Euclidean, and there is no non-trivial connected étale cover. The unconditional finiteness-in-fibres argument (Colliot-Thélène–Skorobogatov–Swinnerton-Dyer for double fibres; Chevalley–Weil with Faltings in general) therefore does not apply to them. The sign quotients of the nine-root surface have finite fundamental group and no such base either. For the natural line pencils and the four-point conic pencils, on the nine-root surface and on every sign quotient, even the orbifold with minimum component multiplicities has negative canonical degree; on the nine-root surface exactly 1,500 of the 2,776 conic pencils have a classical double fibre (one each, over a reducible conic of two cell lines), and a sign quotient has a fibre with minimum two and gcd one. Open: fibrations with a hyperbolic minimum-multiplicity orbifold base (Campana's conjecture would then apply, but is not available), covers étale only on the physical chart, mixed-axis products, and the sector (2,3) itself | **Refereed** (adversarial review by an agent of another model family: no clear defect; the fundamental-group proof re-derived step by step; the pencil census recomputed by an independent method, valuations along arcs, with no labels or blow-up recipe: 2,776 / 1,500 reproduced exactly, all orbifold degrees negative, the gcd-1 min-2 fibre confirmed). Inputs from the separate attack on low-genus curves are refereed there, not here, and are not load-bearing | index 2: refereed | [`squares/fibrations/REPORT.md`](squares/fibrations/REPORT.md), [`reviews/squares-fibrations/REVIEW.md`](reviews/squares-fibrations/REVIEW.md) |

Safe statements, with levels:

1. **Every smooth projective model of the one-axis odd division cover, and of any descent by inversion of an
   isogeny pullback of the twist-trivialised progression surface, is geometrically simply connected.** *Written
   proof, independently refereed.*
2. **Hence every fibration of these surfaces over a curve has a classical (gcd) orbifold base with trivial orbifold
   fundamental group:** base `P¹`, at most two multiple fibres, coprime multiplicities, never hyperbolic or
   Euclidean. **No non-trivial connected étale covers.** *Written deduction, independently refereed.* The
   CTSSD / Chevalley–Weil–Faltings finiteness-in-fibres argument is therefore unavailable on these surfaces.
3. **The sign quotients of the nine-root surface have finite fundamental group and no hyperbolic or Euclidean
   classical base.** *Written proof, independently refereed.*
4. **For natural line pencils and four-crossing conic pencils, on the nine-root surface and every sign quotient,
   the orbifold canonical degree is negative for both gcd and minimum multiplicities.** *Written proof,
   independently refereed; exact computation reproduced independently* (all pencils on the nine-root surface, 400
   random quotients).
5. **On the nine-root surface, exactly 1,500 of the 2,776 four-point conic pencils have a classical double fibre,
   one each.** A sign quotient has a fibre with minimum multiplicity two and gcd one. *Exact computation, reproduced
   by an independent method.*
6. **On the division covers the half-point pencils have no multiple fibre, and the inherited plane pencils keep the
   multiplicities of the nine-root surface.** *Written proof, independently refereed (conclusions; the component
   counts were not checked).*
7. **Open:** hyperbolic minimum-multiplicity bases for other pencils (Campana), covers étale only on the physical
   chart, mixed-axis products, the `(2,3)` sector.
