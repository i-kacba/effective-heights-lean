# Earlier work on semi-magic squares of cubes

## Statements digest

The results below come from the same owner's earlier attack on semi-magic squares of cubes. The status attached to each records the prior mathematical evidence. The two counterexamples below were also confirmed by a separate referee. Heights use natural logarithms and the convention \(\hat h(P)=\frac12\lim_{n\to\infty}4^{-n}h(x([2^n]P))\), the absolute logarithmic Weil height on \(\mathbb P^1\), and \(h(x(O))=0\). Write \(2\langle P,Q\rangle=\hat h(P+Q)-\hat h(P)-\hat h(Q)\). Use \(u^+=\max(u,0)\), and let \(\omega^2+\omega+1=0\), \([\omega](x,y)=(\omega x,y)\).

### Objects and polynomial identities

A rational cube grid is a projective \(3\times3\) array of roots \(c_{ij}\), with \(M_{ij}=c_{ij}^3=P_i-Q_j\). Here and below a transversal is the graph of a permutation of the columns. For a positive integral grid let \(Z=\max c_{ij}\). Define \(S=\sum P_i-\sum Q_j\), \(E_m=e_m(P)-e_m(Q)\) using elementary symmetric polynomials, and \(D=E_2^2-4SE_3\). A cell's arms are the other two cells in its row and the other two in its column. Let \(u_{ij}\) be the product of those four roots, and let \(B_{ij}\), \(C_{ij}\) be the respective row and column products of the two other **values**. Then
\[
 L_{ij}=B_{ij}+C_{ij}-SM_{ij},\qquad D=L_{ij}^2-4u_{ij}^3,\qquad
 Z_{ij}=(4u_{ij},4L_{ij})\in E_D:y^2=x^3+16D.
\]
Use \(E_D\) only for \(D\ne0\). The three line coefficients for the diagonal transversal, in cell order, are \((c_{12}c_{21},c_{02}c_{20},c_{01}c_{10})\), and the rest follow by column permutation. On a standalone primitive integral line \((a,b,c)\) with \(abcD\ne0\), put
\[
 D=(a^3-b^3-c^3)^2-4b^3c^3,\qquad P_a=(4bc,4(a^3-b^3-c^3))
\]
and take cyclic permutations. Here \(y_a+y_b=-8c^3\) and \(\sum_{i<j}y_i y_j=-16D\). The three line marks are the three corresponding grid cell points, with the displayed ordinate convention. This is a polynomial identity. Dividing line coefficients by a common scale \(g\) divides \(D,x,y\) by \(g^6,g^2,g^3\). Dividing all grid roots by \(g\) divides those quantities by \(g^{12},g^4,g^6\). Write \(D=ds^6\), \(s>0\), with signed sixth-power-free \(d\) for integral \(D\). Then \(E_D\to E_d\) divides the coordinates by \(s^2,s^3\). A **scalene** line has distinct coefficient values, equivalently distinct abscissae for \(abc\ne0\).

### Gram formula for a line

**Prior, refereed there, with the referee's safe inequalities.** Let \((a,b,c)\) be any primitive integral line as above. For any algebraic \(Q\in E_D\) put \(t(Q)=x(Q)^3/(16D)\) and \(t(O)=\infty\). At each place \(v\) define the homogeneous map and correction
\[
 F(U,W)=(U(U-8W)^3,64W(U+W)^3),\quad
 \Psi_v(U:W)=\tfrac16\log\frac{\|F(U,W)\|_v}{|64|_v\|(U,W)\|_v^4},\quad
 \Xi_v(t)=\sum_{n\ge0}4^{-n-1}\Psi_v(F^n t).
\]
Here \(\|\cdot\|_v\) is the sup norm on pairs. In a number field use absolute values extending \(\mathbb Q_v\) and weights \([K_v:\mathbb Q_v]/[K:\mathbb Q]\). Then \(t(2Q)=F(t(Q))\) and \(\hat h(Q)=h(t(Q))/6+\sum_v n_v\Xi_v(t(Q))\). In particular \(\Xi_p=0\) for every \(p\ge5\), including at bad primes of \(E_D\). For finite rational \(t\), \(\Xi_2/\log 2\) is \(1/3,1/6,0\) for \(v_2(t)\le0,=1,\ge2\), respectively. The value \(\Xi_3/\log3\) is \(-1/6\) for \(v_3(t)=0,v_3(t+1)=1\), \(-1/4\) for \(v_3(t)=0,v_3(t+1)\ge2\), and zero otherwise. Use \(v_p(0)=+\infty\). At \(t=\infty\), the projective formula gives \(\Xi_2=\log 2/3\), \(\Xi_\infty=-\log 2/3\), and zero at other rational places. These corrections sum to zero.

For each place of \(\mathbb Q\) set \(e_{v,i}=\log^+|t(P_i)|_v/6\), \(k_v=\min_i e_{v,i}\), \(x_{v,i}=e_{v,i}-k_v\), \(K=\sum_v k_v\), \(X_i=\sum_v x_{v,i}\). Here \(x_{v,i}\) already includes \(\log p\) at finite \(p\). Define \(S_c=P_a+P_b\) and
\[
 N_c=(a^2+ab+b^2)^2-c^3(a+b),\quad x(S_c)=4N_c/c^2,\quad
 t(S_c)=4N_c^3/(c^6D),\quad t(P_a)=4b^3c^3/D .
\]
In particular \(S_c\) is affine since \(y_a+y_b\ne0\). Define at each place
\[
 6\mu_c(v)=
 \log\max(|4N_c^3|_v,|c^6D|_v)
 -\log\max(|4b^3c^3|_v,|D|_v)
 -\log\max(|4a^3c^3|_v,|D|_v).
\]
Then \(\hat h(P_i)=K+X_i+\Xi(P_i)\), and \(2\langle P_a,P_b\rangle=\sum_v\mu_c(v)+\Xi(S_c)-\Xi(P_a)-\Xi(P_b)\), with \(\Xi=\sum_{v=2,3,\infty}\Xi_v(t)\).

For every finite prime the sorted \(e_{p,i}\) are \((k_p,k_p,k_p+x)\) for \(x\ge0\). Positive \(x\) occurs only opposite the unique coefficient divisible by \(p\). If it is opposite \(c\), \(x/\log p=\min(v_p(D)-v_p(4),3v_p(c))/6\). At \(p\ge5\) set \(\varepsilon_p=2\) when \(a\equiv b\bmod p\) and \(-1\) otherwise. Then \(\mu_c(p)=\varepsilon_p x_{p,c}\). The second type at positive \(x_{p,c}\) forces \(p\equiv1\bmod3\) and \(a^3\equiv b^3\bmod p\). At \(p=3\), \(\mu_c(3)=2x_{3,c}-(\log3)[x_{3,c}>0]\). At \(p=2\), \(\mu_c(2)=2x_{2,c}+\delta_2\log2\), where \(\delta_2=1/3\) if exactly one coefficient is even, \(-1/3\) if exactly two are even including \(c\), and \(0\) otherwise. Cyclically permute for other pairs.

Put \(A_c^{\rm fin}=\sum_{p\ge5}\varepsilon_p x_{p,c}+2x_{2,c}+2x_{3,c}\). The finite residuals after subtracting these leading terms and adding the local polarization of \(\Xi\) are
\[
 R_2\in\{0,\tfrac13,\tfrac23\}\log2,\qquad
 R_3\in\{0,-\tfrac12,-\tfrac23,-1\}\log3 .
\]
The following more restrictive rows are inclusions. Diagonal intervals in this table use the sharper real estimates verified by the referee.

| \(d\) | \(R_2/\log2\) | \(R_3/\log3\) | Diagonal correction \(\Xi(P_i)\) |
|---:|---|---|---|
| 68 | \(0,2/3\) | \(0,-1/2,-1\) | \([-0.5216,0.3662]\) |
| 181 | \(0,2/3\) | \(0,-1\) | \([-0.2469,0.3662]\) |
| 199 | \(0\) | \(0,-1\) | \([-0.0159,0.3662]\) |

Let \(B_+=\log 2+\frac12\log(11/10)\), \(B_-=\log2\), \(B_{\mathbb C}=\log(10/3)\), \(U=\log(3/2)/3\), and \(L=B_{\operatorname{sgn}D}/3\). The bounds \(-L\le\Xi_\infty\le U\) hold on the corresponding real elliptic curve, and \(-B_{\mathbb C}/3\le\Xi_{\mathbb C}\le U\) holds on the complex curve. After \(m\) terms the archimedean tail is at most \(\max(B,3U)4^{-m}/3\) in absolute value, with \(B\) chosen for the place. For any such line, all of the following hold.

- Diagonal error \(\Xi(P_i)\in[-\tfrac14\log3-L,\tfrac13\log2+U]\). Safe decimals are \([-0.5216,0.36621]\) for \(D>0\), \([-0.50571,0.36621]\) for \(D<0\).
- The second smallest real depth minus the smallest is at most \(\log(2+\sqrt 8)/6\) for \(D>0\) and \(\log4/6\) for \(D<0\). These are suprema. Let \(H=\max(|a|,|b|,|c|)\), \(\rho_L=\log(H^6/|D|)/6\). Then \(\rho_L\ge-\log5/6\), \(0\le e_{\infty,i}\le(\rho_L+\log4/6)^+\) and \(-\rho_L-\log64/6-\log5/3\le\mu_c(\infty)\le2\rho_L+\log5324/6\).
- With \(E_c=2\langle P_a,P_b\rangle-A_c^{\rm fin}-\mu_c(\infty)\), use \(-\log3-L-2U\le E_c\le(2/3)\log2+U+2L\). The respective safe decimal intervals are \([-1.616,1.092]\) and \([-1.600,1.060]\).
- For the real defect of the pair, \(\delta_\infty=\mu_c(\infty)-2x_{\infty,c}\) lies in \([-(25/6)\log2,(15/6)\log2]\), and tends to \(\log3-\log2/3\) along any sequence with \(x_{\infty,c}\to\infty\). Thus the error after taking \(A_c^{\rm fin}+2x_{\infty,c}\) is in \([-4.504,2.825]\). Adding exact endpoints and then rounding yields the sharper common interval \([-4.488378,2.752168]\) used in the rank-one proof.
- For a primitive line, order \(B_i=\max(|D|,4|a_ja_k|^3)\) as \(B_{\max}\ge B_{\rm mid}\ge B_{\min}\). Then \(K+\sum_iX_i=\tfrac16\log(B_{\max}B_{\rm mid}/B_{\min})-\tfrac13(\log2)[2\mid D]\in[\log H-\tfrac16\log8,\log H+\tfrac16\log5]\). Both endpoints are attained, at \((1,1,2)\) and \((1,1,-1)\). Source: corrected in this attack, `general/gram-formula` §6, refereed in `reviews/general`.
- Let \(k_p^{\mathrm{ord}}=k_p/\log p\) and \(K^{\rm fg}=\sum_{p\ge5:\,k_p^{\mathrm{ord}}>v_p(d)/6}k_p\). For every integer combination \(Q=\sum_i n_i P_i\ne O\), \(\hat h(Q)\ge K^{\rm fg}-0.354\) if \(D>0\) and \(\hat h(Q)\ge K^{\rm fg}-(\log2)/3\) if \(D<0\). For every Eisenstein combination \(Q=\sum_i[\alpha_i]P_i\ne O\), \(\hat h(Q)\ge K^{\rm fg}-0.484\). At an included prime, after normalization the marks lie in the same formal subgroup of depth \(k_p^{\mathrm{ord}}-v_p(d)/6\). That subgroup is closed under the relevant multiplications. The constants are independent of all coefficients.

**Refuted endpoints and unsupported observations.** The real defect bounds \(0.260\), \(0.2596\) for \(D>0\) and \(0.2310\) for \(D<0\) are below the corresponding exact suprema. The checked \(\delta_\infty\) endpoints \(-0.743,-0.7433,0.990,0.9897\) and the negative-\(D\) lower endpoint \(-0.6931\) fail. The checked negative-real \(\Xi_\infty\) upper endpoint \(0.04360\), checked universal diagonal upper endpoint \(0.3266\), and negative-\(D\) diagonal lower endpoint \(-0.5057\) fail literally. The four-decimal total off-diagonal interval \([-1.5607,1.5607]\) fails on both sides, and \(R_\infty\le1.0986\) fails. The proposed exact-log interval \([-(2/3)\log2,\log3]\) for \(R_\infty\) remains numerical. The real cusp limit is proved, while cancellation with the finite offsets on cusp families is refuted. The fixed-\(d\) failure claimed for omitted bad places is unestablished by controls with varying \(d\). A line with zero excess has bounded off-diagonal terms by the displayed inequalities. Exact orthogonality does not follow. Source: Gram referee, §§1–5 and “Safe inequalities”, and cyclic-packet referee, §1. The identity \(K+\sum_iX_i=\tfrac16\log\max(|D|,4M^3)-\tfrac13(\log2)[2\mid D]\), stated as exact in the Gram report and accepted by its referee, is also refuted: it omits the real defect \(\tfrac16\log(B_{\rm mid}/B_{\min})\in[0,\tfrac16\log(2+\sqrt8)]\). Example: \((2,3,4)\), \(D=-23\), missing \(\tfrac12\log\tfrac43\). The interval is unaffected (`reviews/identity-audit`).

### Nine-cell depth patterns

**Prior, refereed there and independently replayed.** Let \(f:\{0,1,2\}^2\to L\) for any linearly ordered \(L\). The minimum of \(f\) occurs at least twice on each of the six transversals if and only if every sublevel set \(\{f\le l\}\) meets every transversal in \(0,2,3\) cells. Call a subset with that intersection property good. Exactly 50 of the 512 subsets are good, including the empty and full sets. For \(C=\{f>\min f\}\) the possible forms and all further constraints are as follows.

1. \(C=\varnothing\).
2. \(C\) is a nonempty subset of one row or column. Its values above the global minimum are arbitrary.
3. \(C\) is one transversal. Its own minimum must occur at least twice.
4. \(C=\{(i_0,j_0)\}\cup(\{i\ne i_0\}\times\{j\ne j_0\})\). The two transversals through the corner must each have a repeated minimum. The other four transversals each meet \(C\) in one block cell.

These constraints are sufficient. There are nine singleton complements, 18 axis pairs, six full axes, six transversals, nine corner configurations and one empty complement, in addition to the full complement of the empty sublevel. There are 400 labeled weak orders, equivalently strict chains of nonempty good sublevels ending at the full set. Define the **union** of transversal excess supports by \(U=\bigcup_T\{i\in T:f(i)>\min_{j\in T} f(j)\}\). In the first three cases \(U=C\). In the fourth case \(U\) is the block, with the corner included exactly when its depth exceeds the minimum in at least one of its two transversals. There are 153 labeled corner orders of the first kind and 81 of the second. In the transversal case the transversal itself has only zero or one positive excess, while opposite-parity transversals account for all three cells in the union.

At any finite place the nine cell depths satisfy these hypotheses. For cells in different rows and columns, apply the line formula on their unique common transversal, with the excess at its third cell. At infinity take the actual excess over the three-cell minimum even if the two smallest depths differ. The combinatorial classification supplies permissible depth functions. Arithmetic realization of the difficult profiles is a separate question. Source: Gram report §6 and Gram referee §§5–6.


### Local packet theorem, primitive divisors and uniform floor

**Prior, refereed there.** Let \(k=16d\ne0\) with \(d\) a signed sixth-power-free integer for the good-prime statements, and let \(P_i=(x_i,y_i)\in E_d(\mathbb Q)\) be affine, with \(x_i\ne0\) and \(\sum_{i<j}y_i y_j=-k\). For any prime \(p\) at which \(P_a,P_b\) have integral coordinates and \(v_p(y_c)=-3e<0\), use \(s_0=v_p(x_a)=v_p(x_b)\ge0\). Then
\[
 (y_a+y_b)(y_a+y_c)=x_a^3,\quad
 (y_b+y_a)(y_b+y_c)=x_b^3,\quad
 v_p(y_a+y_b)=3e+3s_0,\qquad
 v_p((x_b/x_a)^3-1)\ge3e.
\]
For \(p\ne3\), there is a unique \(\zeta\in\mu_3(\mathbb Z_p)\) with \(v_p(x_b-\zeta x_a)\ge3e+s_0\). For \(p=3\) the unit ratio is \(1\bmod3\) and \(v_3(x_b/x_a-1)\ge3e-1\). For \(p\nmid6d\), \(P_b+[\zeta]P_a\in E_{3e}(\mathbb Q_p)\), where \(E_j=\{O\}\cup\{v_p(x)\le-2j\}\), \(j\ge1\). This includes reduction to a flex and uses smooth reduction. The valuation-only statements also hold at bad primes.

For every nontorsion rational \(G\) write \(x([n]G)=A_n/B_n^2\) in lowest terms, \(B_n>0\), for \(n\ne0\). At every prime of this integral short model, let \(r\) be the order of the class of \(G\) modulo \(E_1(\mathbb Q_p)\). Then \(p\mid B_n\) precisely if \(r\mid n\), and then \(v_p(B_n)=v_p(B_r)+v_p(n/r)\). At a good prime \(r\) is the order of reduction. This uses the formal logarithm at odd primes and direct duplication at 2. If the marks are pure multiples \([a]G,[b]G,[c]G\) with distinct abscissae, \(c=\max(|a|,|b|,|c|)>0\) after reindexing and changing \(G\)'s sign, then \(B_c\) has no good ordinary primitive divisor \(p\nmid6d\), where primitive means absent at positive indices smaller than \(c\). At such a divisor \(r=c\). The type-1 congruence would imply \(cp^{2e}\mid a+b\). The other type would imply \(cp^{2e}\mid a^2-ab+b^2\) and \(p\equiv1\bmod3\). The latter is impossible by \(0<a^2-ab+b^2<3c^2\) and \(c\le(\sqrt p+1)^2<p^2/3\) for split \(p\ge7\).

For every physical scalene cyclic packet \(P_i=[n_i]G+T_i\), with rational torsion \(T_i\), let \(c=\max_i|n_i|\) and choose \(n_c=c\) by reversing \(G\). A good \(p\ge17\) cannot be signed primitive in the denominator of \(x([c]G+T_c)\), meaning it divides that denominator and none at \(|n|<c\) with \([n]G+T_c\ne O\). For \(T_c\ne O\) the same exclusion holds for every good \(p\ge5\). Here physical means the marks of a positive grid, with all three marks nontorsion. Among physical curves the torsion exponent is \(1,2,3\). Primitive divisors for moving shifts or the Fermat plane coordinate have their own definitions.

**Prior, refereed there, exact floor.** For all \(k\in\mathbb Q^\times\) and all nontorsion \(G\in\{y^2=x^3+k\}(\mathbb Q)\), one has \(\hat h(G)>0.074=37/500\). Put \(W=x(G)^3/(4k)\). The comparison \(h(W)\le6\hat h(G)+\log18\) and \(\hat h(G)\le0.074\) would give \(H(W)=\exp(h(W))\le28\). Under duplication \(W\mapsto W(W-2)^3/(4W+1)^3\). Among reduced rationals \(W=A/B\), \(B>0\), \(\max(|A|,B)\le28\), the four preperiodic or pole cases are \(0,-1,2,-1/4\). They give torsion by the finite fibres of \(W\). For each remaining candidate (963), the numerator/denominator maximum after five iterations has bit length at least 667. This forces \(6\cdot4^5\hat h(G)\ge h(W([32]G))-\log18>666(0.692)-3>6\cdot4^5(0.074)\). The floor is distinct from the formal-group floor for combinations.

**Prior, refereed there, cap with published height inputs.** Fix \(d\in\mathbb Q^\times\) and a triple \(P_i\in E_d(\overline{\mathbb Q})\) with nonzero affine abscissae, \(\sum_{i<j}y_i y_j=-16d\), and rank at most one for the integer span modulo torsion. For a chosen sixth root \(\delta\) of \(d\), use \(w=x/(4\delta^2), v=(y/(4\delta^3)-1)/2\) on \(v^2+v=w^3\). Let \(h_2\) be the absolute point height of the product Segre embedding of the three plane cubics, with finite sup and archimedean Euclidean norms. Then
\[
 h_2(P)\le1\,221\,748,\qquad \sum_i\hat h(P_i)<407\,251.
\]
A sharper bound from the same argument for the latter sum is
\[
 \frac{21609(3\log(333/4)+\tfrac12\log7)+\tfrac32\log5}{3-108/49}<386\,576.
\]
For a physical cyclic packet on the signed sixth-power-free model with a rational nontorsion generator \(G\) and rational torsion offsets, \(\hat h(G)<15.047,\ \log|d|<552,\ \max_i|n_i|\le2345\). Sources: Primitive denominators, §§1, 3–5, and its referee, §§1–4. Single-packet cap referee, §§1–6, 8.

### Uniform rank-one exclusion

**Prior, refereed there after exact replacement of the original floating height filter.** For every primitive \((a,b,c)\in\mathbb Z^3\) with \(abcD\ne0\), assume its marks on \(E_d\) are nontorsion and have pairwise distinct abscissae. Their integer span modulo rational torsion has rank one if and only if the line is a permutation of \((1,-2,-3)\) or of its simultaneous negation. The class is \(d=432\), and in the signed representative the marks are \((24,144),(-12,72),(-8,-80)\), the first three multiples of \((24,144)\). In particular all scalene transversals of a positive rational distinct cube grid have marked rank at least two, hence its rational curve has rank at least two. Such a grid has a scalene transversal: with rows and columns sorted increasingly, the complementary off-diagonal products on the increasing diagonal are strictly ordered. The earlier analysis gives at least five scalene transversals.

For formalization, fix \(g=\hat h(G)>37/500\) and \(P_i=[n_i]G+T_i\), \(n_i\in\mathbb Z\setminus\{0\}\). The diagonal error is in \([-0.521588,0.366205]\). The off-diagonal inequalities for any permutation \((i,j,k)\) are
\[
 -X_i-4.488378\le2\langle P_j,P_k\rangle\le2X_i+2.752168.
\]
Thus \((n_jn_k-n_i^2)g\le1.897672-K\) and \(-(2n_jn_k+n_i^2)g\le5.009966-K\). Relaxing \(K\) to \(0\) in these six inequalities yields a finite word test, apart from all-equal words after permutations and simultaneous signs. With either \(1\le a\le b\le c\) as integer indices or \(1\le a\le b,c<0\), there are 457 nonequal words: 184 with distinct absolute values and largest index at most 17, and 273 repeats with largest index at most 34. There are 164 words with maximum at most 6 and 293 others. For the 40 words reaching 19 the largest \(g\) allowed by the inequalities is \(2504983/18500000<0.13541\). All 40 have repeated absolute indices. The height ceiling for the 293 remaining shifted words is \(192691/500000=0.385382\).

The pure test through index 18 consists of the four relative sign choices on each \(0<a<b<c\le18\), 3,264 signed words. Rational roots of the cleared ordinate equation in \(t=x(G)^3/k\) leave only \(t=2\), indices \((1,2,3)\), up to signs and permutations. Rational \(t\notin\{0,-1\}\) can be tested on \((x(G),y(G),k)=(t(t+1),t(t+1)^2,t^2(t+1)^3)\). The only rank-positive rational torsion cases are order 2 with \(-k\) a cube and order 3 with \(k\) a square. Thus for shifted words use \(t=r^3\) or \(t=Y^2-1\) respectively. The exact small-word elimination finds only \(t=0,-1,8\) in the shifted tests, singular or torsion. For the 293 remaining words, \(H(r)\le8\) and \(H(Y)\le38\) follow from \(H(t)\le72e^{6g}\). The exact modular sieve has zero survivors by prime 43 in the order-two family and by prime 67 in the order-three family. An all-equal scalene word requires three different offsets, hence the full orbit of order-three torsion. For \(T=(0,\sqrt{k})\) on that family the normalized ordinates of \(P,P+T,P+2T\) are \(Y,(Y-3)/(Y+1),(-Y-3)/(Y-1)\); their pairwise product sum is \(-9\), whereas the normalized packet equation requires \(-1\). The non-scalene line \((1,1,2)\) has \(D=32\) and marks \((G,G,G+T)\) with \(G=(8,-32), T=(-8,0)\), and \(G+T=(4,24)\). Source: Cyclic packets and its referee, §§1–5.

### Same-axis pairing

**Prior, subsequently refereed.** The referee confirms the formula and bounds. A finite record must retain the valuation data for the corrections at 2 and 3. For any additive rational cube grid with \(D\ne0\), take two cells in the same row or column with respective values \(A,B\), third value \(T\), marks \(Z=(4u,4L),Z'=(4u',4L')\), and \(G=T(B-A)\). Assume \(uu'G\ne0\). Then \(L-L'=2G\). For primes \(p\ge5\), set \(V=v_p(D)\), \(r=v_p(u), r'=v_p(u')\), \(m=\min(r,r')\), \(h=(V-3r)^+/6,h'=(V-3r')^+/6\). Define \(b_p=(v_p(G)+V/2-3m-3h)^+\) when \(h=h'\), and \(b_p=0\) otherwise. Positive \(b_p\) implies \(r=r'\) and \(u/u'\bmod p\in\mu_3(\mathbb F_p)\). Let \(B_1,B_\omega\) sum \(b_p\log p\) over the positive events with residue \(1\) and residue different from \(1\), respectively. These rules also cover \(p\mid d\).

For \(\zeta\in\{1,\omega,\omega^2\}\) set \(R_\zeta=Z-[\zeta]Z'\),
\[
 N_\zeta=(u^2+\zeta uu'+\zeta^2u'^2)^2-(u+\zeta u')G^2,\qquad
 t_\zeta=t(R_\zeta)=4N_\zeta^3/(DG^6).
\]
At \(p=2,3\) choose the unique place of \(\mathbb Q(\omega)\) over \(p\), normalized by \(v_p(p)=1\) and \(v_p(N_\omega)=\frac12v_p(\mathrm N(N_\omega))\). At the infinite place use the usual complex modulus. For \(v=2,3,\infty\) define
\[
 A_v=\tfrac19\log\frac{\max(1,|t_\omega|_v)}{\max(1,|t_1|_v)} .
\]
Then
\[
 2\langle Z,Z'\rangle=-\tfrac23B_1+\tfrac13B_\omega+A_2+A_3+A_\infty+\mathcal R,\quad
 \mathcal R=\tfrac23\big(\Xi_2(t_\omega)-\Xi_2(t_1)+\Xi_3(t_\omega)-\Xi_3(t_1)
                +\Xi_{\mathbb C}(t_\omega)-\Xi_{\mathbb R}(t_1)\big).
\]
Use the homogeneous corrections in the Gram formula. The written result bounds \(\mathcal R\) between \(-\frac29\log2-\frac16\log3-\frac23(B_{\mathbb C}/3+U)\) and \(\frac29\log2+\frac16\log3+\frac23(B_+/3+U)\), hence \(-0.695<\mathcal R<0.592\). In the finite local extensions with \(v_p(p)=1\) the corrections are
\[
 \Xi_2/\log2=(2-\max(0,v_2(t)))^+/6,\qquad
 \Xi_3/\log3=
 \begin{cases}-\min(v_3(t+1),3/2)/6 & v_3(t)=0,\\0&\text{otherwise}.\end{cases}
\]
On positive grids the real term can be written \(-2b_\infty/3\) with additional error at most \(2\log(33)/3\). For the exact definition, divide the two abscissae by \(|16D|^{1/3}\) and order them \(a\ge b>0\), and divide their corresponding ordinates \(y,y'\) by \(|16D|^{1/2}\). Put \(H=a^2+ab+b^2\). For \(b\ge4,yy'>0\), take \(b_\infty=\log(|\sqrt a-\omega^2\sqrt b|/|\sqrt a-\sqrt b|)\). For \(b<4,a\le16\), take \(b_\infty=\frac12\log(\max(1,H^2/|y-y'|^2)/\max(1,|y+y'|^2/H))\). For other pairs take \(b_\infty=0\).

The intrinsic identity for any two points on a Mordell curve over a number field is \(2\langle Z,Z'\rangle=(\hat h(R_\omega)+\hat h(R_{\omega^2})-2\hat h(R_1))/3\). It is valid at coincidences with \(\hat h(O)=0\), and \(x=0\) marks are torsion. For rational grids the formula fills the 18 same-axis entries. Combining its residual with the safe Gram errors gives a row-sum operator norm error \(<10.932\) for the leading matrix defined using both pairing rules and the diagonal leading terms. Zero transversal excess can still leave axis terms. Source: Same-axis pairings §§1–7.

### Rank-two height cap attempt

**Prior, with separate referee corrections.** Theorem 5 as printed is refuted below. No height cap. The setting for the principal gap argument is a torsion-free rank-two lattice \(\Lambda=E_d(\mathbb Q)\) with regulator \({\rm Reg}=\det(\langle A_i,A_j\rangle)_{i,j=1}^2\) for a basis. Write \(\Lambda_\omega=\Lambda+[\omega]\Lambda\), free of rank two over \(\mathbb Z[\omega]\), and use \(H(U+[\omega]V)=\hat h(U)+\hat h(V)-\langle U,V\rangle\).

1. For a finite set \(T\) of odd primes, integers \(J_p>i_p\ge1\) and independent \(S,S'\in\Lambda\), assume \(S,S'\in E_{J_p}(\mathbb Q_p)\) and that some point of the lattice has exact depth \(i_p\) for each \(p\). Then
   \[
   \sum_{p\in T}(J_p-i_p)\log p\le\log|\det_\Lambda(S,S')|
           \le\tfrac12\log(\hat h(S)\hat h(S')/{\rm Reg}).
   \]
   In the Eisenstein version take a chosen prime at each rational split \(p\), the depth there, independence over \(\mathbb Z[\omega]\), and right-hand bounds \(\log N(\det_{\Lambda_\omega}(S,S'))\le\log(H(S)H(S')/{\rm Reg})\). The proof uses the index of the intersection of sublattices, the local order \(p^{J_p-i_p}\) and Hadamard. The statement extends to a rank-two marked sublattice with its regulator whenever it contains the indicated points and witnesses.
2. Suppose the nine cells lie in \(\Lambda\), and a cell \(c\) is the only pole on each of its two transversals \((a,b,c),(a',b',c)\) at a good \(p\ge5\) with \(p\nmid d\). If its depth is \(x_p\), choose the distinguished roots \(\omega^z,\omega^{z'}\) for which \(S_z=P_a+[\omega^z]P_b\), \(S'_{z'}=P_{a'}+[\omega^{z'}]P_{b'}\) have depth at least \(3x_p\) at the chosen place. For a fixed root pair let \(m^{zz'}=\sum_p x_p\log p\) over all these primes of that pair. Either the two sums are linearly dependent over \(\mathbb Z[\omega]\), or \(m^{00}\le\tfrac14\log(\hat h(S_0)\hat h(S'_0)/{\rm Reg})\) in the rational case, and \(m^{zz'}\le\tfrac12\log(H(S_z)H(S'_{z'})/{\rm Reg})\) in the other cases. At an inert prime only the rational root is available. The analogous estimate for any two attached pair sums obtains at pure transversal and corner places with common positive depth and zero off support.
3. Suppose \(n_aP_a+n_bP_b+n_cP_c=O\), \(n\in\mathbb Z^3\setminus\{0\}\). At a good \(p\ge5\), \(p\nmid d\), with normalized \(\log p\)-free depths \((k,k,k+x)\), \(k,x\ge1\) and excess at \(c\), the formal-log statement gives \(p^x\mid n_a-n_b\) for type 1, plus \(p^{2x}\mid n_c\) if \(n_a=n_b\). For type \(\omega\) it gives \(p^x\mid n_a^2+n_an_b+n_b^2\). In rank two a primitive relation has \(|n_i|\le\sqrt{\hat h(P_j)\hat h(P_k)/{\rm Reg}}\) by minors. Summing the mixed excess constraints over distinct primes bounds their total by \(\log\max(|n_a-n_b|,|n_c|^{1/2})+\log(n_a^2+n_an_b+n_b^2)\) per line and opposite cell in the nontorsion setting. The uncharged profiles are a positive constant on all cells, an arbitrary support on one axis with zero outside, a positive constant on a transversal with zero outside, or a positive constant on a corner-plus-block with zero outside. This is a good-prime conclusion.
4. The proposed combination floors require the combination \(Q\ne O\). For an integer \(m\), set \(Q=P_a+P_b+[m]P_c\), and \(X_c^1=\sum x_{p,c}\) over good \(p\ge5\), \(p\nmid d\), of type 1. The written nonidentity bound is \(\hat h(Q)\ge K^{\rm fg}+(3\ \text{if }m=0,\ 1\ \text{otherwise})X_c^1-0.354\). For \(\alpha\in\mathbb Z[\omega]\) and \(Q=P_a+[\omega]P_b+[\alpha]P_c\ne O\), the analogous \(H(Q)\) lower bound is \(K^{\rm fg}+\frac12(3\ \text{if }\alpha=0,\ 1\ \text{otherwise})X_c^{\omega,+}-0.484\), where \(X_c^{\omega,+}\) counts good excess primes whose distinguished root in the chosen completion is \(\omega\). A type-1 excess prime with \(p\nmid m\) certifies \(Q\ne O\) for \(m\ne0\). The finite group argument supplies a depth for \(O\) as well, but the canonical height inequality applies to nonidentity points.
5. For the zero-axis cases of \(d=68,181,199\), use the basis and \(R=iA+jB\) below. Put \(\mathfrak m=72/\gcd(72,i,j)\in\{9,18,36,72\}\). The written quantization for proportional pair sums either gives a unit proportionality from the class-specific list, or gives \(\sqrt{H(S_z)}+\sqrt{H(S'_{z'})}\ge\mathfrak m_*\sqrt{\kappa m^{zz'}-0.484}\) when the radicand is nonnegative. Here \(\kappa=3\) for \((0,0)\), \(3/2\) otherwise, and \(\mathfrak m_*=\mathfrak m\) on \(\pm R\) rows, \(\mathfrak m/\sqrt3\) on the zero row for \((z,z')\ne(0,0)\). The zero row with \((0,0)\) has no such bound in the report. On a \(\pm R\) row, label \(a,a'\) from the zero row and \(b,b'\) from the other nonzero row. The displayed exceptional unit is \(S_z=[\omega^{z-z'}]S'_{z'}\). At a zero-row cell, label \(a,a'\) from \(R\), \(b,b'\) from \(-R\). A unit relation with exactly one index zero is impossible, and when both are nonzero the exceptional unit is \(S_z=[\varepsilon_z/\varepsilon_{z'}]S'_{z'}\), where \(\varepsilon_1=1,\ \varepsilon_2=-\omega^2\). The report excludes equal nonzero phases by equality of two distinct marks on a row, and opposite nonzero phases in the zero row by the ordering of same-column abscissae.

An exact conic identity supplies infinitely many positive scalene lines with \(P_a+P_b=P_c\), independent of the rank-two search. For \(c(a+b)=a^2+ab+b^2\) take the chord slope \(-2(a+b)\). Substituting \(a=r(r+s), b=s(r+s), c=r^2+rs+s^2\) gives \(D=-(rs)^3 c^2(4r^2+7rs+4s^2)\). The leading model for the whole grid has 16 configuration dimensions. The 270 axis-plus-constant numerical searches gave zero feasible rank-two configurations. The full 499-atom global search remained unresolved, and the rank-three leading model has numerical solutions. A rigorous model certificate and control of the exceptional places would be needed for an explicit cap by this route. Source: Rank-two Gram report, Theorems 1–6 and §§2–7.


### Function-field rank and Albanese multiplicities

**Prior, subsequently refereed with repairs.** Over the complex numbers the change of model from \(u^2+v^3=D_T\) is \(x=-\sqrt[3]{16}\,v,\ y=4u\). Use the three cyclic packet identities in place of the printed quasi-toric decompositions in the cited example. Let \(X\) be the projective cube-root grid over \(\mathbb Q\) cut out by the four independent additive rectangle equations in the cubes of the roots. In a reference chart \(c_*\ne0\) put \(D_*=D/c_*^{12}\) and use the cell points scaled by \((c_*^4,c_*^6)\) on \(E:y^2=x^3+16D_*\) over the function field. Set \(R=\mathbb Z[\omega]\), \(\rho=1+2\omega\), and identify \(R/(\rho)=\mathbb F_3\). Write \(v_\pi\in\mathbb F_3^9\) for the incidence vector of a transversal \(\pi\) and \(C=\operatorname{span}_{\mathbb F_3}\{v_\pi\}\). Then the reported result, with coordinates in the basis supplied by the cell sections, is
\[
  E(\mathbb Q(X))=\mathbb Z^9,\qquad
  E(\mathbb Q(\omega)(X))=E(\overline{\mathbb Q}(X))=E(\mathbb C(X))
   =\rho^{-1}\{a\in R^9:a\bmod\rho\in C\}.
\]
The groups are torsion-free, \(\dim C=5\), and the index over \(R^9\) is \(3^5\). On \(E':y^2=x^3-432D_*\), put \(\iota(x,y)=(x/\rho^2,y/\rho^3)\). In raw homogeneous line coordinates one obtains \(R_\pi=(12H_\pi,-36N_\pi)\) where \(H_\pi=s_1^2-s_2\), \(N_\pi=s_1^3-s_1s_2-s_3\), \(s_i=e_i(a,b,c)\), and the reference chart uses the usual weight scaling. With \(\widehat\phi(R_\pi)=\sum_{j\in\pi} Z_j\), these lift sections map under \(\iota\) to \(-v_\pi/\rho\) using the integer incidence vectors. The enlargement is generated by the lifts and \(R^9\). The formula gives geometric rank 18 over \(\mathbb Z\) and nine over the Eisenstein ring. The separately reported norm-one section counts are 18 on \(E\) and 12 on \(E'\) over \(\mathbb Q(X)\), and 378 on each geometrically, where norm one is the normalized degree along a very general pulled-back line and corresponds to weighted regular coordinates.

For one arbitrary-transversal plane with independent coordinates \((a:b:c)\) and dual sextic \(D=0\), the Alexander polynomial is \((t^2-t+1)^3\). The geometric section lattice in the three mark coordinates is \(R^3+R(1,1,1)/\rho\) with index 3 over the mark span. The rank input comes from Cogolludo-Agustín and Libgober, Theorem 1.1 and Example 6.1 (69). [Cogolludo-Agustín–Libgober](https://arxiv.org/abs/1008.2018)

In the following table every Albanese is that of a smooth projective model of the indicated connected function-field cover over \(\mathbb C\), up to isogeny. Let \(E_0:y^2=x^3+16\), and \(E_F\) be the Fermat cubic \(X^3+Y^3+Z^3=0\). In gap covers adjoin a cube root of each indicated gap divided by \(M_*\), where a gap is \(P_i-P_j\) or \(Q_i-Q_j\). The orientation field adjoins \(\sqrt{D_*}\). For each transversal its incidence cover adjoins one Fermat intersection of the line, and its ordered splitting cover adjoins all three. Over the orientation field the full cell descent cover adjoins cube roots of the nine \(L_{ij}+\sqrt D\) in the reference chart, using the corresponding weight and an irrelevant complex constant factor.

| Cover | Reported Albanese |
|---|---|
| \(X\) and its orientation double cover | \(0\) |
| Sixth root of \(D_*\) | \(E_0^9\) |
| One gap cube root | \(E_F^3\) |
| Two gaps on one axis | \(E_F^6\) |
| Three gaps on one axis | \(E_F^{13}\) |
| All six gaps | \(E_F^{35}\) |
| One transversal incidence or splitting cover | \(E_F\) or \(E_F^2\), respectively |
| Common ordered splitting cover of all six, and full cell descent cover | \(E_F^{12}\) for each |

The gap lower bounds come from triangle pencils \(T_{12}+T_{23}=T_{13}\) and cross-ratio pencils \(T_{12}T_{34}+T_{14}T_{23}=T_{13}T_{24}\), \(T_{ij}\) denoting the difference of two of the six labels. The six gap cover uses 20 and 15, respectively. Neither arbitrary mixed composita nor arithmetic rank jumps are covered. This determines a section count if established, independently of the classical rank threshold \(n-s_0\). Source: Generic Mordell–Weil report §§2–6 and Multiplicity report §§1–5.

### Finiteness and uniform counts

**Prior, refereed there with repairs, using the published uniform Mordell–Lang theorem.** Every constant denoted \(C\) or \(c\) in these existence statements is absolute for its stated family. An explicit numerical value is unavailable. The fixed-sextic argument uses Gao–Ge–Kühne Theorem 1.1′ on the complement of positive-dimensional cosets. The two other counts use the full coset-cover form of Theorem 1.1, checked in the uniformity referee report against v4. For a finite-rank subgroup \(\Gamma\) in a polarized abelian variety of dimension \(g\) and a closed irreducible subvariety \(B\), this gives a cover of \(B\cap\Gamma\) by at most \(c(g,\deg B)^{1+\operatorname{rk}\Gamma}\) geometric cosets contained in \(B\). [Gao–Ge–Kühne](https://arxiv.org/abs/2105.15085)

- **Fixed sextic class.** For every number field \(K\) and \(d\in K^\times\), put \(W_d\) equal to the closure of the locus of affine triples \((Q_i)\in E_d^3\) with \(x(Q_i)\ne0,\sum_{i<j} y(Q_i)y(Q_j)=-16d\). There are at most \(c^{1+3\,\operatorname{rk}E_d(K)}\) such triples over \(K\). The geometric input is that no positive-dimensional coset contained in \(W_d\) passes through such a triple. For every \(d\in\mathbb Q^\times\), the number of rational projective root grids with nonzero cells, arbitrary signs, and \(D\in d\,\mathbb Q^{\times6}\), is at most \(C^{1+\operatorname{rk}E_d(\mathbb Q)}\). One may equivalently count primitive integral grids up to overall sign, or absorb a factor two to count both signs. The six ordered pair-product triples determine the grid projectively. Sources: the fixed-sextic theorem in the Wildcard report §3, and repairs to its coset lemma in the ordered-cover referee report §8 (m2).
- **Fixed squareclass and line-defect support.** Fix \(d_2\in\mathbb Q^\times/\mathbb Q^{\times2}\) and a finite set \(T\) of rational primes. Use \(F=\mathbb Q(\sqrt{d_2},\omega)\) and \(D\in d_2\mathbb Q^{\times2}\). In each ordered transversal use \(A=a^3,B=b^3,C=c^3,\ s=\sqrt D,\ z_2=(A+B-C+s)/2,\ z_0=(B+C-A+s)/2\) and use the cube class of \(\mu=z_2\bar z_0\), with \(\bar s=-s\) in the displayed expression. A rational prime is a line defect when the valuation of \(\mu\) is nonzero modulo three at some place over it in \(F\). Changes of ordering invert or preserve the class and preserve this support. Let \(F(S,3)=\{[z]\in F^\times/F^{\times3}:v_w(z)\equiv0\bmod3 \text{ outside }S\}\), where \(S\) is the places over \(T\cup\{3\}\), and \(L/F\) the compositum of cube roots of representatives of that finite group. Set \(r=\operatorname{rk}E_F(L)\), where here \(E_F\) is the Fermat cubic. Then the number of projective positive rational cube grids with **at least four distinct cell values** and all six line defects supported on \(T\) is at most \(C^{1+r}\). The number is also at most \(C'^{1+|T|+\rho_3(d_2)}\), where \(\rho_3(d_2)=\dim_{\mathbb F_3}\mathrm{Cl}(\mathbb Q(\sqrt{d_2}))[3]\). Per tuple of cubic étale algebras \(C_i\) for the six lines, the group is the product of \(A_{C_i}(\mathbb Q)\), \(A_{C_i}=\ker(\operatorname{Res}_{C_i/\mathbb Q}E_F\to E_F)\) for the sum map. With rank \(r_{\rm tw}\) for that group, the bound is \(C_0^{1+r_{\rm tw}}\). Its proof uses dimension 12, at most \(6^6\) labelings, and a torsion factor bounded by \(\tau^{12}\) where \(\tau=\max_{[N:\mathbb Q]\le6}\#E_F(N)_{\mathrm{tors}}\). The cut at four is sharp: a repeated-axis family of three distinct values has fixed \(d_2,T\) and infinitely many projective grids. Sources: Ordered Fermat lines §§5, 8, its two referee reports, and Uniformity Theorem 2.1 with the referee's reducible-algebra and bounded-multiplicity argument.
- **Two fixed gap classes.** Let \(K\) be any number field, \(k_1,k_2\in K^\times\), and \(F_k\) the smooth projective Fermat curve \(x^3-y^3=k\) with origin \((1:1:0)\). For every projective cube grid over \(K\) with nine pairwise distinct nonzero cell values, no two summing to zero, and adjacent column gaps \(g_{01}=Q_0-Q_1\in k_1 K^{\times3}\) and \(g_{12}=Q_1-Q_2\in k_2 K^{\times3}\), the total number of grids with these prescribed classes is at most \(C^{1+\operatorname{rk}F_{k_1}(K)+\operatorname{rk}F_{k_2}(K)}\). For any two distinct gaps on either axis one can reorder labels or transpose. Over \(\mathbb Q\) the bound is at most \(C'^{1+\omega_3(k_1)+\omega_3(k_2)}\), where \(\omega_3(k)=\#\{p:3\nmid v_p(k)\}\). The input is the fourfold in \(F_{k_1}^3\times F_{k_2}^3\) given by equality of the three ratios \(y(p'_i)/x(p_i)\) on the chart of finite nonzero coordinates. A grid with \(g_{01}=k_1 u^3,g_{12}=k_2 v^3\) maps to \(((c_{i1}/u,c_{i0}/u),(c_{i2}/v,c_{i1}/v))_i\). The proportionality recovers the grid projectively. The corrected geometric model is birational to the normalization of the two gap radical extension. The coset exclusion through admissible points uses the referee's all-Eisenstein-slope repair. Source: Uniformity Theorem 3.5 and referee §§2–4.

These are cardinality estimates for prescribed data. They supply no height cap or uniformity over all class pairs. The separately refereed jet criterion for signed grids with fixed \(d_2,T\) excludes a proper algebraic exceptional locus, which can be defined by existence of a tangent direction satisfying the quadratic and cubic residuals obtained by flattening invariant logarithms through order three. The \(35\times35\) full-rank minor over \(\mathbb F_{101}\) proves properness, and a Latin plane control has rank 27. The exact geometric rank-drop locus is still undetermined.

### Class-by-class exclusions and the remaining residues

**Prior, refereed there, finite certificates, assuming the certified descent inputs as in the earlier reports.** For every positive distinct integral grid with \(D=d s^6\), \(s>0\), \(d\) signed sixth-power-free, \(0<|d|\le200\), the exhaustive list of **classes not excluded** by these results is \(68,181,199\). The count is 391 exclusions out of 394 signed sixth-power-free classes. There is no upper restriction on the scale \(s\) in the exclusions.

| Refinement | Classes retained or newly excluded |
|---|---|
| Pre-packet rank, residue and isogeny filters | 151 retained |
| Finite rank-one certificates | 116 of those excluded. The rank-two survivors are \(-199,-188,-182,-157,-156,-139,-118,-109,-104,-87,-83,-59,-38,-31,-29,-23,29,33,60,68,74,82,83,96,105,109,117,137,148,172,173,181,182,199\), and the rank-three survivor is \(-107\). |
| Forced-axis Fermat rank zero | Excludes \(-156,-87,82,109,148,172\). |
| Forced-axis rank-one incompatible indices | Excludes \(-199,-188,-139,-118,-104,-83,-59,-38,-31,-29,29,60,74,83,105,137\). All four directions of 117 are separately excluded. |
| Further one-line and two-line tests | One-line excludes \(-157,-109,173,182\). Two-line excludes \(-182,-107,-23,33,96\). |
| Directions of 68 | Direction 2 with Fermat cubic field of \(Y^3-Y^2+Y-3\) is excluded for a grid. Every transversal has direction 4 with field of \(Y^3-6Y-10\). The all-2 case is excluded at 463 and the mixed direction case at 373. |

By a direction mean the one-dimensional line spanned by the difference of descent classes of the cells on the transversal. The cell descent is the dual 3-isogeny descent with representative \(y+\sqrt{16d}\) up to cubes. A zero axis consists of three cells of trivial descent class. The following full rational Mordell–Weil bases on \(E_d:y^2=x^3+16d\) have torsion zero. Grid row permutations and transposition are allowed.

| \(d\) | \(A\) | \(B\) | Residues of the three constant rows in \(E_d(\mathbb Q)/72E_d(\mathbb Q)\) | Necessary \(Z\) |
|---:|---|---|---|---:|
| 68 with zero axis | \((-8,24)\) | \((16,72)\) | \(O,R,-R\), \(R=iA+jB\), \((i,j)\equiv(1,2)\bmod3\) | \(>10^{438}\) |
| 68 without zero axis | same | same | \((-2B,-2A,-A-B)\) or simultaneous negative | \(>10^{413}\) |
| 181 | \((12,68)\) | \((220/9,3572/27)\) | \(O,R,-R\), \(R=iA+jB\), \(i-j\equiv1\bmod3\) | \(>10^{2453}\) |
| 199 | \((249/4,3955/8)\) | \((2041/225,211589/3375)\) | \(O,R,-R\), \(R=iA+jB\), \(i-j\equiv1\bmod3\) | \(>10^{4850}\) |

The single-line bounds for any primitive nonzero scalene signed line in classes 181 and 199 are \(H>10^{2093},10^{6302}\), respectively. In direction 4 of class 68 they are \(H>10^{494}\) in the zero coset and \(H>10^{458}\) in the other cosets, except for the projective line \((-9,-8,1)\) up to permutation. For class 199, over the corresponding cubic Fermat field all physical line points are divisible by 7 modulo torsion. If \(R\) is even then all nine cell marks are poles at 7 and all primitive Fermat directions are \((4:1)\). If \(R\) is odd then exactly the three zero-row marks are poles, all six directions are \((2:1)\), and the cubic-field free coordinates are divisible by 21 in the indicated local lattices. In the trace-zero triple-flex disk, writing the three logarithms as \((r,-r/2+s\sqrt{-1},-r/2-s\sqrt{-1})\), the sixth-power-class predicate uses
\[
 \Delta(r,s)=\tfrac{4s^2}{27}(9r^2/4+s^2)^2.
\]
For 181 the distinct leading digit directions are \((2:1),(6:1)\) and the deep direction is \((0:1)\); for 199 they are \((2:1)\) and \((4:1)\), respectively. The deep case requires \(3\mid m=v_7(s/r)>0\) and \(7^{-m}s/r\equiv\pm1\bmod7\) for 181 or \(\pm2\bmod7\) for 199. These tests are in the cubic-field basis, separate from the rational \(A,B\). The source contains the basis logarithm matrices and the exact coordinates from the cubic-field catalogue. Neither these restrictions nor the row-residue height bounds exclude the three classes at all scales. Sources: packet and cap referees, the two zero-axis exclusion reports and their referees, and Last three §§1–5 and its referee.


## Lean candidates and source pointers

1. **Start with the exact algebra.** Prove the additive reindexing and the four rectangle equations, the arm product and \(L^2=D+4u^3\), the common transversal discriminant and ordinate identity, the sum/difference numerators and the conic identity with its corrected sign. The first three live in foundations §1, kill §§1–3, and Gram referee §1. The axis identities are in sameaxis §1, especially (4) and (6). The conic family is in gramrank2 §4.2, with the corrected sign above. For local work, express the packet factorization in a field, then add nonarchimedean valuation hypotheses. See packet §1, packet-review §§1, 3, and Gram referee §2. The exact tropical valuations and recurrences for \(\Psi_2,\Psi_3\) can be formalized before introducing canonical heights. The homogeneous duplication map makes \(O\) and torsion iterates natural cases.
2. **Formalize the small exhaustive certificates.** Start with 512 bitmasks, the 50 good sublevels and 400 chains from gramproof §6 and gramproof-review/enumerate.py. The abstract characterization of sublevels is elementary. For rank one, the rational comparisons and 457-word test are in rankone-review/audit_words.py, the order-three orbit identity and the small words in audit_symbolic.gp, and the exact large-word finite-field sieve in audit_large.py. The five-duplication floor of packet/universal.py is a 963-entry integer computation. Separate its rational logarithm bounds from the supplied height comparison. The conic counts in genericmw/tetrads.py and multiplicity/conics.py are finite-rank problems over \(\mathbb F_{101}\) and \(\mathbb F_{1009}\). Multiplicity gaps.py and ordered.py add larger finite certificates, conditional on the supplied geometric reductions.
3. **Isolate pointwise height and lattice interfaces.** Use sum/difference quadraticity, product-formula telescoping and an explicit tail bound. Keep Lehmer-type floors, number-field extension and geometric height inputs named until formalized. The index/Hadamard argument of gramrank2 §2.1 is an elementary lattice lemma once the formal-subgroup order is supplied. For class exclusions, start with the ordinary/one-pole/all-pole residue lists and finite quotient in lastthree §§2–3, local.cpp and certify.py. Its referee §2 independently repeats the computation and observes the same modulus-72 outcome without the inert deletion rule. Exact-rank, class-group and saturation certificates are additional inputs. The Macaulay determinant in etale §4 and etale-review/indep_jets.py is finite, while the link from jets to translates and uniform Mordell–Lang uses algebraic geometry.

The direct numerical inequalities in the Gram and cyclic-packet reports have either exact logarithmic endpoints or rational certificates. “Checked” extreme values, searches for configurations in \(\mathbb R^{16}\) and statistics on seed grids cannot be imported as inequalities.

## Directions already tried

- **Physics.** Unitarity triangles, split-prime Smith types, phases of cube-entry gauges, permanent and entropy. Gives phase and class restrictions for negative \(D\) and explicit failures of the gauge criterion. Real and 3-adic nonexistence are ruled out as approaches by algebraic and local controls. See physics §§1–5 and theta §5.
- **Potts.** The chiral-Potts star–triangle identity and rapidity curve give cube norms and fractional ideal cubes, but a two-chain control makes the scalar’s determinant quotient a noncube. Genus-two quotients remain tools at fixed gaps. See potts §§2–5.
- **Packing.** Height-lattice near-orthogonality and very small common divisors give explicit sufficient rank hypotheses. The reported rank-five criterion assumes \(\log Z\ge1000\), \(|D|\ge Z^{12-1/100}\) and \(\max\gcd((4u_{ij})^3,16|D|)\le Z^{1/100}\). Numerical leading matrices and density provide no unconditional cap. See packing §§2–6.
- **Lattice and Gram controls.** Three small and hundreds of archived eight-cube controls give usable local data and pairing stress cases. Shared-axis cosines are not uniformly small. The intrinsic axial formula now explains why transversal excess alone cannot predict rank. See lattice, gram and sameaxis §§6–7.
- **Theta.** Toroidal cusp depth, relative orders and the real chamber yield cusp exponents \(1/2,1/3\), chamber volume and finiteness for CM fivefolds. These leave the general rational locus. See theta §§2–6.
- **Klein.** Two disjoint transversals recover a Klein point with three further rational cube tests. Shared-cell fibres give genus 82. Shape off-diagonals and repeated-cell lifts exist without giving a positive distinct grid. The bounded shape and taxicab searches exhausted their stated boxes. See klein §§1–5.
- **Coble.** The Igusa quartic and Segre cubic dictionary gives a hexahedral chart and congruence cover with trivial Albanese. Other double-sixes fail to inherit all nine cubes generically. The Frey fivefold conductor controls selected primes, while its global termination is absent. See coble/dictionary §§1–4 and coble/frey §§2–5.
- **Wildcard.** Zariski's sextuple plane, coset exclusion, fixed-sextic counts, signed \(S_6\) transforms and tropical heights. A real cubic control has nine independent cell points, so an algebraic identity forcing a relation between all nine is unsuitable. See wildcard §§2–7.
- **Anomaly and hunt.** Split-prime cubic residues, missing-cell prime witnesses, the magic sum, Mordell ranks and class-group statistics return seed-dependent anomalies. Several tests are correlated under the seed selection. The scripts provide control populations and tests for hypotheses, without a universal obstruction. See anomaly §§1–7 and hunt/hidden.py.
- **Ideal and forms.** The raw-order cube-ideal condition has the exact obstruction \(\gcd(u,L)>1\). Bhargava cubes and class-group lower bounds work with additional primitivity and norm conditions. The descent of the curve and its cubic fields survives when the ideal-model assumption fails. See forms §§1–6, ideal/NOTE.md and lines §§1–3.
- **Kill and foundations.** Isogeny lifts supply a universal alternating relation among the six lifts and exclude some discriminant classes. The different six-point curve gives exact identities but its proposed absolute class-gap bound fails through square factors of \(D\) and the imaginary angle. See kill §§1–4 and foundations §§2–3.
- **Hecke.** The degree-\(3^5\) ramified neighbour on the cyclic cubic fivefold exists, but its rationally transported real form has seven or three cubic-surface lines while a rational hexahedral grid has at least fifteen. The real obstruction stops iteration through these neighbours. See hecke §§1–6.
- **Selmer.** A generator-free rank-one sieve determines divisibility in some witness-free fields. A triple identity flex survives at every good prime in scope, and finite local index divisibilities can be satisfied together. The witness-based relative-index sieves avoid that particular issue. See selmer §§1–4 and zerorow §3.
- **Radical descent.** Factoring the cubic differences lowers height after extracting new radicals, but the field degree can grow without bound. Affine independence of four offset classes prevents the intended first step in the elementary Kummer field. See descent §§2–5.
- **Low-genus curves and field search.** The special track exhibits complex elliptic and quartic images, rules out many good-reduction charts and leaves bad-chart and moving-axis cases. Negative bounded searches cannot substitute for a genus calculation or a rational-point theorem on an actual relation locus. See special §§7–31 and fieldmap/search.cpp.
- **Étale, monodromy and gap twists.** The cell-only complex complement has abelian fundamental group and geometric pure finite monodromy in the indicated setting. Fixed-shape restrictions, additional branch divisors and mixed variations escape that argument. The successful arithmetic applications hold two gap classes fixed, or a discriminant squareclass plus line-defect support. See etale §8.6, uniform §§3–5 and uniform-review §1.

## Refuted rank-two statements

Theorem 5 of the rank-two Gram report quantifies over all combinations \(P_a+P_b+[m]P_c\), including those equal to \(O\). In each of the following primitive lines the three coefficients are 19-units, \(v_{19}(D)=6\), and \(P_a+P_b=P_c\):

- \((392263554060380,19805645,392263554060381)\), with \(D<0\) and \(D\bmod 19^7=11\cdot19^6\).
- \((996482780990340,-31567115,996482780990341)\), with \(D>0\) and \(D\bmod 19^7=18\cdot19^6\).

For \(m=-1\) the height is zero, while the written lower bound is at least \(\log 19-0.354>0\). The floor requires a nonidentity combination. Both witnesses lie on the conic \(c(a+b)=a^2+ab+b^2\). The printed conic discriminant misses a minus sign. With \((a,b,c)=(r(r+s),s(r+s),r^2+rs+s^2)\), the identity is
\[
  D=-(rs)^3c^2(4r^2+7rs+4s^2).
\]
Run the accompanying check_rank2_floor.py with Python 3 to reproduce the rational calculations.
