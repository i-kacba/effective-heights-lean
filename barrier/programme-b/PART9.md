# Programme B IX. The eight words at 3 and the sharp determinant sectors

**Written proofs and exact certificates, pending independent referee.** None of the eight class-68 words is excluded by the six packet equations at 3. Each has a grid of nine distinct cubes over \(\mathbb Q_3\) in the required global row cosets after local closure, with the two participating zero-row marks different in \(E_2/E_3\). All eight also have such grids over \(\mathbb Q_2\). The two extra words at lower height pass both tests. For \(10:1\) a single rational rank-two tuple can approximate the local grids at \(2,3,401,\infty\) to any prescribed finite precision, satisfy the global word and row residues, and pass both published sieve primes. Its packet equations are approximated only to the requested precision. No rational board or mass share is claimed. [Part VIII and its referee](../../reviews/programme-b/REVIEW-PART8.md)

**Written theorem, uniform in the twist.** For a formal complementary row of minimum depth \(e\) and integral opposite row disks satisfying the depth hypotheses of §3, a primitive diagonal word forces \(a\equiv b\bmod 2^{3e}\) at 2 or \(a\equiv b\bmod 3^{3e-1}\) at 3. Every 3-adic twist having a point of order two admits an exact \(5:1\) grid when the row cosets may vary.

**Written theorem, conditional on the bounded census and its stated inputs.** A positive semi-magic square of nine distinct rational cubes of marked rank two has \(h/\mu\ge9\) for torsion-free marks and \(h/\mu\ge6\) for arbitrary marked torsion. Here \(h\) is the largest of the nine canonical heights and \(\mu\) the least positive height in their generated group. Section 4 gives a sector test in board parameters and the endpoint examples for the planar implication. The free and tagged censuses await review and import Prior results, including the earlier scalene rank-one and six-shape exclusions. The separate \(\mathbb Q_5\) and \(\mathbb Q_{11}\) exclusions of their late labels have been refereed. [Census and inputs](../../classical/coupled-packets/PART6.md) · [Referee at 5](../../reviews/rank2-uniform/REVIEW-PART5.md) · [Referee at 11](../../reviews/rank2-uniform/REVIEW-PART6.md)

## 1. Solving all six packets at 3

**Imported hypothesis for class 68.** On the minimal model \(E:y^2=x^3+17\) take \(A=(-2,3), B_1=(4,9)\), \(\Lambda=\langle A,B_1\rangle\), \(R=16A+8B_1\). This group is free of rank two. The row classification modulo \(72\Lambda\) is Prior, refereed in the earlier attack and imported here. We use its rows \(0,R,-R\), up to signs and permutations. The point \(R\) has order nine modulo \(72\Lambda\). The closure of \(72\Lambda\) at 3 is precisely \(E_2\). Indeed \(6A,6B_1\) have formal depths 1,2, so \(72A\) has depth two and generates \(E_2\) topologically under the formal logarithm. At 2 the corresponding closure is \(E_4\), since \(72A,72B_1\) both have depth four. [Named-class basis and rows](../../classical/rank2-classes/REPORT.md) · [Refereed depths and word restriction](../../reviews/programme-b/REVIEW-PART8.md)

**Local lifting lemma, proved here.** Let \(p=2\) or \(3\), \(E:y^2=x^3+B\) be integral, \(B\ne0\), and \(R_0=(x_0,y_0)\) integral with \(x_0\ne0\). Write \(E_e\) for the disk \(v_p(z)\ge e,\ z=-x/y\) at the origin and use \(e\ge2\). On this disk the elliptic logarithm \(\ell\) is an isometry onto \(p^e\mathbb Z_p\). Let \(a,b\ne0\), \(p\nmid b\). Fix \(C_1,C_2\in E_e\). There are rows \(C_i,P_i,Q_i\), indexed by columns \(i=0,1,2\), with
\[
 P_i\in R_0+E_e,\qquad Q_i\in-R_0+E_e,\qquad
 b(C_0+P_1)=a(C_1+P_0)                                      \tag{1}
\]
and all six packet equations, whenever \([a-b]R_0\in E_e\). This last condition is also necessary for (1) with these row cosets. Degenerate cells may occur for special parameters. Distinct cube cells for the cases used here are certified below.

To prove sufficiency put \(K^2=B,\ f=(y+K)/(y-K)\), with \(f(O)=1\). Define \(P_R(C)\) by its reading \(f(R)f(C)\), choosing the branch based at \(R=(x_R,y_R)\). For \(u=1/y(C)\), including \(u=0\) at \(O\), it has coordinates
\[
 Y=\frac{y_R+B u}{1+y_Ru},\qquad
 X=x_R\left(\frac{1-Bu^2}{(1+y_Ru)^2}\right)^{1/3}.            \tag{2}
\]
The cube root takes value one at zero. Write \(x(C)=v(z)/z^2,\ y(C)=-v(z)/z^3\), where \(v^3-v^2+Bz^6=0,\ v(0)=1\). The root \(v\) has integral coefficients. On \(z=p^{e-1}t\), the nonconstant terms of the radicand in (2) are divisible by \(p^{3(e-1)}\). Its chosen cube root defines an integral convergent restricted series on \(\mathbb Z_p\): at 3 the \(j\)-th binomial coefficient loses at most \(j+v_3(j!)\), and at 2 the exponent \(1/3\) is integral. This also applies when \(p\mid x_R\).

Let \(J_R(z)\) be the integral from zero of \((X/x(C))\omega(C)\), with \(\omega=dx/(2y)\) normalized at \(O\). It equals the formal logarithm of \(P_R(C)-R\). Indeed \(d\log f=-6K\omega/x\) gives the identity near zero, and exponentiating the integral gives the same analytic point on the disk by equality of the series. Here is a bound justifying exponentiation and contraction on the whole disk. The differential \(\omega/dz\) has integral coefficients and constant term one, also at 2, by the integral Weierstrass formal group. On \(z=p^{e-1}t\) the series for \(F(z)=(X/x(C))\omega/dz\) has coefficients divisible by \(p^{2(e-1)}\). For \(J_R(p^et)/p^e\), its coefficient of \(t^{j+1}\) therefore has valuation at least
\[
                   2(e-1)+j-v_p(j+1)\ \ge\ 2(e-1).
\]
Consequently \(C\mapsto J_R(C)\) takes values in \(p^{e+2(e-1)}\mathbb Z_p\), and increases the valuation of differences by at least \(2(e-1)\) in logarithmic coordinates. The expansion of \(\ell(z)=z+\cdots\) and its inverse are isometries on this disk. [Formal group and logarithm, Silverman IV §§4–6](https://doi.org/10.1007/978-0-387-09494-6)

Set \(P_i=P_{R_0}(C_i)\). For \(\{i,j,k\}=\{0,1,2\}\) put \(Q_j=-P_{P_i}(C_k)\). Its reading is \(1/(f(R_0)f(C_i)f(C_k))\), symmetric in \(i,k\). The two possible points agree since \(y\) determines \(x\) uniquely over \(\mathbb Q_2,\mathbb Q_3\). The rows therefore satisfy \(f(P_i)f(Q_j)f(C_k)=1\) on every transversal. In formal logarithms (1) reads
\[
 b\ell(C_0)-a J_{R_0}(C_0)
 = \ell([a-b]R_0)+a\ell(C_1)-bJ_{R_0}(C_1).                 \tag{3}
\]
The right side lies in \(p^e\mathbb Z_p\). Division by the unit \(b\) gives a strict contraction for \(\ell(C_0)\), with a unique solution throughout that disk. Reducing the group equation first modulo \(E_e\) proves necessity. If \(b\) is divisible by \(p\) and \(a\) is a unit, interchange the two rectangle diagonals.

**Exact results for the class-68 menu.** The table gives \(z(C_0)\bmod 3^9\) with \(R_0=R\), and \(z(C_0)\bmod 2^9\) with the choices below. The table uses the necessary ratios of VIII. The eight-word mass sector is \(m_0\ge h/120,\ h\ge148\), or \(h\ge120\) with the earlier attack's constant 0.354. The current Prior-free constant is 0.677. The last two rows cover the ten-word menu for \(120\le h<148\).

| \((a,b)\) | \(z(C_0)\bmod3^9\) | \(z(C_0)\bmod2^9\) |
|---|---:|---:|
| \((5,-4)\) | 16344 | 16 |
| \((7,-2)\) | 13707 | 48 |
| \((8,-1)\) | 414 | 80 |
| \((10,1)\) | 6201 | 320 |
| \((11,2)\) | 19152 | 496 |
| \((13,4)\) | 3393 | 400 |
| \((11,-7)\) | 7011 | 480 |
| \((13,-5)\) | 36 | 416 |
| \((14,5)\) | 6219 | 240 |
| \((14,-13)\) | 10881 | 432 |

Use \(z(C_1)=3^3,z(C_2)=3^4\) except in the last row, where their depths are four and five and their leading units are one. For all eight main rows \(C_0\) has depth two while \(C_1\) has depth three, so the two classes in \(E_2/E_3\) differ as VIII requires. At 2 use \(z(C_1)=2^7,z(C_2)=2^8\), swapping \(a,b\) when \(b\) is even. Take \(R_0=R\) except at \(10:1\), where \(R_0=R'=R+72A\) puts the result in the finer coset needed in §2. Direct addition gives depths \(4,5\) for \(9R,18R\) at 2, and six for \(9R'\). Thus the lemma applies with \(e=4\), or \(e=5\) for \(R'\).

**Reconstruction certificate.** To verify actual cube grids, the replay encloses \(z(C_0)\) modulo \(3^{110}\) and \(2^{260}\). It picks the unique next digit by the elliptic group law and checks the final residue independently in (3) with the formal logarithm. For readings \(r_{ij}=a_i/b_j\) with \(\prod a_i=\prod b_j\), set \(t=(e_1(a)-e_1(b))/(e_2(a)-e_2(b))\). The oriented nodes are \(t s/(t s-1)\) for \(s=a_i,b_j\), and their row-minus-column differences, normalized at cell \(00\), recover the cube values \(M_{ij}\). All denominators have nonzero certified values on the digit balls. At a nonsplit place conjugation sends \(s\) to \(1/s\), \(t\) to \(1/t\), and each node to its complement in 1. The normalized differences therefore belong to the base field. The replay verifies their cube classes, the sixth-power class of the discriminant and all nine marks by the forward four-arm formulas. After scaling the smallest valuation to zero, the largest valuation of any difference between two of the nine values is 27 at 3 for the eight main rows and at most 85 at 2. Thus the exact fixed points are inside disjoint cell-value disks. This proves local solubility for every listed ratio. A positive lower bound on the global mass of one ordinary pair does not follow from these local grids. [Grid inverse and forward formulas](../../classical/geometry/REPORT.md#2-a-four-dimensional-torus-and-the-degree) · [Replay](part9_local.py)

## 2. Simultaneous rational approximation for 10:1

**Proved here, including the shared factor at 2.** Join the local grids above to the positive real and 401-adic grids in VIII. Use global row cosets \(0,-R',R'\bmod72\Lambda\), negating all nine small-place marks to orient the two nonzero rows accordingly. At 3 the change \(R'-R=72A\) is in \(E_2\). The cyclic step \(G=[144]A\) generates \(E_5\) topologically at 2 and \(E_2\) at 3. At 401 it generates the original order-67 image on reduction, and \(67G=24[402]A\) has formal depth one. All targets lie in their prescribed translates of these subgroups.

At the first published sieve prime use the constant finite rows \(X,Y,Z\) from VIII. There \(G\) still generates the subgroup of odd order \(h_1=128102389311343951\). At the second sieve prime \(p_2=2305843009213695023\), the original subgroup order \(h_2=96076792050570626\) was even. Arbitrary 2-adic digits cannot simply be adjoined by CRT with that step. The new constant rows are
\[
\begin{split}
 X&=(1854888895136651493,849058652658234657),\\
 Y&=(407179467614913079,972498897973659296),\\
 Z&=(132687154561890247,1430754879010569133).
\end{split}
\]
All are nonflex, the trace \(y_Xy_Y+y_Xy_Z+y_Yy_Z+17\) vanishes, and \(X+Y\) has order three. The points \(X,Y+R',Z-R'\) are killed by \(h_2/2\), precisely the order of \(G\) in this cyclic group. The odd orders \(h_1,h_2/2,67\cdot401\) are pairwise coprime and prime to 6. At the first sieve prime, too, the row cosets are unchanged by replacing \(R\) by \(R'\). [Original grids, finite groups and sieve conditions](PART8.md#3-ratio-list-and-the-descent-test) · [Refined residue certificate](part9_sectors.py)

Use the eight independent targets \(U=S_2\) and the seven cells other than \(Z_{10},Z_{11}\). The target for \(U\) is in \(-R'+\langle G\rangle\) after finite reduction or local closure at each specified place. In each coset, CRT on the integer coefficient of \(G\) realizes arbitrary prescribed digits at \(2,3,401\) simultaneously with both sieve targets. After fixing them, the remaining real multiples are dense on the connected elliptic circle. Define \(Z_{11}=10U-Z_{00}, Z_{10}=U-Z_{01}\). This imposes the exact word, preserves the row residues since \(9R'\in72\Lambda\), and gives row \(Y\) in both sieve fields since \(9(X+Y)=O\). The chart can be selected to arbitrary precision by continuity. A nonzero rational zero-row cell in \(\mathbb ZA\) and an outer cell with nonzero \(B_1\)-coefficient give rank exactly two. This constructs rational point tuples. They satisfy the packet equations at the analytic places only to the requested precision. No rational board or global mass share is claimed.

**Scope of the existing mechanisms, proved here using VII.** For generic avoidance use the full rational congruence cosets of the eight free variables: after one solution from the cyclic step, they also permit variations in a finite-index subgroup of \(\Lambda\) at every fixed precision. Unconditional signed-pair collisions would give a word of length at most four, while the sole imposed primitive word has coefficient length 22. Nontrivial such equations and parallelisms can be avoided by a further congruence before real approximation, as in VII §3. Fix the noncorner cells with a nonzero minor, then vary \(Z_{22}\) in these same cosets along an independent direction. The fixed minor bounds the ambient index, so the generated maximum determinant grows without bound. The corner height dominates both squared axial diameters and their ratios to \(h\) tend to one. At 401 the eight finite reductions in VIII are distinct, of order 67. The lone pole gives no whole pole transversal, equal-mark or coherent-unit rectangle premise. Complete cell-line and gap depths vanish on the separated \(22\) pattern, and multiplication by 12 misses the nonzero reduction subgroup. This explains the failure of these predicates on the model. The relative mass and the global residual inequalities require a rational board. [Diameter and determinant argument](PART7.md#5-the-remaining-cases-and-an-exact-two-variable-test) · [Audit of the scope](../../reviews/programme-b/REVIEW-OBSTRUCTION.md)

## 3. What the local place forces on an arbitrary twist

**Unconditional necessary character test, from the chord identity.** For any \(B\ne0\) the class \(\chi(P)=[f(P)]\) in the splitting field modulo cubes is a homomorphism, extended at the flexes. On a physical rectangle with complementary corner \(C\), the two common products give \(\chi(S_1)=\chi(S_2)=-\chi(C)\). Thus \(3\nmid a-b\) forces \(\chi(U)=\chi(C)=0\), where \(S_1=aU,S_2=bU\) by Bézout. This holds after localization as well. If the common residue of the two sums in any group quotient has order \(k\), then \(k\mid a-b\). Neither input supplies a nonzero character or a common residue of order nine on every twist. [Descent proof](PART8.md#2-the-word-variety-and-its-components)

**Ordinary pair-sum congruence at 2 and 3, proved here.** Let \(p\in\{2,3\}\) and take any integral model \(E_B/\mathbb Q_p\) as in §1. For the two pairs write \(S_i=P_i+Q_i\) with \(P_i\) finite integral, \(u_i=v_p(x(P_i))\ge0\), \(x(P_i)\ne0\). Suppose both \(S_i\ne O\) are formal, \(m_i=v_p(z(S_i))\), \(d_i=m_i-u_i\ge1\), and their Cayley products agree. An exact primitive word \(bS_1=aS_2\) then forces
\[
 v_p(a/b)=u_1-u_2,\qquad
 \frac{b\,x(P_1)}{a\,x(P_2)}\equiv1\pmod{p^{\min(d_1,d_2)}}.       \tag{4}
\]
If the complementary mark is formal of depth \(n\ge1\), then \(d_i=3n-v_p(3)\) for both pairs. This also covers nonunit integral abscissae and bad integral models under the given depth hypotheses.

Indeed translation by a formal variable \(z\) takes \(-P_i\) to a point with abscissa \(x(P_i)+O(z)\) with integral coefficients. This follows by inserting \(x=v/z^2,\ y=-v/z^3\) in the chord formula, whose remaining denominator is \(v-x(P_i)z^2\). For \(z=x(P_i)t\), the series for \(x(P_i)/x(-P_i+S)\) and \(\omega/dz\) have integral coefficients and constant term one. Integrate \(d\log f=-6K\omega/x\) based at \(-P_i\). For \(v_p(t)=d_i\) and \(j\ge2\), \((j-1)d_i-v_p(j)\ge d_i\) except at \(p=j=2\). In this case the linear coefficient of the integrand after scaling is even: the linear coefficient of \(x(-P_i+S)\) in \(z\) is \(-2y(P_i)\) by \(dx=2y\omega\), and \(\omega/dz\) has no linear term. In fact \(\omega/dz=1-zv'(z)/(2v(z))\) has integral coefficients in powers of \(z^6\), by the equation for \(v\) in §1. The factor 2 cancels the integration denominator. The same estimate for \(\ell(S_i)/z(S_i)\) holds even on \(E_1\) at 2, since the nonconstant differential terms integrate with odd denominators there. Thus
\[
 \log\big(f(P_i)f(Q_i)\big)
 =\frac{-6K\,\ell(S_i)}{x(P_i)}\left(1+O(p^{d_i})\right).
\]
The logarithm is taken at the identity of the norm-one torus over the splitting field, with \(v_p(p)=1\). Exponentiation of the primitive converges there since \(v_p(6K)+d_i>1/(p-1)\). Equal logarithms and the exact word give (4). For the complementary pole, \(\log f(C)=2K/y(C)\,(1+o(1))\) with the parenthesis a unit since \(v_p(1/y(C))=3n\). Comparing valuations gives the asserted \(d_i\).

**Six-packet consequence on any twist, proved here.** Let the complementary row \(C_k\) be formal of minimum depth \(e\ge1\), and let \(P_i\) be the integral row above, with \(u_i=v_p(x(P_i))\). Suppose each of the six outer sums \(S_{ij}=P_i+Q_j\), \(i\ne j\), meets the depth hypothesis \(m_{ij}-u_i\ge1\). Put \(D=3e-v_p(3)\). From the six packet products, \(m_{ij}=u_i+3v_p(z(C_k))-v_p(3)\) for the remaining column \(k\). Because \(P_i-P_j=S_{ik}-S_{jk}\), that difference belongs to \(E_{D+\min(u_i,u_j)}\). Integral translation gives \(v_p(x(P_i)-x(P_j))\ge D+\min(u_i,u_j)\), hence all \(u_i\) agree and \(x(P_i)/x(P_j)\equiv1\bmod p^D\). The log ratio of \(S_{ij},S_{ji}\) is consequently 1 modulo \(p^D\). A primitive diagonal word through this complementary row therefore satisfies **\(a\equiv b\pmod{p^{3e-v_p(3)}}\)**. The exponents are \(3e\) at 2 and \(3e-1\) at 3. In particular at 3 the modulus is at least 243 if \(e\ge2\). The global row classification is needed to place a board in these disks. For the opposite placement of §1 the tested word uses the zero row as one of its outer rows. The replay compares all six depths and three log ratios in the complementary-zero-row placement on each of its 26 grids. [Independent referee of the class-68 specialization at 3](../../reviews/programme-b/REVIEW-PART8.md)

At 3 with two unit abscissae (4) forces \(a\equiv b\bmod3\) whenever the twist permits only one unit abscissa residue. Cubing a unit modulo 9 gives \(+1\) or \(-1\), according to its residue modulo 3. Squares modulo 9 lie in \(\{0,1,4,7\}\). For \(B\bmod9=0,3,6\), only \(x\equiv1\bmod3\) is possible. For \(B=1,2,5\) only \(-1\) is possible. For \(B=4,7\) neither unit is possible. For \(B=8\) both signs pass. These are restrictions on the ordinary integral disks in (4).

**Full local counterexamples, proved here.** Every 3-adic sextic twist with a local point of order two admits an exact nine-distinct cube grid with \(S_1=5S_2\), so \(3\nmid 5-1\). Indeed \(T_2=(\sqrt[3]{-B},0)\) exists precisely for \(-B\) a cube. Modulo sixth powers the four resulting classes are \(B=1,-1,27,-27\): the valuation modulo six is 0 or 3, and unit cubes are \(\pm(1+9\mathbb Z_3)\), with \(1+9\mathbb Z_3\) the sixth powers of units. For each representative take \(R_0=T_2+C_*\), \(z(C_*)=9\). Then \([4]R_0\in E_2\). Apply (1) with \(z(C_1)=27,z(C_2)=81\) and reconstruct the cells as in §1. The four certified roots \(z(C_0)\bmod3^9\), in the order above, are 18639, 1386, 16209 and 3816. A sextic scaling of the model preserves the word and rescales all four-arm abscissae and ordinates by the same weight-two and weight-three factors. On \(B=17\), in the same local sextic class as \(-1\), the \(5:1\) root is 11592. Even the excluded global word \(7S_1=13S_2\) has an exact local cube grid there, using \(z(C_1)=81,z(C_2)=243\), with root 16092. The last grid has \([6]R_0\) of depth three, incompatible with the required depth one of a nonzero class-68 row. This locates the class-specific step. The imported global rows put the sums in a common residue of order divisible by nine, or put two outer rows in opposite cosets of a prescribed nonformal point while the third row lies in \(E_2\). The formal, six-packet and differential identities themselves hold on general twists under their local hypotheses. The \(5:1\) example rules out a blanket mod-3 conclusion from full local incidence even on the same local curve. The \(10:1\) grid at 2 in §1 likewise has odd coefficient difference. A uniform global restriction could still use rationality or positivity. [Independent earlier pair-only example](../../classical/rank2-uniform/PART4.md) · [Full-grid certificates](part9_local.py)

## 4. The determinant cutoffs in height variables

**Sharp planar lemma, proved here.** In any Euclidean lattice of rank two scale the minimum squared length to one. For a generating set of labels write \(Q\) for their largest squared length and \(\Delta\) for their maximum pair determinant in the generated free lattice. Then
\[
       Q<9\ \Longrightarrow\ \Delta\le8,\qquad
       Q<6\ \Longrightarrow\ \Delta\le5.                              \tag{5}
\]
Both thresholds are optimal using this scalar alone. For comparison, Hadamard and the planar Hermite constant \(2/\sqrt3\) give the smaller cutoffs \(9\sqrt3/2\) and \(3\sqrt3\).

Extend a primitive shortest vector to a basis and subtract an integer multiple from the second. After sign changes the norm form is \(m^2+2t mn+c n^2,\ 0\le t\le1/2,\ c\ge1\). Replacing \(c\) by one only lowers the lengths, preserves the minimum one (the new form is still reduced), and leaves the integral determinants unchanged. At squared norm \(\le9\), completing the square in either coordinate after this replacement gives \(|m|,|n|\le3\), since \(3m^2/4,3n^2/4\le9\). Thus for \(d=6,9\) minimize over the finite pairs of such vectors of absolute determinant \(\ge d\), and \(0\le t\le1/2\), the larger of their two affine functions
\[
                      m^2+n^2+2tmn.
\]
Only the endpoints and the intersection of those two lines need testing. Exact rational arithmetic gives \(6,9\), respectively. Independently, split the interval at every root of \(m^2+n^2+2tmn=d\), enumerate the open disk at every cut and on each intervening interval, and take all pair areas. The two computations use separate candidate generation and agree. At \(t=1/4\) the vectors \((1,2),(2,-2)\) attain six with determinant six. At \(t=0\) the square-lattice pair \((3,0),(0,3)\) attains nine with determinant nine. One may add a basis within either disk, so taking the generated lattice cannot improve these endpoints. Sharpness concerns geometry of numbers. The endpoint labels alone do not realize packets. [Exact independent enumerations](part9_sectors.py) · [Previously refereed height lattice](../../reviews/programme-b/REVIEW.md)

**Board theorem and scope.** Apply (5) with the canonical-height pairing on the free part of the actual marked group. Attach each actual torsion offset before using the bounded exclusion. The censuses through free determinant eight and marked-torsion determinant five, including the two refereed whole-prime cuts, exclude all rank-two boards in the respective open height sectors. No determinant bound is an input on the board. The new intervals extend the previous floors 4 (free) and 2 (arbitrary torsion), or 3 for six distinct gap classes. They are the largest initial intervals certified by \(h/\mu\) and unrestricted planar lattice geometry. Extra arithmetic or individual pairings can give further sectors. For example, with known marked regulator \(\mathrm{Reg}\), any pair of heights \(h_i,h_j\) has determinant at most \(\sqrt{h_i h_j/\mathrm{Reg}}\), so one can use the two largest individual caps. The previous favourable-sector bound \(h/\mu<97\) gives only \(\Delta\le112\) (111 if the unrounded bound 96.817 is retained). [Earlier small-ratio results](PART5.md) · [Scope of the bounded census](../../reviews/rank2-uniform/REVIEW-PART6.md)

**Overlap with the ordinary mass sector.** The grouped word itself gives \(4h\ge \max(\widehat h(S_1),\widehat h(S_2))=\max(a^2,b^2)\widehat h(U)\ge\max(a^2,b^2)\mu\) whenever the common generator \(U\) is nontorsion. Among the eight class-68 words, only \((5,-4)\) can enter the free sector \(Q<9\), and even that requires \(Q\ge25/4\). The \(10:1\) ratio already forces \(Q\ge25\). Thus the sharp bounded exclusion and the local obstruction family make different demands on height.

**A check using only board data, proved here from refereed estimates.** In I §3 put \(c=\log5/6+\log3/3\), \(U=\log H+c\), \(M=\max(0.074,L/36-0.265,K_*-0.354)\), with the last common-depth constant and the uniform floor identified as Prior. Here \(L=\log|d|\), \(F\) is the common denominator depth, \(S=\log s-F\), \(\rho=\log H-\log|D|/6\) for the maximizing primitive packet \(D=ds^6\), and \(K_*\) is the common normalized finite depth on the primes of the gcd. Then \(h\le U,\ \mu\ge M\). With \(c_D=9\) for free marks or 6 for arbitrary torsion, the exact open sublevel of this certificate is
\[
              S+\rho < c_D M-L/6-F-c.                               \tag{6}
\]
It implies exclusion even without imposing \(S,\rho\le T\). One may replace \(M\) by the larger explicit Voutier–Yabuta row for the sixth-power-free coefficient, or \(U\) by the smaller of the preceding cap and \(\max_i h_{\rm Weil}(x_i^3/(16d))/6+\log3/3\). These refinements use board coordinates and class data without computing a basis or determinant. A failed check does not imply a large actual ratio. With *only* \(M=L/36-0.265\), (6) at six would require \(F+S+\rho<-1.59-c\), impossible since \(F+S\ge0\) and \(\rho\ge-\log3/6\) for positive packets. The constant floor \(0.074\) alone cannot give either cutoff when \(H\ge2\). [Pointwise inequalities and Prior inputs](REPORT.md#2-source-audit-for-the-heights) · [Referee](../../reviews/programme-b/REVIEW.md) · [Voutier–Yabuta, Theorem 1.2](https://arxiv.org/abs/1305.6560v4)

**Nonvacuity in board parameters, exact comparison.** The conic packet \(u=3,v=1\) gives \((a,b,c)=(12,4,13)\), \(D=d=-278343,\ s=1,\ B=16d=-4453488\). The constant additive rows with roots \(bc,ac,ab\), divided by their common gcd, yield a positive semi-magic board with **three** distinct entries. Its marks \(P=(208,-2132),Q=(624,-15444),P+Q=(192,1620)\) generate rank two. None of them is a double modulo 43, so the first two are independent modulo doubles there. The rational curve has trivial torsion (the valuation of \(B\) at 61 is one, excluding the rational 2- and 3-torsion possibilities). A primitive integral dependence would contradict reduction at 43. Here \(F=S=0,\ 0<\rho<T=L/6\), so this is also in the original favourable sector. The Tamagawa numbers at 13 and 61 are 3 and 1, with no other bad primes above 3. The negative-sign Voutier–Yabuta row gives
\[
 M=\log|B|/18-2\log2/9-\log3/4-.004>0.4178 .
\]
The three invariant fractions \(x^3/B\) have largest naïve multiplicative height 16384. Thus the individual cap gives \(U/M<4.748<6\) (the crude \((\log13+c)/M<7.66<9\)). The displayed bounds certify a nonempty parameter sector on actual positive rank-two boards when repetitions are allowed. The exclusion of nine distinct entries uses the bounded census. This example does not produce marked torsion or a nine-distinct board. [Conic construction](PART5.md) · [Group and integer checks](part9_sectors.py)

## Replay

**Exact certificate.** From the repository root in a Python environment containing cypari2, run

~~~sh
nice -n 19 python3 -B barrier/programme-b/part9_local.py
nice -n 19 python3 -B barrier/programme-b/part9_sectors.py
~~~

The first replay checks the digit disks both by coordinate addition and by formal logarithms, then reconstructs the nine distinct cube values and recomputes all nine marks. It checks the six depth identities and three log-ratio congruences in the complementary pole row on every grid. The second solves the planar optimization in two ways and checks the repeated-board and simultaneous sieve certificates. The census remains an external input.
