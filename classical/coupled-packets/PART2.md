# Coupled packets II

The no-exact-opposites input and the extended exclusions are in [Part III](PART3.md).

**Outcomes after the referee's repair.** The exact computation excludes positive distinct rational rank-two squares with torsion-free marked group for \(\Delta\le5\) and local primitive words of sup-norm at most two, and for \(\Delta\le3\) with arbitrary local words. At \(\Delta=1\) the exclusion also holds with torsion. The enumeration was repaired and rerun after the referee showed that the original sign screen dropped admissible boards. The three exclusions use the two earlier-attack inputs named below, the packet identity classification and additive-axis collision lemma, Fermat at exponent three, Olson's torsion classification, and PARI's two-descent rank upper bounds for the 12 explicit twist classes in the Cayley replay, including \(y^2=x^3-48\). The doubling and two-chord obstructions apply without a coefficient bound. The favourable sector \(h/\mu<97\) remains unresolved. [Part II referee](../../reviews/coupled-packets/REVIEW-PART2.md) · [Twist replay](uniform_cayley.py)

**Proof status and earlier inputs.** The referee independently checked the Cayley certificates and the corrected enumerations against the available independent checks. The \(\Delta\le5\) exclusion at word bound two is a computer-assisted theorem conditional on the named inputs, including the earlier cube attack's six-shape theorem and positive scalene rank-one classification. Part I names these inputs as well. Its replay distinguishes 452 preliminary orbits from 228 after counting opposite pairs per cell and checks doubling symbolically. Its geometric finiteness prescription has its own two geometric inputs. [Part I](REPORT.md) · [Part I referee](../../reviews/coupled-packets/REVIEW.md) · [Packet classification](../packet-rank2/REPORT.md) · [Prior review](../../reviews/prior-cubes/REVIEW.md)

## 1. Signed Cayley relations

**Written proof.** Write \(B=16D\ne0\), \(K^2=B\), and \(w(P)=(y(P)+K)/(y(P)-K)\) on \(E_B:y^2=x^3+B\). The nine physical marks have \(x>0\), \(w\ne0,1,\infty\), and \(w(-P)=w(P)^{-1}\). If \(B\) is nonsquare, conjugation in \(\mathbb Q(K)\) inverts \(w\). The trace identity for any finite nontorsion rational point is
\[
w+w^{-1}=2+\frac{4B}{x^3}.
\]
It determines the rational sixth-power class of \(B\) provided \(w\ne-1\). Indeed, two points with the same trace have the same nonzero \(y^2/x^3\). Their abscissa ratio is a rational square and their ordinates differ by a signed rational cube factor. The excluded value \(w=-1\) gives \(y=0\). The six packet equations are \(\prod w(P)=1\) along the rows and columns in packet order. [Dictionary checked by the Part I referee](../../reviews/coupled-packets/REVIEW.md#11-the-dictionary-behind-every-cut-check_dictionarypy)

Choose a basis \(U,V\) of the free marked lattice and write \(P_i=[v_{i1}]U+[v_{i2}]V\) in the torsion-free case. Take one representative of each pair of labels \(\{v,-v\}\). Form a six-row matrix \(M\) whose entry is the signed count of the corresponding label in that packet. The readings of these representatives belong to the multiplicative group cut out by the rows of \(M\). Its character group is \(\mathbb Z^s/\operatorname{row}_{\mathbb Z}M\), where \(s\) counts the unoriented labels. The Smith normal form of \(M\) gives both its free characters and the possible root-of-unity factors. In particular:

- A character killed over \(\mathbb Q\) evaluates to a root of unity. Over \(\mathbb Q(K)\) its order divides \(1,2,3,4,\) or \(6\). The possible traces of nontrivial readings other than \(-1\) are \(-1,0,1\). The corresponding twists have rational rank at most one by the exact descent bounds in the replay below.
- If the reading characters of \(P\) and \(2P\) are proportional in the free quotient and have nonzero free part, after Smith normalization write \(w(P)=\epsilon q^m,\ w(2P)=\eta q^n\) with \(m>0\), roots of unity \(\epsilon,\eta\), and \(q\in\mathbb Q(K)^\times\). For nonsquare \(B\) all these values can be taken norm one. The quotient can have dimension larger than one. Only the two chosen characters must lie in one rational direction.
- A different sufficient condition is an integer row-lattice relation supported on several multiples of a common rational point. This condition also produces just one variable and applies when the individual readings span more than one torus parameter.

**Why Part I had one equation (exact computation with script).** For its six orbits the nonzero invariant factors of \(M\) are five ones. The primitive cocharacter has absolute entries \(1,2,3,4,5,7\) in every case. In each, a signed label and its double have exponents \(7,-3\) after inversion of the common parameter if needed. For example, take the following packet array in basis \(U,V\):
\[
(2V,U,U-V;\ V,-U-V,-U;\ U-2V,-2V,U-V).
\]
Set \(q=w(U-V)\). The rows and columns give \(w(U)=q^2,\ w(2V)=q^{-3},\ w(U+V)=q^5,\ w(V)=q^7,\ w(U-2V)=q^{-4}\). Thus the signed multiplicative equations, together with the location of the doubling pair in the free lattice, determine the exponents. A rank-two basis by itself supplies two **elliptic** variables. The six incidence equations in the monomial calculation govern **multiplicative** variables.

Doubling on \(y^2=x^3+1\) sends \(u=y\) to \(u_2=(u^4+18u^2-27)/(8u^3)\). With \(u=(w+1)/(w-1)\) this gives
\[
 F_2(w)=\frac{(2w-1)^3}{w(2-w)^3}.
\]
The parameter \(q\in\mathbb Q(K)\) must therefore satisfy \((2q^7-1)^3=q^4(2-q^7)^3\). The integer residual after dividing by \(q-1\) is monic of degree 24, with reduction \((q^{25}-1)/(q-1)=\Phi_5(q)\Phi_{25}(q)\) in \(\mathbb F_2[q]\). Its gcd with \(q^4-q\) is 1. More generally, for unshifted powers and \(N=m+n>0\) the polynomial \((2q^m-1)^3-q^N(2-q^m)^3\) is monic, anti-reciprocal of degree \(3m+N\), and after removing \(q-1\) its reduction is the geometric sum of length \(4m+n\). If \(\gcd(4m+n,6)=1\) this gives a uniform degree-two exclusion. With \([a]_+=\max(a,0)\), the phased polynomial is
\[
 q^{[-N]_+}(2\epsilon q^m-1)^3
 -\epsilon\eta\,q^{[N]_+}(2-\epsilon q^m)^3 .
\]
It is nonzero and has degree at most \(3m+|N|\), with coefficients in the root-of-unity field of the phases. [Six Smith and finite-field certificates](cayley_sieve.py)

### 1.1 Equations for a prescribed configuration

**Written proof.** Since \(w\) generates the invariant field for \((x,y)\mapsto(\zeta_3x,y)\), there is a rational map \(F_n\in\mathbb Q(w)\) with \(w([n]P)=F_n(w(P))\). It has degree \(n^2\) by commutation with \([n]\) and the degree-three quotient. Coefficients are obtained by the group law on \(y^2=x^3+1\). For example, using \(u=y\), \(f_n=x([n]P)/x(P)\), \(g_n=y([n]P)\) and \(s=(g_n-g_m)/(f_n-f_m)\) gives \(f_{m+n}=s^2/(u^2-1)-f_m-f_n\) and \(g_{m+n}=s(f_m-f_{m+n})-g_m\) for distinct indices with \(f_m\ne f_n\). Start with duplication, then add \(P\).

Suppose a nonzero row-lattice character \((k_j)\) has support on the labels \(n_j v\) for distinct positive \(n_j\). With \(q=w([v_1]U+[v_2]V)\), the numerator of \(\prod_j F_{n_j}(q)^{k_j}-1\) is a necessary polynomial of degree at most \(\sum_j |k_j| n_j^2\). It is nonzero. For the greatest \(n_j\) with nonzero coefficient, there is a lift of the order-three zero of \(w\) under \([n_j]\) of exact order \(3n_j\). At that lift all shorter maps are finite and nonzero. A character in the saturated row lattice can be used after multiplying its exponents by its order in the Smith torsion. This gives a finite exact test whenever a polynomial of this type has only degenerate factors of degree at most two. The implemented test takes \(n_j\le3\). The degree-two root-of-unity factors are degenerate for rank two by the trace argument above. [Multiple-map certificates](multiples_cayley.py)

For arbitrary labels, an alternative explicit prescription gives a polynomial on the **isolated** geometric solutions. Normalize to \(E:y^2=x^3+16\) over the sextic twist extension, define \(\phi_i:E^2\to E\) by the two integer coefficients of mark \(i\), and impose the six packet equations on the graph of the \(\phi_i\), with Cayley denominators and the open-chart expressions inverted. The group-law graphs or division polynomials and these equations have rational coefficients. Let \(Z_0\) be the reduced union of zero-dimensional components of this open scheme. For any chosen reading \(w_i\) take the monic squarefree generator in \(\mathbb Q[q]\) of the elimination ideal of \(Z_0\) and \(q=w_i\). Equivalently, take the squarefree part of the characteristic polynomial of multiplication by \(w_i\) on its finite coordinate algebra. Empty schemes give \(1\). A basis change acts by an automorphism of \(E^2\) and leaves this polynomial unchanged. Grid symmetries permute the choice of reading. Every rational square represented by an isolated point has a root in \(\mathbb Q(\sqrt D)\). Pulling the sections \(y\pm4\) of \(3[O]\) back gives the common divisor class \(L=\sum_i 3\phi_i^*[O]\). For two independent rows the intersections of the pulled-back point divisors have degree \(\det(v_i,v_j)^2\); a dependent pair has zero intersection. Thus
\[
\deg P_{\rm config}\ \le\ L^2=18\sum_{i<j}\det(v_i,v_j)^2\ \le\ 648\Delta^2 .
\]
For the bound, extend the packet sections to the common class using products of their denominators. Remove fixed curves, then intersect two general remaining sections. The moving class is nef since no curve is fixed. Its square is at most \(L^2\) by nefness of both classes and effectiveness of the removed divisor. Each isolated solution contributes at least one intersection point.

On a positive-dimensional component on which a chosen \(w_i\) moves, elimination in that \(w_i\) gives the zero ideal. For such a component the prescription is a curve problem on the original root chart. The six original cases and the multiple-supported character criterion supply nonzero polynomials by additional conditions. In a prescribed torsion configuration use \(E:y^2=x^3+1\) and translate the \(\phi_i\) by the specified normalized torsion. For a rational \(T\) of order two or three choose the sextic root in the isomorphism so that normalized \(T\) is respectively \((-1,0)\) or \((0,1)\). The degree calculation uses numerical divisor classes and is unchanged by translation. [Part I, geometry and the genus restriction from earlier work](REPORT.md#6-effective-scope)

### 1.2 Uniform doubling obstruction

**Written proof with an exact finite twist check.** Suppose \(P\) and \(2P\) both have positive abscissa and are rational nontorsion marks. If their readings are powers of one value up to phase as above, the twist has rank at most one, or the two readings are impossible. In particular this rules out the configuration in rank two.

Put \(R(w)=(2w-1)/(2-w)\), so \(R(w)^3=ww_2\). If \(B>0\), the two readings are positive, and by replacing both points with their negatives one can take \(q>1,\ w=q^m>1\). Positivity of \(w_2\) gives \(1<w<2\). The identity
\[
 2w-1-w^3(2-w)=(w-1)^3(w+1)
\]
then gives \(F_2(w)>w^8\), hence \(n>8m\). At an odd prime with nonzero valuation of \(q\), \(R(w)\) would be a unit and give \(m+n=0\). At a place above 2 with positive valuation of \(q\), \(F_2(w)\) has negative valuation, contradicting \(n>0\). A negative valuation is handled by inverting both readings. Thus \(q\) is a unit. A positive real quadratic norm-one unit \(q>1\) has integer trace at least 3 and \(q\ge(3+\sqrt5)/2>2\). A positive rational unit at every prime is 1.

Let \(B<0\). A unit \(q\) everywhere is a root of unity. If \(m+n=0\), \(R(w)\) is a root of unity. For \(a=R(w)+R(w)^{-1}\), the trace of \(w\) is \((5a+8)/(2a+5)\). The new traces apart from those covered by the root-of-unity readings are \(8/5,13/7\), giving the twists \(-100,-21168\). If \(m+n\ne0\), only 2 can support \(q\). The norm-one condition forces 2 to split if \(q\) is a nonunit, so the two phases are signs. Invert both readings if necessary and let the positive valuation of \(q\) at one of the split places be \(v\).

- If \(mv>1\), \(\nu_2(R(w))=-1\) implies \((m+n)v=-3\). Thus \(v=1\) or \(3\). With \(r=R(w)^{-1}\) one has \(w=\pm r^{mv}\). The norm-one \(r\) has valuations \(1,-1\) over 2, and is a unit elsewhere. Consequently \(r+r^{-1}=A/2\) with \(A\in\{-3,-1,1,3\}\). Since \(w=(r+2)/(2r+1)\), its positive valuation is \(k=1+\nu_2(5+A)\). For this identity use \((r+2)(r^{-1}+2)=5+A\).
- If \(mv=1\), take \(r=w\) and again its trace is \(A/2\). The denominator \(2-r\) has valuation \(k=1+\nu_2(5-A)\) by the corresponding norm identity. The equation for \(R\) gives \(R(r)=\pm r^{-k}\).

The two cases reduce, respectively, to testing \(\pm r^k(2r+1)-(r+2)\) and \(\pm r^k(2r-1)+(r-2)\) modulo \(2r^2-Ar+2\). Exactly eight remainders vanish. Their traces are
\[
 -3/2,-1/2,1/2,3/2,\ 1/4,11/8,7/4,31/16.
\]
The two traces \(3/2,31/16\) give the same twist \(-343\). The upper entries in PARI's two-descent rank bounds are at most one for every twist in the calculation. The polynomial and valuation steps give a finite reduction, and the rank assertions use PARI rather than a Lean proof. [Exact remainders and descent bounds](uniform_cayley.py) · [PARI ellrank](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank)

### 1.3 Two chords

**Written proof, discriminants independently replayed by symbolic arithmetic.** Suppose two distinct unordered pairs of real nontorsion points have the same sum \(S\ne O\), with \(S\) nontorsion, and for each pair \((P,Q)\) one has \(w(P)w(Q)=w(S)^{-2}\). For a nonhorizontal chord \(y=mx+b\), evaluating the monic intersection cubic at \(x=(\pm K-b)/m\) gives the product of the three readings as \(((b+K)/(b-K))^3\). This formula also holds for a horizontal chord when defined. The third point is \(-S\). A vertical chord gives \(S=O\).

If \(B>0\), equality of cubes of real numbers forces \(b=y(-S)\); the slope vanishes unless \(x(-S)=0\), which is torsion. A horizontal chord has only one real point, counting distinct points, because the real cube map is injective. For \(B<0\) put \(v=\sqrt3\,y(-S)/\sqrt{-B}\), and scale the intercept by the same factor. The two alternatives to a horizontal chord are \(b_\sigma=(v-3\sigma)/(1+\sigma v)\) for \(\sigma=\pm1\), from the two nontrivial cube roots of unity. A vanishing denominator gives the vertical intercept at infinity. With \(t=v-b_\sigma\), the discriminant of the remaining quadratic, times a positive factor, equals
\[
 t^4+2(v^2+3)t^2-3(v^2+3)^2+8(v^2+3)t b_\sigma
 =-\frac{4(v^2+3)^2(v+3\sigma)(3v+\sigma)}{(v+\sigma)^4}.
\]
The nonnegative ranges for the two signs are disjoint. Each admissible chord gives one unordered real pair including multiplicities. This proves the obstruction independently of \(\Delta\). [Discriminant check and incidence witness](uniform_cayley.py)

## 2. Bounded exact computation

**Written chart proof.** For a rank-two marked group let \(\Delta=\max_{i<j}|\det(v_i,v_j)|\) in the lattice **generated by the marks**. Select an ordered pair attaining \(\Delta=d\). Represent a vector \(v\) by its two Cramer numerators relative to the pair, so the pivots are \((d,0),(0,d)\). The containing integral chart lattice has index \(d\) and contains \(d\mathbb Z^2\). Enumerate Hermite charts \(\langle(h,0),(b,d/h)\rangle\), \(h\mid d,\ 0\le b<h\). Choose the pivots either in a common packet or in different rows and columns. These are all possibilities under row and column relabeling and transposition. Require the nine chart columns to generate their chart lattice by taking the gcd of their 36 determinants. Require nonzero columns and bound their coordinates by \(d\) and chart determinants by \(d^2\). Canonicalize over all maximal pivots and grid symmetries. This gives GL\(_2(\mathbb Z)\) orbits in the generated lattice, including cases with no unimodular pair of actual marks.

The search tests rank-two packet words as soon as a packet is complete. These are the signed three minors divided by their gcd. It uses Part I's short identity families, including conflicts between their two signs of \(D\) and opposite-parity restrictions for the two special branches. A rank-one packet must be non-scalene and have a repeated mark. An all-equal packet forces the rank-one twist \(-48\) and hence cannot occur. There are at most one exact repeat and two exact inverse pairs in the nine marks. The latter must lie on the two smallest additive axes. The real sign pattern forms a lower ideal of size at most three in the increasing additive grid, with at most one positive ordinate in each packet. A nonempty ideal is a prefix of the first row or first column. An ideal containing both neighboring slots to the first cell either has at least four cells or contains a pair in a common packet. Signs and the exact array symmetries can be tested using finite permutations. [Exact enumeration](bounded.cpp) · [Identity families](REPORT.md#4-repetition-and-an-exact-obstruction-at-coefficient-bound-one)

**Screen repair and independent checks.** For packet coordinates \((i,j)\), the additive coordinates are \((i+j,i-j)\bmod3\). For additive row and column orderings \(r,c\), use the inverse \((a,b)\mapsto(2(a+b),2(a-b))\bmod3\) at \((a,b)=(r_s,c_t)\) when listing the cell at ordered position \((s,t)\). The original screens also applied \(r,c\) to packet coordinates, wrongly rejecting 4,538 of the referee's 70,300 patterns. Both compiled screens now use the direct inverse, with the same additive ranks for signs and for the smallest-axis condition. Each is compared against an implementation that tries all 512 sign subsets and tests lower closure and the matching condition from their definitions. Its 70,300 inputs include up to two opposite pairs on distinct axis families, at most one equal pair, and at most one forced A or C packet. The comparison found zero mismatches in each screen. The referee's independent \(\Delta=5\), word-bound-two enumeration uses actual lattice frames, row-pair completion and determinant-matrix orbit keys. Its complete orbit set agrees with all 4,778 corrected Cramer orbits. [Screen comparison](check_sign_screen.py) · [Compiled screen driver](check_sign_screen.cpp) · [Independent enumeration](../../reviews/coupled-packets/part2_independent.py)

**Audit of the other searches.** The defect was confined to `bounded.cpp` and `torsion_small.cpp`.

- Part I's `short_boards.py` computes `add_pos` from the original packet cells and obtains additive ranks with `rows.index` and `cols.index`. Its packet relabeling is used only for orbit canonicalization. The rerun reproduces the same six survivors as the independent enumeration and excludes all six by the original Cayley certificates. [Part I search](short_boards.py) · [Part I referee](../../reviews/coupled-packets/REVIEW.md)
- The `lattice_sieve.py` label and cycle counts and the `parallel_components.py`, `parallel_position.py`, `pair_certificate.py`, `cross_certificate.py`, `triple_certificate.py` and `latin_tangents.py` case enumerations do not use the Part II sign screen. [Part I replay](REPORT.md#7-replay-and-lean-candidates)
- `real_log_screen.py`, `torsion_real.py` and `cayley_order.py` already use genuine additive-order templates. `local_screen.cpp` works with ordered packet reductions. `cayley_sieve.py`, `uniform_cayley.py` and `multiples_cayley.py` use signed packet incidence. [Real templates](real_log_screen.py) · [Part II replay](#5-replay-and-lean-candidates)
- In the packet report, `scan.gp` and `small_points.py` enumerate single primitive triples and `relations.py` enumerates relation words. `geometry.py`, `identities.py` and `height_floor.py` use polynomial or single-point data. None use grid permutations. [Packet-rank2 replay](../packet-rank2/REPORT.md#6-reproduction-and-lean-candidates)

**Written local necessity.** For inert \(p\ge5\), consider the model \(y^2=x^3+k\) with \(0\le e=\nu_p(k)\le5\). Adjoin a suitable sixth root of \(p^e\) and scale to good reduction. If \(e=0\) the two unit twists have cyclic rational reduction of order \(p+1\). The cube map permutes \(\mathbb F_p\) and exactly one nonzero order-two point is rational; these facts give the count and cyclicity. For \(e\ne0\) the inertia scalar has order \(6/\gcd(6,e)\), so rational images are in \(O\), the order-two subgroup, or the flex subgroup. The nonzero small images lift to rational local torsion. For a flex the residue unit must be square and Hensel lifts \(y=\pm\sqrt{k}\). For order two, a cube root of the unit part lifts because \(p\equiv2\bmod3\).

For larger good-reduction images, apply the homogeneous packet equation \(Y_1Y_2 Z_3+Y_1Y_3 Z_2+Y_2Y_3 Z_1+kZ_1Z_2Z_3=0\) in ordinate coordinates, with \(O\) read as \(Y:Z=1:0\). For all images zero, divide formal logarithms by their smallest common depth. Their leading readings are \(\theta(v_i)\) for some nonzero linear functional \(\theta\) over \(\mathbb F_p\). Using the normalized formal parameters multiplies the rational parameters by one common scalar. The leading Cayley increment is a nonzero constant times the cube of the parameter. Hence each packet with all images zero forces \(\sum_i\theta(v_i)^3=0\). For order-two or flex images, first subtract the corresponding rational torsion lifts. In a packet with two nonzero order-two images, Cayley expansion at the order-two point is linear with the same leading coefficient for both. In a packet with one of each nonzero flex, Cayley leading terms are reciprocals of scaled cubes with the same scaling, and cubing is injective. In both cases the corresponding two \(\theta\)-values sum to zero. If the flex counts are two of one sign and one of the other, the single point has depth equal to the sum of the other two positive depths, so its leading reading is zero. This also applies at a good prime if the image lies in its flex subgroup. A good nonsquare order-three subgroup can have nonflex reduction, and is tested by the homogeneous equation, as are all larger images. These are necessary tests using the two images of a lattice basis, not a local existence theorem. [Exact local sieve](local_screen.cpp)

**Written real necessity.** Use the real elliptic logarithm modulo one with orientation making a small positive logarithm correspond to \(y>0\) near \(O\). For \(x>0\), its representative \(s\) on each side of zero has \(0<|s|<1/2\) if \(D<0\), or \(0<|s|<1/3\) if \(D>0\). The endpoint in the latter case is a flex and in the former case the real order-two point is at \(1/2\). On each sign interval \(y(s)\) decreases strictly, by the invariant differential. Along an additive axis \(y_i>y_j\) implies \(s_i<s_j\) for the same sign. For opposite signs within a packet, \(y_i+y_j<0\) gives \(s_i+s_j>0\) by applying monotonicity on the positive branch to \(P_i,-P_j\). With two real basis logarithms in \([-1/2,1/2]^2\), each lifted \(s_i\) is affine on an integer translate. Exact rational polygon clipping tests their finitely many possible translates. [Exact real sieve](real_log_screen.py)

A separate written test uses \(\log w\) when \(D>0\) and the principal \(\arg(w)/(2\pi)\) when \(D<0\). Each has the sign of \(y\) and is decreasing on each ordinate-sign interval. The signed packet sum is zero for \(D>0\). For \(D<0\) it is \(-1\) when all three ordinates are negative, and zero otherwise. In the latter case the positive argument exceeds each negative magnitude by the pairwise ordinate test, so the sum is in \((-1/2,1/2)\). These constraints give six affine linear equations on the same signed incidence matrix, with strict axis, sign and cross-sign inequalities. Rational Fourier–Motzkin elimination is exact. It rejected none of the real-log survivors through \(\Delta=7\) at word bound two, so the counts below exclude it from the main replay. [Cayley order check](cayley_order.py)

**Exact computation.** For sup-bound two, the local columns use \(5,11,17,23,29,41,47,53,59,71\) in that order. The first count is after the geometric and sign cuts. The Cayley stage applies the root-of-unity, exact equality, doubling, two-chord and multiple-map certificates.

| \(\Delta\) | Grid orbits | Pass local | Pass real | Unresolved after Cayley |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 6 | 0 | 0 | 0 |
| 4 | 48,247 | 283 | 1 | 0 |
| 5 | 4,778 | 19 | 1 | 0 |
| 6 | 200,720 | 6,753 | 95 | 71 |
| 7 | 36,884 | 965 | 13 | 11 |
| 8 | 2,519,329 | 89,234 | 2,400 | 2,110 |
| 9 | 109,893 | 10,583 | 358 | 333 |
| 10 | 1,965,508 | 65,434 | — | — |
| 11 | 182,414 | 4,607 | 148 | 143 |

At \(\Delta=4\) the local sieve discards 47,964 of 48,247 orbits. The 2 newly admitted orbits at \(\Delta=4\) and the 29 at \(\Delta=5\) all fail at \(p=5\). The corrected local stage adds 41 boards at \(\Delta=6\) and one at \(\Delta=8\). The real check excludes these additions. [Referee's per-range audit](../../reviews/coupled-packets/REVIEW-PART2.md#4-the-larger-ranges-question-4)

The \(\Delta=3\) sup-bound-two cases also have the degree-25 certificates in §1. At \(\Delta=4\), the real survivor is
\[
((-4,-2),(-2,-3),(-2,1);\ (0,-4),(-2,-3),(2,1);\ (4,0),(-4,2),(0,4))
\]
in Cramer coordinates. The characters of \((2,1),(4,2)\) have ratio \(1:-2\), using inversion for the second mark. At \(\Delta=5\), choose a basis \(U,V\) and put \(S_0=U+V\). The real survivor has array
\[
(4S_0,U+2V,U;\ V,-2U-3V,-4S_0;\ 2U+V,2S_0,-3U-2V).
\]
The two pairs \((2S_0+U,S_0+V)\), \((S_0+U,2S_0+V)\) sum to \(4S_0\) and have Cayley product \(w(4S_0)^{-2}\) by the packet equations. The script prints the witnesses for each tested slice. At \(\Delta=6\) these reject 10 by doubling, 11 by two chords, and 3 by a multiple-map test. At \(\Delta=7\) one fails doubling and one fails two chords. At \(\Delta=8\) these methods exclude respectively 239, 45, and 6. At \(\Delta=9\) they exclude 2, 1, and 22 in the same order. At \(\Delta=11\), three fail two chords and two fail a multiple-map test.

**Full word bound at \(\Delta=3\) (exact computation).** Sup-bound three includes every primitive word because the three unnormalized minor entries are bounded by \(\Delta\). The 88,830 geometry-screened orbits give 276 and 60 after the first two primes, 60 after the remaining primes, and two after the real test. All 15 restored orbits fail at \(p=5\). One surviving signed incidence character forces \(w(P)w(2P)=w(3P)^3\), and the other forces \(w(2P)^2=w(3P)\), allowing \(P\) to be an unmarked combination of the basis. In the first numerator the factors of degrees \(1,1,2,8,18\) occur once, and the factors of degree at most two are \(q-1,q+1,q^2-q+1\). In the second the degrees are \(1,16\), with the linear factor \(q-1\). These exclude both candidates by the trace identity. The normalizations and exponents can be reproduced without floating-point ranks. [Per-orbit certificates](multiples_cayley.py)

**Cost (measured and extrapolated).** At word bound two the corrected geometry pass took about 533 seconds for \(\Delta=8\), 16 seconds for 9, 223 seconds for 10, and 19 seconds for 11, before local and real tests. At word bound three, \(\Delta=3\) took about 59 seconds. Scaling the corrected \(\Delta=8\) benchmark as \(d^4\) or \(d^5\) would give about 237 days or 9.1 years respectively for the single \(d=112\) slice at word bound two. The measurements have substantial dependence on both divisors of \(d\) and concurrent load. With unrestricted words, the reviewed rank-two chart ceiling \(4\binom92 3^{14} B_2^9\) has 28 decimal digits at \(B_2=112\). The Part I referee's different data count only nine distinct unoriented labels, already giving 16 frame-counted sets at \(\Delta=4\) and 25,329,736 at \(\Delta=14\). The corresponding extrapolation through 112 is order \(10^{15}\)–\(10^{16}\) label sets and \(10^{19}\)–\(10^{22}\) boards. Its \(\Delta=4\) example has a four-dimensional product-one torus, even at word bound two. In Cramer coordinates, choose pivots \((2,2),(0,2)\) in the referee's displayed basis. The chart board is \(((0,2),(0,4),(2,-2);(2,4),(4,0),(2,0);(4,4),(4,2),(2,2))\). It fails the new local test already at \(p=5\), in the exact replay. The newer methods cut the actual small-word orbits by the amounts in the table. They supply no upper bound for the fraction of unrestricted orbits surviving through 112.

The corrected geometry and local stages were run through \(\Delta=11\). The real and algebraic stages cover \(\Delta\le9\) and 11, as in the original range. Larger jobs can be split by \(d\), Hermite chart and pivot type, with compatible packet triples and quotient-row bitsets tested during assembly. Deduplication by orbit and exact algebraic tests are still needed after the local screens. The full range requires a new argument. [Reviewed chart ceiling](../../reviews/programme-b/REVIEW.md#4-coefficient-bounds-and-counts-claim-4) · [Referee's nine-label count and four-dimensional example](../../reviews/coupled-packets/REVIEW.md#16-section-6-size-of-the-remaining-search-count_growthpy-find_delta4py)

## 3. Torsion

**Classification (written reduction, standard torsion classification).** On a positive-rank rational Mordell curve the rational torsion is \(0,C_2\), or \(C_3\). Compare L. D. Olson, *Points of finite order on elliptic curves with complex multiplication*, Manuscripta Math. **14** (1974), 195–205. Here the good inert reductions have order \(p+1\) and give exponent dividing six by varying \(p\) in progressions outside the bad primes. There is at most one nonzero rational order-two point, at \(x^3=-B\). The order-three division polynomial is \(3x(x^3+4B)\). Outside the flexes \(x=0\), rational order three implies \(x^3=-4B,\ y^2=-3B\), fixing the twist to \(B=-432\) up to a rational sixth power. It is rank zero via the Fermat cubic \(u^3+v^3=1\). For the flexes, rational order three requires \(B\) square. If both order two and these order-three points exist, the twist is \(B=1\) up to a rational sixth power, also rank zero. Each order-three case allows a single inverse pair. The packet family on \(Y^2=X^3-48\) with \(P_a+P_b\) of order three proves that the modular interpretation of words matters even for positive rank-two packets. [Packet torsion examples](../packet-rank2/REPORT.md#3-torsion-fibers)

**General modification (written proof).** With a generator \(T\) of the marked torsion of order \(m\), write \(P_i=[v_{i1}]U+[v_{i2}]V+t_iT\). The free labels and all determinant bounds are unchanged. Fixing lifts of two free generators gives \(m^9\) assignments of \(t_i\); changing two lifts acts freely since the free marks generate, leaving \(m^7\). The target of a word is \(\sum_i\lambda_i t_i\bmod m\). Equality and opposition cuts use actual \((v_i,t_i)\), reduction uses reductions of both free generators and \(T\), and the real-log screen adds \(t_i/m\) before choosing the integer translate. For \(m=3\), \(w\) is rational and translation by a flex acts via \(\rho(w)=1/(1-w)\) or its inverse. This follows by the invariant-field argument and the cyclic permutation of \(w=1,\infty,0\). The packet incidence is then the product of the shifted readings. For \(m=2\), write \(r^3=-B\). Translation by \((r,0)\) sends \(y\) to \(-3r^2y/(x-r)^2\); the Cayley coordinate alone is insufficient. Use \(a=x/r\), \(a^3=-4w/(w-1)^2\), and
\[
a(2P)=\frac{a(a^3+8)}{4(a^3-1)}.
\]
For \(Q=2P+T\), put \(s=-4w/(w-1)^2\), \(c=(s+8)/(4(s-1))\), \(u_Q=(w(Q)+1)/(w(Q)-1)\), and let \(u_2=y(2P)/K\) be the rational doubling expression. Then \(a^3=s\) and
\[
 A a^2+C_1 a+C_0=0,\qquad
 (A,C_1,C_0)=(u_Qc^2,-2u_Qc,u_Q+3u_2).
\]
The explicit eliminated expression is \(C_0^3+C_1^3s+A^3s^2-3AC_1C_0s=0\) by taking the norm in the cubic algebra. Substitution of powers for both readings and clearing denominators yields a one-variable necessary equation for a dependent \(C_2\) pair. It may have extraneous roots from the auxiliary cubic. There is no uniform \(C_2\) exclusion here from this equation. [Exact cubic norm replay](uniform_cayley.py)

**A translated doubling obstruction for \(C_3\) (written proof and exact quartic check).** Suppose both \(P\) and \(P'=2P+T\) are physical nontorsion marks, \(T\ne O\), and their readings are powers of the same positive rational \(q\). Invert both marks if necessary and choose the sign of the exponents so that, for \(m>0,\ n\ne0\),
\[
 F_2(q^m)=\frac1{1-q^n}.
\]
At an odd prime where \(q\) has positive valuation the left side has negative valuation and the right side has nonnegative valuation. At a prime of negative valuation equality gives \(n=m\). If \(n=m\), putting \(w=q^m\) gives \(-7w^4+14w^3-6w^2-w-1=0\), which has no rational root. Otherwise \(q=2^j\) for nonzero integral \(j\). For \(j>0\) the left side has negative 2-adic valuation, or a pole at \(q^m=2\), and the right side has nonnegative valuation. For \(j<0\), \(q^m=1/2\) gives a zero; for \(q^m<1/2\) the left side is negative, forcing \(n<0\), but its valuation is positive while the right side has valuation zero. [Exact quartic replay](uniform_cayley.py)

**Exact computation at \(\Delta=1\).** With nonzero basis vectors \(e,f\), all possible free labels belong to \(\pm e,\pm f,\pm(e+sf)\) for some \(s\in\{-1,1\}\). The pivots are unimodular, so gauge their two torsion labels to zero. A \(C_2\) translate flips the sign of the ordinate. In a \(C_3\) orbit there are at most two physical lifts and they have opposite ordinate signs, by the three fractional-linear readings and the condition \(x>0\). Thus there are at most twelve actual signed labels in six inverse-pair classes. More explicitly, above each of the three unoriented free labels at most two inverse classes can contain physical marks. Nine slots need at least eight distinct marks. At most two actual inverse pairs are allowed, hence at most eight actual marks are used, necessarily with one repeated and two inverse pairs. The repeated mark shares a packet with its duplicate and is negative, since the identical ordinates add to minus eight times a positive cube. In this range the only permissible exact full-support word for a scalene packet is the negative-\(D\) conic word, so the exact packets with this word still obey its sign and parity exclusions.

For torsion order two the corrected enumeration through \(p=5,11,17,23\), including the bad models where the image of \(T\) is nonzero, leaves 52 and 52 candidates at the two values of \(s\), before possible overlap from symmetries. The additive-axis repair and removal of the unjustified \(|S|\ge2\) cut raise the total from 33 to 104. Two opposite pairs can share the sole positive mark when their common negatives are an equal pair. The exact shifted real-log tests exclude all 104 candidates. For order three both counts are zero already locally. Together with the torsion-free labels this proves the \(\Delta=1\) statement. [Torsion enumeration](torsion_small.cpp) · [Shifted log certificates](torsion_real.py)

**Torsion at \(\Delta=2\) (unfinished).** The implementation enumerates the three index-two Hermite charts and uses the least pair of pivot torsion labels in each translation class. An index-two pivot is singular modulo two and may leave a nonzero pivot torsion label. The earlier order-two counts, 14,894,242, 14,878,978 and 9,239,776, used the defective sign screen and are superseded. No exclusion at \(\Delta=2\) with torsion follows. Splitting the real logarithm plane at the rational sign, lift and ordering lines could allow real tests during assembly. [Torsion search and pivot gauges](torsion_small.cpp)

## 4. Joining the two sieves

**Written deduction from exact certificates.** In Programme B's favourable sector \(h/\mu<97\), with \(h\) the largest marked canonical height and \(\mu\) the minimum in the generated free lattice, Hermite gives
\[
  \Delta \le \left\lfloor \frac{2}{\sqrt3}\frac{h}{\mu}\right\rfloor\le112.
\]
Every primitive rank-two packet word is then bounded by 112 in sup-norm. A torsion target can be kept modulo \(m\), instead of increasing the coefficient bound to \(m\Delta\) by multiplying words. The torsion-free global exclusion for \(\Delta\le3\) now covers \(h/\mu<2\sqrt3\), since this implies \(\Delta<4\). The \(\Delta\le5\) conclusion still requires the separate packet bound two.

At the two small inert primes in the gram-cone calculation, the common quotient has order \(\ell=509>2\cdot112\). Two independent projected rows give the free rank-two row plane modulo \(\ell\). Its wedge fixes the 36 minors up to a common nonzero scalar. The centered lifts at each scalar are unique. One can discard any lift violating size, the integer Plücker identities, primitivity, or the real and algebraic obstructions in §§1–3. This works modulo torsion since \(\ell>3\). All 227 tested pairs of small-prime neighborhoods already fail the size test. The separate large-prime short-word argument gives a stronger ratio exclusion on another 227 pairs of neighborhoods. These congruence results and our tests outside those neighborhoods are compatible. Passing a small-prime scalar test supplies a candidate free configuration, not an actual square. [Gram-cone calculation and input neighborhoods](../gram-cone/PART2.md#3-smaller-moduli-and-the-finite-configuration-bounds) · [Large-prime short-word certificates](../gram-cone/PART2.md#2-two-reductions-give-one-short-word-certificate) · [Reviewed lattice bound](../../reviews/programme-b/REVIEW.md#4-coefficient-bounds-and-counts-claim-4)

**A limitation of coverage by fixed good-reduction projections (written local argument).** At any finite set of eligible inert \(p\ge5\), there are local classes for which every projected row is zero or skipped, even after allowing sixth-power normalization of the model. At one such prime take a \(p\)-adic unit \(w_0\) with \(w_0^3=-2\), and start with the packet \((1,1,w_0^2)\). It has \(D=0\) and \(\partial_a D=-24\). Vary \(a\) to make \(\nu_p(D)=6N\) for any specified positive \(N\). The Latin array of the three packet products gives a local semi-magic square of cubes with unit roots. Perturb its additive cube values by arbitrarily small generic additive increments. All remain local cubes by Hensel, all nine become distinct, and the valuation \(6N\) is unchanged. Before normalization every marked abscissa is a unit. After the \(p^{2N},p^{3N}\) coordinate scaling all nine marks are formal. Repeating this construction at the finitely many primes gives compatible congruences on the additive coordinates by CRT. The proof concerns local classes and their projections. It supplies no rational positive distinct cube square, and does not address their global ratio sector. A coverage proof using only the two-row rank test on arbitrary locally admissible classes would miss these classes. A proof for all rational grids would need an extra argument at common formal primes or a global restriction on which local classes a rational grid in the sector can occupy. Leading local terms as in §2 provide additional tests, but a covering theorem with them is open in this calculation.

## 5. Replay and Lean candidates

Run the following from the repository root. Set `PYTHON` to the absolute path of a Python with SymPy and cypari2. `bounded` takes optional `FIRST_DELTA` after the upper bound and the word bound. Use an empty scratch output directory to avoid mixing outputs from distinct enumerator revisions.

```sh
cd classical/coupled-packets
scratch="$(mktemp -d)"
review="$PWD/../../reviews/coupled-packets"
mkdir -p "$scratch"
nice -n 19 c++ -std=c++17 -O3 bounded.cpp -o "$scratch/bounded"
nice -n 19 c++ -std=c++17 -O3 local_screen.cpp -o "$scratch/local_screen"
nice -n 19 c++ -std=c++17 -O3 torsion_small.cpp -o "$scratch/torsion_small"
nice -n 19 c++ -std=c++17 -O3 check_sign_screen.cpp -o "$scratch/check_bounded_signs"
nice -n 19 c++ -std=c++17 -O3 -DCHECK_TORSION check_sign_screen.cpp -o "$scratch/check_torsion_signs"
nice -n 19 "$PYTHON" -B check_sign_screen.py "$scratch/check_bounded_signs" "$scratch/check_torsion_signs"

screen_local() {
  nice -n 19 "$scratch/local_screen" "$1" 5 11 17 23 29 41 47 53 59 71 \
    < "$scratch/boards-$2" > "$scratch/local-$2"
}
screen_real_and_cayley() {
  nice -n 19 "$PYTHON" -B real_log_screen.py \
    < "$scratch/local-$1" > "$scratch/real-$1"
  nice -n 19 "$PYTHON" -B multiples_cayley.py --all --witnesses \
    < "$scratch/real-$1" > "$scratch/cayley-$1"
}
nice -n 19 "$PYTHON" -B uniform_cayley.py

nice -n 19 "$scratch/bounded" 9 2 > "$scratch/boards-1-9"
screen_local 9 1-9
screen_real_and_cayley 1-9

nice -n 19 "$scratch/bounded" 10 2 10 > "$scratch/boards-10"
screen_local 10 10
nice -n 19 "$scratch/bounded" 11 2 11 > "$scratch/boards-11"
screen_local 11 11
screen_real_and_cayley 11

nice -n 19 "$scratch/bounded" 3 3 3 > "$scratch/boards-all-words-3"
screen_local 3 all-words-3
screen_real_and_cayley all-words-3

nice -n 19 "$scratch/torsion_small" > "$scratch/torsion"
nice -n 19 "$PYTHON" -B torsion_real.py < "$scratch/torsion"

# Independent Delta=5 enumeration. It writes its own key list under out/.
# For a comparison without regenerating the list, use review/out instead.
(
  cd "$scratch"
  mkdir -p out
  nice -n 19 "$PYTHON" -B "$review/part2_independent.py" 5 1
  PYTHONPATH="$review" nice -n 19 "$PYTHON" -B - <<'PY'
from pathlib import Path
from part2_compare_counts import chart_keys

keys = {tuple(map(int, row.split())) for row in
        Path("out/part2_independent_D5.keys").read_text().splitlines()}
assert len(keys) == 4778
assert keys == chart_keys("boards-1-9", 5)
print("all 4,778 independent orbit keys agree")
PY
)
```

**Lean candidates (stated, no new Lean verification).**

1. Over a characteristic-zero field with the denominators nonzero, derive \(u(2P)=(u^4+18u^2-27)/(8u^3)\) on \(E_1\) and \(w(2P)=(2w-1)^3/[w(2-w)^3]\). Verify the multiple-map recurrence in §1.1 and the two cleared rational identities for \(F_2,F_3\) used by the \(\Delta=3\) sup-bound-three certificates.
2. In \(\mathbb Z[q]\), \(F=(2q^7-1)^3-q^4(2-q^7)^3\) is divisible by \(q-1\) with monic quotient \(G\). In \(\mathbb F_2[q]\), \(\overline G=(1+q+q^2+q^3+q^4)(1+q^5+q^{10}+q^{15}+q^{20})\) and \(\gcd(\overline G,q^4-q)=1\). This gives a degree-two exclusion independently of the computed irreducibility of \(G\) over \(\mathbb Q\).
3. For each of the six input arrays of Part I, the signed incidence matrix has Smith invariants \((1,1,1,1,1,0)\), and a pair of rows of the array labels \(v,2v\) has character coordinates \(7,-3\) after choice of common sign. For the two \(\Delta=3\) sup-bound-three survivors and the \(\Delta=5\) survivor, certify exact row-lattice membership of respectively the stated multiple and chord characters.
4. Verify the three-reading chord product by evaluation of the monic intersection cubic. Prove the discriminant identity in §1.3 for each \(\sigma\), and prove nonnegativity forces disjoint intervals \([-3,-1/3]\) and \([1/3,3]\). Verify the \(\Delta=4\) character ratio and the \(\Delta=5\) two-chord witness with integer operations.
5. Formalize the two finite remainder lists for \(A\in\{-3,-1,1,3\},\ \sigma\in\{-1,1\}\) in §1.2. Keep the finite Mordell rank upper bounds as named hypotheses until there is an independently verified descent. Check the \(C_3\) translated-doubling quartic and its four rational-root candidates. For \(C_2\), verify the cubic-algebra determinant \(C_0^3+C_1^3s+A^3s^2-3AC_1C_0s\).
6. State the Cramer chart and torsion-gauge completeness lemmas as prerequisites for a reflected finite calculation. For local quotients, exterior multiplication of two independent projected rows gives a scalar multiple of the marked wedge, and for \(\ell>2\Delta\) every \(\Delta\)-bounded integer representative of an entry is unique.
