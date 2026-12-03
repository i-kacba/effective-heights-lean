# Finite valuations, trees and cubic phases of the cell marks

The statements below have written proofs and await independent review. The
PARI checks are exact for the sample. We use \(\widehat h\sim h(x)/2\).
Finite depths and contributions are divided by \(\log p\), and \(v(p)=1\)
even after a local extension. The reduction-tree comparisons assume that
the relevant orbit points are distinct.

## 1. Cubic reciprocity with rational arguments

For a primitive positive line \((a,b,c)\), use
\(D=(a^3-b^3-c^3)^2-4b^3c^3\). The excess \(x_p\) at \(P_c\) is
positive at \(p\ge5\) exactly when \(p\mid c\), \(a,b\) are units,
and \(\overline{a/b}\in\mu_3(\mathbb F_p)\). The coefficient for twice
the pairing of the other marks is \(2x_p\) at residue \(1\), and
\(-x_p\) at either other root. This rule comes from the same owner's
earlier attack.

**Cancellation prime by prime.** Put \(F=\mathbb Q(\omega)\). For
\(r,s\in\mathbb Q^\times\),
\(\prod_{\mathfrak p\mid p}(r,s)_{\mathfrak p,3}=1\) at each rational
prime \(p\), including \(p=3\). The Hilbert symbol is natural under
Galois conjugation, which fixes the inputs and inverts \(\mu_3\).
At a split prime the two symbols are inverse, and at a fixed place
the symbol equals its inverse and is \(1\). This applies to every
pair of rational grid functions.

At an active split prime the cubic residue character of the unit
\(r=a/b\) is \(\overline r^{(p-1)/3}\). This recovers the local phase
up to a known power at \(p\equiv4,7\pmod9\), and collapses all three
phases at \(p\equiv1\pmod9\). The tame symbol with \(s=c\) adds the
exponent \(v_p(c)\), up to inversion, losing phase information also
when \(3\mid v_p(c)\). The two positive lines \((20,1,19)\) and
\((7,1,19)\) both have depths \((0,0,1/3)\) at \(19\). Their cubic
characters at \(19\) both equal \(1\), and their local coefficients
for twice the pairing are \(2/3\) and \(-1/3\), respectively.
[Milne, *Class Field Theory*, III.4](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

**Arbitrary finite packet profiles.** Fix a finite set \(S\) of
primes at least \(5\) and prescribe either type at each \(p\in S\),
allowing \(\omega\) only when \(p\equiv1\pmod3\). There is a primitive
positive rational line with precisely these finite excess primes,
all at the same mark with \(k_p=0\) and \(x_p=1/3\). For nonempty
\(S\), take \(b=1\) and \(c=\prod_{p\in S}p\). At each \(p\in S\)
select a unit \(a\bmod p^2\) with the prescribed cube root of unity
modulo \(p\) and \(v_p(a^3-1)=1\). A lift exists because the
derivative at that root is a unit. CRT and Dirichlet give a prime
\(a>c^3+1\) in the specified classes, coprime to \(6\). At \(p\in S\)
one has \(v_p(D)=2<3v_p(c)\). At \(a\),
\(D\equiv(c^3-1)^2\not\equiv0\pmod a\). At the other primes the
coefficients are all units and their depths agree. For empty \(S\),
take \((1,1,1)\). This rules out a finite packet parity law based
only on the support and excess weights.

The constant-row rational root grid with row \((bc,ac,ab)\)
realizes the packet on all six transversals, since all opposite
coefficient triples are \(abc(a,b,c)\) up to permutation. Thus
every single-packet profile occurs on a complete positive rational
grid when repeated cells are allowed. The six copies have even
total nontrivial phase count.

**Exact integer factors.** For a primitive line put
\[
G_1=\gcd(c^3,(a-b)^2)_{(6)},\qquad
G_\omega=\gcd(c^3,(a^2+ab+b^2)^2)_{(6)},
\]
where the subscript removes the factors at \(2,3\). The sum of the
main local terms for twice the pairing over \(p\ge5\) is
\(\tfrac16\log(G_1^2/G_\omega)\). Indeed, when \(p\mid c\) and \(a,b\)
are units, with \(m=v(a^3-b^3)\) and \(\gamma=v(c)\),
\(6x_p=\min(2m,3\gamma)\). If \(2m<3\gamma\), the \((a^3-b^3)^2\)
term fixes \(v(D)\). If \(2m>3\gamma\), the term \(-4b^3c^3\)
fixes it. In the equal case \(v(D)\ge3\gamma\), which suffices
after clipping. Exactly one gcd factor can have positive valuation
since the two factors of \(a^3-b^3\) share no such good prime
when \(a,b\) are units. If \(p\mid c\) and one of \(a,b\) is
a nonunit, both gcds have valuation zero by primitivity.

## 2. Two diagonals of a grid block

Write the root grid as
\[
C=\begin{pmatrix} A&B&X\\ C_0&D_0&Y\\ Z&W&H\end{pmatrix}.
\]
The cubes of its entries are additive. Let \(p\ge5\), assume integral
roots and \(X,Y,Z,W\) units, and take nonzero grid discriminant.
The pairs on **both** block diagonals give positive excess at the
common outer mark \(H\) if and only if all four block roots
\(A,B,C_0,D_0\) vanish modulo \(p\).

Indeed, their opposite packet coefficients are respectively
\((XZ,YW,BC_0)\) and \((XW,YZ,AD_0)\), with the first two in
either order. Double activity forces at least one zero on each
block diagonal, so two zeros share a row or column. Additivity of
the cube values then makes \(X^3=Y^3\) or \(Z^3=W^3\) in the residue
field. Both active ratios have cube \(1\), so either equality
implies the other. The block is therefore identically zero modulo \(p\).
Conversely, an identically zero block implies both exterior
equalities by additivity, so both packets have excess.

Let \(\eta=\overline{X/Y}\) and \(\theta=\overline{Z/W}\). On that
support the oriented phases are \(\eta\theta\) and \(\eta/\theta\).
There is exactly one nontrivial diagonal phase if and only if both
exterior phases are nontrivial. The rule uses eight roots and
applies to the two rational packets of an eight-cube grid when
its hole is \(H\). At \(p=19\) all four ordered type profiles occur
locally on the same cube-value grid. Take block roots all \(19\),
\(X=Y=10\), \(Z=W=27\), and \(H=24\), using
\(19^3+24^3=10^3+27^3\), then multiply \(X,Z\) by local cube
roots of unity. The initial rational grid has repeated cells.
The changed phases can require nonrational roots. All four
phase profiles have trivial ordinary cubic character at \(19\).

**Dead end.** Summing the rational-argument cubic symbols across a
square cancels already at each rational prime and misses active
phases at primes \(1\bmod9\), so this calculation supplies no parity
law for positive distinct rational nine-cube grids.

## 3. Packet tropicalization and projective grid fan

Let \(t_a=4(bc)^3/D\), and define \(t_b,t_c\) cyclically.
The packet image in the three-dimensional \(t\)-torus is
\[
\frac{t_a t_b}{t_c}+\frac{t_a t_c}{t_b}+\frac{t_b t_c}{t_a}
     -2(t_a+t_b+t_c)-4=0.
\]
Writing \(A=a^3,B=b^3,C=c^3\) gives
\((A:B:C)=(1/t_a:1/t_b:1/t_c)\). Substituting into the
quadratic Heron polynomial in \(A,B,C\) gives the equation and
recovers every torus point over the algebraic closure, by taking
cube roots of those coordinates. For
\(w=(v(t_a),v(t_b),v(t_c))\), the exact tropical condition over the
algebraic closure is that the minimum of
\[
v(4),\quad w_a+w_b-w_c,\quad w_a+w_c-w_b,\quad w_b+w_c-w_a
\]
is attained twice. The linear monomials have exponents that are
midpoints of pairs of the displayed nonconstant exponents and have
coefficient valuation \(v(2)\ge0\). They cannot change the locus
where the minimum is attained twice. Sorting the \(w_i\), either
the two largest tie or the unique largest satisfies
\(w_3=w_1+w_2-v(4)\), forcing \(w_1>v(4)\ge0\).
Clipping to \(e_i=\max(0,-w_i)/6\) gives exactly the three
branches \((k,k,k+x)\) and their permutations, with \(k,x\ge0\).
Every such rational-valued depth triple lifts geometrically by
choosing \(w_i=-6e_i\). [Speyer and Sturmfels, *The Tropical Grassmannian*, §2](https://arxiv.org/abs/math/0304218)

Let \(M_{ij}=P_i-Q_j\) be the cube values and
\(A_{\mathrm{arm}}\) the adjacency matrix on the nine cells joining
cells sharing one row or column. The tropicalization with respect
to the nine projective cube-value coordinates is the Bergman fan
of \(K_{3,3}\), the bipartite graph of the six potentials. Every
cycle must have its minimum edge valuation twice. For sufficiency,
complete the edge valuations to the six vertices by assigning to
a pair the maximum, over connecting paths, of the minimum edge
valuation on the path. For an original edge this preserves its
valuation, since a higher-valued alternate path would create a
cycle with unique minimum. This completion satisfies the
ultrametric minimum inequality. The equivalence classes obtained
by raising a valuation threshold are nested. Assigning distinct
residue labels to children at each split constructs six potentials
with precisely these difference valuations over the algebraic
closure. The potentials can be perturbed at higher valuation to
ensure a nonzero discriminant. Taking cube roots divides the fan
coordinates by three. Keeping the two systems of same-part gaps in
addition gives the Bergman fan of \(K_6\).

The **projective** tropicalization in the nine mark \(t\)-coordinates
is the image of this fan under \(A_{\mathrm{arm}}\). For
\(w=(v(M_{ij}))\) one has
\[
v(t_{ij})=(A_{\mathrm{arm}}w)_{ij}+v(4)-v(D).
\]
The eigenvalues of \(A_{\mathrm{arm}}\) are \(4,1,-2\) on
the constants, the row or column contrasts, and the zero row and
column sum subspaces, respectively. Thus \((A_{\mathrm{arm}}+I)/2\)
inverts the map modulo constants. The absolute lift still has its
common \(v(D)\) coordinate to determine. With \(v(D)\) and the
phase data supplied, the finite Gram terms are piecewise linear
in the cube-value and gap valuations.
[Ardila and Klivans, *The Bergman complex of a matroid and phylogenetic trees*](https://arxiv.org/abs/math/0311370)

## 4. Reduction tree for all good-characteristic entries

Pass at \(p\ge5\) to a local field where \(\omega\) and a sixth
root of \(16D\) exist and normalize the curve to \(Y^2=X^3+1\),
which has good reduction. Write \(E_n\) for the kernel of reduction
modulo the \(n\)-th power of a uniformizer. For distinct points
\(P,Q\), the length of their shared path in the tree of cosets of
the \(E_n\), rooted above the special-fiber residue classes, is
\(e(P-Q)\). Edges between successive positive depth levels have
length \(v(\pi)\), as do the edges from the root to the first
residue classes. Indeed, a point outside \(E_1\) has depth zero,
and within \(E_1\) the formal parameter \(z=-X/Y\) has
\(v(z)=-v(X)/2=e\). Include \(O\) and the three CM phases of both
signs of each mark, truncating only beyond the finite pairwise
contacts. The diagonal is the contact with \(O\).

For a pair \(P,Q\), put \(s=-1\) on the same axis and \(s=+1\)
on a transversal, and \(d_\zeta=e(P+s[\zeta]Q)\).
The local term for twice the Gram entry is
\[
\frac{s}{3}\big(2d_1-d_\omega-d_{\omega^2}\big).
\]
On axes this is the CM contrast from the same owner's earlier
pairing calculation, which supplied the numerical leading weights.
It follows from \(1+[\omega]+[\omega^2]=0\) by polarizing
the three global heights \(\widehat h(P-[\zeta]Q)\). At \(p\ge5\)
the invariant local height used there is \(e\), since the good
reduction model has \(t=X^3\). The same global identity with sums
chooses the opposite sign on transversals. Locally this second
contrast also gives the earlier packet Gram term.

To see this, suppose a transversal has excess \(x\) at its third
mark, let the primitive coefficient valuations of \(a,b,c\) be
\(0,0,\gamma\), and write \(V=v(D)\), \(m=v(a^3-b^3)\).
The chord formula gives
\[
x(P_a+[\zeta]P_b)=\frac{4N_\zeta}{c^2},\qquad
N_\zeta=(b^2+\zeta ab+\zeta^2a^2)^2-c^3(b+\zeta a).
\]
Its numerator is a unit for the unique phase
\(b\equiv\zeta a\), giving depth \(\gamma+V/6\).
For the other two phases, factor
\((b-\zeta a)(b^2+\zeta ab+\zeta^2a^2)=b^3-a^3\).
If \(V<3\gamma\), then \(2m=V\) and \(v(N_\zeta)=V\).
If \(V=3\gamma\), then \(v(N_\zeta)\ge3\gamma\).
If \(V>3\gamma\), then \(2m=3\gamma\) and, with
\(r=\overline{\zeta a/b}\ne1\),
\[
\overline{N_\zeta/c^3}
 =\bar b\big(4/(1-r)^2-(1+r)\big)=-\bar b\,r^2/3\ne0.
\]
Consequently the other two contacts coincide, and the difference
from the maximal contact is \(3x=\min(V,3\gamma)/2\).
If the pair has unequal depths, all three contacts equal the
smaller depth by the reduction filtration. If all depths are
equal and \(c\) is a unit, the numerator above is integral
and gives contact at most \(V/6\). When \(V>0\) in this case
all coefficients are units and the formal group gives contact at
least \(V/6\). When \(V=0\) all contacts are zero. Finally if
all depths are equal and \(c\) is a nonunit, \(V=0\) and
\(a^3-b^3\) is a unit, so all contacts equal \(\gamma\).
This proves agreement with the known packet term in every case.

The local packet matrix at \(19\) for \((20,1,19)\) has
diagonal \((0,0,1/3)\) and upper-left off-diagonal \(1/3\).
Its upper-left principal minor is \(-1/9\), which rules out
equality with a graph Laplacian or its Green operator on the
zero-eigenvalue complement extended by zero. The reduction
tree provides the contacts used by the signed formula.
[Baker, Payne and Rabinoff, *Nonarchimedean geometry, tropicalization, and metrics on curves*](https://arxiv.org/abs/1104.0320)

## 5. Checks and next calculations

**Numerical evidence with exact arithmetic.** PARI checked 10,385
line/prime records from 1,000 seeded random positive lines and
constructed all 16 type assignments on the fixed support
\(\{7,13,19,31\}\). On 227 eight-cube controls from the same
owner's earlier attack it checked 1,958 grid/prime records, including
the absolute packet tests, the projective fan tests and the paired
diagonal rule. The unit-exterior double support occurred nine times.
Over the two rational packets there were 105 nontrivial phase
incidences and 55 grids had an odd count. Other transversals and
the rationality of the hole are outside that count. Completing
one archived eight-cube grid over the real cubic field of its
hole root gave 2,214 diagonal and 8,856 off-diagonal exact
prime-place comparisons for the full \(9\times9\) matrix, using
PARI group operations over the compositum with
\(\mathbb Q(\omega)\). These grid checks concern residue characteristic
at least \(5\), with the full grid tested at primes dividing \(D\)
or an ordinate difference and a fixed set of small control primes.

~~~sh
nice -n 19 python3 -B exotic/tropical/check.py --gp gp
nice -n 19 python3 -B exotic/tropical/check.py --gp gp --grids grids.json
~~~

The second command accepts the archive or any JSON array of records
with a \(3\times3\) integer cube-value matrix in field **M**. The
default includes one control and the complete cubic-field check.

1. Use a Hilbert symbol with a nonrational input such as an oriented
   Eisenstein factor \(a-\omega b\) or a grid descent class over
   \(\mathbb Q(\sqrt D,\omega)\). Identify every off-support
   place in its reciprocity product. Then test whether the
   paired-diagonal identities cancel those places across all six
   transversals, retaining information at \(p\equiv1\pmod9\).
2. Compute the absolute lift of the projective grid fan by the
   discriminant graph. On each cone of the \(K_6\) fan its
   initial discriminant and the available residue labels can be
   computed in cluster coordinates. This would identify where
   all nine pole depths can be lifted uniformly and where the
   reduction tree has a transversal or axis collision.

The earlier Gram, same-axis and exotic studies are prior unpublished
work by the same owner. We checked their physics, Potts, packing,
lattice, theta, Klein, Coble, wildcard, anomaly, line ideals, marked
isogenies, hidden-cube search, Hecke and Selmer tracks before choosing
the packet symbols and reduction-tree contrasts. The underlying
threefold description of the transversal is also covered by
Cogolludo-Agustín and Libgober, Example 6.1. The local arguments are
independent of rank. [Cogolludo-Agustín and Libgober](https://arxiv.org/abs/1008.2018)
