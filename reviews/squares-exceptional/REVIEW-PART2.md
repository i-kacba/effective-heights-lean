# Referee report: `squares/exceptional/PART2.md`

**Verdict: no significant issues.** All four claims hold. They differ in how much has actually been
done:

| Claim | Status |
|---|---|
| (2) Geometry of the resolution | Proved and recomputed independently. It is slightly stronger than stated: the resolved cover is smooth, with no A1 points at all. |
| (3) Coordinate-pair orbit | Proved by an elementary argument. The explicit section is correct but is not what yields the bound. |
| (4) Degree bounds 80/40/20 and the plane filter | The degree bounds are proved; on 18 computed pairs the bound 40 is respected and is attained. The filter reproduces the two quartics. The complete classification is only a plan. |
| (1) The tower bound \(\log e<2^{2^{10Q}}\), \(Q=2^{65536}\) | A valid proof that *some* explicit bound exists. Every step uses a named effective theorem, and the anomalous support curves are excluded by hypothesis. The numerical bookkeeping is sketched, with enormous slack, and is only spot-checked here. |

Scope: `PART2.md` (md5 `b8c97779…`), `geometry_orbits.py` (`c6ef6e8f…`) and `plane_search.py`
(`9f469583…`), all unchanged during this review. Several files appeared in the same folder while I
worked: `boundary_sections.*`, `cubic_*`, `run_cubics.sh`, `wronskian.py`. I did **not** review them.

## 1. Claim (2): resolution, invariants, sections, orbits

**Recomputed independently** (`check_part2.py`, standard library). Inertia vectors come from the
radicands, \(\chi\) from Noether's formula rather than from eigensheaves, and orbits from an explicit
group action.

**Arrangement.**

- The 11 lines have 21 crossings: 13 double, 2 triple and 6 quadruple points, and the quadruple
  points are exactly the six pencil centres.
- All 11 inertia vectors are distinct and non-zero.
- Every exceptional inertia vector (the sum over the lines through the point) is non-zero, so all 21
  exceptional lines are branched.

**Smoothness (sharper than stated).** On the blow-up \(S\) the branch divisor has 32 smooth rational
components. Strict transforms are pairwise disjoint, exceptional lines are pairwise disjoint, and
there are 56 crossings between them. **At none of the 56 crossings do the two inertia vectors
coincide**, so the local \((\mathbf Z/2)^6\)-cover is smooth everywhere. Hence \(W'\) is smooth and
\(Y=W'\). The text's "A1 points, resolved crepantly" is correct but vacuous. The mark maps are
morphisms: the pencils become morphisms on \(S\), and \(W'\) is normal over the double cover
\(E\to\mathbf P^1\).

**Canonical class and \(\chi\).** \(K_Y=\pi^*\bigl(\tfrac52H+\sum_p(1-\tfrac{m_p}2+\tfrac{\varepsilon_p}2)E_p\bigr)\),
which equals \(\pi^*\bigl(\tfrac52H-\tfrac12\sum_{\rm centres}E_p+\tfrac12\sum_{\rm double}E_p\bigr)\);
the coefficient is 0 at the triple points. Then:

- \(K_Y^2=64\bigl(\tfrac{25}4-\tfrac64-\tfrac{13}4\bigr)=96\);
- \(e(S)=24\), and stratifying the branch locus gives \(e(Y)=64\cdot16+32\cdot(-48)+16\cdot56=384\);
- Noether's formula gives \(\chi(\mathcal O_Y)=(96+384)/12=\mathbf{40}\), equal to my own
  eigensheaf sum and to the author's script.

**Intersection numbers.**

- \(2M_k\sim\pi^*(H-E_{c_k})\), so \(K_Y\cdot M_k=64\), \(M_k\cdot M_l=16(1-\delta_{kl})\) and
  \(M^2=480\). This is consistent with Part 1.
- \(K_Y\cdot L_\Phi=64\|\Phi\|_F^2\). The off-diagonal classes of \(\Phi_j^*(O)\) change sign under
  a deck sign (parallelogram law), and \(K_Y\) is deck-invariant.

**Sections of \(3D\).** These are exact on the stated boxes; \(L_\Phi\) is nef, so \(h^2(3D)=0\).

| Menu | Box | min \(\chi(3D)\) | min \((3D-K)\cdot L\) | max \(M\cdot3D\) |
|---|---|---|---|---|
| split, window \(u,v\in[10,23]\) | as in PART2 | \(40+1632/2=856\) | 3520 | 9600 |
| split, actual roundings | sharper | 2248 | 4928 | 9120 |
| Gaussian, \(s_i\in[169,361]\), exact corners | sharper | 2,486,728 | 2,152,384 | 163,200 |

PART2's Gaussian lower bounds (514,504 and 1,482,688) pair the minimal determinant with the maximal
trace. That is valid but not sharp.

**Orbits.** The 8-element plane group (swap; \(t\mapsto-t\); \(z\mapsto-z\), each with a whole-axis
CM phase that leaves \(L_\Phi\) unchanged), together with the deck signs and the row signs, acts on
the menu and preserves sections and heights. Counted by brute-force orbit enumeration:

- 561 orbits on the 338-row window;
- **465** orbits on the 314 reachable rows.

The intermediate counts (169, 92, 33, 30) agree with the author's script.

## 2. Claim (3): the coordinate-pair orbit

**The section** (verified symbolically for all nine row/column pairs \((i,j)\)). Here
\(L_\Phi\sim16(M_x+M_y)\), because the sum of the 4-torsion points is \(O\). So
\(2D\sim\pi^*(26H-15E_p-15E_q+\sum_{\text{other centres}}E)\). Take \(15\tilde L_{ij}+11\tilde t\);
it needs only non-negative exceptional corrections:

- \(+11E_q\);
- \(+12\) at the other two column centres;
- \(+1\) at the other row centres;
- \(+11\) at \([1:0:0]\);
- \(+15\) at the other crossings on \(L_{ij}\).

The support lies over the boundary, and no physical board meets it.

**The bound** does not use the section. It is a direct comparison:

- \([m:a:b]=[xy-ij:x+j:y+i]\); I checked this identity exactly on examples.
- \(\log m\le h(x)+h(y)+\log2\).
- \(h(X)\le2\widehat h\) when \(v_2(X)<0\). This holds here: \(m\) is odd and \(8\mid a,b\).
- \(h(X_k)\le\log2m\), and \(\widehat h\le h/2+\frac13\log2\).
- Rounding gives \(16(\widehat h_x+\widehat h_y)\le\frac34h_M\).

Combining these gives \(\frac{23}{32}\log m\le\frac{47}{32}\log2\), so
\(\log e\le\frac{47}{46}\log2\) and \(e\le2\), which is impossible for a board. The arithmetic is
checked exactly.

**Inputs and scope.** The two height inequalities come from the companion squares report §3 (written;
its referee is another agent). Numerically they are consistent: on 708 rational points with
\(v_2(X)<0\), \(0<\xi\le0.173<\log2/3\) (`check_part2_heights.gp`). The bound closes exactly 3 of the
465 orbits: the endpoint/centre combinations of the rows \(\pm4e\).

## 3. Claim (4): anomalous curves

**Degree bounds: proved.**

- **General pair: 80.** The global sign change preserves the wedge and acts freely on the étale
  chart. So components come in pairs, or \([C:B]\) is even, and \(\deg B\le160/2=80\).
- **Disjoint supports: 40.** The two block signs give a free group of order 4 preserving
  \(\operatorname{div}\omega\).
- **Four-coordinate support: 20.** The two unused signs and the support sign give a group of order 8.

**Exact check of the bound 40** (`check_part2_norms.py`). For disjoint triples, the relative-sign
norm is the norm over the remaining 16 sheets, so its non-boundary part must have degree \(\le40\)
counted with multiplicity. On 18 pairs (the 16 unit pairs, \((1,4,5)/(2,3,5)\) and
\((1,2,2)/(2,1,1)\)) the non-boundary degree is 40, 38, 32 or 36. **The bound is attained**, for
example by \(36+4\) for the \(J_0\) pair.

**Plane coefficient bound.** \(2^{160}(90M_0^2)^{32}27^{64}\approx2^{2291}<2^{2300}\): correct
arithmetic, using Mahler measure \(\ge1\) for Gaussian integral factors.

**Chart count.** \(16{,}575=5\cdot\sum_{d=3}^{80}(d+1)\). The reduction to these elimination
systems is plausible as described: complex relation planes give the same restricted relation spaces,
and finiteness of the projection follows from Rémond. It is a **plan**; nothing was run.

**`plane_search.py`, re-run.**

- On \(J_0\): blocks \((0,1,2),(3,4,5)\), relation rows \((1,1,1,0,0,0)\) and \((0,0,0,1,1,1)\);
  the curve meets the positive chamber.
- On \(J_1\): rows \((1,-i,1)\) and its column analogue (a unit multiple of \((i,1,i)\)); the curve
  misses the chamber.
- `--orbit-count` prints the Burnside histogram. The formula is right, but I did not
  independently recompute the histogram.
- `--slice 3 0 1` prints nothing, as expected.

## 4. Claim (1): the tower-type bound

**Is it a valid proof of some explicit bound? Yes, at sketch level.** The chain is complete, and
every step uses a named effective input:

1. **A section of \(3D\) for every menu matrix.** Explicit Riemann–Roch, from \(\chi=40\) (§1 above).
2. **Representing \(s^k a_\nu\) by degree-\(k\) forms.** \(H^1(\mathcal I_{G_0}(k))=0\) for
   \(k\ge\operatorname{reg}\). The regularity is bounded by:
   - Dubé's Gröbner degree bound, applied twice;
   - \(\operatorname{reg}I\le\operatorname{reg}\operatorname{in}(I)\);
   - the Taylor-resolution bound for monomial ideals.

   This step is sound, because the elimination ideal is the prime cone ideal: the parameter ring is
   a domain.
3. **A small-height solution of the linear system.** Cramer/Hadamard, with existence from step 2.
   Some kernel basis vector has \(q_0\not\equiv0\) on \(W'\).
4. **The height inequality away from the support of the section.** Part 1's argument; the \(A\)-terms
   cancel exactly.
5. **Degree and height of the support curves.**
   - Arithmetic Bézout on \(G\cap\{q_0\cdot(\text{mark coordinate})^k=0\}\). The intersection is
     proper because \(q_0\not\equiv0\).
   - Heights of \(G\) and of its projections via essential minima and Zhang's inequalities. A
     coordinate projection does not increase the sup-norm height.
6. **Non-anomalous support curves.** Viada's Theorem 6.1 on a transverse projection to \(E^5\)
   (checked in my Part 1 review).

The final comparison \(\log_2\log_2B\approx8Q+65559<10Q\) is correct.

**Spot-checked.**

- monomial counts and the \(<2^{100}\) coordinates;
- \(192=6\cdot32\) additions, using \(|\Re|,|\Im|\le16\) for the rounded \(16U\);
- the degree-doubling estimate \(<2^{8000}\);
- the final exponent.

**Not derived in the text.** The following are asserted, all with very large slack:

- the \(h_2\) bounds for hypersurface components (\(\le Q^4\)) and for \(G\)
  (\(Q^{2Q}\), \(Q^{3Q}\)), including Zhang's additive constants;
- "Viada's constants at \(N=5\) are \(<Q^2\)". This is true by an enormous margin: their logarithms
  are polynomial in \(N=5\), while \(\log_2Q^2=2^{17}\).

I found nothing that could plausibly exceed the stated margins. The bound should still be labelled
"written proof, constants sketched", not "certified".

**Are the anomalous support curves excluded? Yes, by hypothesis.** The statement assumes that the
point lies in \(T_6^{\rm oa,[2]}\). That set omits every curve in a coset of codimension \(\ge2\),
hence every anomalous support component. Two cases remain:

- Points on non-anomalous support components, including curves in a codimension-one coset, are
  handled by Viada.
- Points off the supports are handled by the section.

The excluded set is the full anomalous locus: finite and well defined, but **not explicitly known**.
A version with an explicit exceptional set ("the anomalous components of the supports") is available
in principle and is not computed.

**Scope correction (accepted).** The split menu covers only the sector \((2,2)\). Coincident step
classes with joint rank 4 but no \((2,2)\) need the Gaussian menu, which the bound uses.

## 5. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None that affect a claim.

**(c) Weak concerns.**

1. **Status of claim (1).** Label the tower bound as a written proof with sketched constants, not as
   a "proved worst-case upper bound". The structure is sound; the bookkeeping in §3.1–3.3 is asserted
   rather than derived.
2. **Wording of claim (3).** The bound \(\frac{47}{46}\log2\) comes from direct comparison, not from
   the section. Say so, and name the companion-report height inputs it uses.
3. **Wording of claim (2).** State that \(W'\) is smooth: no crossing has equal inertia vectors.

**(d) Optional remarks.**

1. The sharper exact values of \(\chi(3D)\) are given in the table in §1 of this report.
2. The bound 40 is sharp on the unit pairs. So the 40-degree box is the right size for disjoint
   triples.

## 6. Verdicts and safe statements

| Claim | Verdict | Level |
|---|---|---|
| (1) \(\log e<2^{2^{10Q}}\) off the anomalous locus, joint rank \(\le4\) | Valid proof of an explicit bound; constants sketched | Written; refereed at sketch level |
| (2) Geometry, \(\chi=40\), \(K\cdot M_i=64\), sections of \(3D\), orbit counts 561/465 | Correct; \(W'\) is in fact smooth | Proved and computed; recomputed independently |
| (3) Coordinate-pair orbit: \(\log e\le\frac{47}{46}\log2\), orbit excluded | Correct | Proved, given the companion height bounds |
| (4) Degree bounds 80/40/20, coefficient box, filter reproduces \(J_0,J_1\); 16,575 systems | Bounds correct; filter works; classification not run | Proved / computed / plan |

**Safe statements.**

> **(P1)** Blow up the 21 crossings of the 11 branch lines. The normal \((\mathbf Z/2)^6\)-cover \(Y\)
> of the resulting surface is smooth, and the six mark maps are morphisms. It has
> \(K_Y^2=96\), \(e(Y)=384\), \(\chi(\mathcal O_Y)=40\), \(K_Y\cdot M_k=64\) and
> \(K_Y\cdot L_\Phi=64\|\Phi\|_F^2\). For every matrix of the split menu (\(\ell=1\)) and of the
> Gaussian menu (\(\ell=7\)), \(3(L_\Phi-\ell M)\) has a non-zero section, and its divisor has
> \(M\)-degree \(\le9600\), respectively \(\le163{,}200\). Up to symmetry the split menu has 465
> reachable orbits.

> **(P2)** If both axis relations of a primitive board round to single-coordinate rows \(\pm4e\),
> then \(\log e\le\frac{47}{46}\log2\). So no board lies in these 3 orbits. This uses the companion
> report's bounds \(\frac12h(X)\le\widehat h\le\frac12h(X)+\frac13\log2\) for \(v_2(X)<0\).

> **(P3)** Every anomalous curve meeting the chart has a plane image of degree \(\le80\), or
> \(\le40\) if it carries two relations on disjoint supports. Its equation can be chosen with
> Gaussian coefficients of modulus \(<2^{2300}\). **No complete list is known**; \(J_0\) and \(J_1\)
> are the only curves found.

> **(P4)** (Written proof, constants sketched.) Let \(Q=2^{65536}\). Every primitive board whose
> six-mark point lies in \(T_6^{\rm oa,[2]}\) and has joint Gaussian rank \(\le4\) satisfies
> \(\log e<2^{2^{10Q}}\). The exceptional set is the finite but unclassified anomalous locus.

## Reproduction

```sh
nice -n 19 python3 -I check_part2.py > check_part2.out                  # standard library
nice -n 19 python3 check_part2_norms.py > check_part2_norms.out         # passagemath (Singular)
nice -n 19 gp -q check_part2_heights.gp > check_part2_heights.out       # PARI/GP >= 2.15 (ellrank)
nice -n 19 python3 -I ../../squares/exceptional/geometry_orbits.py > author2_geometry_orbits.out
# plane_search.py needs SymPy >= 1.9 (QQ_I); output collected in author2_plane_search.out
```

| File | Content |
|---|---|
| `check_part2.py` / `.out` | Crossings, inertia, smoothness, \(e\), \(K^2\), \(\chi\) (Noether and eigensheaves), intersection numbers, Riemann–Roch tables, orbit counts, the explicit divisor and the \(\frac{47}{46}\) arithmetic, chart count, final exponent |
| `check_part2_norms.py` / `.out` | Non-boundary degrees of exact critical norms against the bound 40 |
| `check_part2_heights.gp` / `.out` | Numerical sanity check of the height bounds used in (P2) |
| `author2_*.out` | Re-runs of the author's two scripts |
