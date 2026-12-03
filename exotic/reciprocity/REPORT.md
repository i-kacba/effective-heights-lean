# Cubic phases and the absolute discriminant valuation

The arguments below are written proofs awaiting independent review. The
explicit symbols, counterexamples and atlas counts were checked using the
included scripts. The local Gram formulas are inputs from the same
owner's earlier attack and from the reduction-tree calculation in the
[tropical report](../tropical/REPORT.md).

## 1. Fixed cubic Hilbert symbols cannot recover the phases

Let \(K=\mathbb Q(\omega)\) and let \(W\) be the affine grid of nine
roots \(C_{ij}\), with \(M_{ij}=C_{ij}^3=P_i-Q_j\). Write \(U_i\)
for the product of the four arms of cell \(i\), so its marked
abscissa is \(4U_i\). There are 36 off-diagonal entries and nine
phase-free diagonals. At an active prime, the oriented phase of
an ordered pair \(i,j\) is the unique \(k\in\mathbb F_3\) for which
\[
v(U_i-\omega^k U_j)>v(U_j)=v(U_i).
\]
The maximizing phase in a sum of transversal marks uses the
appropriate orientation of the pair. Type \(1\) means \(k=0\)
in either orientation. The same test applies to the contact of
same-axis marks. A reduction in \(\mu_3\) contains more information
than a residue class in the quotient of units by cubes.

**Local obstruction.** For either kind of edge, fix any finite
family \(f_\nu,g_\nu\in K(W)^\times\). There are infinitely many
split rational primes, which can be required to be \(1\bmod9\),
at which two integral local full grids have the same cube values
and an active edge of different types. All the indicated Hilbert
symbols on both grids are \(1\). In particular there is no
uniform recovery of the types by a fixed finite family of cubic
Hilbert symbols of rational functions on the variety.

To prove it, start with either of the following smooth local
charts of the root cover, in characteristic zero.

- For an axis, start at cube values
  \((8,-1,-1;1,-8,-8;1,-8,-8)\). All nine roots are nonzero.
  The selected edge joins the last two cells of the first row.
  Their column gap vanishes and \(D=4352\). Perturb the five
  additive coordinates linearly in a parameter \(T\). The gap
  has positive valuation after specialization, and \(D,U_i,U_j\)
  are units at all but finitely many primes.
- For a transversal, start with \(M_{ij}=i+j\) for
  \(0\le i,j\le2\). Perturb the five additive coordinates at
  order \(T^3\), with \(M_{00}=T^3\). Use edge \((0,1),(1,0)\).
  Its opposite packet coefficients, cubed, have values \(6,6,0\)
  at \(T=0\). The last has order \(3\) and the difference of the
  first two has order at least \(3\). The Heron formula gives
  \(D\) of order \(3\) with nonzero leading coefficient and hence
  a positive excess after specialization. The eight nonzero
  roots lift by the formal implicit function theorem. The ninth
  root is \(T\).

The perturbation slopes can be chosen to keep all functions
nonzero on both arcs. In formal local parameters the slopes of
the independent additive coordinates are free. The first
nonzero weighted homogeneous part of each numerator or denominator
is a nonzero polynomial in those slopes. Avoid the finitely many
zero sets for both choices of leading cube phases. One can flip
the selected type by replacing a suitable arm root by its
multiple by \(\omega\), with every cube value fixed.

Choose a prime split completely in a finite normal field
containing the two sets of initial roots, coefficients and
\(\mu_9\). The resulting formal roots converge after
specialization at \(T=p^3\), by Hensel at each unit root and by
the explicit root at the zero cell. Discard the finitely many
primes dividing a denominator or leading coefficient of the
selected functions on the two arcs. Every function has valuation
in \(3\mathbb Z\), since its leading term has the form
\(cT^m\) with \(c\) a unit. The tame Hilbert symbol is then
trivial regardless of the residue units. Chebotarev gives
infinitely many such primes.

The axis example also occurs on actual integral Eisenstein
grids. Set
\[
Y_j=\omega^jt^2-\omega^{-j},\qquad
C_{0j}=Y_j^2+2t^2,\quad C_{1j}=t(t+Y_j),\quad C_{2j}=t(t-Y_j).
\]
This is the parametrized conic from the same owner's earlier
attack. The identities \(\sum Y_j=0\), \(e_2(Y)=3t^2\) imply
additivity of the cubes. At \(t=1\) the cube values are the
axis chart above. For \(t=1+p^3\) away from finitely many
primes, the two types again occur after rephasing a root. Every
fixed rational function that restricts to a nonzero function
on both curves has valuation divisible by \(3\) at all but
finitely many such primes. The formal-chart argument handles
functions vanishing identically on this particular family.

This obstruction is also compatible with base extension. Under
restriction to a local extension of degree \(3\) a cubic
Hilbert-symbol invariant from the base is multiplied by \(3\)
and vanishes. A preferred phase of the base points survives.
[Milne, *Class Field Theory*, III.4 and IV.4](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

## 2. A complete correction formula for natural symbols

For each oriented edge and phase candidate use
\[
B_{ij,k}=U_i-\omega^k U_j,\qquad (B_{ij,k},D)_{\mathfrak p,3}.
\]
These are explicit even on pairs whose active support is empty.
Values with \(B_{ij,k}D=0\) are outside the symbol's domain.
The same correction formulas apply if \(D\) is replaced by a
nonzero packet coefficient or an axial gap.

For a finite place away from \(3\), put \(m=v(B_{ij,k})\),
\(n=v(D)\), where the local uniformizer has valuation \(1\).
In the tame convention used here the symbol is
\[
  \left(\frac{\overline{D/\pi^n}^{\,m}}
             {\overline{B_{ij,k}/\pi^m}^{\,n}}\right)^{(q-1)/3}.
\]
The tame sign disappears because \(-1\) is a cube. At a place
outside the active support this same formula computes the
correction, including primes dividing \(B_{ij,k}\) alone or \(D\)
alone. At pairs with positive phase contact, both valuations
can be divisible by \(3\), as in §1. The complex place contributes
the trivial symbol.

Here is the wild correction over \(K\). Put \(\lambda=1-\omega\)
and let \((a_0,a_1,a_2,a_3)(A)\in\mathbb F_3^4\) be the cube-class
coordinates of \(A\in K_\lambda^\times\) against
\((\lambda,\omega,-2,1+\lambda^3)\). The first coordinate is its
valuation modulo \(3\). Normalize by \(\lambda^{v(A)}\) and reduce
modulo \(9\). The 54 units modulo \(9\) are represented uniquely
by the signs of the 27 products of the last three generators.
This follows from the successive unit quotients at orders
\(1,2,3\) and the fact that \(U_4=U_2^3\), by the \(3\)-adic
logarithm. The symbol is \(\omega^{a(A)Ba(D)^t}\), where
\[
B=\begin{pmatrix}
0&0&2&2\\0&0&1&0\\-2&-1&0&0\\-2&0&0&0
\end{pmatrix}.
\]
For the six basis pairs one can compute \(B\) by reciprocity.
All their tame terms are at \(2\) or \(7\), since
\(N(1+\lambda^3)=28\). The upper-triangular exponents in order
\((01,02,03,12,13,23)\) at \(2\) are
\((0,1,1,2,2,2)\), and at \(7\) they are
\((0,0,0,0,1,1)\). Their negatives give the six entries of \(B\).
The script uses this table at arbitrary wild inputs, and then
computes all tame corrections independently of those inputs'
wild calculation. Over a cubic extension \(L/K\) with \(D\in K\)
the product of the wild terms over all primes above \(3\) is
\((N_{L/K} B_{ij,k},D)_{\lambda,3}\) by the projection formula.
This is the correction used in the full cubic-field checks.

The computed product formula is a relation among symbols
including the off-support terms. It cannot be read as a
relation among the types, since the local identification of
symbols and types already fails at the places in §1.

## 3. Gram congruence and a full Eisenstein counterexample

At \(t=2\) in the family above, the nine nonzero cube values are
pairwise distinct. PARI counts 20 nontrivial active phases across
the finite places above \(p\ge5\). Multiplying \(C_{00}\) by
\(\omega\) changes that count to 61. Multiplying \(C_{12}\)
instead changes it to 45. Thus both parities and all residues
modulo \(3\) occur on a fixed array of cube values. These counts
include both axis and transversal edges and count places of \(K\)
individually. They provide no counterexample over the positive
rational locus, where a nonreal rephasing leaves that locus.

At a good-characteristic place of \(K\), write \(H_{\mathfrak p}\)
for the main-term matrix measured in units of \(\log p\), before
applying the absolute place weights. Then \(12H_{\mathfrak p}\) is
integral. For transversals, the scaled entries are \(2(6x)\) and
\(-6x\). Both reduce to \(-6x\bmod3\). For axes they are
\(-4b\) and \(2b\). Both reduce to \(2b\bmod3\), since \(2b\)
is integral. Thus the scaled matrix modulo \(3\), including all
its minors, already forgets every phase. This congruence also
holds with formal prime-weight variables before setting them
equal to real logarithms. Reduction of a real height regulator
modulo \(3\) does not follow.

Independent rephasings of the nine points preserve their
\(\mathbb Z[\omega]\)-span exactly. In particular the counterexample
has the same CM lattice and regulator for every choice above,
without needing any rank assumption. The same-axis and
transversal choices can change the real pairings of particular
generators. The observed congruence gives no new condition on
the rank of that lattice.

## 4. Absolute lift of the valuative fan

The following description is on the open chart with all roots, all six
same-part gaps and \(D\) nonzero. Use the complete graph \(K_6\) of
the six potentials. Its restriction to the cross edges recovers
the projective \(K_{3,3}\) fan. Keeping the same-part edges also
retains the gap valuations needed for axes. Normalize the
minimum difference valuation to zero. A chain of partitions
describes the nested equivalence relations of reduction to
successively greater depth. Choose an order of the six leaves
whose clusters are intervals, and let \(g_1,\ldots,g_5\) be the
consecutive differences. Every other difference is an interval
sum. Its valuation must be the minimum of the valuations of the
gaps in that interval.

Here is an exact geometric lift criterion over \(\overline{\mathbb Q}_p\).
In a chain chart expand
\[
D(g)=(e_2(P)-e_2(Q))^2
       -4(e_1(P)-e_1(Q))(e_3(P)-e_3(Q)).
\]
For prescribed gap valuations \(w_i\), set
\(m=\min_\alpha\{v(d_\alpha)+\sum_i\alpha_iw_i\}\), where
\(d_\alpha\) are the coefficients of this quartic. Form its
initial polynomial \(F\) from the minimizing terms, with divided
unit coefficients. Localize the residue polynomial ring by all
initial interval sums. The attained valuations of \(D\) are
\[
\begin{cases}
\{m\},&F\text{ is a unit in the localization},\\
\{m\}\ \cup\ \{V\in\mathbb Q:V>m\},&F\text{ is a nonunit}.
\end{cases}
\]
The unit test amounts to repeatedly dividing \(F\) by the linear
initial interval forms. The value \(m\) is always achieved by
avoiding the zeros of \(F\) and of the interval forms. Greater
valuation requires an allowed zero of \(F\). Conversely, at such
a zero choose a generic affine line in the normalized gap
coordinates through a lift of the zero. Its reduction has a
zero at parameter \(0\) and a nonzero reduced polynomial.
For any target \(D=d\) of valuation \(V>m\), the normalized
one-variable equation \(D-d=0\) has the same reduction. Over the
algebraic closure a root reduces to \(0\), by the univariate
lifting theorem for a root of arbitrary multiplicity. The
initial interval forms stay nonzero. If the common minimum
valuation before normalization was \(c\), restore \(4c\) to \(V\)
by homogeneity.

**Exact polyhedral recipe for the Gram data on this geometric
lift.** Write \(S_i\) for the sum of the four cube-value arm
valuations and \(h_i=(V-S_i)^+/6\). A transversal \(i,j,k\)
has positive excess at \(k\) when \(h_k>h_i=h_j\), with
weight \(h_k-h_i\) on edge \(i,j\). On an axis \(i,j,k\),
if \(h_i=h_j\) the weight is
\[
 \left(v(M_k)+v(\text{parallel gap})+V/2
        -\min(S_i,S_j)-3h_i\right)^+ .
\]
Unequal depths give zero on that axis. These comparisons
specify the additional linear subdivisions for the Gram formula.
For the positive-edge graph, assign arbitrary labels in
\(\mathbb F_3\) to the vertices and take type \(1\) on an edge
precisely when its labels agree. This gives exactly the possible
types. In each active component the normalized cubed abscissa
units agree, so choosing one cube root of that common unit
identifies each preferred ratio with a label difference.
Changing the phases of the individual roots changes the labels
of the marked abscissae by the arm matrix. Its determinant is
\(4\cdot1^4\cdot(-2)^4=64\), a unit modulo \(3\).
Consequently one can realize every cell-label assignment.

**Exact gate over the completion \(K_{\mathfrak p}\).** In addition
to the geometric criterion, require integer difference valuations
and \(V\), and require each cross valuation to be a multiple of \(3\).
For a prescribed normalized record, enumerate the five independent
potentials modulo \(\pi^N\), with
\(N=1+\max(V,\max w_{ij})\). Keep the specified exact difference
valuations and exact \(D\)-valuation and test that each normalized
cross unit reduces to a cube. This test is necessary and sufficient.
Any lift of the retained potentials preserves the prescribed
valuations, and each required cube root lifts by Hensel at
\(p\ge5\). Once this gate passes, the preceding phase-label
description applies unchanged, since \(K_{\mathfrak p}\)
contains \(\mu_3\). The gate can exclude whole geometric
strata. For instance at a split prime over \(7\), all differences
cannot be units. For any one \(P_i\) there are only two choices
for \(Q_j\bmod7\) with \(P_i-Q_j\) a unit cube (\(\pm1\)), whereas
the all-unit complete graph would require three distinct choices.

The all-unit chart admits a small exhaustive arithmetic check.
Fix \(P_0=0\) in the residue field and enumerate distinct
\(P_1,P_2\). Each \(Q_j\) is chosen from the intersection of the
three translated sets of nonzero cube units, with the three
\(Q_j\) distinct. At split primes over \(7,13,19,31\) the chart
has no residues. At \(37,43\) there are respectively 432 and
1,008 labeled residues with all differences units and \(D\) a
unit, and none with \(D\) vanishing. At \(73\) there are 31,104
unit-\(D\) residues and 576 smooth zero-\(D\) residues. Thus on
this chart the attained \(V\)'s over a split completion are
respectively empty, \(\{0\}\), and \(\mathbb Z_{\ge0}\) at these
three sets of primes. The last conclusion follows by lifting
\(D\) to any prescribed target of positive integral valuation
using a nonzero partial derivative. One residue witness is
\(P=(0,1,9)\), \(Q=(8,10,65)\).

## 5. Atlas, counts and checks

The fine partition fan for the six labeled potentials has
1, 201, 1,865, 4,245 and 2,700 relative open cones of dimensions
0 through 4 modulo the common valuation shift. Subdividing by the
minimizing scores of the quartic and lifting \(D\) produces
**11,184 strata at \(V=m\)** and **1,710 strata at \(V>m\)**.
These are counts of the geometric discriminant lift on the
specified open chart. They are the same in characteristic
\(5\) and in all characteristics at least \(7\). The program
checks \(p=5\) directly. For \(p\ge7\) the quartic coefficient
valuations are all zero. The nontrivial contents of the
integer remainders in the linear division tests, and of the
final nonconstant parts, are \(3\) and \(4\). Hence the unit
tests have the same outcome in each of these characteristics.
[Ardila and Klivans, *The Bergman complex of a matroid and phylogenetic trees*](https://arxiv.org/abs/math/0311370)

[fan-31.jsonl](fan-31.jsonl) is directly loadable, with one
record per base chain after the header. Each record gives the
ordered leaves, level indices for their five consecutive gaps,
and a list of triples consisting of the tied minimizing scores,
strictly larger scores, and the Boolean for \(V>m\). A score
has a constant term followed by the coefficients of the
positive successive valuation increments. The five gaps
give every pair difference by interval minimum.
The functions **gram_input** and **type_profiles** in [fan.py](fan.py)
evaluate the depth and active-edge formulas and enumerate the
realizable type profiles over any accepted valuation record.
The 499 and 256 Gram-cone atoms are
linear generators of earlier coarse models. The counts above
count strata of the discriminant valuation before the additional
Gram comparisons of §4 and do not count the fully phase-refined
arithmetic cells after the residue gate. The latter count has
not been computed here.

**PARI checks.** The 227 eight-cube controls contribute all
rationally available active edges, and two full controls lift
over cubic fields and are evaluated in their composita with
\(K\). With the two Eisenstein phase choices audited separately,
there are 231 audits and 3,726 reciprocity products. In this
sample 1,524 sums over only the active places are nonzero.
There are 18,099 nontrivial off-support tame factors and 630
nontrivial wild factors. The cubic-field corrections use the
relative norm formula. The explicit local obstructions were
also tested at six axis primes and two transversal primes
(\(307,919\)). The geometric discriminant atlas was checked
against exact valuations from 1,919 archive prime records.
Of these, 824 have \(V>m\). These comparisons test the output
of the geometric criterion on actual inputs and are not an
arithmetic lift census.

~~~sh
nice -n 19 python3 -B exotic/reciprocity/check.py --gp gp
nice -n 19 python3 -B exotic/reciprocity/check.py --gp gp --grids grids.json
nice -n 19 python3 -B exotic/reciprocity/fan.py --prime 31 --generic-certificate
nice -n 19 python3 -B exotic/reciprocity/fan.py --prime 5
~~~

The auxiliary cubic Hilbert calculation is a cup-product
calculation on values of grid functions. Cassels–Tate calculations
instead use Selmer and duality data of the elliptic curve, so a
separate Selmer argument would be needed to get a rank
restriction there. Stange's elliptic nets give another way of
encoding the relations of specified marks. This report makes no
priority claim for any of the local tests. A remaining direction
is to test whether a descent class on the whole square forces
relations among its marks. [Fisher and Newton, *Computing the Cassels–Tate pairing on the 3-Selmer group*](https://arxiv.org/abs/1306.1410) · [Stange, *Elliptic nets and elliptic curves*](https://arxiv.org/abs/0710.1316)
