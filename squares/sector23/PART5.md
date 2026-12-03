# Common primes and the missing square in the two norm-five triangles

**Outcome, written proof with exact certificates, independently refereed.** For both \((2,3,5)\) and \((2,5,3)\), the two odd saturated evaluations have a squarefree common divisor supported on at most four explicit primes in each column. Each listed prime occurs on a local arc. The norm in the two-support descent, however, can have odd valuation at a prime outside the entire resultant list even when the two evaluations are units and all nine physical cells are distinct nonzero local squares. Indeed one smooth local point per triangle defeats every proposed column, orientation and resultant-supported twist simultaneously (§2). The chord does give a different necessary condition: after clearing denominators, six positive integers formed from its slope are Gaussian norms (§4). Each candidate norm has a simple zero on the relation curve. The proposed covers are therefore ramified and omit strict local points. Coverage of the rational boards is unproved, and neither triangle is excluded. [Independent referee](../../reviews/squares-sector23/REVIEW-PART5.md)

## 1. Which factors can meet

Use a primitive board with abscissae \(M_i=m+iS\) and steps \(S,D\). Its nine cells \(M_i+jD\) are distinct positive squares. Absorb the coefficient signs into the ordinates so that \(W_-+W_0+W_+=O\), where \(W_i=[n_i]P_i\) and \((n_-,n_0,n_+)=(2,a,b)\). For normalized abscissae \(X=x/D\) on \(E_1:Y^2=X^3-X\) put \(u=M_0/D,\ v=M_+/D,\ w=2u-v\). On the physical twist use \(E_D:y^2=x^3-D^2x\). Write \(R_n(X)=X([n]P)\) and \(T_h=(h,0)\), \(h=0,\pm1\).

For odd \(n\), fix the monic \(A_{n,h}\) by
\[
 R_n(X)-h=(X-h)(A_{n,h}(X)/\psi_n(X))^2.
\]
Use the degree-\((n^2-1)/2\) homogeneous evaluations of both polynomials at the relatively prime numerator and denominator of each argument. The cross products in column \(h\) are
\[
 U_h=A_{a,h}(u)\psi_b(v),\qquad V_h=A_{b,h}(v)\psi_a(u).
\]
Here and below taking their ratio cancels the homogeneous scale. [Division and translation formulas](PART3.md#2-signed-square-roots-for-all-three-columns)

**Common-factor theorem, written proof with exact finite arithmetic.** The \(O\) column below gives simultaneous zeros of the two odd denominators. Each remaining column gives simultaneous zeros of the two odd saturated numerators for the indicated target. For every primitive board, \(\gcd(U_h,V_h)\) divides the product of the primes in column \(O\) and column \(h\), each to exponent **one**. Each individual entry is sharp for local points.

| Profile | \(O\) | \(h=0\) | \(h=1\) | \(h=-1\) |
|---|---|---|---|---|
| \((2,3,5)\) | 7321, 1310999 | none | 517249, 521041 | 517249, 521041 |
| \((2,5,3)\) | 521041 | 517249 | 7321, 1310999 | 7321, 1310999 |

At \(p\nmid 30D\) the two entries within *each* odd evaluation are relatively prime, since their targets \(O,T_h\) are distinct under good reduction, also at the source branch points. Thus \(p^k\mid(U_h,V_h)\) puts both denominator evaluations or both numerator evaluations in \(p^k\). Pass to the unramified extension obtained by adjoining \(\sqrt D\), if needed. In the first case each odd multiple is at formal depth at least \(k\) from \(O\), by the pole of order two of \(X\). In the second it is at depth at least \(k\) from the same \(T_h\), by the double zero of \(X-h\). Here the source is off the four branch points because \(p\nmid ab\). Since \(2T_h=O\), the relation puts \([2]P_-\) at depth at least \(k\) from \(O\) in both cases. Multiplication by two is étale, so \(P_-\) approaches a finite \(T_H,\ H=0,\pm1\), to that depth and \(w\equiv H\bmod p^{2k}\).

For the common target take \(f_n=\psi_n\) or \(A_{n,h}\). It follows that \(p^k\) divides an integer Bézout constant for \(f_a(X), f_b(2X-H)\), since both vanish at \(X=u\bmod p^k\). The replay clears denominators in a rational polynomial Bézout identity, checks the integer identity and computes the resultant independently. At each candidate prime it retains common rational roots for which the nonzero \(H+j,u+j,2u-H+j\) all have one quadratic character. This is necessary since multiplication by \(D\) makes the cells squares. A second calculation constructs the polynomials from PARI's multiplication maps and performs the character and Frobenius tests by polynomial gcd, without enumerating the first program's roots. The prime exponents in the Bézout constants at all surviving roots are one. Simultaneous negation of the three normalized abscissae exchanges the two outer targets and preserves the single-character condition. [Bézout certificates, factorization and independent residue tests](part5_factors.py) · [Referee's unfiltered denominator resultants](../../reviews/squares-full-support/finite_overlap.out)

At \(p>5\) dividing \(D\), primitivity gives at least two unit \(M_i\), hence at least one of the odd slots is at \(X=\infty\bmod p\) with evaluation \((1,n)\) up to a unit. The other pair is itself primitive on the reduced \(X\)-line. At 2 and 3 all \(M_i\) are units, \(24\mid D\) and both odd slots are at infinity. Their cross products reduce to \(b,a\) up to units. At 5 the three-index denominator and each of its shifted numerators are units at all six points of \(\mathbf P^1(\mathbf F_5)\), by direct substitution. The five-index pair has no common zero. This accounts for all primes.

For sharpness the replay supplies an actual twist and three points over each residue field with the required multiplication targets. The even mark is \(T_H\); the odd marks have nonzero ordinates. In invariant differential coordinates the relation and progression have rows proportional to \((2,a,b)\), \((0,-2Y_0,Y_+)\). They are independent, and their common tangent moves both odd marks. The signs of the odd ordinates may be chosen so that the tangent also moves the even mark, since negating either leaves its multiple fixed at \(O\) or \(T_h\). The odd evaluations are simple at these roots. Lifting the equations and avoiding at most two first digits gives valuation exactly one in both odd slots. All three starting marks are doubles over the residue field (the two-descent criterion, including the usual product of the other two differences at a finite 2-torsion point). They remain doubles on lifting at these odd primes. A strict point can be chosen on the arc: it moves off the branch, and the proper collision lines do not contain the residual irreducible plane component. This is sharpness prime by prime, without any assertion of simultaneous or rational realization. [Local lifting method](../../reviews/squares-full-support/REVIEW.md) · [Residual plane and its components](../profile-curves/REPORT.md#2-components-genera-and-fixed-maps)

## 2. Strict local points omitted by the resultant-supported covers

**Obstruction, written proof with explicit local certificates.** With two supports, Bézout gives one point \(R\) on the physical twist such that the two marks are \([a]R,[b]R\). In a fixed column the two cell roots are the same base root \(\sqrt{x(R)-hD}\) times the two signed multiplication ratios. Reflecting across the central row or taking the midpoint therefore gives \(2V_h^2-U_h^2=W_h^2\) or \(U_h^2+V_h^2=2W_h^2\). This supplies the square norm *before* coprimality is used. On a triangle the two base roots are \(\sqrt{M_0-hD}\) and \(\sqrt{M_+-hD}\). The original cells are in progression, while their **multiples** lie on an elliptic chord. Reinserting the two distinct base roots and undoing the multiplication only recovers the original column equation with its variable column content. The new gcd bound in §1 does not supply the missing square.

For a direct test put \(A=((A_{a,h}/\psi_a)(u))^2,\ B=((A_{b,h}/\psi_b)(v))^2\). The three raw conics, up to constant signs and a common square, are \(F_0=A-2B,\ F_1=B-2A,\ F_2=A+B\). The following are strict local certificates. Each entry is \((p,u,v)\) modulo \(p\); the replay also prints the determinant and one lift modulo \(p^2\). For \(h=1\) negate \(u,v\) in the \(h=-1\) row. All primes are outside the corresponding eight-prime resultant set and both saturated entries are units. In each chart there is a \(\mathbf Q_p\)-point with \(v_p(F_k)=1\).

| Profile | \(h\) | \(F_0\) | \(F_1\) | \(F_2\) |
|---|---|---|---|---|
| \((2,3,5)\) | \(-1\) | (577,192,70) | (449,188,85) | (1193,504,1117) |
| | \(0\) | (1361,41,720) | (281,83,178) | (337,168,329) |
| \((2,5,3)\) | \(-1\) | (449,404,350) | (313,156,310) | (373,126,19) |
| | \(0\) | (271,78,17) | (449,171,234) | (373,29,88) |

Write \(x=R_2(w),\,y=R_a(u),\,z=R_b(v)\) for normalized multiplied abscissae. The chord eliminant is
\[
 K=(y-z)^2x^2-2(y+z)(yz-1)x+(yz+1)^2
   =(xy+yz+zx+1)^2-4(x+y+z)xyz .
\]
At each tabulated point, \(K=F_k=0\bmod p\) and the two gradients in \(u,v\) are independent. The cells have one nonzero quadratic character and are distinct. Choosing the unit \(D\) of that character supplies their square roots, and direct elliptic addition verifies a sign for the word. Hensel on \((K,F_k)=(0,p)\) keeps the cells strict. The chord relation continues to hold with coherent signs: away from branch and coincident abscissae the three lift to the curve and the eliminant selects one of the two signed sums. The prime splits in the relevant quadratic field since a unit solution of \(A=2B,\ B=2A\) or \(A=-B\) supplies a square root of \(2\) or \(-1\). Exactly one conjugate factor therefore has odd valuation, and the other is a unit. This defeats all twists supported on the eight primes and 2 at that chart, including twists defined over the quadratic field itself. [Two independent equations, derivatives, exact signed additions and lifts](part5_zeros.py)

**One point defeats the entire menu simultaneously, exact computation.** At the points below all nine \(F_k\) (three per column) are nonzero nonsquares. The primes are \(1\bmod8\), and every prime in the corresponding eight-prime menu *and* in the sharp table of §1 is a square modulo \(p\). Hence every rational multiplier supported there and at 2 has square residue, regardless of sign. The norm of a quadratic-field twist supported above those primes also has this property up to rational squares. No proposed choice of factor, orientation or column lifts these points to a resultant-supported square-factor cover. Each point lifts to a strict local point of the original triangle. The replay verifies smoothness both by a simple root of the sliced eliminant and by the invariant differential of the original signed sum. These are witnesses against the coverage argument, not obstructions to the original curves. [Independent elliptic group and character checks](part5_menu.py)

| Profile | Prime | \(u\) | \(v\) | Physical twist \(D\) |
|---|---:|---:|---:|---:|
| 235 | 122201 | 23764 | 63094 | 3 |
| 253 | 339841 | 7777 | 92000 | 1 |

**Scope of the obstruction.** A genuine arithmetic theorem could still put every *rational* board on an extra cover that omits these local points. The resultant argument by itself controls only shared primes. To use it for an all-height exclusion one would need a reason, valid for every rational board, for even valuation also at the unshared primes of one norm factor, or an independent bound on their square classes. Section 3 shows why this cannot come from an identity among the tested functions, even over \(\mathbf Q(i,\sqrt2)\).

## 3. Finite lists and the function-field test

**Exact enumeration for the proposed rational twists.** The two denominator-resultant menus are
\[
 S_{235}=\{13,59,349,1021,7321,9349,190979,1310999\},\quad
 S_{253}=\{37,151,479,1021,1789,3433,107339,521041\}.
\]
The complete formal list of positive squarefree odd multipliers in either menu is \(\{\prod_{p\in I}p:I\subseteq S\}\), of size 256. For the actual common divisor §1 replaces \(S\) by the union of two columns of the table: 4 choices for \(h=0\) and 16 for either outer \(h\) in 235, and respectively 4 and 8 in 253. The outer numerator primes in 235 and the middle numerator prime in 253 include primes outside the corresponding original eight. These are lists of divisors, with occurrence of combinations over \(\mathbf Q\) undetermined.

For completeness the entire candidate menu **in the quadratic field** also has a finite parametrization. In each of the two principal ideal rings take all products
\[
 \delta=\eta\,\pi_2^{e_2}\prod_{p\in S}\prod_{\mathfrak p\mid p}\pi_{\mathfrak p}^{e_{\mathfrak p}},\qquad e_*\in\{0,1\}.
\]
Here \(\pi_2=\sqrt2\) or \(1+i\), an inert prime uses \(\pi_{(p)}=p\), and at a split prime use a generator and its conjugate. For \(\mathbf Q(\sqrt2)\) take \(\eta=\pm(1+\sqrt2)^e\); for \(\mathbf Q(i)\) take \(\eta=i^e\), \(e=0,1\). Unique factorization gives every square class with even valuations outside this support exactly once. Including 2, there are 8,192 and 32,768 classes in the real field for 235 and 253 respectively, and 32,768 in the Gaussian field for either triangle. For each such class the corresponding imposed equation is explicitly \(Z^2=\delta(U_h+\sqrt2V_h)\), its swapped version, or \(Z^2=\delta(U_h+iV_h)\), with the homogeneous forms of §1 (on the affine chart one fixes numerator inputs \(u,v\) and denominator inputs 1). The norm contradiction at the simultaneous witness applies to every class. For evaluating a factor itself the affine and primitive homogeneous normalizations differ by a square, since both homogeneous degrees (4 and 12) are even.

One can also classify **every bare conic** in the enlarged list \(t=\pm2^\epsilon\prod_{p\in I}p,\ \epsilon=0,1,\ I\subseteq S\) (1,024 per profile). For \(2V^2-U^2=tZ^2\) and the reverse orientation both signs and either \(\epsilon\) are allowed, and \(I\) must be a subset of the real-quadratic column below. For \(U^2+V^2=2tZ^2\) require positive \(t\), either \(\epsilon\), and \(I\) a subset of the Gaussian column. Every omitted case is obstructed at an inert prime appearing to odd order, or at the real place for negative Gaussian \(t\). Every case retained is a soluble smooth genus-zero conic, with trivial Jacobian and rank zero.

| Profile | Split primes in \(S\) for \(\mathbf Q(\sqrt2)\) | Soluble / 1024 | Split primes in \(S\) for \(\mathbf Q(i)\) | Soluble / 1024 |
|---|---|---:|---|---:|
| 235 | 7321, 1310999 | 16 | 13, 349, 1021, 7321, 9349 | 64 |
| 253 | 151, 479, 3433, 521041 | 64 | 37, 1021, 1789, 3433, 521041 | 64 |

Indeed the norm equations are \(N(U+\sqrt2V)=-tZ^2\) and \(N(U+iV)=2tZ^2\). Each ring is norm-Euclidean, split primes and the prime over 2 are principal, and \(1+\sqrt2\) has norm \(-1\). Norm multiplicativity gives solutions in every listed case. The replay compares this construction criterion on the complete list with PARI's Hilbert symbols at all possibly obstructing places. A rational common multiplier \(g\) on a *linear* factor contributes \(g^2\) to its norm and cannot even change the rational norm square class. Allowing all \(t\) in this table is the more permissive test. [Complete twist enumeration and Hilbert-symbol check](part5_twists.py)

**Geometric obstruction, written proof with exact certificates.** On each geometric root component of either triangle the nine raw conics (three in each column) and the nine functions
\[
 C_{i,h}=x+y+z-X(W_i)+h,\qquad i=-,0,+,\quad h=-1,0,1
\]
have independent classes modulo squares over the algebraic closure of the constant field. Independence still holds modulo products of the chord slope, the three chord intercepts at the 2-torsion abscissae, and the ordinary cell, denominator and shifted numerator factors wherever these are viewed on the corresponding signed cover.

For each of the 18 functions the replay exhibits a separate transverse point of \(K=0\) modulo a prime \(\le109\) where that function vanishes and the other 17 are units. The original cells and all \(x-h,y-h,z-h\), the slope and the denominators are units there. The determinant is checked twice, by differences modulo \(p^2\) and by differentiating the second formula for \(K\) with PARI's independently constructed \(R_n\). Hensel lifts the intersection \(K=F=0\) to characteristic zero. It is an isolated algebraic point since the Jacobian has rank two. It lies on the residual plane component: \(D,S\) and all nine cell differences are nonzero and the raw eliminant has only that component off the boundary. The cell-root and ordinate extensions are étale at this point, so the simple zero persists on every geometric root component. The valuations at these 18 points give an identity matrix modulo two. For a raw conic the two linear factors over \(\overline{\mathbf Q}\) are distinct, and just one vanishes there. Constant-field conjugation exchanges them on the plane, so each also has a private simple zero which lifts to every root component. This rules out a nonempty square product of the 18 individual conic factors and the nine chord functions under the same unit qualifications. [Intersection certificates](part5_zeros.py) · [Residual component and root covering degree](../profile-curves/REPORT.md#2-components-genera-and-fixed-maps)

In particular no fixed finite set of primes controls these local square classes. Take a number field of definition of one such transverse zero and the nine roots above it, including the required constant square roots. Infinitely many rational primes split completely there by Chebotarev, and after deleting finitely many primes the zero, determinant and unit conditions reduce as above. Perturbing at any such prime gives valuation one. Conversely imposing \(Z^2=tF\) as an additional equation over the physical component \(X\) defines an explicit *ramified* cover. Its genus is \(2g(X)-1+r/2=1705+r/2\), where \(r\) counts its geometric odd-order zeros and poles. The degree-16 root cover is étale at the private zero, so \(r\ge16\) and this genus is at least 1713. The same genus formula and lower bound hold for each individual linear-factor cover above, since that factor also has a private simple zero. The finite constant twist does not affect the geometric branch count. Their Jacobian ranks are undetermined. There is no covering theorem assigning a rational board to one of these curves, so ranks on them cannot certify an exhaustive descent.

## 4. What the chord slope supplies

**Written proof, awaiting review.** Work in physical coordinates. For the line through the signed \(W_i\), write \(y=\lambda x+\nu\) and \(x_i=x(W_i)\). The points are nontorsion rational doubles, so \(x_i,x_i\pm D\) are positive rational squares. The line is finite, since a vertical line would put the third multiple at infinity. A tangent counts with intersection multiplicity. Comparing the cubic coefficients and evaluating at \(hD\) gives
\[
 \lambda^2=\sum_i x_i,\qquad (\lambda hD+\nu)^2=\prod_i(x_i-hD).
\]
In particular the latter three products are already products of squares term by term. There is a further arithmetic consequence of the first formula. Take \(h_i=0\) for every \(i\), or any permutation of \((-1,0,1)\). Let \(b\) be the lcm of the reduced denominators of the \(\sqrt{x_i}\), set \(u_i=b\sqrt{x_i-h_iD}>0,\quad L=b|\lambda|\). These are integers since the shifted squares have denominators dividing \(b^2\), and
\[
 L^2=\sum u_i^2,\qquad L+u_i,\ L-u_i\ \text{are positive norms from }\mathbf Z[i].
\]
Indeed no inert prime \(p\equiv3\bmod4\) divides all three \(u_i\). If \(p\mid b\), a slot of maximal denominator has unit scaled root, also after a shift. If \(p\nmid bD\), take a slot with \(h_i=0\); reduction of \(x_i=0\) would make both \(D\) and \(-D\) nonzero squares. If \(p\mid D,\ p\nmid b\), at least two original \(M_i\) are units. Such marks lie in the smooth subgroup of the integral cubic, and their multiples with finite integral coordinates reduce to smooth finite points, hence unit abscissae on \(y^2=x^3\bmod p\). Now \((L-u_i)(L+u_i)=u_j^2+u_k^2\) has even inert valuations. An inert prime dividing both factors would divide \(L,u_i\) and then both other \(u_j,u_k\), a contradiction. Each positive factor is therefore a sum of two integer squares, by the classical two-square theorem.

For these triangles \(v_2(b)=1\). The even slot has \(v_2(x([2]P_-))=-2\) by duplication at the odd unit \(M_-\) with \(8\mid D\); the two odd multiples have unit physical abscissae by odd multiplication at the common positive formal depth on \(E_1\). Consequently each odd-slot \(u_i\equiv2\bmod4\), \(L\) is odd, and its positive odd norm \(L+u_i\) is \(1\bmod4\). Thus **\(b|\lambda|\equiv3\bmod4\)** in both triangles. This condition involves the global denominator and the real absolute value. It gives no local exclusion here. Replacing the sum of two squares by a square would assert precisely one of the \(C_{i,h}\) ruled out as an identity in §3. For an exact rational control take \(D=24,\ P=(25,35)\) with row roots \(1,5,7\) and use the signed multiples \([2]P,[3]P,[-5]P\) in the two orders. This is the deleted diagonal \(S=0\). Fraction arithmetic and PARI give \(b=204793056203082720475172070\), \(L=4086668951888522643716161699\). For all seven shift choices the replay constructs and verifies actual integer two-square representations for every \(L\pm u_i\). Independently of the intersection replay, a direct signed chord search and PARI group addition check the Vieta equations on strict charts and find failures of the adjacent square tests at 409 in all three columns of both triangles. [Direct local chord tests](part5_chords.py)

## Replay

From the repository root, with Python, python-flint and cypari2 installed:


```sh
nice -n 19 python3 -B squares/sector23/part5_factors.py
nice -n 19 python3 -B squares/sector23/part5_zeros.py
nice -n 19 python3 -B squares/sector23/part5_menu.py
nice -n 19 python3 -B squares/sector23/part5_twists.py
nice -n 19 python3 -B squares/sector23/part5_chords.py
```
