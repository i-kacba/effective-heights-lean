# A magic square of distinct squares has an axis with three independent marks

**Theorem.** In any \(3\times3\) magic square of nine distinct integer squares, at least one of the two axial triples of congruent-number marks is independent over \(\mathbf Z\). Equivalently, the two marked subgroups cannot both have rank at most two.

## 1. Board, marks and centre

Write the squared entries in additive coordinates \(m+iS+jD\), where \(i,j\in\{-1,0,1\}\) and \(m=e^2\). Subtract the center from the actual magic layout, so that the row sums are zero and opposite entries are negatives. Taking the two top corner entries to be \(S,D\) gives the layout
\[
\begin{pmatrix}
m+S&m-S-D&m+D\\
m-S+D&m&m+S-D\\
m-D&m+S+D&m-S
\end{pmatrix}.
\]
Indeed the opposite sums follow from the four lines through the center, each of sum \(3m\) by adding those four sums and comparing with the sum of all nine entries. The outer line sums then determine the other entries from two parameters. We use the displayed order of the additive indices for the marks. A zero center forces every cell to be zero. A zero cell away from a positive center would make its opposite \(2e^2\), which is not an integer square. Thus all roots are positive. Reflect the additive axes to take \(D,S>0\). Then \(m>D+S\). Divide the roots by their common gcd. This scales each curve and its three marks by the rational isomorphism \((x,y)\mapsto(x/k^2,y/k^3)\) when the divisor of the roots is \(k\). Hence we can assume the board primitive. In this case \(\gcd(m,D,S)=1\): a prime divisor of all three divides every root. A three-term progression of square residues modulo four or three is constant, by inspection of \(0,1\). Applying this along both additive axes shows that all roots are prime to six. Odd squares are \(1\bmod8\), so \(24\mid D,S\).

Set \(M_i=m+iS\), \(N_j=m+jD\), \(g_i=\gcd(M_i,D)\), \(g'_j=\gcd(N_j,S)\). The marks \(P_i=(M_i,\pm\sqrt{M_i(M_i^2-D^2)})\) lie on \(E_D:y^2=x^3-D^2x\), and \(Q_j\) are the transposed marks on \(E_S\). Each mark is a rational double. In a line with roots \(a,b,c>0\) in order, \(a^2,b^2,c^2\) of difference \(D\), put \(U=(a+b)(b+c)\), \(V=U(a+c)\). The identities \(U-D=(a+b)(a+c)\), \(U+D=(b+c)(a+c)\) show \((U,V)\in E_D(\mathbf Q)\). Its tangent has slope \(a+b+c\), and \((a+b+c)^2-2U=b^2\). Thus the double has the required abscissa and one of the two ordinate signs. The other sign comes from negating the half-point. The abscissae are distinct on each axis because the other step is nonzero. Sign changes preserve rank.

We use \(\widehat h\sim h(x)/2\) and its bilinear pairing \(\langle\, ,\,\rangle\), normalised so that \(\langle P,P\rangle=\widehat h(P)\). Put \(L=\log e\) and
\[
 K_D=\tfrac12\log(D/\prod_i g_i),\qquad K_S=\tfrac12\log(S/\prod_j g'_j).
\]
The three contents on either axis are pairwise coprime. A common prime in \(g_i,g_{i'}\), for example, is odd because \(M_i\) is odd. It divides \(D\) and \((i-i')S\), hence \(m,D,S\), a contradiction. Each \(g_i\) is a square because it is the gcd of the three cell squares on its line. For every \(i,j\), \(g_i g'_j\mid m+iS+jD\): both factors divide that cell and any common prime again divides \(m,D,S\).

### The centre floor and step bound

The four positive offsets \(D,S,D+S,|D-S|\) are distinct since the nine cells are distinct. An opposite pair \(a^2,b^2\) around \(m\), with \(b>a>0\), gives positive integers \(X=(b+a)/2>Y=(b-a)/2\), with \(X^2+Y^2=e^2\) and offset \(2XY\). The number of such pairs is
\[
 \frac{\prod_{p\equiv1\bmod4}(2v_p(e)+1)-1}{2}.
\]
To see this, use the Euclidean norm on \(\mathbf Z[i]\): rounding each coordinate of a quotient gives remainder of norm at most half the divisor norm, hence unique factorization. An odd prime \(p\equiv3\bmod4\) is inert because \(-1\) is not a square modulo \(p\). For \(p\equiv1\bmod4\), \(-1\) is a square and a Gaussian gcd of \(p\) and a square root of \(-1\) plus \(i\) gives one of the two conjugate norm-\(p\) factors. These factors are nonassociate since \(p\) is odd. In an element of norm \(e^2\), the inert factor exponents and the exponent of \(1+i\) are fixed. The exponent of a chosen split factor can range from \(0\) to \(2v_p(e)\), with the complementary exponent on its conjugate. Exactly one selection up to units yields an element on an axis. The other selections pair under conjugation up to units. There are no diagonal representations \(X=Y\), since \(e^2=2X^2\) has no nonzero integer solutions. Hence each remaining pair gives exactly one \(X>Y>0\). Four offsets require at least two split primes in \(e\), or a fourth power of one of them. The least possible \(e\) is \(5\cdot13=65\), and \(65\) has four representations. This proves sharpness of the offset floor as a necessary condition. It gives the requisite floor without a search.

For either central progression the preceding \(X,Y\) satisfy \(X\le e-1\), hence \(2e-1\le Y^2<e^2/2\). The function \(4z(e^2-z)\) increases on this interval, so both steps are at least
\[
 T(e)=2(e-1)\sqrt{2e-1}\ \ge e^{3/2}\qquad(e\ge2).
\]
For the last inequality, \(T(e)^2/e^3=4(2-1/e)(1-1/e)^2>1\) in that range.

## 2. Proof

### Local group facts

We use the formal-group parameter \(z=-x/y\) at \(O\) on an integral Weierstrass equation. Points with \(v_p(z)\ge r>0\) form a subgroup with formal addition \(z_1+z_2+z_1z_2 A(z_1,z_2)\) for an integral power series \(A\). These identities follow from the formal group construction at the point at infinity. On the models here inversion is \(z\mapsto-z\), so the addition series is divisible by \(z_1+z_2\) with unit quotient on positive depths. Also \([p]z=pz+O(z^3)\) by oddness of the multiplication series. Reduction on the smooth locus and the parameter expansion at \(O\) use only integral Weierstrass coefficients, so the proofs apply to nonminimal models and over ramified local extensions with the extended valuation. [Silverman, The Arithmetic of Elliptic Curves, 2nd ed., Ch. IV §§1–3 and Ch. VII §2](https://doi.org/10.1007/978-0-387-09494-6)

<a name="4-the-theorem"></a>

### Canonical heights and the Gram estimates

**Height comparison.** Let \(X=x/D=A/B\) in lowest terms on \(E_D\). Duplication in the normalized abscissa is
\[
 [A:B]\longmapsto [(A^2+B^2)^2:4AB(A^2-B^2)] .
\]
An odd common prime divisor would divide \(A^2+B^2\) and one of \(A,B,A^2-B^2\), which is impossible for a coprime pair. The dyadic common factor is 4 if \(A,B\) are odd and 1 otherwise. In the first case \(A^2+B^2\equiv2\bmod8\), and \(8\mid A^2-B^2\). In either case the reduced output has odd numerator and even denominator, including the projective identity. Thus starting at any finite double, every duplication uses the uncancelled forms. At the real place the maximum of the two forms in absolute value is the first form, since their sum and difference are \((A^2\pm2AB-B^2)^2\). Telescoping
\(\widehat h(R)=\lim_{\ell\to\infty}4^{-\ell}h(X([2^\ell]R))/2\) gives
\[
 \widehat h(R)=\tfrac12 h(X(R))+\xi(R),\qquad
 \xi(R)=\sum_{\ell\ge0}4^{-\ell-1}\log(1+w_\ell^2),\qquad
 0\le \xi(R)\le\tfrac13\log2 ,
\]
where \(w_\ell=\min(|X([2^\ell]R)|,|X([2^\ell]R)|^{-1})\) and \(w_\ell=0\) at infinity. Replacing \(x\) by \(x/D\) in the limit changes the naive height by a bounded amount for the given curve. The correction bound is independent of \(D\). The odd-numerator even-denominator condition gives \(h(X(R))\ge\log2\) for any nonzero rational double, so all such doubles are nontorsion.

On a mark \(P_i\) the normalized abscissa exceeds one, and
\[
 \tfrac12\log(M_i/g_i)\le h_i<\tfrac12\log((M_i+D)/g_i)<L+\tfrac12\log2.
\]
For the upper bound use \(\log(A+B)\) in the limit, because every doubled normalized abscissa remains greater than one. The sum of the two positive duplication forms is \((A+B)^4-4AB^2(A+2B)\), strictly less than \((A+B)^4\). Reduction cannot increase the sum, so the first strict decrease bounds the limit strictly below \(\tfrac12\log(A+B)\). The last inequality uses \(M_i+D<2m\).

Write the finite pole depth of a rational point at \(p\) as \(\tfrac12\log^+|X|_p\), with \(|p|_p=p^{-1}\). The sum of their pointwise minima over the three marks is precisely \(K_D\): at \(p\) the minimum is \(\tfrac12(v_p(D)-\max_i v_p(g_i))\log p\). The same holds for \(K_S\). On the fixed model \(Y^2=X^3-X\) over \(\mathbf Q_p(\sqrt D)\), the positive pole depths are formal parameter valuations times \(\log p\). Closure of the depth subgroups shows that every linear combination retains at least the common finite depth at each prime where it is positive. The height comparison then gives \(\mu\ge K_D\) for the marked lattice on \(D\), including in rank one. Applying the diagonal lower bound to all three marks gives
\[
 \sum_i h_i\ge K_D+\tfrac12\log(M_-M_0M_+/D)>K_D+2L ,
\]
since \(M_->D\), \(M_0=m\), and \(M_+>m\). The crossing products from §1 give
\(\prod_j g'_j\le M_i(M_i^2-D^2)/g_i^3\).
Using \(\prod_j g'_j=S\exp(-2K_S)\) in this inequality gives \(h_i\ge(\log S-2K_S)/6\), after dropping the positive contribution \(-\log(1-D^2/M_i^2)/6\).

**Finite pairings.** For two distinct marks on \(D\), write \(P=P_i\), \(Q=P_j\) and
\[
 A_v=\tfrac14\log\frac{\max(1,|X(P+Q)|_v)}{\max(1,|X(P-Q)|_v)} .
\]
Both \(P\pm Q\) are nonzero doubles. Polarization and the height comparison give
\(2\langle P,Q\rangle=\sum_v A_v+(\xi(P+Q)-\xi(P-Q))/2\). The final term has absolute value at most \((\log2)/6\).

We verify that at every odd prime \(|A_p|\) is the common pole depth on \(S\). Work on the fixed model over the local extension. A pole of normalized abscissa with parameter \(\tau=-X/Y\) has depth \(v_p(\tau)\), measured temporarily in valuation units. If both points are poles of equal depth \(k>0\), then
\[
 v_p(X(P)-X(Q))=v_p(\tau(P)-\tau(Q))+v_p(\tau(P)+\tau(Q))-4k .
\]
Indeed \(X-1/X=\tau^{-2}\) and \(1+1/(X(P)X(Q))\) is a unit. The formal addition facts of §2 identify the depths of \(P\pm Q\) with the two valuations of \(\tau(P)\pm\tau(Q)\). If the poles have unequal depths both output depths are the smaller. At odd \(p\) adding an integral point to a pole gives an integral point, by good reduction. Two integral input abscissae have output depths
\[
 \big(v_p(X(P)-X(Q))-v_p(Y(P)\mp Y(Q))\big)^+
\]
by the chord formula, with the convention that a zero ordinate difference makes this depth zero.

* If \(p\mid D,S\), both middles and physical ordinates are units. Put \(d=v_p(D)\), \(s=v_p(S)\). The two poles have depth \(d/2\), while their abscissa difference has valuation \(s-d\). The smaller output depth is \(d/2\), since \(p\ne2\), so the output depth difference is \(s\). The common pole depth on \(S\) is \(s/2\).
* If \(p\mid D\) and \(p\nmid S\), at most one middle is nonunit. For two unit middles, the abscissa difference has valuation \(-d\), so both output depths equal \(d/2\). If a nonunit middle occurs in the pair, either the poles have unequal depth or only one is a pole. In both cases the two output depths agree. The common depth on \(S\) is zero.
* If \(p\nmid D\) and \(p\mid S\), put \(s=v_p(S)\), \(l=v_p(f(m/D))\) for \(f(X)=X^3-X\). If \(l=0\), the ordinates are units and one sign gives ordinate difference valuation at least \(s\), the other zero. The depth difference is \(s\). If \(l>0\), the common reduced abscissa is one of the simple roots of \(f\). The factor \(X(P)^2+X(P)X(Q)+X(Q)^2-1\) is then a unit, so the sum of the valuations of the two ordinate differences is \(s\). For \(l<s\), all the ordinate valuations are \(l/2\) and one difference has valuation \(l/2\), since \(p\ne2\). This gives depth difference \(s-l\). For \(l\ge s\), both ordinate difference valuations are at least \(s/2\), so they equal \(s/2\). The difference is zero. In all three cases the common depth on \(S\) is \((s-l)^+/2\): the product of \((m+jD)/D\) is \(f(m/D)\) and at most one factor can have positive valuation.
* If \(p\nmid DS\), both abscissae are integral with unit difference. Both output depths are zero, as is the common depth on \(S\).

Since \(|A_p|\) equals half the difference of the output depths times \(\log p\), this proves the odd-prime assertion. At \(2\) the two poles have equal depth \(d/2\), with \(d=v_2(D)\), and \(v_2(X(P)-X(Q))=s-d+v_2(i-j)\), \(s=v_2(S)\). The ratio of their parameters is a rational 2-adic unit because \(\tau=-\sqrt D\,x/y\). Exactly one of the ratio's distances to \(1,-1\) has valuation one. The smaller output depth is therefore \(d/2+1\), and the depth difference is \(s-2+v_2(i-j)\). As the opposite common depth at two is \(s(\log2)/2\), we have exactly
\[
 \sum_{p}|A_p|=K_S-\big(1-\tfrac12 v_2(i-j)\big)\log2
 \le K_S-\tfrac12\log2 .
\]

**The real term.** Choose positive ordinates for the two marks for this absolute-value calculation, and put \(u=X(P)>1\), \(v=X(Q)>1\), \(\delta=u-v\),
\(b_\infty=(u+v)(uv-1)\), \(c_\infty=2Y(P)Y(Q)>0\).
The chord formulas are \(X(P\pm Q)=(b_\infty\mp c_\infty)/\delta^2\).
Direct expansion gives \(b_\infty^2-c_\infty^2=\delta^2(uv+1)^2\), so \(c_\infty\le b_\infty\).
Both sums are on the real identity component, where \(X\ge1\) for finite points. Hence
\[
 |A_\infty|=\tfrac12\log\frac{b_\infty+c_\infty}{|\delta|(uv+1)}
 \le\tfrac12\log\frac{2(u+v)}{|\delta|}
 \le\tfrac12\log\frac{2(2m+S)}{S}
 <\tfrac12\log\frac{6m}{S}.
\]
The two distinct middles sum to at most \(2m+S\) and differ by at least \(S\). Reversing an ordinate sign exchanges sum and difference and preserves the absolute bound. Combining this with the finite mass and the correction term yields the last inequality of (1).

<a name="1-the-two-audit-remarks"></a>

### Spectral test and the centre threshold

The height and pairing estimates give, for \(h_i=\widehat h(P_i)\),
\[
 \begin{split}
 K_D\le h_i &< L+\tfrac12\log2,\\
 \sum_i h_i &> 2L+K_D,\qquad
 h_i\ge(\log S-2K_S)/6,\\
 |\langle P_i,P_j\rangle| &\le K_S/2+\tfrac14\log(6m/S)-\tfrac16\log2 \quad(i\ne j).
 \end{split}                                                    \tag{1}
\]
They also apply with \(D,S\) exchanged.

A symmetric Gram with diagonals \(h_i>0\) and off-diagonal bounds \(b\ge0\) is positive definite if \(b\sum_i(h_i+b)^{-1}<1\). Indeed
\[
 z^{\mathsf T}Gz\ \ge\ \sum_i(h_i+b)z_i^2-b\Big(\sum_i|z_i|\Big)^2
 \ \ge\ \Big(1-b\sum_i(h_i+b)^{-1}\Big)\sum_i(h_i+b)z_i^2 .
\]
For three proposed diagonals \(x,y,z\), the test is equivalent by multiplication to \(xyz>b^2(x+y+z)+2b^3\). To give an upper bound on the reciprocal sum under \(u\le h_i\le H\), \(\sum h_i\ge T_{\mathrm{tr}}\), first decrease the trace to \(T_{\mathrm{tr}}\), which increases the objective. The convex function on that plane attains its maximum at a vertex. When \(u<T_{\mathrm{tr}}-u-H<H\), a vertex must have one coordinate \(u\) and another \(H\), since two at either bound would force the third outside the box. Its entries are therefore a permutation of \(u,T_{\mathrm{tr}}-u-H,H\). Each \(b/(h_i+b)\) increases with \(b\).

In units of \(L\) define
\[
 H(e)=1+\frac{\log2}{2L},\qquad
 \beta(e)=\frac{\frac14\log(6e^2/T(e))-\frac16\log2}{L}.
\]
Then the pairing bound is \(K_S/(2L)+\beta(e)\). Both bounds decrease with \(e\ge2\). For \(\beta\), write it as \(1/8+c(e)/L\), where \(c(e)=\frac14\log6-\frac16\log2-\frac18\log(4(2-1/e)(1-1/e)^2)\) is positive and decreasing. Its limit is positive because \(6^6>2^{13}\). For every \(e\ge24\) we may use the rational caps \(H_0=11091/10000\), \(b_0=19/125\), since \(H(24)<H_0\) and \(\beta(24)<b_0\). The logarithm comparisons in this paragraph can be checked without floating point. For an integer \(a=2^k v\) with \(1\le v<2\), use \(k\log 2+\log v\) and
\[
 2\sum_{j=0}^{11}\frac{w^{2j+1}}{2j+1}
 \ \le\ \log v\ \le\
 2\sum_{j=0}^{11}\frac{w^{2j+1}}{2j+1}+\frac{2w^{25}}{25(1-w^2)},
 \qquad w=\frac{v-1}{v+1}.
\]
For \(\log2\) use the same formula with \(w=1/3\). It follows by integrating the geometric series and bounding the remaining denominators from below by 25. For substitution use \(\beta(e)=\tfrac12+(\tfrac14\log6-\tfrac5{12}\log2-\tfrac14\log(e-1)-\tfrac18\log(2e-1))/L\). The resulting rational intervals also give \(H(23)>2221/2000\) and \(\beta(23)>15253/100000\). [Exact scalar replay](effective/theorem_constants.py)

Put \(x_0=9/50\) and \(x_1=4269/10000\). If the \(D\)-axis is singular and \(K_S/L\le x_0\), (1) gives a normalized diagonal lower bound \(u=(3/2-2x_0)/6\), trace at least two and pair bound \(b=b_0+x_0/2\). The vertex triple \(u,2-u-H_0,H_0\) satisfies \(u<2-u-H_0<H_0\). The difference \(uH_0(2-u-H_0)-2b^2(1+b)=22269801/10^{10}>0\) contradicts singularity. If both axes are singular, it follows that \(x=\min(K_D,K_S)/L>x_0\). Suppose \(x\le x_1\) and choose the axis opposite the lesser depth. Its diagonal lower bound is \(x\), trace at least \(2+x\), and pair bound \(b_0+x/2\). The vertex triple is \(x,2-H_0,H_0\) on this whole interval. The test reduces to positivity of
\[
 F(x)=xH_0(2-H_0)-(b_0+x/2)^2(2+2x+2b_0).
\]
The subtracted polynomial has nonnegative coefficients, so \(F\) is concave on \(x\ge0\). Its two endpoint values are \(109214991/5000000000\) and \(165617313/2000000000000\). Both are positive. Thus the two depths exceed \(x_1L\). The chosen constants satisfy \(4H_0^2<27x_1^2\).

The endpoint \(24\) is sharp for the scalar test with the exact caps \(H(e)\), \(\beta(e)\) and the target rank-two coefficient bound \(<3\). Its target depth in units of \(L\) is \(x_*=2H(e)/(3\sqrt3)\). For \(3\le e\le23\), \(H(e)>H_-=2221/2000\), \(\beta(e)>B_-=15253/100000\), and \(x_*>x_-=2137/5000>2B_-\). The vertex \((x_*,2-H(e),H(e))\) applies there because \(1<H(e)<4/3\). In the ratio \(F(x)/x\) with the exact caps, the term \(H(e)(2-H(e))\) is at most \(H_-(2-H_-)\). The subtracted term is at least \((B_-+x/2)^2(2+2x+2B_-)/x\). This lower bound increases for \(x\ge x_-\), since \((B_-+x/2)^2/x=B_-^2/x+B_-+x/4\) increases there. At \(x_-\), the numerator with \(H_-,B_-\) is \(-816514098097/500000000000000<0\). So the vertex test fails at the required depth and on the interval above it where this vertex applies. The threshold concerns this particular Gram envelope and target coefficient bound.

<a name="2-local-arguments-and-short-relations"></a>

### Short relations

**Parity.** Substitute \(x=4x'\), \(y=8y'\) to get the integral model \(y'^2=x'^3-(D/4)^2x'\) over \(\mathbf Z_2\). Every mark has odd \(x,y\), hence \(v_2(x')=-2\), \(v_2(y')=-3\). All three marks map to the nonzero class of formal level one modulo level two, where the parameter adds modulo four. Thus every exact relation has even coefficient sum, for any choice of ordinate signs. [Parity proof, §2.2](../reviews/squares-22/REVIEW-PART3.md#22-the-profiles-of-norm-at-most-two)

**Magnitude shape \((1,1,2)\).** By changing signs, the three points in a relation of this shape can be written \(P-Q,P,P+Q\), with \(P\) the point of coefficient magnitude two and \(Q\) a nonzero double because it is a difference of doubles. Write \(u=x(P)\), \(v=x(Q)\), \(r=v/u\), \(k=D/u\). These are finite points, and \(u\ne v\) since \(Q=\pm P\) would make one endpoint \(O\). The abscissa of any finite double on \(E_D\) is a nonzero rational square, by \(x(2R)=(x(R)^2+D^2)^2/(4y(R)^2)\). Thus \(v_3(r)\) is even. Also \(u\) is a board square prime to three, so \(v_3(k)\ge1\).

Write \(F=(1+r)(r-k^2)\), \(J=2y(P)y(Q)/u^3\). Squaring the two chord slopes gives
\[
 \frac{x(P\pm Q)}u=\frac{F\mp J}{(1-r)^2},\qquad
 J^2=4(1-k^2)r(r^2-k^2).
\]
If \(P\) has the middle abscissa, the average of these ratios is 1. This gives
\(r(3-k^2)=1+k^2\), since \(F-(1-r)^2=r(3-k^2)-(1+k^2)\).
The two sides have valuations \(v_3(r)+1\) and 0, impossible for an even \(v_3(r)\).
If an endpoint has the middle abscissa, twice its ratio equals 1 plus the other endpoint's ratio, whence \(F-(1-r)^2=\pm3J\). Squaring gives
\[
 [r(3-k^2)-(1+k^2)]^2=36(1-k^2)r(r^2-k^2).
\]
If \(v_3(r)\ge0\), the left side is a unit and the right side is divisible by \(3^2\). If \(h=v_3(r)\le-2\), the two valuations are \(2h+2\) and \(3h+2\) respectively. Neither case permits equality. This proves the exclusion for every placement. By parity, a primitive row of norm at most two has exactly two odd entries. Its magnitudes are then \((1,1,2)\) or \((0,1,1)\). The latter identifies two abscissae, so no such row occurs.

### Ranks zero, one and two

The canonical comparison for nonzero doubles implies strict positivity of their heights, including those of nonzero combinations of the marks. Thus their generated group is torsion-free, every individual mark is nontorsion, and rank zero is impossible. A coincidence up to sign on one axis would require two equal abscissae on that axis. This is excluded already by \(D,S\ne0\). The argument never compares abscissae across the axes. Coincident twist classes or even a cross-axis coincidence of normalized marks cause no change.

When both axes have rank at most two, both Grams are singular, so the preceding depth bound applies. If one axis has rank one, its marks are \([n_i]R\) for a generator of its marked subgroup. By the common-depth lower bound, \(\widehat h(R)\ge K>x_1 L\). Hence \(n_i^2<H_0/x_1<4\), with \(n_i\ne0\). All the marks would be \(\pm R\), contradicting their distinct abscissae.

If an axis has rank two, the height form is semidefinite on its real span by density of rational lattice combinations, and degeneracy would give the square of a linear form taking zero or arbitrarily small values on nonzero lattice vectors by rational approximation, contrary to the \(\tfrac12\log 2\) height floor. Let \(\mu\) be the shortest squared length in the marked lattice and \(A\) its covolume. Choose a shortest vector and complete it to a basis. Subtract an integer multiple of the shortest vector from the other basis vector so that the projection onto the first vector has absolute length at most \(\sqrt\mu/2\). The other vector has length at least \(\sqrt\mu\). This gives \(A\ge\sqrt3\,\mu/2\). The three signed minors of the coefficient matrix of the three marks in an integral basis generate their one-dimensional relation space. Dividing by their gcd gives the primitive row \(c\). Each Euclidean area of a mark pair is at most the product of their lengths, which is \(<H_0L\). The areas are the integral minors times \(A\), up to signs. Since \(\mu\ge K>x_1L\), one obtains
\[
 \|c\|_\infty < \frac{2H_0}{\sqrt3 x_1}<3.
\]
The preceding short-relation arguments exclude every nonzero primitive row of norm at most two. This treats rank two without any external rank-one input. The separate assertion that **each** axis has rank at least two, even when the other already has rank three, does not follow from the rank-one argument above.

**Conclusion and corollaries.** A primitive board meets the centre floor of §1. If both ranks were at most two, the depth bound would force a coincident pair or a norm-two relation. Distinct abscissae and the short-relation exclusions rule out those alternatives. Scaling back preserves the marked ranks. Thus some axis has three independent marks. On the other axis the rank is at least one by positivity of the heights of nonzero doubles. If the two step classes are distinct, the joint Gaussian rank is the sum of the two axis ranks: complex conjugation separates the real and imaginary integer parts of a Gaussian relation, and Galois averaging separates the two distinct quadratic characters. In this case the theorem gives joint Gaussian rank at least four on its own. Combining with Heard's separate rank-one exclusion gives at least five for distinct classes. For coincident classes a merged rank can be smaller than the sum. [Heard, Theorem 1.1, working paper](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Character splitting](REPORT.md#1-marks-and-their-ambient-surface)

The theorem does not decide the existence of a magic square of nine distinct squares. In particular a board with one axis of rank two and the other of rank three remains an open sector. The proof covers boards on the anomalous locus as well as off it.

## 3. Further one-axis estimates

**Cusp parameter to higher precision.** Put \(a=-D^2\) and use \((t,w)=(x/y,1/y)\), with \(O=(0,0)\), so \(w=t^3+a t w^2\). When \(p\mid D\) and \(t,w\) are integral, the integral solution \(w=w(t)\) is unique by contraction. Iterating from \(t^3\) gives a power series in \(t\) with coefficients in \(\mathbf Z_p\) tending to zero, since the non-initial terms have increasing powers of \(a\). Hence the slope \(\mu=(w_2-w_1)/(t_2-t_1)\) of the line \(w=\mu t+\kappa\) between two such points is integral, including the tangent by the derivative formula. Also \(\kappa\) is integral. Substitution gives the cubic
\[
 (1+a\mu^2)t^3+2a\mu\kappa t^2+(a\kappa^2-\mu)t-\kappa=0 .
\]
Its leading coefficient is a unit and the third \(t\)-coordinate is integral by the sum-of-roots formula. Negation changes both \(t,w\) to their negatives, so
\[
 t(P+Q)=t_1+t_2+\frac{2a\mu\kappa}{1+a\mu^2}.
\]
Thus \(z=-t\) adds modulo \(p^{2v_p(D)}\) at odd \(p\) and modulo \(2^{2v_2(D)+1}\) at two. In particular it adds modulo \(p^2\) at a bad odd prime, modulo nine at three, and modulo 64 at two on a primitive board. For a relation among the three smooth finite marks this gives the tested identity \(\sum_i c_i z(P_i)=0\) in the indicated residue ring. [Cusp chart and proof](../reviews/squares-effective/REVIEW.md#1-what-the-sieve-proves-task-1)

**The sum and endpoint difference.** Suppose \(s=v_p(S)\ge1\) and \(y_0=y(P_0)\) is a unit. Align the ordinates with \(y_0\bmod p\) at odd \(p\), or with \(y_0\bmod4\) at two on a board. This changes the coefficient signs accordingly. Put \(C=c_-+c_0+c_+\), \(\Delta=c_+-c_-\), \(T_i=P_i-P_0\) for \(i=\pm1\). Their slope is \(\ell_i=(y_i+y_0)/(iS)\). If \(r_0=-v_p(\ell_i)>0\), the formulas \(x(T_i)=\ell_i^2-x_i-x_0\) and \(-y(T_i)=\ell_i(x(T_i)-x_i)+y_i\) give
\[
 z(T_i)=\ell_i^{-1}(1+O(p^{2r_0})).
\]
Here \(r_0=s\) at an odd prime, and \(s-1\) at two because \(y_i+y_0\) has valuation one. The difference \(y_i^2-y_0^2\) is a multiple of \(iS\). Dividing by \(y_i+y_0\) gives \(v_p(y_i-y_0)\ge s\) at odd \(p\), and at least \(s-1\) at two. Hence
\[
 z(T_i)\equiv \frac{iS}{2y_0}\pmod{p^{2s}}\quad(p\text{ odd}),\qquad
 z(T_i)\equiv \frac{iS}{2y_0}\pmod{2^{2s-3}}\quad(p=2).
\]
In the dyadic congruence, replacing \((y_i+y_0)/2\) by \(y_0\) loses at most \(s-2\) parameter digits beyond the initial depth \(s-1\).

The exact relation is \([C]P_0=-([c_-]T_-+[c_+]T_+)\). If \(C=0\), the right-hand parameters add linearly modulo \(p^{2r_0}\), since the addition error at level \(r_0\) is a multiple of \(p^{2r_0}\). This also holds for arbitrary integral multiples by iteration and inversion. The first digits give \(p^s\mid\Delta\) at odd \(p\) and \(2^{s-2}\mid\Delta\) at two. If \(C\ne0\) and \(p\mid D\), cusp additivity modulo \(p^2\) gives \(v_p(z([p]P_0))=1\). Multiplication by a unit preserves positive depth, while multiplication by \(p\) at depth \(r\ge1\) raises it by one: the term \(pz\) has valuation \(r+1<3r\). Thus the depth of \([C]P_0\) is exactly \(v_p(C)\), with depth zero when \(p\nmid C\) by cusp reduction. The right side has depth at least \(r_0\). This gives \(p^s\mid C\) at a shared odd prime and \(2^{s-1}\mid C\) at two. At a good prime the relation at least gives \([C]\overline{P}_0=O\) by smooth reduction. These are the two coefficient tests, with the displayed stronger depth versions.

**One-axis norm at least five.** The remaining exclusions are from the same owner's earlier attack. Here is a proof independent of the earlier text. Let \(d_i=\sqrt{g_i}\) be the line root content. A primitive progression with roots \(a,b,c\) has \(((c+a)/2,(c-a)/2,b)\) a primitive Pythagorean triple. Indeed a common prime of the legs and \(b\) would divide \(a,b,c\), and the legs have opposite parity. Factoring \(b^2-X^2=Y^2\) on the odd leg \(X\) yields the usual coprime parameters \(r,s\) of opposite parity with \(b=r^2+s^2\) and legs \(|r^2-s^2|,2rs\). The product of its three roots, up to sign, is
\((r^4-6r^2s^2+s^4)(r^2+s^2)\). It is \(1\bmod4\) by the parity of \(r,s\). It is \(1\bmod3\) whether one or neither of \(r,s\) is divisible by three. Let \(\chi_{12}=\chi_3\chi_4\), the product of the sign characters on units modulo three and four. It is unchanged by negation. Scaling the primitive progression gives \(\chi_{12}(y_i)=\chi_{12}(d_i)\).

If a prime \(p\) divides \(d_i\), then \(p\ge5\), \(p\nmid S\), and the other two middles are units. Scale to \(E_U\) with \(U=D/d_i^2\). The other marks reduce to \(O\), and this mark has integral abscissa \(X=M_i/d_i^2\) and finite smooth reduction, because \(\gcd(X,U)=1\). Its order divides \(c_i\). It follows that \(|c_i|=1\) forces \(d_i=1\). If \(|c_i|=3\), the finite point has order three, so is in good reduction, as a nonzero point on the cusp would have order \(p\). Its abscissa is nonzero and \(x(2Q)=x(Q)\) gives \(3X^4-6U^2X^2-U^4=0\bmod p\) by duplication. Hence \((U^2+3X^2)^2=12X^4\bmod p\). This makes 3 a square modulo \(p\). The reciprocity identity \((3/p)=(p/3)(-1)^{(p-1)/2}=\chi_{12}(p)\) then gives \(\chi_{12}(d_i)=1\).

Going between the aligned orientations at three and two multiplies the coefficient of mark \(i\) by \(\chi_{12}(y_i)\chi_{12}(y_0)\). In particular the relative sign of two coefficients of magnitude \(1\) or \(3\) is preserved. The local conclusions above require \(4\mid C_2\), \(3\mid C_3\) and \(3\mid\Delta_3\) if \(C_3=0\). For \((1,2,3)\), a zero sum at three would have entries \(1,2,-3\) up to common negation, with pairwise differences \(1,4,5\) in magnitude. Thus the sum is \(\pm6\) and the coefficients of magnitudes one and three have the same sign. The aligned sum at two is then \(\pm4\pm2\), impossible. For \((1,1,4)\), the two ones must agree at three and disagree at two, also impossible. For \((1,3,4)\), zero sum at three gives pairwise differences of magnitudes \(2,5,7\), so \(C_3=\pm6\) and the coefficients of magnitudes one and three are opposite. At two they must agree. These arguments cover every placement of the three shapes. To exhaust primitive rows of norm at most four, parity forces two odd coefficients. Their magnitudes are \((1,1),(1,3)\) or \((3,3)\), with the even entry of magnitude 0, 2 or 4. The last pair fails primitivity or divisibility by three, and \((1,3,0)\) fails divisibility by three. The first pair with even entry 0 or 2 is excluded in §2. This proves the claimed lower bound without the single-profile enumeration.

**Shared-prime estimate.** This is also a result of the same owner's earlier attack, proved here with the preceding norm bound. Put \(n=\operatorname{sf}(D)\), \(b_n=4n(6/\gcd(6,n))^2\), \(\kappa(n)=\sqrt{(b_n+1)^2+b_n^2}\), \(f(n)=\frac12\log \kappa(n)\), and \(\rho=\log(2e^2)/\log\kappa(n)\). We first recover the minimum bound \(\mu\ge f(n)\) for the lattice of doubles on \(E_n\). For a nontorsion rational point \(R\) on that curve write \(x(R)/n=A/B\) in lowest terms with \(B>0\). The curve equation gives \(AB(A^2-B^2)=n j^2\) with integral \(j\ne0\): \(nAB(A^2-B^2)\) is an integer square. In the first duplication the reduced denominator is \(4n(j/g)^2\), where \(g=2\) if both \(A,B\) are odd and \(g=1\) otherwise, as proved in §2. If \(g=2\), \(v_2(A^2-B^2)\ge3\), which gives \(2\mid j\), and \(4\mid j\) for odd \(n\). If \(g=1\) and \(n\) is odd, \(AB\) is even and \(2\mid j\). Also \(3\mid AB(A-B)(A+B)\), so \(3\mid j/g\) when \(3\nmid n\). Thus the first reduced denominator \(B_1\) is at least \(b_n\), and \(A_1\ge B_1+1\) by the duplication formula and its strict real square identity. After the second duplication the numerator is at least \(((b_n+1)^2+b_n^2)^2\), with no cancellation by the first parity step. The lower height comparison for \(4R\) then gives \(4\widehat h(R)\ge f(n)\). This yields the floor for all nonzero rational doubles.

The maximum height of the marks is \(<\rho f(n)\) by (1). For their primitive rank-two relation \(c=(a,b,c_+)\), put \(W=a^2+b^2+c_+^2\). The sum of the squares of the three Euclidean minors is \(\det(\sum_i P_iP_i^{\mathsf T})\) in orthonormal lattice coordinates, by expansion. This determinant is at most \((\sum_i h_i)^2/4\) by the arithmetic-geometric mean inequality for the two eigenvalues. The minors equal the covolume times the integral minors in a lattice basis, whose common divisor is at least one. Using the covolume bound in §2 gives \(W<3\rho^2\). Also \(\|c\|_\infty<2\rho/\sqrt3\), by the individual area bound. The norm-five lemma implies \(\rho>5\sqrt3/2\).

Let \(S_D=\prod_{p\mid D}p^{v_p(S)}\). Fix the middle coefficient sign and distribute common prime powers over the four orientations of the endpoints, using the alignment above. Assign \(p^{v_p(S)}\) at each shared odd prime and \(2^{v_2(S)-2}\) at two. The four products \(q_\epsilon\) have product \(S_D/4\). For an orientation with sum \(C_\epsilon\ne0\), the coefficient tests above show \(q_\epsilon\mid C_\epsilon/2\), using parity for the odd primes and \(2^{s-1}\mid C_2\) for the dyadic part. If \(C_\epsilon=0\), \(q_\epsilon\mid\Delta_\epsilon\). When no sum vanishes, multiplying the four sums gives, up to sign, \(W^2-2(a^4+b^4+c_+^4)\). Its absolute value is at most \(W^2\), so \(S_D\le W^2/4<9\rho^4/4\).

If a sum vanishes, all coefficients are nonzero: otherwise primitivity and zero sum would identify two marks up to sign. Two distinct zero orientations would force one coefficient to be zero, by adding or subtracting their sums. Align the marks to that unique zero sum. The three other absolute half-sums are \(|a|,|b|,|c_+|\). The zero-sum orientation has \(\Delta\ne0\), as zero endpoint difference would give the excluded group progression. Hence \(S_D/4\le |ab c_+\Delta|\). The zero-sum relation implies affine collinearity in the height lattice. Write \(P_-=P_0+iZ,\ P_+=P_0+jZ\) for a primitive lattice vector \(Z\) and integers \(i,j\). The primitive relation is \((j,i-j,-i)\) divided by the common gcd, up to sign. Both \(|i|,|j|\) are \(<2\sqrt\rho\) by the triangle inequality and \(\widehat h(Z)\ge f(n)\). Then
\[
 |ab c_+\Delta|\le |ij(i^2-j^2)|
 \le \frac{2}{3\sqrt3}\max(|i|,|j|)^4
 <\frac{32}{3\sqrt3}\rho^2 ,
\]
where the middle inequality is the maximum of \(t(1-t^2)\) on \(0\le t\le1\). Thus \(S_D<128\rho^2/(3\sqrt3)<9\rho^4/4\) in this case too, using \(\rho>5\sqrt3/2\).

Every shared prime has \(v_p(g'_j)=0\) by primitivity. It follows that the part of \(S/\prod_j g'_j\) coprime to \(D\) equals \((S/\prod_j g'_j)/S_D\). Applying the bound \(K_S>0.23L\) proved in §5 gives
\[
 \frac{S/\prod_j g'_j}{S_D}>\frac{4(\sqrt m)^{23/50}}{9\rho^4},
 \qquad \gcd(\operatorname{sf}(D),\operatorname{sf}(S))\mid S_D.
\]
The norm-five and support estimates are additional statements about a single rank-two axis. The main exclusion uses the norm-two argument in §2. [Review of the one-axis estimates, §5](../reviews/squares-theorem/REVIEW.md#5-3-dependencies-and-the-two-one-axis-facts)

## 4. Dependencies and formal verification

**Evidence for the main theorem.** Each entry concerns the stated component of the proof.

| Input | Evidence |
| --- | --- |
| Board arithmetic and crossing content | Proved in §1. Several identities are **Lean**, including \(\gcd(g_i,g'_j)=1\) and crossing divisibility. |
| Halving, duplication, chord identities | Derived in §§1–2. The relevant algebra is **Lean** in [Squares.lean](../EffectiveHeights/Squares.lean) and [SquaresDuplication.lean](../EffectiveHeights/SquaresDuplication.lean). |
| Canonical height is a quadratic form: existence of the limit, the parallelogram law and bilinearity of the pairing. Nothing more is used: that the marks are not torsion follows from the explicit height floor, and the definiteness needed at rank two is proved in the text by rational approximation (Dirichlet's approximation theorem) | **External published theorem.** Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Ch. VIII, §9 (Proposition 9.1 and Theorem 9.3). |
| Formal group and smooth reduction | **External published results.** Silverman, Ch. IV §§1–3 and Ch. VII §2. The specific local consequences are derived in §§2–3. |
| Height comparison, finite coupling and real-place bound | The derivation in [§2](#canonical-heights-and-the-gram-estimates) includes the stronger real bound used in §5. [Independent review](../reviews/squares-theorem/REVIEW.md#3-4-the-height-machinery). |
| Trace, diagonal crossing bound, convex vertex test and rank-at-most-two argument | Derived in §2 and [independently reviewed](../reviews/squares-theorem/REVIEW.md#1-1a-the-centre-floor-and-the-threshold). |
| Centre floor | Proved via Gaussian factorization in §1. The alternative floor \(e>64\) is **Lean** in [`center_floor_64`](../EffectiveHeights/SquaresRankTwo/SmallCenterFloor.lean). |
| Parity and the norm-two obstructions | Derived in §2 and [independently reviewed](../reviews/squares-theorem/REVIEW.md#4-2-local-arguments). The primitive short-row splitting, the unit-pair obstruction and the group-progression obstruction have **Lean** proofs. |
| Covolume inequality and torsion of doubles | Derived in §2. The proof uses the canonical-height theorem and no torsion classification. |

The full exclusion is a written theorem with an [independent standalone review](../reviews/squares-theorem/REVIEW.md). The library's norm-two assembly, for ranks \((2,2)\) and in a second form for both ranks at most two, assumes only a short-row height input; dyadic parity (`Board.relation_even`) and the group-progression obstruction are proved in Lean. [Norm-two kernel assembly](../EffectiveHeights/SquaresRankTwo/AssemblyShortKernel.lean) · [Short rows and named hypotheses](../EffectiveHeights/SquaresRankTwo/ShortRows.lean) · [Group-progression proof](../EffectiveHeights/SquaresRankTwo/Progression.lean) · [Lean scope and axiom declarations](lean/README.md)

## 5. One rank-two axis and one rank-three axis

A singular Gram on the \(D\)-axis still gives an opposite-depth bound. The following strengthened version of the audited \(0.23\) estimate uses the elementary centre floor \(e\ge65\). For \(t=(\log2)/L\), \(0<t<1/6\). The step bound of §1 gives
\(\log S\ge\frac32 L+\frac{147}{100}\log2\), by the rational comparison
\([4(2-1/65)(1-1/65)^2]^{50}>2^{147}\).
In the stronger real bound in §2, \(2(2m+S)/S=4m/S+2\) decreases with \(S\). Replace \(S\) there by \(T(e)\) and use \(2T(e)/m\le4\sqrt{2/65}<3/4\). Thus the factor replacing 6 in the off-diagonal bound is at most \(19/4\), and \(\log_2(19/4)<9/4\) by \(19^4<2^{17}\). If \(K_S\le0.23L\), the normalized off-diagonal cap becomes \(b=6/25+(17/600)t\). The common diagonal lower bound is \(u=13/75+(49/200)t\), the upper bound is \(H=1+t/2\), and the trace is at least 2. At every \(t\in[0,1/6]\) the vertex is \((u,2-u-H,H)\), since the required strict affine inequalities hold at both endpoints. In units \(s=6t\), the cubic \(u(2-u-H)H-2b^2(1+b)\) has coefficients
\[
 \frac{62}{140625},\quad\frac{130487}{20250000},\quad
 \frac{10760929}{972000000},\quad\frac{324247609}{23328000000}
\]
in the basis \(\binom3j s^j(1-s)^{3-j}\). All are positive. This proves \(K_S>0.23L\) from a singular \(D\)-axis alone. [Refereed opposite-depth argument at the earlier floor](../reviews/squares-22/REVIEW-PART3.md#11-the-inputs-re-derived) · [Exact constants for the elementary floor](effective/theorem_constants.py)

The short-row sieve route also starts with the crossing inequalities, the common-depth lower bound in the marked lattice, and the rank-two relation bound. Its step giving a small \(S\)-axis diagonal from a Schur complement needs \(\det G_S=0\). The spectral route above likewise uses the second singular matrix to make \(K_D\) large. With rank three on \(S\), neither step supplies a lower bound proportional to \(L\) for \(K_D\). The one-axis coefficient inequality is still
\[
 \|c\|_\infty <\frac{(2/\sqrt3)(L+\frac12\log2)}
                         {\max\{K_D,f(\operatorname{sf}(D))\}} .
\]
Consequently the unknown large-word regime has small own depth and small own class. Rank three on \(S\) is compatible with large \(K_S\) and its resulting large lattice minimum. The pair sieve has no second input row. Its one-axis projection alone retains 20,349 profiles up to norm 74 before the cross-place norm-five exclusions. The explicit division covers show thinness on the rational root surface. Thinness here gives no point-height bound. [Refereed one-axis results and exact replay](../reviews/squares-22/REVIEW-PART3.md) · [One-axis computation and coefficient tail](effective/PART3.md)

The strongest next arithmetic test from these inequalities is to compare the large divisor of \(S/\prod_j g'_j\) away from \(D\), bounded from below in §3, with the denominators of short multiples of the central mark \(P_0\). At an odd prime dividing \(S\) but not \(D\) with unit central ordinate, the secant proof gives \([C]P_0\) formal at depth at least \(v_p(S)\). A bounded primitive row supplies only four possible \(C\)'s across the places. The zero-sum case uses \(\Delta\), and at nonunit central ordinates there is also a contribution from the denominator of \(2P_0\). A uniform estimate for the simultaneous prime powers furnished by those local equations, in terms of the large row contents carried by \(D\), would be the missing new input. The local divisibilities alone do not bound that divisor as the height and row vary. [Prior denominator conditions and their scope](../reviews/prior-squares/REVIEW.md#44-support-denominators-and-descent-caps) · [Heard, Remark 5.4](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf)

Further work is tracked in `squares/sector23/`.

## 6. History and reviews

The first proof combined a coupled Gram argument with a centre search through \(2^{18}\) and a bounded-relation sieve. The bound-40 rectangle certificate and the complete replay at bound 74 were independently reviewed. A later sieve-free proof still used the larger centre search. Its independent audit identified two improvements: the four-offset floor \(e\ge65\) suffices, and singularity of both Gram matrices handles rank one as well as rank two. Section 2 gives the analytic threshold \(e\ge24\) for the stated Gram estimates. A separate referee then checked the assembled proof as a standalone theorem. [Earlier sieve proof](effective/PART2.md) · [Sieve review](../reviews/squares-effective/REVIEW.md) · [Sieve-free proof](effective/PART3.md) · [Audit of the two improvements](../reviews/squares-22/REVIEW-PART3.md#24-two-strengthenings-checked-here) · [Standalone review](../reviews/squares-theorem/REVIEW.md)

