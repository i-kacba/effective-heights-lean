# The eight-line degree test

**Proved here.** Suppose the distinct cell lines on a value plane consist of eight lines with a single ordinary triple point and otherwise double intersections. Every geometric root curve of genus at most one meeting the physical chart has value image of plane degree at most **648**. This applies over the algebraic closure, in particular on every rational plane of this type. Existence of a physical elliptic curve in this family is **open**.

**Proved here.** Work over the complex numbers. On the blow-up of the triple point write \(L\) for the pullback of a line and \(E\) for the exceptional curve. The geometric projective cube-root cover has the standard meridian group \(\mathbf F_3^8/\langle(1,\ldots,1)\rangle\): ratios of distinct line forms to a chosen one are independent modulo cubes by valuations. Take the quotient sending the three triple meridians to the standard basis vectors and the remaining five to
\[
 (-1,-1,0),\quad (1,0,1),\quad(0,1,1),\quad(1,0,-1),\quad(1,-1,1).
\]
Their total, including the basis, vanishes modulo three. Their directions are distinct and the exceptional meridian is the sum of the three basis vectors. At every crossing the two inertia vectors are independent, so the normalized quotient \(p:Y\to\operatorname{Bl}_O\mathbf P^2\) is smooth by the local cube-root coordinates. The reduced branch divisor \(B\) has class \(8L-2E\), nine rational components and 28 nodes (25 surviving line pairs and three exceptional intersections). The ramification formula and stratification by the number of local sheets give
\[
 K_Y=p^*((7L-E)/3),\qquad K_Y^2=144,\qquad
 e(Y)=27\big(4-9\cdot4/3+28\cdot4/9\big)=120.
\]
The canonical divisor is ample since \(7L-E\) is ample.

**Proved here.** Let \(C\subset Y\) be the strict image of a low-genus root curve. Its normalization has genus at most one. Set \(k=K_Y\cdot C>0\). Sabatino's inequality for an irreducible, possibly singular curve on a smooth surface, with empty logarithmic boundary, gives for \(0\le\alpha\le1\)
\[
 0\le \alpha^2(C^2+3k)/2-2\alpha k+216 .
\]
Indeed \(216=3e(Y)-K_Y^2\); the extra terms for a rational normalization are \(3e(C^\nu)(\alpha^2/2-\alpha)\le0\), which may be dropped. Hodge index gives \(C^2\le k^2/144\). Taking \(\alpha=2k/(k^2/144+3k)\) gives \(2k^2\le216(k^2/144+3k)\), hence \(k\le1296\). The pencil \(L-E\) is nef, so \(k\ge2(p^*L\cdot C)\), and \(p^*L\cdot C\) is at least the degree of the plane image. [Sabatino, Theorem 1.1(i)](https://arxiv.org/abs/1901.02541)

**Proved here.** This bounds the degrees to which the plane normalization and Kummer ramification test in the first report must be applied. It supplies no assertion of emptiness, rational-point count or result about nonplane surfaces. [Plane test](SPECIAL-SET.md) · [Refereed arrangement inputs](../../reviews/generic/REVIEW.md)

