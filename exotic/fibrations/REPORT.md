# Pencils, threefolds, and low-genus curves on value planes

**Arithmetic.** There is an explicit irreducible nonlinear threefold of additive values on which only finitely many primitive positive nine-distinct rational cube grids occur, independently of Mordell–Weil rank. Section 3 gives its equations. Its complete physical locus projects first to a fixed genus-ten curve with **one** rational point, then to a genus-four curve, then to finitely many value lines. A second nonlinear threefold meets the physical real chamber and has an empty physical rational locus by Fermat at exponent three. A class of linear threefolds, including one containing Boyer's eight-cube example, also has finite physical rational loci.

**Geometry.** On every complex value plane with nine different cell lines and no triple intersection, the smooth root surface contains **no rational curves**. There are at most three elliptic **value** images. For a plane defined over \(\mathbf Q\), every elliptic **root** image has degree at most **54** in \(\mathbf P^8\). The example in §4 has no elliptic or rational curves anywhere. This strengthens the positive-Segre-number conclusion of the preceding [report](../generic/REPORT.md).

**Evidence.** Written proofs, with exact finite checks for the example and the archived grids. The new material awaits independent review. The genus-ten fixed-line argument, the translated-row curves and the zero Albanese of the plain fourfold build on the same owner's earlier attacks. The arithmetic conclusions are for each specified threefold. No uniform bound on the height of its points is asserted.

## 1. Where the planes are, and what varies

Write \(V=\mathbf Q^6/\mathbf Q\mathbf1\), \(A_{ij}=P_i-Q_j\). For four selected cells \(S\) let \(F_S:V\to\mathbf Q^4\) evaluate their actual values, let \(r\) be its rank and \(K=\mathbf P(\ker F_S)\). A value plane \(T\) has four distinct concurrent restricted lines precisely when \(F_S(T)\) is a projective line \(L\) on which the coordinate functionals have four distinct zeros. In particular no coordinate vanishes identically. Use rational linear spaces throughout for statements about rational points. The resulting target is the **actual** curve \(C_L\subset\mathbf P^3\) cut out by the two linear equations for \(L\), applied to the four cubed coordinates. A rational root grid projects to its four rational roots on \(C_L\). The degree-27 cover of \(L\) has four branch points of order three and genus ten. Diagonal rescalings by arbitrary rationals may change its rational twist. [Descent and genus calculation](../generic/REPORT.md)

Label cells \(0,\ldots,8\) in additive row-major order. The counts under row and column permutations and transposition follow either by connected blocks of the bipartite graph or by the supplied enumeration. “Zeros at center” counts all vanishing cells at the generic concurrence, before restriction. [Incidence certificate](check_families.py)

| Four cells | Orbit size | \(r\) | Zeros at center | Dimension of plane family | Dimension through one physical point |
|---|---:|---:|---:|---:|---:|
| 0,1,2,3 | 36 | 4 | 6 | 4 | 2 |
| 0,1,3,4 (rectangle) | 9 | 3 | 4 | 5 | 3 |
| 0,1,3,5 | 36 | 4 | 6 | 4 | 2 |
| 0,1,3,8 | 36 | 4 | 5 | 4 | 2 |
| 0,1,5,8 | 9 | 4 | 4 | 4 | 2 |

For a forest \(r=4\), \(K\) is a point and \(T=\overline{F_S^{-1}(L)}\) is uniquely determined by a line in \(\mathbf P^3\), an open subset of \(\operatorname{Gr}(2,4)\). For a rectangle \(r=3\), \(K\) is a line and \(L\) can be any eligible line in the rectangle value plane \(a+d=b+c\). Its inverse image is a hyperplane \(H_L\); inside it take any plane meeting \(K\) in exactly one point. This gives dimensions \(2+3=5\). Through a given physical point \(x\) choose a line \(L\) through \(F_S(x)\), that meets none of the six loci where two selected coordinates vanish. This removes a proper closed subset of choices. For rectangles additionally choose \(T\subset H_L\) through \(x\). Every physical value point, including rational ones with rational choices of \(L,T\), is covered for **every** quadruple; the unions are dense in \(\mathbf P^4\). More exactly, away from \(K\) the union for a given quadruple omits exactly the points with two or more selected entries zero. The center \(K\) itself is covered: choose a general \(L\), and in the rectangle case a plane with its prescribed intersection on \(K\).

**Moduli.** The cross-ratio of the four branch points varies in both incidence types. For a forest the four pencil forms are arbitrary. For a rectangle take \(a=uS,\ b=vT,\ c=S+T,\ d=(1-u)S+(1+v)T\) in \(a+d=b+c\). Vary \(u,v\) away from zero and collisions. A fixed geometric genus-ten curve has finite automorphism group; hence it has only finitely many order-27 deck groups, their quotients and marked branch cross-ratios. Thus the curve generally varies even geometrically. For a *fixed* rectangle image line \(L\), the entire three-dimensional family of planes inside \(H_L\) has literally constant target. Faltings gives finitely many value **planes** in \(H_L\); finiteness of points on those surfaces needs another argument.

For a prescribed arithmetic isomorphism class there are only finitely many rational **rectangle image lines** \(L\), even allowing unmarked isomorphisms. Indeed, on a fixed genus-ten curve there are only finitely many possibilities for the deck subgroup and its four ordered reduced branch fibers. Once identified, each coordinate ratio has divisor equal to the difference of the corresponding two reduced fibers. Ratios on two rational models with these data therefore differ by rational constants. Starting from one rational model with unscaled binary forms \(\ell_i\), the permitted root-coordinate dilations \(d_i\) must satisfy \(\sum_i\epsilon_i d_i^3\ell_i=0\) identically, with fixed rectangle signs. These are two linear conditions on the four \(d_i^3\). Their solution line has four distinct coordinate zeros: its complementary \(2\times2\) minors are the nonzero minors of the coefficient matrix of the \(\ell_i\), up to signs. Its root cover is another smooth genus-ten curve. Faltings gives finitely many projective rational dilations. Over the forest locus, by contrast, *any* diagonal rational root dilation is permitted. The following sections give isotrivial families in which one obtains genuine threefold finiteness.

## 2. A computable direction curve and linear threefolds

Use the ordered value line \(L_*\) with coordinates
\[
 [A:D:(A+D)/2:(A+7D)/8].
\]
The four forms have distinct zeros. Its genus-ten curve has
\[
                  C_{L_*}(\mathbf Q)=\{[1:1:1:1]\}.
\]
In fact the first three roots satisfy \(x^3+y^3=2z^3\). This projective cubic has rational points \([1:1:1]\) and \([1:-1:0]\) only. Its elliptic model is \(Y^2=X^3-27\), of rank zero and torsion \(\{O,(3,0)\}\). On \(z\ne0,x+y\ne0\) the coordinates are \(X=6z/(x+y)\), \(Y=9(x-y)/(x+y)\). At the second point the fourth root would satisfy \(w^3=-3x^3/4\), which is impossible for \(x\ne0\). All surviving rational diagonal root scalings or permutations give equally explicit directions. Unrelated twists require their own arithmetic. [LMFDB 36.a3](https://www.lmfdb.org/EllipticCurve/Q/36/a/3) · [PARI/GP check](direction.gp)

For example, for **every forest** \(S\) and every prescribed four nonzero rational roots \([r_1:r_2:r_3:r_4]\), take the image line \(\operatorname{diag}(r_i^3)L_*\). The unique rational four-root direction is now exactly \([r_1:r_2:r_3:r_4]\). Therefore a fixed arithmetic curve can occur over *all* four-root tuples as its embedding varies. Forgetting the embedding would erase the arithmetic information.

**Linear threefold finiteness.** Impose a linear relation on three values \(a,b,c\) in one additive row (or column), with three nonzero coefficients. If the associated diagonal ternary cubic has finitely many rational points, there are only finitely many primitive positive distinct rational grids on the resulting hyperplane. Project to the three roots, then fix one of the finitely many projective triples and normalize it to \((u,v,w)\). Each further row consists of cubes \(x^3,y^3,z^3\) with
\[
 x^3=s+u^3,\quad y^3=s+v^3,\quad z^3=s+w^3 .
\]
This fixed translation curve has genus ten: over the \(s\)-line its three independent cube radicals branch at the three distinct negatives of the original cubes and at infinity. Faltings gives finitely many choices for each remaining row. This is a fixed **row triple**; fixing only the ratio of two gaps allows varying twists. A concrete family with known first directions has equation
\[
      a/u^3+b/v^3=2c/w^3,\qquad 0<u,v,w\in\mathbf Q\ \text{distinct}.
\]
Its unique physical row direction is \([u:v:w]\) in roots. This hyperplane is also swept out by the planes whose forest \(S\) consists of that row and one extra cell: use \(L_*\), scale the first three root coordinates by \(u,v,w\), and vary the fourth rational root scale. Geometrically the family sweeps the hyperplane; arithmetically the rank-zero quotient and the translated-row argument handle even points over special directions.

## 3. A nonlinear threefold with finite physical rational locus

Use \(a=A_{00}, d=A_{22}, b=A_{01}, c=A_{10}\), a rank-four forest. Let \(Y\) be the value-space closure of the inverse images of the lines
\[
 [a:d:b:c]=[A:64D:t^6(A+D)/2:(t+1)^3(A+7D)/8],\quad [A:D]\in\mathbf P^1.
 \tag{1}
\]
For \(t\ne0,-1,\infty\), scale the four roots by \(1,4,t^2,t+1\) respectively. The direction curve is \(C_{L_*}\) over \(\mathbf Q(t)\). The image in \(\mathbf P^3\) is an irreducible surface: \([A:D]\) is recovered from the first two coordinates, and \(t\) varies nontrivially. Its section at a general \([A:D]\) is nonlinear because \(1,t^6,(t+1)^3\) are independent. Its cone \(Y\) from \(\mathbf P(\ker F_S)\) is consequently an irreducible nonlinear threefold. It meets the physical real chamber: take \(A=D=1,t=3/2,A_{02}=28,A_{20}=37\). The remaining values are determined by additivity and are positive and pairwise distinct.

**Rationality of the ruling.** At any physical rational value point of \(Y\), write \(a=A,d=64D\) with positive \(A,D\). Then
\[
   U=2b/(A+D)=t^6>0,\qquad V=8c/(A+7D)=(t+1)^3>0
\]
are rational. Some finite complex \(t\) satisfies both equations: on this chart the parameter curve is the affine image of \(t\mapsto(t^6,(t+1)^3)\), which is closed since the parameter is integral over \(\mathbf Q[t^6]\). Limits over varying \([A:D]\) add nothing on the chart since after the displayed invertible rescalings it is a product. For a nonreal \(t\) in the upper half-plane with \(t^6>0\), its argument is \(\pi/3\) or \(2\pi/3\). The argument of \(t+1\) lies strictly between zero and \(\arg(t)\), incompatible with \((t+1)^3>0\). Conjugation handles the lower half-plane. Every conjugate of \(t\) is therefore real, and the positive real cube root of \(V\) is unique, so \(t\in\mathbf Q\). In particular \(t\ne0,-1\). Generically the parameter is recovered rationally also over \(\mathbf C\): a second reading would have \(t'=\zeta t,\ t'+1=\eta(t+1)\), with \(\zeta^6=\eta^3=1\), forcing equality or one of finitely many constant parameters.

For a full cube grid, divide the four actual roots by \(1,4,t^2,t+1\). The result is a rational point of \(C_{L_*}\); hence \(A=D\). Normalize by the first root. The missing rectangle corner \(A_{11}=b+c-a\) supplies a rational point of
\[
                      h^3=t^6+(t+1)^3-1 .
\]
The sextic is squarefree; the reproducible GP check gives its gcd with its derivative. Its degree-three cover of the \(t\)-line branches at six simple zeros, with no branching at infinity, so its smooth normalization has genus four. Faltings leaves finitely many parameters. For each, the four selected values have fixed projective ratios; their inverse image is one rational value line. The line lemma and Faltings finish the proof. Only this first genus-ten direction set was determined effectively. [Line lemma](../generic/REPORT.md) · [Polynomial check](direction.gp)

**Scope of maps to curves.** The root components dominating \(Y\) admit the rational map to \(C_{L_*}\) just constructed, since the four adjusted root functions give the map at the generic point and \([A:D]\) varies. On the full smooth proper grid model every rational map to a positive-genus curve is constant: composition with the Abel–Jacobi embedding factors through its zero Albanese after resolution. A plane with nine cell lines in general position likewise has zero Albanese: its smooth root surface is a complete intersection of six cubics in \(\mathbf P^8\), and Lefschetz gives \(H^1=0\). For a cover with Albanese isogenous to \(E^m\), a genus-\(g\) target requires its Jacobian to be a quotient isogenous to \(E^g\), \(g\le m\). This condition alone does not construct a map. The reviewed multiplicities are nine on the sixth-root cover and \(3,6,13,35\) on the specified gap covers. The incidence classification in §1 exhausts planes whose pencils are induced by four actual cell coordinates; a classification of arbitrary maps on arbitrary nonlinear subvarieties or branched covers is not established. [Multiplicity referee report](../../reviews/multiplicity/REVIEW.md)

**An effective empty threefold.** In (1) instead take \(b=t^6(A+D)\) and \(c=(t+1)^3(A+7D)\), keeping \(a=A,d=64D\). The same irreducibility, nonlinearity and rationality-of-\(t\) proof applies to the whole positive chart. It meets that chart with nine distinct values, for example at \(A=D=1,t=3/2,A_{02}=28,A_{20}=37\). Now the first three adjusted roots satisfy \(x^3+y^3=z^3\), which has no nonzero rational solution by Fermat's theorem at exponent three. Indeed the full direction curve has just \([1:0:1:1]\) over \(\mathbf Q\): at \(A=0\) the fourth coordinate needs a cube root of 7, and at \(A=-D\) it needs a cube root of \(-6\) relative to \(A\). Thus the physical rational locus on this particular nonlinear threefold is **empty**, with no ineffective step.

**Through any prescribed rational cube grid.** More generally choose the four positive distinct selected roots \(r_a,r_d,r_b,r_c\) of any proposed grid and a positive rational \(\lambda\). In (1) replace the four root scalings by
\[
       r_a,\qquad r_d,\qquad r_b t^2,\qquad r_c (t+\lambda)/(1+\lambda).
\]
The threefold contains the prescribed grid at \(A=D,\ t=1\). Positivity again makes \(t\) rational: adding any \(\lambda>0\) gives the same strict decrease of argument used above. At the unique rational direction the residual polynomial is
\[
        r_b^3t^6+r_c^3((t+\lambda)/(1+\lambda))^3-r_a^3.
\]
It is squarefree except for finitely many \(\lambda\): as \(\lambda\to\infty\) the coefficients tend to those of \(r_b^3t^6+r_c^3-r_a^3\), which is squarefree since \(r_a\ne r_c\). Its discriminant is therefore a nonzero rational function of \(\lambda\). The threefolds for positive \(\lambda\) are distinct: on a fixed general \([A:D]\) at \(b=0\) the finite chart forces \(t=0\), and the remaining normalized coordinate is \((\lambda/(1+\lambda))^3\). Thus **every** physical rational cube grid would lie on infinitely many different explicitly constructible nonlinear threefolds, **each** with a finite physical rational locus. Neither finiteness nor a common height bound follows for their union.

On a component of the surface with a **fixed entire row**, normalization by that row's first root identifies the two remaining rows with two independent points on the same translated-row genus-ten curve \(C\). The open surface is birational to \(C\times C\). Every dominant map from it to a curve \(D\) of genus at least two comes from one factor: a rational map extends on the smooth product (exceptional rational curves have constant image). If its restriction to a general first-factor slice is nonconstant, the maps \(C\to D\) on those slices belong to the finite de Franchis set and are constant as a family; otherwise the map factors through the second projection. Conversely every map from a factor supplies one. Without a restriction on new ramification, every curve over \(\mathbf Q\) can occur after some finite cover of \(X\): base-change a geometrically integral general hyperplane pencil by a nonconstant map from the desired curve to \(\mathbf P^1\). Regularity of the generic fiber field over \(\mathbf Q(t)\) ensures connectedness. Rational grid points need not lift through that base change.

## 4. Every nine-line plane without triple points

Work over \(\mathbf C\). Denote the nine dual points of the cell lines by \(p_1,\ldots,p_9\). They are distinct, with no three collinear. Any value line outside the arrangement meets at least five distinct cell-zero points, since at most two lines pass through one point. A branch line meets the other eight in eight distinct points. The Kummer genus calculation thus excludes every linear value image of a rational or elliptic root curve, even on the boundary.

### The equality case of the Wronskian

Let \(f:B\to\mathbf P^2\) be the value map from the smooth normalization of a nonlinear root curve of genus \(g\le1\), and \(d=\deg f^*O(1)>0\). Its three-dimensional base-point-free linear series has Wronskian of degree \(3d+3(2g-2)\). Each cell divisor pulls back with orders \(v\) divisible by three. At a marked contact the Wronskian weight is at least \(v-2\). At two simultaneous contacts of orders \(v,w\), the two independent line forms and a nonvanishing form give weight at least \(v+w-3\) (row reduction can only raise the sorted orders). Thus paying \(v-2\) for each imposes a strict extra unit at a double contact. These are all cases. Since \(v-2\ge v/3\), the total budget is at least \(9d/3=3d\). This excludes genus zero. In genus one equality forces every marked contact to be a disjoint ordinary flex, with vanishing sequence \(0,1,3\) and contact three. At every other point the sequence is \(0,1,2\). In particular \(f\) is immersive. This application uses the usual Plücker formula for a linear series. [Eisenbud–Harris, *Limit linear series*, §1](https://doi.org/10.1007/BF01389094)

The map \(B\) to the normalization \(B_0\) of its value image is consequently unramified. Riemann–Hurwitz gives \(g(B_0)=1\). Put \(D=\deg f(B)\), so each marked line has \(D/3\) flex contacts on \(B_0\). The Gauss map from \(B_0\) to the dual plane is birational onto its image \(G\) in characteristic zero (biduality): if the tangent covector is λ, the identities λ·f=λ·f′=0 imply λ′·f=0, recovering the original point from the generic tangent of the dual. Its three sections are the \(2\times2\) first-jet minors of the value coordinates, in \(O(1)^2\otimes K_{B_0}\); immersion gives no base points. Therefore \(\deg G=2D\). Each ordinary flex induces an ordinary cusp branch on \(G\): locally the tangent to \((z,az^3+O(z^4))\), \(a\ne0\), has dual coordinates of respective orders two and three. The \(D/3\) branches over each \(p_i\) give multiplicity \(k=2D/3\) there. They are all the branches there since every contact of that line was counted.

### The cubic through the nine dual points

There is a plane cubic \(E\) through all \(p_i\) by dimension. If it is reducible, its line component contains at most two of the nine points, so at least seven are on the remaining conic. Bézout excludes \(G\), since \(7k>2\deg G=6k\) and the elliptic \(G\) cannot be a conic component. If \(E\) is irreducible but singular at a marked point, its total intersection with \(G\) would exceed \(9k=3\deg G\), again impossible. Otherwise \(E\) is integral and smooth at all nine points. It has degree three whereas \(G\) has even degree.

Blow up the nine points to obtain \(S\). Write \(F=3H-\sum E_i=-K_S\), the class of the strict cubic \(\tilde E\), with \(F^2=0\). The strict dual curve \(\tilde G\) has class \(kF\) and is disjoint from \(\tilde E\). In particular the period \(\eta=O_{\tilde E}(F)\in\operatorname{Pic}^0(\tilde E)\) is torsion. Let \(m\) be its exact order. The following argument includes the singular integral cubic case. It is the usual Halphen-pencil description. [Cantat–Dolgachev, Proposition 2.2](https://arxiv.org/html/1106.0930#S2)

For \(0\le j<m\), \(h^0(jF)=1\): restrict successively to \(\tilde E\), using that a nontrivial degree-zero line bundle on an integral projective curve has no nonzero section. On this rational surface Riemann–Roch gives \(\chi(jF)=1\) and \(h^2(jF)=0\), so \(h^1((m-1)F)=0\). At \(j=m\) restriction therefore supplies a section nonvanishing on \(\tilde E\). The pencil \(|mF|\) is base-point-free, generated by this section and the divisor \(m\tilde E\). The irreducible \(\tilde G\), having intersection zero with a fiber, is contained in a fiber. Hence \(k\le m\) by plane degree. Its effective class is \(kF\) and its support differs from \(\tilde E\), so \(k\ge m\) by the preceding dimension calculation. Thus \(k=m\), and \(\tilde G\) is the whole reduced fiber (any residual effective divisor would have zero class). Its arithmetic genus by adjunction is one; its geometric genus is one, so it is smooth.

On each exceptional line \(E_i\simeq\mathbf P^1\), the pencil induces a map of degree \(m\). Every intersection with the fiber \(\tilde G\) has multiplicity two, from the ordinary cusp branches on \(G\). Their strict transforms are distinct on \(E_i\) since \(\tilde G\) is smooth. Thus \(m\) is even and each candidate fiber consumes \(m/2\) of the \(2m-2\) ramification budget of this **same** exceptional-line map. There are at most \(\lfloor4-4/m\rfloor\le3\) such fibers. Biduality gives at most three elliptic value images. This gives a finite procedure for any plane with a known period: form \(|mF|\), compute the common fiber values with these even contacts on the nine exceptional lines, take the indicated plane duals and check their Kummer lifts. Odd order or infinite order gives an empty list immediately.

The projective Kummer cover has at most \(3^8\) sheets. Its restriction from a root component to \(B_0\) is an unramified elementary-abelian 3-cover, since the base field contains the cube roots of unity and the field is generated by cube roots of the cell ratios. Every free deck transformation of an elliptic curve is a translation, as an automorphism with nonidentity linear part has a fixed point. Hence the degree \(e\) is at most \(\#B[3]=9\). For any complex plane of this type there are at most \(3\cdot3^8=19683\) elliptic root images. Moreover \(D=3m/2\), and the root degree is \(eD/3=em/2\). On a rational plane choose \(E\) over \(\mathbf Q\). If its cubic system has projective dimension at least one, either a reducible cubic rules out \(G\), or a second cubic restricts to a section of the period bundle giving \(m=1\) (two distinct integral cubics meet exactly at the nine simple base points). In the remaining case the unique integral cubic is defined over \(\mathbf Q\). For smooth \(E\) the rational torsion order \(m\le12\) by Mazur. For an integral singular cubic its generalized Jacobian is additive or a one-dimensional torus splitting over a quadratic extension; rational torsion then has order at most six. Thus **54 bounds elliptic root-image degrees uniformly over all rational planes satisfying the nine-line condition**. This bound concerns embedded images over the algebraic closure, not degrees of their multiple parametrizations. [Mazur, *Modular curves and the Eisenstein ideal*](https://doi.org/10.1007/BF02684393)

### A completely empty list

Take cell forms with coefficient vectors \(r_i+s_j\) on a plane, with
\[
 (r_i)=((5,1,2),(17,-3,4),(40,2,-1)),\quad
 (s_j)=((1,0,0),(3,4,1),(8,-2,5)).
\]
At the first coordinate vector the values are positive and distinct. All 84 triple determinants of these nine dual points are nonzero. The cubic evaluation matrix has rank nine modulo 13, 17 and 19. At each prime the unique cubic through the reductions is smooth over the algebraic closure: its three partial derivatives, multiplied by all degree-two monomials, span the full degree-four piece. Exact point counts at the three primes are **20, 26, 27** respectively. Hence the unique cubic over \(\mathbf Q\) is smooth and has trivial rational torsion (injectivity of torsion reduction for good primes \(p>2\)). Its period is nonzero, because a trivial period would give a second cubic by the restriction sequence above. The period is therefore nontorsion. The entire root surface has no rational or elliptic curves. This statement includes curves with no real points. [Exact certificate, stock Python](check_plane.py)

## 5. Original semi-magic order and data

One reindexing is \(B_{ij}=A_{i+j,i-j}\) with indices modulo three. Here \(B\) is the original semi-magic table, \(A\) the additive table. Every row and column of \(B\) traverses each additive index once; the inverse follows from the equal dimension five of the two linear spaces in characteristic zero. In particular a frozen additive row or column is one **cyclic diagonal** of the original board. For any specified forest plane the membership test in terms of actual board entries is just the two equations cutting out \(L\) applied to \(B_{2(r+s),\,2(r-s)}\) at the four selected \((r,s)\). For a rectangle one equation holds by semi-magic, the other specifies \(H_L\), and the individual plane has one more independent linear equation. Allowing the plane to vary imposes no extra condition on a physical board.

The supplied data contain the five determining values for each of 227 primitive eight-cube grids from the same owner's earlier attacks, ordered up to row and column permutations and transposition. A multiplicity column reproduces the separate 400-grid labelled/scaled sample, which reduces to 73 of those primitive representatives. All 227 have eight genuine cubes and nine different positive values. Every board lies on a permissible plane for each of the 126 cell selections; 70 selections per board avoid its unique noncube. Testing all 72 orientations, the linear threefold of §2 with \((u,v,w)=(24,55,206)\) contains **4/227** representatives (**71/400** counted with sample multiplicity). The row \((72,165,618)\) of the classical example motivated that choice, so these frequencies are descriptive. Both the nonlinear threefold (1) and its effective empty companion contain **0/227** (**0/400**), tested on the full values, even when the noncube is one of the selected cells. This checks membership in the geometric threefold via the rationality argument for \(t\), independently of applying the genus-ten theorem to a near-solution. [Data](near_grids.csv) · [Membership tests](check_families.py) · [Boyer, *Some notes on the magic squares of squares problem* and cube examples](https://cs.uwaterloo.ca/journals/JIS/VOL11/Boyer/boyer-new.pdf)

In this convention, (1) reads \(a=B_{00}, d=B_{20}, b=B_{21}, c=B_{22}\). The extra cube in the genus-four step is \(B_{10}=B_{21}+B_{22}-B_{00}\), by the common sums of the bottom row and first column. The three top additive-row entries in §2 occupy \(B_{00},B_{21},B_{12}\).

## Reproduction and limits

From this directory:

~~~sh
nice -n 19 python3 -B check_plane.py
nice -n 19 python3 -B check_families.py
nice -n 19 gp -fq direction.gp
~~~

The rank-zero step and the plane without low-genus curves are explicit. The rational points of the residual genus-four curve in §3 and the final finite menu of physical lines have not been enumerated. The degree bound 54 is uniform on the nine-line rational planes, and gives no bound on rational-point heights there. The most direct next arithmetic step is the determination of the rational points of \(h^3=t^6+(t+1)^3-1\); the geometric one is to solve the even-period condition for planes actually cut out by the \(K_{3,3}\) arrangement.
