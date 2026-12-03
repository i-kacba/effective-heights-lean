# Rational torsion in the rank-one packet proof

The required conclusion is `∀ (L : Line) (P : CyclicPresentation L), OffsetFamily L P`. The proof uses the order bound for the three offsets, the affine formulas at orders two and three, and exclusions of two fixed coefficient classes. [Library assembly](../../EffectiveHeights/RankOne/RankOne.lean) · [Replay](PROOF.md#replay)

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

If both a nonzero two-part and a nonzero three-part occur among the offsets, \(k\) is both a cube and a square. Thus \(k=s^6\) with \(s\ne0\). On the model of coefficient one, `mordell_one_abscissa` gives \(x=2\) for every affine rational point with \(xy\ne0\). Scaling back and applying the tangent formula shows that each such point doubles to an abscissa-zero point and is therefore killed by six. The zero-coordinate cases are killed by two or three directly. The offset argument only needs that the presentation's generator is torsion in this class. Uniqueness of the rational cube root and the two signs of a rational square root give exactly the three alternatives in `OffsetFamily`.

## The curve of coefficient one

On \(y^2=x^3+1\) with \(xy\ne0\), set
\[
  X=\frac{x^3+4}{x^2},\qquad Y=\frac{y(x^3-8)}{x^3}.
\]
The coordinate equations give \(Y^2=X^3-27\) and \(X\ne0\). The two rational numbers \((9+Y)/(3X)\) and \((9-Y)/(3X)\) have cubes summing to two. Clearing denominators puts their cubes at the ends of an integer arithmetic progression with nonzero middle term. Legendre's theorem makes them equal. Then \(Y=0\), so \(x^3=8\) and \(x=2\). The reduction checks the coordinate identities directly. [González-Jiménez, *Three cubes in arithmetic progression over quadratic fields*, §1 for Legendre and §2 for the parametrization](https://arxiv.org/abs/0909.0227)

## Descent on the middle cube root

For \(a^3+b^3=2c^3\), both endpoints have the same parity. Put \(u=(a+b)/2\) and \(v=(a-b)/2\), giving \(u(u^2+3v^2)=c^3\). If \(c v\ne0\), choose a solution with least \(|c|\). Dividing out the common divisor of \(u,v\) and \(c\) gives \(\gcd(u,v)=1\). The primitive pair has opposite parity. If both were odd, the norm product would be four modulo eight, which is impossible for a cube.

`eisenstein_cube_norm` checks Euler's cube calculation. For coprime \(u,v\) of opposite parity with \(3\nmid u\), if \(u^2+3v^2=w^3\), then
\[
  u=e(e^2-9f^2),\qquad v=3f(e^2-f^2),\qquad w=e^2+3f^2.
\]
In Mathlib's PID of Eisenstein integers, the two conjugate factors are coprime. A common prime would divide \(2\), \(\sqrt{-3}\), or both \(u\) and \(v\), all excluded by the hypotheses. A factor is a cube times a unit. Multiplying its cube root by a power of the third root of unity puts the root in \(\mathbb Z[\sqrt{-3}]\). The coordinate parity test excludes the units other than \(\pm1\), and the minus sign can be absorbed in the cube root. Expanding the cube gives the displayed equations.

- If \(3\nmid u\), coprimality gives \(u=t^3\), \(u^2+3v^2=w^3\) and \(c=tw\). The cube calculation gives three pairwise coprime factors \(e-3f,e,e+3f\) with product \(t^3\). Each is a cube. The resulting nonconstant progression has nonzero middle term \(e\), whose cube root has absolute value at most \(|e|<w\le |c|\).
- If \(3\mid u\), the norm equation gives \(c=3d\) and \(u=9s\). Then \(s(v^2+27s^2)=d^3\), with coprime factors. Write \(s=t^3\), \(v^2+3(3t^3)^2=w^3\) and \(d=tw\). Apply the cube calculation to \(v,3t^3\). The three pairwise coprime factors \(f-e,f,f+e\) have product \((-t)^3\). This progression has middle root of absolute value at most \(|f|<w\le |c|\), again nonzero.

In each case the smaller progression gives a smaller solution of the norm equation. `cube_arithmetic_progression` closes the descent by strong induction on \(|c|\). [Cube norm](../../EffectiveHeights/RankOne/EisensteinCubeNorm.lean) · [Descent](../../EffectiveHeights/RankOne/CubeProgressionDescent.lean) · [Abscissa classification](../../EffectiveHeights/RankOne/MordellOne.lean)
