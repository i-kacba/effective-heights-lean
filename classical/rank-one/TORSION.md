# Rational torsion in the rank-one packet proof

The required conclusion is `∀ (L : Line) (P : CyclicPresentation L), OffsetFamily L P`. The proof uses the order bound for the three offsets, the affine formulas at orders two and three, and exclusions of two fixed coefficient classes.

## Order at large primes

For a fixed rational torsion point \(T\) of order \(n\), choose a bound on the denominators of the coefficient and the coordinates of the finitely many points \([i]T\), \(0\le i<n\). Also bound the absolute numerator of the nonzero coefficient. At a prime larger than all these bounds and larger than three, every affine point of this particular cyclic group has a smooth affine residue. The generator supplies the affine anchor for the point-law specialization.

If a point has an affine residue and also specializes to infinity, it is the identity. Indeed, a finite point in the infinity chart has \(1/y\) of residue zero, contradicting \(y(1/y)=1\) when \(y\) has an affine residue. Applying this to the multiples shows that the reduced generator also has order \(n\). The proof uses reduction only for this finite group and these sufficiently large primes.

If \(p\equiv2\pmod3\), cubing permutes \(\mathbb F_p\), with inverse exponent \((2p-1)/3\). Each ordinate determines one abscissa and there is one point at infinity. Therefore \(n\mid p+1\) for all sufficiently large primes in this progression. Mathlib’s `Nat.forall_exists_prime_gt_and_modEq` supplies primes congruent to \(5\bmod12\) and \(5\bmod9\), bounding the multiplicities of two and three by one. For each prime \(\ell\ge5\), the simultaneous congruences \(p\equiv2\bmod3\), \(p\equiv1\bmod\ell\) exclude \(\ell\mid n\). This gives \([6]T=O\).

## Turning the order bound into the offset alternatives

Write \(T=U+V\), where \(U=[3]T\), \(V=-[2]T\), \([2]U=O\), and \([3]V=O\). A nonzero \(U\) has ordinate zero and its abscissa satisfies \(e^3=-k\). The tangent formula for a point killed by three gives either \(x=0\) with ordinate \(m^2=k\), or \(x^3=-4k\).

In the second case the point's ordinate gives a nonzero \(s=y/(3x)\) with \(k=-432s^6\). Rescale the coordinates of a rational point to \(Y^2=X^3-432\), where \(X\ne0\). The identity
\[
  \left(\frac{36+Y}{6X}\right)^3+
  \left(\frac{36-Y}{6X}\right)^3=1
\]
and the rational form of Mathlib's `fermatLastTheoremThree` force \(Y=\pm36\) and \(X^3=1728\). The original rational point is then killed by three. The presentation's nontorsion generator rules out this coefficient class.

If there is a nonzero \(U\) and a nonzero \(V\) among the offsets, \(k\) is both a cube and a square. Thus \(k=s^6\) with \(s\ne0\). The one remaining classical input is `MordellOneAbscissa`:
\[
  \forall x,y\in\mathbb Q,\qquad
  y^2=x^3+1\ \land\ x\ne0\ \land\ y\ne0\quad\Longrightarrow\quad x=2.
\]
The data accompanying J. E. Cremona’s *Algorithms for Modular Elliptic Curves* (2nd ed., 1997) give rank zero and torsion order six for curve 36a1 with model \([0,0,0,0,1]\). The six points \(O,(-1,0),(0,\pm1),(2,\pm3)\) exhibit the whole group and imply the input. The Cremona and LMFDB records are external evidence for this fixed curve. [Cremona’s elliptic curve data, row 36a1](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.00000-09999) · [LMFDB 36.a4](https://www.lmfdb.org/EllipticCurve/Q/36/a/4)

On the scaled model of coefficient \(s^6\), the input and the tangent formula show that every rational affine point with both coordinates nonzero doubles to an abscissa-zero point and is therefore killed by six. The zero-coordinate cases are killed by two or three directly. This excludes simultaneous nonzero two- and three-parts in the presentation. Uniqueness of the rational cube root and the two signs of a rational square root give exactly the three alternatives in `OffsetFamily`.

## Formalizing the fixed-curve fact

Mathlib 4.33.1 has division polynomials and the affine group law. Its `Reduction.lean` addresses integral and minimal models and good reduction. The order proof here specializes a single finite cyclic group and counts this particular reduced curve. The pinned library has no Nagell–Lutz theorem or rank computation for this curve. Nagell–Lutz would restrict torsion and the remaining abscissa assertion concerns all rational points.

A two-isogeny descent can start with the shift `X = x + 1`, which gives `y² = X³ − 3X² + 3X`, with dual `v² = u³ + 6u² − 3u`. The possible dual abscissa squareclasses are `1`, `−1`, `3`, and `−3`. For `u = −z²` or `u = 3z²`, the respective cleared equations with `z = a/b` in lowest terms require `−a⁴ + 6a²b² + 3b⁴` or `3a⁴ + 6a²b² − b⁴` to be integral squares. The first is impossible modulo three if `3 ∤ a` and modulo nine otherwise. The second is impossible modulo three if `3 ∤ b` and modulo nine otherwise. To finish the descent, translate by the order-two point to choose the square abscissa class on each curve. On the first curve that gives a lift along the dual isogeny. Translating this lift by the dual curve’s order-two point preserves its image and makes the lift itself an image of the forward isogeny. The composition is duplication. Consequently each rational point is twice a rational point up to the rational two-torsion. Within `RankOneDeepInputs`, repeated halving would divide canonical height by four at each step and contradict the positive floor for any nontorsion point. A standalone `MordellTorsionFamily` proof also needs the descent to finish without those height inputs. These squareclass bounds, lifting formulas, and height arguments have written outlines only.
