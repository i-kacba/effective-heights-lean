# A magic square of nine distinct squares has an axis with three independent marks: the proof, rewritten

Second referee's own derivation of the theorem of `squares/THEOREM.md`. Level of evidence: written proof, re-derived line by line by this referee; every identity and constant below is also machine-checked by the scripts in this folder (see `REVIEW.md`, §6). Nothing here is Lean-verified except where a Lean declaration is named.

The document is self-contained apart from the five external facts (E1)–(E5) of §0.3, each stated exactly and with its hypotheses checked at the place of use.

## 0. Statement, conventions, inputs

### 0.1 Statement

A *magic square* is a \(3\times 3\) array of numbers whose three rows, three columns and two diagonals all have the same sum.

**Theorem.** Let a \(3\times3\) magic square have as entries nine pairwise distinct squares of integers. Write its entries as \(m+iS+jD\), \(i,j\in\{-1,0,1\}\), as in Lemma 1.1, and let
\[
 P_i=\bigl(m+iS,\ \sqrt{(m+iS)\bigl((m+iS)^2-D^2\bigr)}\bigr)\in E_D(\mathbf Q),\qquad
 Q_j=\bigl(m+jD,\ \sqrt{(m+jD)\bigl((m+jD)^2-S^2\bigr)}\bigr)\in E_S(\mathbf Q),
\]
where \(E_N:\ y^2=x^3-N^2x\). Then at least one of the two triples \((P_{-1},P_0,P_1)\), \((Q_{-1},Q_0,Q_1)\) is linearly independent over \(\mathbf Z\). Equivalently: the subgroups \(\Lambda_D=\langle P_{-1},P_0,P_1\rangle\subset E_D(\mathbf Q)\) and \(\Lambda_S=\langle Q_{-1},Q_0,Q_1\rangle\subset E_S(\mathbf Q)\) do not both have rank at most two.

The two formulations are equivalent because three elements of an abelian group are \(\mathbf Z\)-independent exactly when the group they generate has rank three. The choice of the signs of the square roots is irrelevant: replacing a point by its negative changes neither the group generated nor independence.

The theorem does not decide whether such a magic square exists.

### 0.2 Conventions

* \(v_p\) is the \(p\)-adic valuation on \(\mathbf Q\), \(|x|_p=p^{-v_p(x)}\), \(|\cdot|_\infty\) the ordinary absolute value, \(\log^+t=\log\max(1,t)\), \(t^+=\max(t,0)\).
* For a rational number \(X=A/B\) in lowest terms, \(h(X)=\log\max(|A|,|B|)=\sum_v\log^+|X|_v\), the sum over all places \(v\le\infty\) of \(\mathbf Q\). (The second expression: \(\sum_p\log^+|X|_p=\log|B|\) and \(\log^+|X|_\infty=\log\max(1,|A/B|)\).)
* On an elliptic curve \(E/\mathbf Q\) in Weierstrass form, \(\widehat h\) is the canonical height in Silverman's normalisation, \(\widehat h(P)=\tfrac12\lim_{\ell\to\infty}4^{-\ell}h(x([2^\ell]P))\), and
 \[\langle P,Q\rangle=\tfrac12\bigl(\widehat h(P+Q)-\widehat h(P)-\widehat h(Q)\bigr),\]
 so that \(\langle P,P\rangle=\widehat h(P)\) and \(\widehat h(P+Q)-\widehat h(P-Q)=4\langle P,Q\rangle\). (This pairing is one half of the pairing of Silverman VIII.9.3(c).)
* A *double* in an abelian group \(G\) is an element of \(2G\).

### 0.3 External inputs

**(E1) Canonical height** (Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VIII Prop. 9.1 and Thm. 9.3 (a)–(c), with \(K=\mathbf Q\) and the even function \(f=x\) of degree 2). For an elliptic curve \(E/\mathbf Q\) given by a Weierstrass equation the limit defining \(\widehat h\) exists for every \(P\in E(\mathbf Q)\); \(\widehat h(P+Q)+\widehat h(P-Q)=2\widehat h(P)+2\widehat h(Q)\); \(\widehat h([n]P)=n^2\widehat h(P)\); the pairing \(\langle\ ,\ \rangle\) is \(\mathbf Z\)-bilinear and symmetric; \(\widehat h\ge 0\). Consequently \(\widehat h\) vanishes on torsion points, and \(\widehat h(\sum_ic_iP_i)=\sum_{i,j}c_ic_j\langle P_i,P_j\rangle\).
 *Not used:* the converse "\(\widehat h(P)=0\Rightarrow P\) torsion" and positive definiteness on \(E(\mathbf Q)\otimes\mathbf R\) (VIII.9.3(d), 9.6). The only positive-definiteness statement needed is proved directly in Lemma 7.3.

**(E2) Formal group of an integral Weierstrass equation** (Silverman IV.1.1, IV.2, IV.3.2(a), VII.2.2). Let \(K\) be a finite extension of \(\mathbf Q_p\), \(R\) its ring of integers, \(\mathfrak m\) its maximal ideal, \(v\) the valuation of \(K\) extending \(v_p\) (so \(v(p)=1\) and \(v\) takes values in \(\tfrac1{e_K}\mathbf Z\)). Let \(E/K\) be an elliptic curve given by a Weierstrass equation \(y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6\) with all \(a_i\in R\); *the equation is not assumed minimal*. Put \(z=-x/y\) and \(E^1(K)=\{P\in E(K):v(x(P))<0\}\cup\{O\}\). Then:

 1. If \(P\in E^1(K)\), \(P\ne O\), then \(v(x(P))=-2v(z(P))\), \(v(y(P))=-3v(z(P))\), and \(v(z(P))>0\).
 2. \(E^1(K)\) is a subgroup of \(E(K)\), and \(P\mapsto z(P)\) (with \(z(O)=0\)) is a bijection \(E^1(K)\to\mathfrak m\) which is a group isomorphism when \(\mathfrak m\) carries the law \(z_1\oplus z_2=F(z_1,z_2)\), where \(F\in R[[z_1,z_2]]\) is the formal group law of the equation. It has the shape \(F(z_1,z_2)=z_1+z_2+z_1z_2A(z_1,z_2)\) with \(A\in R[[z_1,z_2]]\).

 *Hypotheses and scope.* Silverman states VII.2.2 for a minimal equation, but minimality is not used in its proof: the proof needs only \(a_i\in R\) (so that \(w(z)\in R[[z]]\) converges on \(\mathfrak m\), the point \((z/w(z),-1/w(z))\) lies on the curve with \(v(x)<0\), uniqueness of the solution \(w\in\mathfrak m\) of \(w=f(z,w)\) gives the inverse map, and \(F\) is derived from the chord law). The statement for an arbitrary Weierstrass curve over the integers of a finite extension of \(\mathbf Q_p\), including non-minimal ones and with the filtration, is recorded in R. Pannekoek, *On p-torsion of p-adic elliptic curves with additive reduction*, arXiv:1211.5833, §2.1, formula (2) and Proposition 4. The ring \(R\) is a complete discrete valuation ring whether or not \(K/\mathbf Q_p\) is ramified, which is all that IV.1–IV.3 require. The script `identities.gp` (block I10) recomputes \(F\) for \(y^2=x^3+ax\) from the chord construction to total degree 13 and checks 2. and Lemma 2.1 below on \(p\)-adic points for \(p=2,3,5,7\), including non-minimal \(a\).

**(E3) Reduction at a prime of good reduction** (Silverman VII.2.1). With \(K,R,\mathfrak m,k=R/\mathfrak m\) as in (E2), suppose the discriminant of the integral Weierstrass equation is a unit of \(R\). Then the equation is minimal, the reduced curve \(\widetilde E/k\) is an elliptic curve, and reduction \(E(K)\to\widetilde E(k)\) is a group homomorphism with kernel \(E^1(K)\).

**(E4) Gaussian integers.** \(\mathbf Z[i]\) is a unique factorisation domain with units \(\pm1,\pm i\). (Proved in Lemma 1.6 from the division algorithm, as in the source.)

**(E5) Dirichlet's approximation theorem.** For real \(\theta\) and an integer \(N\ge1\) there are integers \(a,b\) with \(1\le b\le N\) and \(|b\theta-a|<1/N\). (Proof: of the \(N+1\) fractional parts \(\{k\theta\}\), \(0\le k\le N\), two lie in the same interval \([\tfrac jN,\tfrac{j+1}N)\); take \(b\) to be the difference of the two indices.)

Silverman's statement numbers are quoted from memory and from papers that cite them; no copy of the book was at hand (see `REVIEW.md`, §8).

No other input is used: no computer search, no sieve, no unpublished result. The numerical inequalities are reduced to comparisons of explicit integers and rational numbers (§5.3 and Appendix A).

---

## 1. The board

### Lemma 1.1 (normal form)
Let \((a_{rc})_{1\le r,c\le3}\) be a magic square of real numbers with common line sum \(\sigma\). Put \(m=a_{22}\), \(S=a_{11}-m\), \(D=a_{13}-m\). Then \(\sigma=3m\) and
\[
(a_{rc})=\begin{pmatrix} m+S&m-S-D&m+D\\ m-S+D&m&m+S-D\\ m-D&m+S+D&m-S\end{pmatrix}.
\]
In particular the nine entries are the numbers \(m+iS+jD\), \(i,j\in\{-1,0,1\}\), each occurring in exactly one cell. Conversely every such array is magic.

*Proof.* The middle row, the middle column and the two diagonals contain the centre four times and every other cell once, so \(4\sigma=(\text{sum of all cells})+3m=3\sigma+3m\); hence \(\sigma=3m\). Each of these four lines then says that two opposite cells sum to \(2m\): \(a_{33}=m-S\), \(a_{31}=m-D\). The top row gives \(a_{12}=3m-(m+S)-(m+D)=m-S-D\), hence \(a_{32}=m+S+D\). The left column gives \(a_{21}=3m-(m+S)-(m-D)=m-S+D\), hence \(a_{23}=m+S-D\). The converse is a direct check of the eight sums (`board_gram_lattice.py`, B0). The cells are \((i,j)=(1,0),(-1,-1),(0,1);\ (-1,1),(0,0),(1,-1);\ (0,-1),(1,1),(-1,0)\), all nine pairs. \(\square\)

So for each \(i\) the three cells \(M_i-D,\ M_i,\ M_i+D\) with \(M_i:=m+iS\) form an arithmetic progression of common difference \(D\) (a "\(D\)-line"), and for each \(j\) the cells \(N_j-S,\ N_j,\ N_j+S\) with \(N_j:=m+jD\) form an "\(S\)-line".

### Lemma 1.2 (positivity, orientation, offsets)
Suppose the nine entries are pairwise distinct squares of integers. Then:

1. \(m=e^2\) with an integer \(e\ge1\), and every entry is a *positive* square.
2. \(aS+bD\ne0\) for all \((a,b)\in\{-2,\dots,2\}^2\smallsetminus\{(0,0)\}\); that is, \(S\ne0\), \(D\ne0\), \(|S|\ne|D|\), \(|S|\ne2|D|\), \(|D|\ne2|S|\).
3. The substitutions \(S\mapsto-S\) and \(D\mapsto-D\) permute the nine cells, exchange \(M_i\leftrightarrow M_{-i}\) (resp. \(N_j\leftrightarrow N_{-j}\)) and leave the curves \(E_D,E_S\) and the two sets of marks unchanged. Hence we may and do assume \(D>0\), \(S>0\). Then \(m-D-S\ge1\), in particular \(m>D+S\).
4. The four numbers \(D,\ S,\ D+S,\ |D-S|\) are positive and pairwise distinct, and for each \(\delta\) among them both \(m-\delta\) and \(m+\delta\) are positive squares.

*Proof.* (1) \(m\) is an entry, so \(m=e^2\), \(e\ge0\). Opposite cells are \(m\pm\delta\). If \(e=0\), then \(\delta\) and \(-\delta\) are both squares, so every \(\delta=0\) and all entries vanish, contradicting distinctness. If \(e\ge1\) and some entry \(m+\delta\) were \(0\), the opposite entry would be \(2e^2\), a square, so \(\sqrt2\in\mathbf Q\); impossible. (2) Cells \((i,j)\ne(i',j')\) coincide iff \((i-i')S+(j-j')D=0\), and the differences \((i-i',j-j')\) run over all nonzero pairs in \(\{-2,\dots,2\}^2\). Up to a common factor the conditions are \(S\ne0\), \(D\ne0\), \(S\ne\pm D\), \(S\ne\pm2D\), \(2S\ne\pm D\). (3) Clear from Lemma 1.1; \(m-D-S\) is an entry, hence a positive integer. (4) \(D\ne S\); \(D+S\) exceeds both; \(|D-S|>0\); \(|D-S|=D\) iff \(S=2D\); \(|D-S|=S\) iff \(D=2S\); \(|D-S|<D+S\). The pairs \(m\pm D\), \(m\pm S\), \(m\pm(D+S)\), \(m\pm(D-S)\) are pairs of opposite cells. \(\square\)

### Lemma 1.3 (primitive boards)
Let \(k\ge1\) be the gcd of the nine positive roots. Dividing all roots by \(k\) gives a magic square of nine distinct squares with parameters \((m,S,D)/k^2\), and \((x,y)\mapsto(x/k^2,y/k^3)\) is a group isomorphism \(E_D(\mathbf Q)\to E_{D/k^2}(\mathbf Q)\) (and likewise for \(S\)) sending the marks to the marks. Hence the ranks of \(\Lambda_D,\Lambda_S\) are unchanged, and it suffices to prove the theorem for *primitive* boards (\(k=1\)). For a primitive board:

1. \(\gcd(m,D,S)=1\);
2. every root is prime to \(6\); in particular all cells, all \(M_i\) and all \(N_j\) are odd and prime to \(3\);
3. \(24\mid D\) and \(24\mid S\).

*Proof.* \(k^2\) divides every cell, hence \(m\), \(D=(m+D)-m\), \(S\). The map is the restriction of the isomorphism of Weierstrass curves \(y^2=x^3-D^2x\to y'^2=x'^3-(D/k^2)^2x'\), \(x'=x/k^2,\ y'=y/k^3\), which fixes the point at infinity and maps lines to lines, so it respects the chord–tangent law.
(1) A prime dividing \(m,D,S\) divides every cell \(m+iS+jD\), hence every root.
(2),(3) Squares are \(0,1\bmod 4\) and \(0,1\bmod 3\). If \(a,a+d,a+2d\) are all in \(\{0,1\}\) modulo \(4\) then \(d\equiv0\bmod 4\): for \(d\equiv1,3\) the three terms are three distinct classes, not all in \(\{0,1\}\) (\(d\equiv 1\): \(a,a+1,a+2\) contains \(2\) or \(3\); \(d\equiv3\): \(a,a+3,a+2\) likewise), and for \(d\equiv2\) the class \(a+2\in\{2,3\}\). Modulo \(3\), \(d\not\equiv0\) makes the three terms all three classes, including \(2\). Applying this to the \(D\)-line and the \(S\)-line through the centre gives \(12\mid D\), \(12\mid S\). Then every cell is \(\equiv m\) modulo \(4\) and modulo \(3\); if \(2\mid m\) (resp. \(3\mid m\)) every cell, hence every root, would be even (resp. divisible by \(3\)), contradicting primitivity. So all roots are prime to \(6\). An odd square is \(1\bmod 8\), so \(D=(m+D)-m\equiv0\bmod8\), likewise \(S\); with \(3\mid D,S\) this gives \(24\mid D,S\). \(\square\)

**From now on the board is primitive, \(D,S>0\), \(m=e^2\), \(e\ge1\), and \(L:=\log e\).**

### Lemma 1.4 (the marks are rational doubles)
Let \(0<a<b<c\) be integers with \(b^2-a^2=c^2-b^2=D\). Put \(U=(a+b)(b+c)\), \(V=U(a+c)\). Then \((U,V)\in E_D(\mathbf Q)\), \(V\ne0\), and \([2](U,V)=(b^2,\ \pm abc)\); also \((abc)^2=b^2(b^4-D^2)\). Consequently both points of \(E_D(\mathbf Q)\) with abscissa \(b^2\) are doubles of rational points.

*Proof.* \(U-D=(a+b)(b+c)-(b-a)(b+a)=(a+b)(a+c)\) and \(U+D=(a+b)(b+c)+(c-b)(c+b)=(b+c)(a+c)\). Hence \(U(U-D)(U+D)=U\cdot(a+b)(b+c)\cdot(a+c)^2=V^2\). The tangent slope at \((U,V)\) is \(\lambda=(3U^2-D^2)/(2V)\). Now \(3U^2-D^2=2U^2+(U-D)(U+D)=U\,[2(a+b)(b+c)+(a+c)^2]\) and \(2V(a+b+c)=U\,[2(a+c)^2+2b(a+c)]\); these agree because \(2(a+b)(b+c)-(a+c)^2-2b(a+c)=2b^2-a^2-c^2=0\). So \(\lambda=a+b+c\) and \(x([2](U,V))=\lambda^2-2U=a^2+c^2-b^2=b^2\). The ordinate is determined up to sign by the curve: \(y^2=b^2(b^2-D)(b^2+D)=(abc)^2\). The other sign is \([2](U,-V)\). (`identities.gp`, I1, I2.) \(\square\)

**Definition (marks).** For \(i\in\{-1,0,1\}\) let \(y_i>0\) be the product of the three roots of the \(D\)-line through \(M_i\), and \(P_i=(M_i,y_i)\in E_D(\mathbf Q)\). Similarly \(Q_j=(N_j,y'_j)\in E_S(\mathbf Q)\). By Lemma 1.4, \(P_i\in 2E_D(\mathbf Q)\) and \(Q_j\in2E_S(\mathbf Q)\). The abscissae \(M_{-1}<M_0<M_1\) are pairwise distinct (as \(S>0\)), so
\[P_i\ne\pm P_{i'}\quad(i\ne i'),\tag{1.1}\]
and likewise for the \(Q_j\). The transposition \((D,S,M_i,N_j,P_i,Q_j)\leftrightarrow(S,D,N_j,M_i,Q_j,P_i)\) is a symmetry of the whole set-up (it corresponds to reflecting the square in a diagonal); every statement below proved for the \(D\)-axis holds for the \(S\)-axis with the roles exchanged.

### Lemma 1.5 (contents)
Put \(g_i=\gcd(M_i,D)\), \(g'_j=\gcd(N_j,S)\). Then:

1. \(g_{-1},g_0,g_1\) are pairwise coprime; hence \(\prod_ig_i\mid D\). Likewise \(\prod_jg'_j\mid S\).
2. \(\gcd(g_i,g'_j)=1\) and \(g_ig'_j\mid m+iS+jD\) for all \(i,j\).
3. \(g_i^3\prod_jg'_j\ \big|\ M_i(M_i^2-D^2)\) for each \(i\).

*Proof.* (1) A prime \(p\) dividing \(g_i\) and \(g_{i'}\), \(i\ne i'\), is odd (as \(M_i\) is odd) and divides \(D\) and \(M_i-M_{i'}=(i-i')S\) with \(|i-i'|\in\{1,2\}\); so \(p\mid S\), then \(p\mid M_i-iS=m\), contradicting \(\gcd(m,D,S)=1\). Pairwise coprime divisors of \(D\) have product dividing \(D\). (2) \(g_i\) divides \(M_i\) and \(D\), hence \(M_i+jD\); \(g'_j\) divides \(N_j\) and \(S\), hence \(N_j+iS\), the same cell. A common prime of \(g_i,g'_j\) divides \(D\), \(S\) and \(M_i\), hence \(m\); impossible. Coprime divisors of the cell have product dividing it. (3) Multiply (2) over \(j\): \(\prod_j(g_ig'_j)\mid\prod_j(M_i+jD)\). \(\square\)

(Lean: `crossing_content`, `contents_pairwise` in `EffectiveHeights/SquaresRankTwo/Board.lean`. Each \(g_i\) is in fact a square, being the gcd of the three squares on its line; this is not used in the proof of the theorem.)

**Definition (depth constants).**
\[K_D=\tfrac12\log\frac{D}{g_{-1}g_0g_1}\ \ge0,\qquad K_S=\tfrac12\log\frac{S}{g'_{-1}g'_0g'_1}\ \ge0.\]

### Lemma 1.6 (centre floor)
For an integer \(e\ge1\), the number of pairs of integers \(X>Y>0\) with \(X^2+Y^2=e^2\) is
\[\rho(e)=\frac12\Bigl(\prod_{p\equiv1\ (4)}(2v_p(e)+1)-1\Bigr).\]
The map \(\delta\mapsto(X,Y)=\bigl(\tfrac{b+a}2,\tfrac{b-a}2\bigr)\), where \(e^2-\delta=a^2\), \(e^2+\delta=b^2\), \(0<a<b\), is a bijection from the set of \(\delta>0\) with \(e^2\pm\delta\) both positive squares onto the set of such pairs, and \(\delta=2XY\). Consequently, on a board, \(\rho(e)\ge4\) and
\[e\ \ge\ 65 .\]

*Proof.* *Correspondence.* If \(e^2-\delta=a^2\), \(e^2+\delta=b^2\), then \(a^2+b^2=2e^2\), so \(a\equiv b\bmod2\), \(X,Y\) are integers, \(X>Y>0\), \(X^2+Y^2=(a^2+b^2)/2=e^2\), \(2XY=(b^2-a^2)/2=\delta\). Conversely \(a=X-Y\), \(b=X+Y\).
*Arithmetic of \(\mathbf Z[i]\).* For \(\alpha,\beta\in\mathbf Z[i]\), \(\beta\ne0\), rounding the two coordinates of \(\alpha/\beta\) gives \(\gamma\) with \(N(\alpha/\beta-\gamma)\le\frac14+\frac14\), so \(N(\alpha-\gamma\beta)\le N(\beta)/2<N(\beta)\): the ring is Euclidean, hence a principal ideal domain and a UFD; units are the elements of norm \(1\). A rational prime \(q\equiv3\bmod4\) is prime in \(\mathbf Z[i]\): a factorisation into non-units would give \(q=a^2+b^2\), impossible modulo \(4\). For \(p\equiv1\bmod4\) there is \(n\) with \(n^2\equiv-1\bmod p\) (e.g. \(n=((p-1)/2)!\), by Wilson's theorem); \(p\mid(n+i)(n-i)\) but \(p\nmid n\pm i\), so \(p\) is not prime, \(p=\pi\pi'\) with \(N\pi=N\pi'=p\), whence \(\pi'=\bar\pi\) and \(\pi\) is prime (prime norm). \(\pi=a+bi\) and \(\bar\pi\) are not associate: \(\bar\pi=\pm\pi\) forces \(ab=0\), \(\bar\pi=\pm i\pi\) forces \(a=\pm b\), and then \(p\in\{a^2,b^2,2a^2\}\), impossible. Finally \(2=-i(1+i)^2\) with \(1+i\) prime, \(\overline{1+i}=-i(1+i)\). Every prime of \(\mathbf Z[i]\) divides a rational prime, so these are all primes up to units.
*Count.* Write \(e=2^{c}\prod_kp_k^{a_k}\prod_lq_l^{b_l}\) (\(p_k\equiv1\), \(q_l\equiv3\bmod 4\), \(p_k=\pi_k\bar\pi_k\)). If \(\alpha\bar\alpha=e^2\), unique factorisation gives \(\alpha=u(1+i)^{t}\prod\pi_k^{s_k}\bar\pi_k^{t_k}\prod q_l^{d_l}\), and comparing \(\alpha\bar\alpha\) with \(e^2\): \(t=2c\), \(d_l=b_l\), \(s_k+t_k=2a_k\). So \(\alpha\) is determined by the unit \(u\) (4 choices) and the \(s_k\in\{0,\dots,2a_k\}\): the number of \((X,Y)\in\mathbf Z^2\) with \(X^2+Y^2=e^2\) is \(4\prod_k(2a_k+1)\). Exactly four of them have \(XY=0\). None has \(|X|=|Y|\), since \(2X^2=e^2\) has no solution \(X\neq 0\). On the remaining solutions the group of order \(8\) generated by the two sign changes and the swap acts freely, and each orbit contains exactly one point with \(X>Y>0\). Hence \(\rho(e)=(4\prod(2a_k+1)-4)/8\).
*Floor.* By Lemma 1.2(4) a board has four distinct offsets, so \(\rho(e)\ge4\), i.e. \(\prod_k(2a_k+1)\ge9\). If \(e<65=5\cdot13\), then \(e\) has at most one prime factor \(\equiv1\bmod4\) (the product of two distinct ones is at least \(65\)), with exponent \(a\) satisfying \(2a+1\ge9\), so \(e\ge5^4=625\); contradiction. \(\square\)

(Independent confirmations: `center_floor_64 : ∀ B : Board, 64 < B.e.natAbs` in `EffectiveHeights/SquaresRankTwo/SmallCenterFloor.lean`, a kernel-checked finite search; and the brute-force table for \(e\le4000\) in `board_gram_lattice.py`, B1. \(65\) itself has the four representations \((63,16),(60,25),(56,33),(52,39)\).)

### Lemma 1.7 (step bound)
\[D\ \ge\ T(e),\quad S\ \ge\ T(e),\qquad T(e):=2(e-1)\sqrt{2e-1}\ >\ e^{3/2}.\]

*Proof.* \(D=2XY\) with \(X>Y>0\), \(X^2+Y^2=e^2\) (Lemma 1.6 applied to the pair \(m\pm D\)). Since \(Y\ge1\), \(X<e\), so \(X\le e-1\) and \(z:=Y^2=e^2-X^2\ge2e-1\); also \(z<e^2/2\) because \(Y<X\). The function \(z\mapsto4z(e^2-z)=D^2\) is increasing on \(z\le e^2/2\), so \(D^2\ge4(2e-1)(e^2-2e+1)=T(e)^2\). Same for \(S\). Finally \(T(e)^2-e^3=7e^3-20e^2+16e-4=e^2(7e-20)+(16e-4)>0\) for \(e\ge3\) (and equals \(4\) at \(e=2\)). \(\square\)

For later use write \(T(e)^2=e^3\varphi(e)\) with \(\varphi(e)=4(2-\tfrac1e)(1-\tfrac1e)^2\), an increasing function of \(e\ge1\) with \(1<\varphi(e)<8\) for \(e\ge2\).

---

## 2. Local facts

Throughout this section \(K,R,\mathfrak m,v\) are as in (E2) and \(E/K\) is given by an integral Weierstrass equation **with \(a_1=a_3=0\)**. For \(P\in E^1(K)\) call \(v(z(P))\in(0,\infty]\) the *depth* of \(P\) (\(z(O)=0\), depth \(\infty\)).

### Lemma 2.1
1. \(z(-P)=-z(P)\) for \(P\in E^1(K)\).
2. \(F(z_1,z_2)=(z_1+z_2)\,G(z_1,z_2)\) with \(G\in R[[z_1,z_2]]\), \(G(0,0)=1\).
3. For \(P,Q\in E^1(K)\): \(v(z(P+Q))=v(z(P)+z(Q))\) and \(v(z(P-Q))=v(z(P)-z(Q))\). (Both sides are \(\infty\) simultaneously.)
4. For every real \(r>0\), \(E^{(r)}(K):=\{P\in E^1(K):v(z(P))\ge r\}\) is a subgroup of \(E(K)\).
5. If \(P,Q\in E^1(K)\) have different depths, then \(P+Q\) and \(P-Q\) both have depth \(\min(v(z(P)),v(z(Q)))\).
6. If \(P,Q\in E^{(r)}(K)\) then \(z(P+Q)-z(P)-z(Q)\) has valuation \(\ge 2r\).

*Proof.* (1) \(-(x,y)=(x,-y)\) since \(a_1=a_3=0\), and \(z=-x/y\). (2) By (1) and (E2), the formal inverse is \(-z\): \(F(z,-z)=0\) identically (it vanishes for all \(z\in\mathfrak m\), and a power series over \(R\) vanishing on \(\mathfrak m\) is zero; alternatively this is the formal identity \(i(z)=-z\) of Silverman IV.1). Substitute \(z_2=u-z_1\): \(F(z_1,u-z_1)\in R[[z_1,u]]\) vanishes at \(u=0\), hence is divisible by \(u\); so \(F=(z_1+z_2)G\) with \(G\in R[[z_1,z_2]]\). Comparing terms of degree one, \(G(0,0)=1\). (3) For \(z_1,z_2\in\mathfrak m\), \(G(z_1,z_2)\in1+\mathfrak m\) is a unit, so \(v(F(z_1,z_2))=v(z_1+z_2)\); apply (E2).2 to \(P,Q\) and to \(P,-Q\). (4) \(\{z:v(z)\ge r\}\) is an additive subgroup of \(R\) closed under negation, so by (3) and (1) \(E^{(r)}(K)\) is closed under \(\pm\). (5) \(v(z(P)\pm z(Q))=\min\) when the valuations differ. (6) \(F(z_1,z_2)-z_1-z_2=z_1z_2A(z_1,z_2)\). \(\square\)

### 2.2 The fixed model
Fix a prime \(p\), put \(K=\mathbf Q_p(\sqrt D)\) (equal to \(\mathbf Q_p\) or a quadratic extension, possibly ramified), and
\[\mathcal E:\ Y^2=X^3-X\quad\text{over }R .\]
This is an integral Weierstrass equation with \(a_1=a_3=0\) and discriminant \(64\); for odd \(p\) the discriminant is a unit, so (E3) applies. The map
\[\iota:E_D(\mathbf Q)\to\mathcal E(K),\qquad(x,y)\mapsto(X,Y)=\bigl(x/D,\ y/(D\sqrt D)\bigr)\]
is an injective group homomorphism (restriction of a linear isomorphism of Weierstrass curves over \(K\) fixing the point at infinity). For \(P\in E_D(\mathbf Q)\), \(P\neq O\), we write \(X(P)=x(P)/D\in\mathbf Q\) (the *normalised abscissa*) and
\[\tau(P)=-X/Y=-\sqrt D\,x(P)/y(P)\qquad(y(P)\ne0).\]
**Definition (depth at \(p\)).** For \(R\in E_D(\mathbf Q)\), \(R\ne O\): \(\ \delta_p(R)=\tfrac12\bigl(-v_p(X(R))\bigr)^+\); \(\delta_p(O)=\infty\).
By (E2).1, \(\delta_p(R)>0\) iff \(\iota(R)\in\mathcal E^1(K)\), and then \(\delta_p(R)=v(\tau(R))\) is the depth of \(\iota(R)\) in the sense above. Note \(\tfrac12\log^+|X(R)|_p=\delta_p(R)\log p\).

### Lemma 2.2 (four consequences)
Let \(P,Q\in E_D(\mathbf Q)\) be finite points with \(P\ne\pm Q\) (so \(P\pm Q\ne O\) and \(X(P)\ne X(Q)\)).

1. *(Subgroups.)* For \(r>0\), \(\{R\in E_D(\mathbf Q):\delta_p(R)\ge r\}\) is a subgroup.
2. *(Two poles of equal depth.)* If \(\delta_p(P)=\delta_p(Q)=k>0\), then
 \[\delta_p(P+Q)+\delta_p(P-Q)=v_p\bigl(X(P)-X(Q)\bigr)+4k,\]
 and \(\delta_p(P\pm Q)=v(\tau(P)\pm\tau(Q))\ge k\).
3. *(Two integral points.)* If \(v_p(X(P))\ge0\), \(v_p(X(Q))\ge0\), then with \(Y(\cdot)\) the ordinates on \(\mathcal E\),
 \[\delta_p(P\pm Q)=\Bigl(v\bigl(X(P)-X(Q)\bigr)-v\bigl(Y(P)\mp Y(Q)\bigr)\Bigr)^+ ,\]
 where \(v(0)=+\infty\) makes the right side \(0\).
4. *(Integral plus pole, \(p\) odd.)* If \(p\) is odd, \(v_p(X(P))\ge0\) and \(\delta_p(Q)>0\), then \(\delta_p(P\pm Q)=0\).

*Proof.* (1) is Lemma 2.1(4) pulled back by \(\iota\). (2) On \(\mathcal E\), \(Y^2/X^2=X-1/X\), i.e. \(\tau^{-2}=X-X^{-1}\). Hence
\[\tau(P)^{-2}-\tau(Q)^{-2}=(X(P)-X(Q))\Bigl(1+\frac1{X(P)X(Q)}\Bigr),\]
and the last factor is a unit because \(v(X(P)X(Q))=-4k<0\). The left side equals \((\tau(Q)-\tau(P))(\tau(Q)+\tau(P))/(\tau(P)\tau(Q))^2\), of valuation \(v(\tau(P)-\tau(Q))+v(\tau(P)+\tau(Q))-4k\). By Lemma 2.1(3) these two valuations are the depths of \(\iota(P\mp Q)\), both \(\ge k>0\), hence equal to \(\delta_p(P\mp Q)\). (3) \(X(P)\ne X(Q)\). The chord through \(\iota P\) and \(\iota(\pm Q)=(X(Q),\pm Y(Q))\) has slope \(\lambda_\pm=(Y(P)\mp Y(Q))/(X(P)-X(Q))\) and \(X(P\pm Q)=\lambda_\pm^2-X(P)-X(Q)\). As \(X(P)+X(Q)\) is integral: if \(v(\lambda_\pm)<0\) then \(v(X(P\pm Q))=2v(\lambda_\pm)\) and \(\delta_p=-v(\lambda_\pm)\); if \(v(\lambda_\pm)\ge0\) then \(X(P\pm Q)\) is integral and \(\delta_p=0\). (4) By (E3), reduction \(\mathcal E(K)\to\widetilde{\mathcal E}(k)\) is a homomorphism with kernel \(\mathcal E^1(K)\). \(\iota Q\) is in the kernel and \(\iota P\) is not, so \(\iota(P\pm Q)\) is not: its abscissa is integral. \(\square\)

---

## 3. Canonical heights of doubles and of the marks

In this section \(N\ne0\) is any nonzero integer and \(E_N:y^2=x^3-N^2x\); \(X=x/N\).

### Lemma 3.1 (duplication in the normalised abscissa)
Let \(R'\in E_N(\mathbf Q)\) be a finite point with \(y(R')\ne0\) and \(X(R')=A/B\) in lowest terms. Then
\[X([2]R')=\frac{(A^2+B^2)^2}{4AB(A^2-B^2)},\]
the gcd of numerator and denominator on the right is \(4\) if \(A,B\) are both odd and \(1\) otherwise, and in lowest terms \(X([2]R')=A_1/B_1\) with **\(A_1\) odd, \(B_1\) even, \(B_1\ne0\)**. Moreover for all real \(A,B\):
\[(A^2+B^2)^2\pm4AB(A^2-B^2)=(A^2\pm2AB-B^2)^2 .\tag{3.1}\]

*Proof.* On \(y^2=x^3-N^2x\) the tangent construction gives \(x([2]R')=(x^2+N^2)^2/(4y^2)=(x^2+N^2)^2/(4x(x^2-N^2))\); divide by \(N\) and put \(x=NA/B\) (`identities.gp`, I3). \(y(R')\ne0\) means \(A\ne0\), \(A\neq\pm B\) (and \(B\ne0\)), so the denominator is nonzero. An odd prime dividing \(A^2+B^2\) and \(4AB(A^2-B^2)\) divides \(A\) (then \(B\)), or \(B\) (then \(A\)), or \(A^2-B^2\) (then \(2A^2\), then \(A\) and \(B\)); impossible for coprime \(A,B\). If \(A,B\) are odd, \(A^2+B^2\equiv2\bmod8\), so \(v_2((A^2+B^2)^2)=2\), while \(v_2(4AB(A^2-B^2))\ge2+3\): the gcd is \(4\), the reduced numerator \(((A^2+B^2)/2)^2\) is odd and the reduced denominator \(AB(A^2-B^2)\) is even. If exactly one of \(A,B\) is even, the numerator is odd, the gcd is \(1\) and the denominator is even. (3.1) is an expansion (`identities.gp`, I4). \(\square\)

### Lemma 3.2 (height of a nonzero double)
Let \(R\in2E_N(\mathbf Q)\), \(R\ne O\). Then:

1. \(X(R)=A_0/B_0\) in lowest terms with \(A_0\) odd and \(B_0\) even, \(B_0\ne0\). For every \(\ell\ge0\), \([2^\ell]R\ne O\) and \(X([2^\ell]R)=A_\ell/B_\ell\) in lowest terms, where
 \[A_{\ell+1}=(A_\ell^2+B_\ell^2)^2,\qquad B_{\ell+1}=4A_\ell B_\ell(A_\ell^2-B_\ell^2),\]
 with \(A_\ell\) odd, \(B_\ell\ne0\) even, and \(A_{\ell+1}\ge|B_{\ell+1}|\). Also \(|A_0|\ge|B_0|\), i.e. \(|X(R)|\ge1\), and \(X(R)\ne\pm1\).
2. \[\widehat h(R)=\tfrac12h(X(R))+\xi(R),\qquad\xi(R)=\sum_{\ell\ge0}4^{-\ell-1}\log(1+w_\ell^2),\qquad0<\xi(R)\le\tfrac13\log2,\]
 where \(w_\ell=\min(|X([2^\ell]R)|,|X([2^\ell]R)|^{-1})\in(0,1]\).
3. \(\widehat h(R)\ \ge\ \tfrac12h(X(R))\ \ge\ \tfrac12\log2>0\). In particular \(R\) is not a torsion point.

*Proof.* (1) Write \(R=[2]R'\). \(R'\) is finite with \(y(R')\ne0\) (otherwise \(R=O\)); Lemma 3.1 gives the shape of \(X(R)\), and (3.1) shows that the numerator of the unreduced fraction dominates the denominator in absolute value, so \(|X(R)|\ge1\); \(X(R)\neq\pm1\) by parity. Induction on \(\ell\): if \(X([2^\ell]R)=A_\ell/B_\ell\) with \(A_\ell\) odd, \(B_\ell\ne0\) even, then \(A_\ell\ne0\), \(A_\ell\ne\pm B_\ell\) (parity), so \(y([2^\ell]R)\ne0\), \([2^{\ell+1}]R\ne O\), and by Lemma 3.1 (case of opposite parities: gcd \(1\)) the displayed forms are already in lowest terms, with \(A_{\ell+1}\) odd and \(B_{\ell+1}\) even and nonzero. \(A_{\ell+1}\mp B_{\ell+1}\ge0\) by (3.1).
(2) By (1), \(h(X([2^{\ell+1}]R))=\log A_{\ell+1}=2\log(A_\ell^2+B_\ell^2)=4\log\max(|A_\ell|,|B_\ell|)+2\log(1+w_\ell^2)\), i.e. \(h_{\ell+1}=4h_\ell+2\log(1+w_\ell^2)\) with \(h_\ell=h(X([2^\ell]R))\). Hence \(4^{-\ell}h_\ell=h_0+\sum_{k<\ell}2\cdot4^{-k-1}\log(1+w_k^2)\). Since \(|h(x)-h(x/N)|\le\log|N|\) for all rational \(x\), \(\widehat h(R)=\tfrac12\lim4^{-\ell}h(x([2^\ell]R))=\tfrac12\lim4^{-\ell}h_\ell\) (E1), which is the formula. \(0<w_\ell\le1\) gives \(0<\xi\le\sum4^{-\ell-1}\log2=\tfrac13\log2\).
(3) \(\max(|A_0|,|B_0|)\ge|B_0|\ge2\). A torsion point has \(\widehat h=0\) by (E1). \(\square\)

**Corollary 3.3.** Let \(\Lambda\subset2E_N(\mathbf Q)\) be a subgroup. Then \(\Lambda\) is torsion-free and \(\widehat h(R)\ge\tfrac12\log2\) for every \(R\in\Lambda\smallsetminus\{O\}\). \(\square\)

(Numerical check: `heights_coupling.gp`, test H: on 618 doubles the identity of Lemma 3.2(2) agrees with PARI's canonical height to \(10^{-25}\), \(\xi\) ranges over \((0,0.1733]\), below \(\tfrac13\log 2=0.2310\); for non-doubles the quantity \(\widehat h-\tfrac12h(X)\) takes negative values, so the hypothesis "double" cannot be dropped.)

### Lemma 3.4 (heights of the marks)
For each \(i\), \(X(P_i)=M_i/D>1\), its lowest-terms form is \((M_i/g_i)/(D/g_i)\), and
\[\tfrac12\log\frac{M_i}{g_i}\ \le\ h_i:=\widehat h(P_i)\ <\ \tfrac12\log\frac{M_i+D}{g_i}\ <\ L+\tfrac12\log2 .\]

*Proof.* \(M_i-D\ge1\). The lower bound is Lemma 3.2(3) with \(h(X(P_i))=\log(M_i/g_i)\). Upper bound: let \(A_\ell>0,B_\ell\) be as in Lemma 3.2(1) for \(R=P_i\), with signs chosen so that \(B_0>0\); so \(A_0>B_0>0\). If \(A_\ell>B_\ell>0\) then \(B_{\ell+1}>0\) and \(A_{\ell+1}-B_{\ell+1}=(A_\ell^2-2A_\ell B_\ell-B_\ell^2)^2>0\) (it is a nonzero integer because \(1+\sqrt2\notin\mathbf Q\)); so \(A_\ell>B_\ell>0\) for all \(\ell\). By (3.1), \(A_{\ell+1}+B_{\ell+1}=(A_\ell^2+2A_\ell B_\ell-B_\ell^2)^2<(A_\ell+B_\ell)^4\), because \(0<A_\ell^2+2A_\ell B_\ell-B_\ell^2<(A_\ell+B_\ell)^2\). So \(s_\ell:=4^{-\ell}\log(A_\ell+B_\ell)\) is strictly decreasing, and \(4^{-\ell}h(X([2^\ell]P_i))=4^{-\ell}\log A_\ell<s_\ell\le s_1<s_0\) for \(\ell\ge1\). Hence \(\widehat h(P_i)\le\tfrac12s_1<\tfrac12s_0=\tfrac12\log(A_0+B_0)=\tfrac12\log((M_i+D)/g_i)\). Finally \(M_i+D\le m+S+D<2m\) by Lemma 1.2(3), and \(\tfrac12\log(2m)=L+\tfrac12\log2\). \(\square\)

### Lemma 3.5 (common depth and the minimum of the marked lattice)
1. \(\displaystyle\sum_p\min_i\delta_p(P_i)\log p=K_D\).
2. For every \(R\in\Lambda_D\smallsetminus\{O\}\): \(\delta_p(R)\ge\min_i\delta_p(P_i)\) for every prime \(p\), and
 \[\widehat h(R)\ \ge\ \max\bigl(K_D,\ \tfrac12\log2\bigr).\]

*Proof.* (1) \(-v_p(M_i/D)=v_p(D)-v_p(M_i)\), so \(2\delta_p(P_i)=(v_p(D)-v_p(M_i))^+=v_p(D)-\min(v_p(D),v_p(M_i))=v_p(D)-v_p(g_i)\). The \(g_i\) are pairwise coprime (Lemma 1.5), so \(\max_iv_p(g_i)=v_p(g_{-1}g_0g_1)\) and \(2\min_i\delta_p(P_i)=v_p(D/\prod g_i)\). Sum over \(p\).
(2) If \(r:=\min_i\delta_p(P_i)>0\), all three marks lie in the subgroup of Lemma 2.2(1), hence so does \(R\). If \(r=0\) there is nothing to prove. \(R\) is a nonzero double, so by Lemma 3.2(3) and §0.2,
\(\widehat h(R)\ge\tfrac12h(X(R))\ge\tfrac12\sum_p\log^+|X(R)|_p=\sum_p\delta_p(R)\log p\ge K_D\). \(\square\)

### Lemma 3.6 (trace and crossing bounds)
\[\sum_ih_i\ >\ 2L+K_D,\qquad h_i\ \ge\ \tfrac16\bigl(\log S-2K_S\bigr)\ \ge\ \tfrac16\bigl(\tfrac32L-2K_S\bigr)\quad(i=-1,0,1).\]

*Proof.* By Lemma 3.4, \(\sum_ih_i\ge\tfrac12\log\frac{M_{-1}M_0M_1}{g_{-1}g_0g_1}=K_D+\tfrac12\log\frac{M_{-1}M_0M_1}{D}\), and \(M_{-1}=m-S>D\), \(M_0=m\), \(M_1>m\) give \(M_{-1}M_0M_1/D>m^2=e^4\). By Lemma 1.5(3), \(g_i^3\prod_jg'_j\le M_i(M_i^2-D^2)<M_i^3\), so \((M_i/g_i)^3>\prod_jg'_j=S\,e^{-2K_S}\) and \(h_i\ge\tfrac12\log(M_i/g_i)>\tfrac16(\log S-2K_S)\). Lemma 1.7 gives \(\log S\ge\tfrac32L\). \(\square\)

---

## 4. The pairing of two marks

Fix \(i\ne j\) in \(\{-1,0,1\}\) and write \(P=P_i\), \(Q=P_j\). By (1.1), \(P\pm Q\ne O\); both are nonzero doubles. For a place \(v\) put
\[A_v=\tfrac14\log\frac{\max(1,|X(P+Q)|_v)}{\max(1,|X(P-Q)|_v)} .\]
For a prime \(p\): \(A_p=\tfrac12\bigl(\delta_p(P+Q)-\delta_p(P-Q)\bigr)\log p\).

### Lemma 4.1 (decomposition)
\[2\langle P,Q\rangle=\sum_{v\le\infty}A_v+\tfrac12\bigl(\xi(P+Q)-\xi(P-Q)\bigr),\qquad\bigl|\xi(P+Q)-\xi(P-Q)\bigr|<\tfrac13\log2 .\]

*Proof.* \(4\langle P,Q\rangle=\widehat h(P+Q)-\widehat h(P-Q)\) (§0.2). Apply Lemma 3.2(2) to \(P\pm Q\) and \(h(X)=\sum_v\log^+|X|_v\): \(\tfrac12h(X(P+Q))-\tfrac12h(X(P-Q))=2\sum_vA_v\). Both \(\xi\) lie in \((0,\tfrac13\log2]\). \(\square\)

### Proposition 4.2 (odd primes)
Let \(p\) be an odd prime, \(d=v_p(D)\), \(s=v_p(S)\). Then
\[\bigl|\delta_p(P+Q)-\delta_p(P-Q)\bigr|=s-\max_{j'}v_p(g'_{j'})=2\min_{j'}\delta_p(Q_{j'}),\qquad\text{i.e.}\qquad|A_p|=\min_{j'}\delta_p(Q_{j'})\,\log p .\]
(The right-hand depths are on the \(S\)-axis: \(2\delta_p(Q_{j'})=(v_p(S)-v_p(N_{j'}))^+=s-v_p(g'_{j'})\).)

*Proof.* Throughout, \(X(P)-X(Q)=(i-j)S/D\) has valuation \(s-d\) (as \(i-j\in\{\pm1,\pm2\}\) is a \(p\)-adic unit). Four cases, exhaustive and exclusive.

**(a) \(p\mid D\) and \(p\mid S\).** Then \(p\nmid m\) (primitivity), so \(M_i\equiv M_j\equiv m\) are units, \(v_p(X(P))=v_p(X(Q))=-d\): two poles of equal depth \(k=d/2\). By Lemma 2.2(2), \(\delta_p(P+Q)+\delta_p(P-Q)=(s-d)+2d=s+d\) and both depths are \(\ge d/2\); they are \(v(\tau(P)\pm\tau(Q))\), and \((\tau(P)+\tau(Q))+(\tau(P)-\tau(Q))=2\tau(P)\) has valuation exactly \(d/2\) (here \(p\ne2\) is used), so the smaller depth is exactly \(d/2\) and the larger is \(s+d/2\). Difference: \(s\). On the other axis \(p\nmid N_{j'}\equiv m\), so \(v_p(g'_{j'})=0\) for all \(j'\): the claim holds.

**(b) \(p\mid D\), \(p\nmid S\).** Right side: \(s=0\), so it is \(0\). At most one of \(M_i,M_j\) is divisible by \(p\) (else \(p\mid(i-j)S\)). Put \(a=\max(v_p(M_i),v_p(M_j))\).
 (b1) \(a=0\): two poles of equal depth \(d/2\); Lemma 2.2(2) gives \(\delta_p(P+Q)+\delta_p(P-Q)=-d+2d=d\) with both \(\ge d/2\); so both equal \(d/2\).
 (b2) \(0<a<d\): two poles of depths \((d-a)/2\ne d/2\); by Lemma 2.1(5) both \(P\pm Q\) have depth \((d-a)/2\).
 (b3) \(a\ge d\): one point has integral \(X\), the other is a pole; by Lemma 2.2(4) both \(\delta_p(P\pm Q)=0\).
 In all three sub-cases the difference is \(0\).

**(c) \(p\nmid D\), \(p\mid S\).** Here \(K/\mathbf Q_p\) is unramified, \(X(P),X(Q)\) are integral, \(X(P)\equiv X(Q)\equiv m/D\bmod p^s\), and \(v(X(P)-X(Q))=s\ge1\). Let \(f(X)=X^3-X\) and \(l=v_p(f(m/D))=v_p(N_{-1}N_0N_1)\) (note \(f(m/D)=m(m-D)(m+D)/D^3\ne0\)). At most one \(N_{j'}\) is divisible by \(p\) (else \(p\mid(j'-j'')D\)), so \(l=\max_{j'}v_p(N_{j'})\) and \(\max_{j'}v_p(g'_{j'})=\min(l,s)\): the right side of the claim is \((s-l)^+\).
 Since \(Y^2=f(X)\) on \(\mathcal E\),
 \[(Y(P)-Y(Q))(Y(P)+Y(Q))=f(X(P))-f(X(Q))=(X(P)-X(Q))\,\Phi,\quad\Phi=X(P)^2+X(P)X(Q)+X(Q)^2-1,\tag{4.1}\]
 and \(\Phi\equiv f'(m/D)\bmod p\). By Lemma 2.2(3), \(\delta_p(P\pm Q)=(s-v(Y(P)\mp Y(Q)))^+\).
 (c1) \(l=0\): \(f(X(P))\equiv f(X(Q))\equiv f(m/D)\) are units, so \(Y(P),Y(Q)\) are units; the sum of \(Y(P)-Y(Q)\) and \(Y(P)+Y(Q)\) is the unit \(2Y(P)\), so one of them is a unit, and by (4.1) the other has valuation \(s+v(\Phi)\ge s\). The two depths are \(s\) and \(0\): difference \(s=(s-l)^+\).
 (c2) \(0<l<s\): \(m/D\) is congruent mod \(p\) to one of the roots \(0,\pm1\) of \(f\), which are simple modulo the odd prime \(p\) (\(f'(0)=-1\), \(f'(\pm1)=2\)); so \(\Phi\) is a unit and \(v(Y(P)-Y(Q))+v(Y(P)+Y(Q))=s\). Since \(f(X(P))\equiv f(m/D)\bmod p^s\) and \(l<s\), \(v(Y(P)^2)=v(Y(Q)^2)=l\), so both ordinates have valuation \(l/2\) and \(v(Y(P)\pm Y(Q))\ge l/2\) with sum of the two terms \(2Y(P)\) of valuation exactly \(l/2\): one of the two valuations is \(l/2\), the other \(s-l/2\). The depths are \(s-l/2\) and \(l/2\); difference \(s-l=(s-l)^+\).
 (c3) \(l\ge s\): again \(\Phi\) is a unit and the two valuations sum to \(s\). Now \(v(f(X(P))),v(f(X(Q)))\ge s\), so \(v(Y(P)),v(Y(Q))\ge s/2\), so both \(v(Y(P)\pm Y(Q))\ge s/2\); hence both equal \(s/2\). Both depths are \(s/2\): difference \(0=(s-l)^+\).

**(d) \(p\nmid DS\).** \(X(P),X(Q)\) are integral and \(X(P)-X(Q)\) is a unit; the slopes in Lemma 2.2(3) are integral, both depths are \(0\); and \(s=0\). \(\square\)

*Remark.* The prime \(3\) always falls in case (a) (Lemma 1.3). At an odd prime \(p\) the proof uses of the marks only that \(P,Q\) are rational points of \(E_D\) with distinct integral abscissae \(M_i,M_j\) and that \(p\nmid\gcd(m,D,S)\); it does not use that they are doubles. The script tests the statement in that generality as well (`heights_coupling.gp`, test G).

### Proposition 4.3 (the prime 2)
Let \(d=v_2(D)\ge3\), \(s=v_2(S)\ge3\). Then
\[\bigl|\delta_2(P+Q)-\delta_2(P-Q)\bigr|=s-2+v_2(i-j),\qquad|A_2|=\tfrac s2\log2-\bigl(1-\tfrac12v_2(i-j)\bigr)\log2,\]
while \(\min_{j'}\delta_2(Q_{j'})\log2=\tfrac s2\log2\) (the \(N_{j'}\) are odd).

*Proof.* \(M_i,M_j\) are odd, so \(v_2(X(P))=v_2(X(Q))=-d\): two poles of equal depth \(k=d/2\), and \(v_2(X(P)-X(Q))=v_2((i-j)S/D)=s-d+v_2(i-j)\). By Lemma 2.2(2) (valid for \(p=2\): \(\mathcal E\) is integral with \(a_1=a_3=0\)),
\[v(\tau(P)-\tau(Q))+v(\tau(P)+\tau(Q))=s+d+v_2(i-j).\]
The ratio \(\rho=\tau(P)/\tau(Q)=(M_i\,y_j)/(M_j\,y_i)\) is a *rational* number, and a 2-adic unit because \(M_i,M_j,y_i,y_j\) are odd. So \(\rho-1\) and \(\rho+1\) are 2-adic integers of positive valuation differing by \(2\): exactly one of them has valuation exactly \(1\). Therefore \(\min_\pm v(\tau(P)\pm\tau(Q))=d/2+1\), the other valuation is \(s+d/2+v_2(i-j)-1\), and the difference of the two depths is \(s-2+v_2(i-j)\ (\ge1)\). \(\square\)

### Corollary 4.4 (finite mass)
\[\sum_p|A_p|=K_S-\bigl(1-\tfrac12v_2(i-j)\bigr)\log2\ \le\ K_S-\tfrac12\log2 .\]

*Proof.* By Lemma 3.5(1) for the \(S\)-axis, \(\sum_p\min_{j'}\delta_p(Q_{j'})\log p=K_S\). Propositions 4.2 and 4.3 give \(|A_p|=\min_{j'}\delta_p(Q_{j'})\log p\) for odd \(p\) and that quantity minus \((1-\tfrac12v_2(i-j))\log2\) at \(p=2\); \(v_2(i-j)\in\{0,1\}\). \(\square\)

### Proposition 4.5 (the real place)
\[|A_\infty|<\tfrac12\log\frac{2(X(P)+X(Q))}{|X(P)-X(Q)|}\le\tfrac12\log\frac{2(2m+S)}{S}<\tfrac12\log\frac{6m}{S}.\]

*Proof.* Put \(u=X(P)>1\), \(v=X(Q)>1\), \(\delta=u-v\ne0\), and let \(Y(P),Y(Q)>0\) be the real ordinates on \(\mathcal E\) (\(\sqrt D>0\), \(y_i,y_j>0\)). With \(b=(u+v)(uv-1)>0\) and \(c=2Y(P)Y(Q)>0\), the chord formula gives (using \(Y(P)^2+Y(Q)^2=(u+v)(u^2-uv+v^2-1)\))
\[X(P\pm Q)=\frac{b\mp c}{\delta^2},\qquad b^2-c^2=(u+v)^2(uv-1)^2-4uv(u^2-1)(v^2-1)=\delta^2(uv+1)^2>0\]
(`identities.gp`, I5). So \(0<c<b\) and \(X(P+Q)X(P-Q)=(uv+1)^2/\delta^2\). The points \(P\pm Q\) are nonzero doubles in \(E_D(\mathbf Q)\), so \(|X(P\pm Q)|\ge1\) and \(X(P\pm Q)\ne-1\) by Lemma 3.2(1). They are real points of \(\mathcal E\) (as \(D>0\)), where \(X^3-X=Y^2\ge0\) forces \(X\in[-1,0]\cup[1,\infty)\). Hence \(X(P\pm Q)\ge1\) and
\[|A_\infty|=\tfrac14\log\frac{b+c}{b-c}=\tfrac14\log\frac{(b+c)^2}{b^2-c^2}=\tfrac12\log\frac{b+c}{|\delta|(uv+1)}<\tfrac12\log\frac{2(u+v)(uv-1)}{|\delta|(uv+1)}<\tfrac12\log\frac{2(u+v)}{|\delta|}.\]
Finally \(u+v=(M_i+M_j)/D\le(2m+S)/D\) (two distinct elements of \(\{m-S,m,m+S\}\)), \(|\delta|=|i-j|S/D\ge S/D\), and \(2(2m+S)<6m\) because \(S<m\). \(\square\)

### Corollary 4.6 (the pairing bound)
For \(i\ne j\):
\[|\langle P_i,P_j\rangle|\ <\ \tfrac12K_S+\tfrac14\log\frac{6m}{S}-\tfrac16\log2 .\]

*Proof.* Lemma 4.1: \(|\langle P,Q\rangle|\le\tfrac12\sum_p|A_p|+\tfrac12|A_\infty|+\tfrac14|\xi(P+Q)-\xi(P-Q)|<\tfrac12(K_S-\tfrac12\log2)+\tfrac14\log\frac{6m}S+\tfrac1{12}\log2\). \(\square\)

(Numerical check, `heights_coupling.gp`, test C: on 271 pairs of full lines with a common difference — from 2-descent generators on the curves \(E_n\), \(n\le330\) squarefree, of positive rank, from the exhaustive list of progressions with middle root \(\le4500\), from Bremner's square with seven squares and from Parker's square — the identities of Propositions 4.2, 4.3, Corollary 4.4, Proposition 4.5 and Lemma 4.1 hold exactly, prime by prime and for the three labellings \((i,j)=(0,1),(1,0),(-1,1)\); every sub-case (a), (b1)–(b3), (c1)–(c3) occurs at least 22 times; the bound of Corollary 4.6 holds on the 581 labelled pairs which satisfy \(m>D+S\).)

---

## 5. The Gram test

### 5.1 The four inequalities
Collecting Lemmas 3.4, 3.5, 3.6, 1.7 and Corollary 4.6, with \(h_i=\widehat h(P_i)\):
\[\begin{aligned}
&\text{(i)}\quad K_D\le h_i<L+\tfrac12\log2;\\
&\text{(ii)}\quad \textstyle\sum_ih_i>2L+K_D;\\
&\text{(iii)}\quad h_i\ge\tfrac16\bigl(\tfrac32L-2K_S\bigr);\\
&\text{(iv)}\quad |\langle P_i,P_j\rangle|<\tfrac12K_S+\beta(e)L\quad(i\ne j),\qquad \beta(e)L:=\tfrac14\log\frac{6e^2}{T(e)}-\tfrac16\log2 .
\end{aligned}\tag{5.1}\]
(For (iv): \(S\ge T(e)\).) The same four inequalities hold with \((D,P_i,K_D,K_S)\) replaced by \((S,Q_j,K_S,K_D)\).

### Lemma 5.2 (criterion and vertex bound)
1. Let \(G\) be a real symmetric \(3\times3\) matrix with diagonal entries \(h_1,h_2,h_3>0\) and \(|G_{ij}|\le b\) for \(i\ne j\), where \(b\ge0\). If \(b\sum_i(h_i+b)^{-1}<1\), then \(G\) is positive definite.
2. For \(x,y,z>0\), \(b>0\): \(b\bigl(\tfrac1{x+b}+\tfrac1{y+b}+\tfrac1{z+b}\bigr)<1\iff xyz>b^2(x+y+z)+2b^3\).
3. Let \(0<u<H\), \(T\) real with \(u<T-u-H<H\), and \(b>0\). On the set \(\{u\le h_i\le H\ (i=1,2,3),\ \sum h_i\ge T\}\) the function \(\Psi_b(h)=\sum_ib/(h_i+b)\) is at most its value at \((u,\,T-u-H,\,H)\). Moreover \(\Psi_b(h)\) is increasing in \(b\) for fixed \(h\).

*Proof.* (1) For \(z\in\mathbf R^3\): \(z^{\mathsf T}Gz\ge\sum h_iz_i^2-b\sum_{i\ne j}|z_i||z_j|=\sum(h_i+b)z_i^2-b(\sum|z_i|)^2\), and by Cauchy–Schwarz \((\sum|z_i|)^2\le\sum(h_i+b)^{-1}\cdot\sum(h_i+b)z_i^2\). So \(z^{\mathsf T}Gz\ge(1-b\sum(h_i+b)^{-1})\sum(h_i+b)z_i^2>0\) for \(z\ne0\).
(2) Multiply by \((x+b)(y+b)(z+b)>0\) and expand: \((x+b)(y+b)(z+b)-b\sum_{\rm cyc}(y+b)(z+b)=xyz-b^2(x+y+z)-2b^3\) (`identities.gp`, I8).
(3) Each term \(b/(h_i+b)\) is decreasing and convex in \(h_i>-b\). Given a point of the set with \(\sum h_i>T\), decrease coordinates (keeping them \(\ge u\)) until the sum is \(T\); this is possible because \(3u<T\) (from \(u<T-u-H\) and \(u<H\)), and it does not decrease \(\Psi_b\). On the compact convex polygon \(\{u\le h_i\le H,\ \sum h_i=T\}\) the convex function \(\Psi_b\) attains its maximum at a vertex. At a vertex at least two of the box constraints are active. Two coordinates equal to \(u\) would force the third to be \(T-2u>H\); two equal to \(H\) would force the third to be \(T-2H<u\); one coordinate \(u\) and one \(H\) gives the third \(T-u-H\in(u,H)\). So the vertices are the permutations of \((u,T-u-H,H)\), on which \(\Psi_b\) takes one value. Monotonicity in \(b\): \(b/(h+b)=1-h/(h+b)\). \(\square\)

### Lemma 5.3 (the constants)
Put
\[H_0=\frac{11091}{10000},\qquad b_0=\frac{19}{125},\qquad x_0=\frac9{50},\qquad x_1=\frac{4269}{10000}.\]
1. For every integer \(e\ge65\): \(\ 1+\dfrac{\log2}{2L}<\dfrac{13}{12}<H_0\) and \(\beta(e)<\dfrac{85}{576}<b_0\), and \(\beta(e)>\tfrac18>0\).
2. With \(u=\tfrac16(\tfrac32-2x_0)=\tfrac{19}{100}\) and \(b=b_0+\tfrac12x_0=\tfrac{121}{500}\): \(\ u<2-u-H_0<H_0\) and
 \[u\,(2-u-H_0)\,H_0-2b^2(1+b)=\frac{22269801}{10^{10}}>0 .\]
3. Let \(F(x)=xH_0(2-H_0)-(b_0+\tfrac x2)^2(2+2x+2b_0)\). Then \(F\) is concave on \(x\ge0\), \(F(x_0)=\dfrac{109214991}{5\cdot10^{9}}>0\) and \(F(x_1)=\dfrac{165617313}{2\cdot10^{12}}>0\); hence \(F>0\) on \([x_0,x_1]\). Also \(x_1<2-H_0<H_0\).
4. \(4H_0^2<27x_1^2\) (so \(2H_0/(\sqrt3x_1)<3\)) and \(H_0/x_1<4\).

*Proof.* (1) \(65>2^6\) gives \(L>6\log2\), so \(\log2/(2L)<1/12\); and \(13\cdot10000<12\cdot11091\). For \(\beta\): \(\log T(e)=\tfrac32L+\tfrac12\log\varphi(e)\) and \(\varphi(e)\ge\varphi(65)=\frac{2113536}{274625}>7\) (as \(7\cdot274625=1922375\)), so
\(\beta(e)L\le\tfrac14\log6+\tfrac12L-\tfrac38L-\tfrac18\log7-\tfrac16\log2=\tfrac18L+\tfrac1{24}\log\frac{6^6}{7^3\,2^4}\), and \(\frac{6^6}{7^32^4}=\frac{46656}{5488}<9<2^{13/4}\) (\(46656<49392\); \(9^4=6561<8192\)). Hence \(\beta(e)L<\tfrac18L+\tfrac{13}{96}\log2<\tfrac18L+\tfrac{13}{576}L\), i.e. \(\beta(e)<\tfrac{85}{576}\), and \(85\cdot125=10625<10944=19\cdot576\). Lower bound: \(\varphi(e)<8\) gives \(\beta(e)L>\tfrac18L+\tfrac14\log6-\tfrac38\log2-\tfrac16\log2=\tfrac18L+\tfrac1{24}\log\frac{6^6}{2^{13}}>\tfrac18L\) since \(6^6=46656>8192\).
(2)–(4) are identities and inequalities between explicit rational numbers: \(2-u-H_0=\frac{7009}{10000}\); \(u(2-u-H_0)H_0=\frac{19\cdot7009\cdot11091}{10^{10}}=\frac{1476999561}{10^{10}}\) and \(2b^2(1+b)=\frac{2\cdot121^2\cdot621}{500^3}=\frac{1454729760}{10^{10}}\); \(H_0(2-H_0)=\frac{98809719}{10^8}\); \(4H_0^2=4.92041\ldots<27x_1^2=4.92057\ldots\) (exactly: \(4\cdot11091^2=492041124<492057747=27\cdot4269^2\)); \(11091<4\cdot4269\). Concavity: the subtracted term is \(\tfrac12x^3+\tfrac{22}{25}x^2+\tfrac{6194}{15625}x+\tfrac{103968}{1953125}\), a cubic with positive coefficients, convex on \(x\ge0\). A concave function positive at both ends of an interval is positive on it. All values are recomputed with exact rational arithmetic in `constants_exact.py`. \(\square\)

*Remark (the source's range).* The source claims the caps \(H_0,b_0\) already for \(e\ge24\). That is correct: \(1+\log2/(2\log24)<H_0\iff2^{5000}<24^{1091}\), which follows from \(3^{12}>2^{19}\); and \(\beta(24)<b_0\) is the integer inequality \(3456^{750}<46^{750}47^{375}2^{500}24^{456}\); with monotonicity of both functions (\(\beta(e)=\tfrac18+c(e)/L\), \(c(e)=\tfrac14\log6-\tfrac16\log2-\tfrac18\log\varphi(e)\) positive and decreasing). The theorem only needs \(e\ge65\), where the elementary proof above suffices.

### Proposition 5.4 (two dependent axes force large depths)
Assume \(e\ge65\).

1. If \(K_S\le x_0L\), the Gram matrix \(G_D=(\langle P_i,P_j\rangle)\) is positive definite. (Symmetrically for \(K_D\le x_0L\) and \(G_S\).)
2. If \(K_S\le K_D\) and \(K_S\le x_1L\) and \(K_S>x_0L\), then \(G_D\) is positive definite. (Symmetrically.)
3. Consequently, if neither \(G_D\) nor \(G_S\) is positive definite, then \(K_D>x_1L\) and \(K_S>x_1L\).

*Proof.* Divide all heights by \(L>0\): \(\eta_i=h_i/L\), and let \(b^*=\max_{i\ne j}|\langle P_i,P_j\rangle|/L\). By (5.1)(i) and Lemma 5.3(1), \(\eta_i<H_0\); by (5.1)(iv), \(b^*<\tfrac{K_S}{2L}+b_0\).
(1) By (5.1)(iii), \(\eta_i\ge\tfrac16(\tfrac32-2x_0)=u\); by (ii), \(\sum\eta_i>2\); and \(b^*<b:=b_0+x_0/2\). By Lemma 5.2(3) with \((u,H,T)=(u,H_0,2)\) (hypothesis \(u<2-u-H_0<H_0\): Lemma 5.3(2)), \(\Psi_{b^*}(\eta)\le\Psi_b(\eta)\le\Psi_b(u,2-u-H_0,H_0)\), and the last is \(<1\) by Lemma 5.2(2) and Lemma 5.3(2) (the sum of the vertex coordinates is \(2\)). Lemma 5.2(1) applies to \(G_D/L\).
(2) Put \(x=K_S/L\in(x_0,x_1]\). By (i), \(\eta_i\ge K_D/L\ge x\); by (ii), \(\sum\eta_i>2+K_D/L\ge2+x\); \(b^*<b:=b_0+x/2\). Lemma 5.2(3) with \((u,H,T)=(x,H_0,2+x)\): the middle coordinate is \(T-u-H=2-H_0\), and \(x\le x_1<2-H_0<H_0\). The vertex is \((x,2-H_0,H_0)\), with coordinate sum \(2+x\), and the product test of Lemma 5.2(2) reads \(xH_0(2-H_0)>b^2(2+x)+2b^3=b^2(2+2x+2b_0)\), i.e. \(F(x)>0\): Lemma 5.3(3).
(3) Suppose neither is positive definite. By (1) and its transpose, \(K_S>x_0L\) and \(K_D>x_0L\). Say \(K_S\le K_D\) (the other case is symmetric). If \(K_S\le x_1L\), (2) makes \(G_D\) positive definite. So \(K_D\ge K_S>x_1L\). \(\square\)

---

## 6. Short relations on one axis

A *relation* is a vector \(c=(c_{-1},c_0,c_1)\in\mathbf Z^3\) with \(c_{-1}P_{-1}+c_0P_0+c_1P_1=O\). (Everything in this section holds verbatim on the \(S\)-axis.)

### Lemma 6.1 (parity)
Every relation has \(c_{-1}+c_0+c_1\) even.

*Proof.* \(8\mid D\), so \(c:=D/4\in2\mathbf Z\) and \(E':y'^2=x'^3-c^2x'\) is an integral Weierstrass equation over \(\mathbf Z_2\) with \(a_1=a_3=0\); \(\phi:(x,y)\mapsto(x/4,y/8)\) is an injective homomorphism \(E_D(\mathbf Q)\to E'(\mathbf Q_2)\). For a mark, \(M_i\) and \(y_i\) are odd (\(y_i^2=M_i(M_i-D)(M_i+D)\) is odd), so \(v_2(x'(\phi P_i))=-2<0\): \(\phi(P_i)\in E'^1(\mathbf Q_2)\), with parameter \(z'=-x'/y'=-2M_i/y_i\equiv2\bmod4\). By Lemma 2.1(6) with \(r=1\) and Lemma 2.1(1), the map \(E'^1(\mathbf Q_2)\to2\mathbf Z_2/4\mathbf Z_2\), \(A\mapsto z'(A)\bmod4\), is a group homomorphism (this is Silverman IV.3.2(a) for \(n=1\)). Applying it to \(\sum c_i\phi(P_i)=O\) gives \(2\sum c_i\equiv0\bmod4\). \(\square\)

(Lean: `Board.relation_even` in `EffectiveHeights/SquaresRankTwo/DyadicParity.lean`.)

### Lemma 6.2 (no unit pair)
There is no relation with magnitudes \((|c_{-1}|,|c_0|,|c_1|)\) equal to a permutation of \((0,1,1)\).

*Proof.* Such a relation says \(P_i=\pm P_{i'}\) for some \(i\ne i'\), contradicting (1.1). \(\square\)

### Lemma 6.3 (no group progression)
There is no relation with magnitudes a permutation of \((1,1,2)\).

*Proof.* Suppose \(\varepsilon_1A+\varepsilon_2B+2\varepsilon_3C=O\) with \(\{A,B,C\}=\{P_{-1},P_0,P_1\}\) and signs \(\varepsilon_k=\pm1\). Put \(P=-\varepsilon_3C\), \(A'=\varepsilon_1A\), \(B'=\varepsilon_2B\), so \(A'+B'=[2]P\), and \(Q=B'-P=P-A'\). Then \(A'=P-Q\), \(B'=P+Q\). \(Q\) is a double (a difference of doubles). Moreover \(Q\ne O\) and \(Q\ne\pm P\): \(Q=O\) would give \(B'=P\), contradicting (1.1); \(Q=P\) would give \(A'=O\) and \(Q=-P\) would give \(B'=O\), but the marks are finite points. So \(P,Q\) are finite with \(x(P)\ne x(Q)\) and the chord formulas apply to \(P\pm Q\). Let
\[u=x(P),\quad v=x(Q),\quad r=v/u,\quad k=D/u .\]
\(u\) is the abscissa of a mark: the square of an integer prime to \(3\); \(3\mid D\). So \(v_3(k)\ge1\). \(v\) is the abscissa of a finite rational double on \(E_D\), hence a nonzero rational square, because \(x([2]R')=\bigl((x(R')^2+D^2)/(2y(R'))\bigr)^2\). So \(v_3(r)\) is even.
With \(F=(1+r)(r-k^2)\) and \(J=2y(P)y(Q)/u^3\), the chord formulas on \(E_D\) give (`identities.gp`, I7)
\[\frac{x(P\pm Q)}u=\frac{F\mp J}{(1-r)^2},\qquad J^2=4(1-k^2)\,r\,(r^2-k^2),\qquad F-(1-r)^2=r(3-k^2)-(1+k^2).\]
The abscissae of \(P-Q,\ P,\ P+Q\) are the three numbers \(m-S,m,m+S\) in some order.

*Case 1: \(P\) has the middle abscissa \(m\).* Then \(x(P-Q)+x(P+Q)=2u\), i.e. \(2F=2(1-r)^2\), i.e. \(r(3-k^2)=1+k^2\). As \(v_3(k)\ge1\): \(v_3(3-k^2)=1\) and \(v_3(1+k^2)=0\), so \(v_3(r)=-1\), odd. Contradiction.

*Case 2: \(P\) has an end abscissa.* Then one of \(P\pm Q\) has the middle abscissa and \(x(P)+x(\text{other})=2x(\text{middle})\): \((1-r)^2+(F\pm J)=2(F\mp J)\), i.e. \(F-(1-r)^2=\pm3J\). Squaring:
\[\bigl[r(3-k^2)-(1+k^2)\bigr]^2=36\,(1-k^2)\,r\,(r^2-k^2).\]
If \(v_3(r)\ge0\): the left side is a \(3\)-adic unit (\(v_3(r(3-k^2))\ge1\), \(1+k^2\) a unit), the right side has valuation \(\ge2\). If \(\eta:=v_3(r)<0\), then \(\eta\le-2\) because \(\eta\) is even; so \(v_3(r(3-k^2))=\eta+1<0=v_3(1+k^2)\) and the left side has valuation \(2\eta+2\), while the right side has valuation \(v_3(36)+v_3(1-k^2)+v_3(r)+v_3(r^2-k^2)=2+0+\eta+2\eta=3\eta+2\) (as \(v_3(r^2)=2\eta<0<v_3(k^2)\)). Equality \(2\eta+2=3\eta+2\) would force \(\eta=0\). Contradiction in both sub-cases; since \(v_3(r)\) is even, the two sub-cases are exhaustive. \(\square\)

(Lean: `no_progression_axis`, `no_unit_pair_axis` in `EffectiveHeights/SquaresRankTwo/ShortRows.lean`; the underlying `no_group_progression` is stated for an arbitrary congruent-number curve.)

### Corollary 6.4
There is no relation \(c\ne0\) with \(\gcd(c_{-1},c_0,c_1)=1\) and \(\max|c_i|\le2\).

*Proof.* By Lemma 6.1 the number of odd entries is even; it is not \(0\) (primitivity), so it is \(2\). The odd entries are \(\pm1\) and the even entry is \(0\) or \(\pm2\): the magnitudes are a permutation of \((0,1,1)\) or \((1,1,2)\). Lemmas 6.2 and 6.3. \(\square\)

(Lean: `norm_two_shapes`.)

---

## 7. Ranks zero, one and two; proof of the theorem

### Lemma 7.1 (rank zero; torsion; coincidences)
\(\Lambda_D\) and \(\Lambda_S\) are torsion-free, every mark has infinite order, and both ranks are at least \(1\). No two marks on one axis are equal or opposite.

*Proof.* \(\Lambda_D\subset2E_D(\mathbf Q)\): Corollary 3.3. \(P_0\ne O\) has \(\widehat h(P_0)>0\). (1.1). \(\square\)

Nothing in the argument compares points of \(E_D\) with points of \(E_S\); the cases \(D/S\in\mathbf Q^{\times2}\) (isomorphic curves) need no separate treatment.

### Lemma 7.2 (rank one)
If \(K_D>x_1L\) then \(\Lambda_D\) does not have rank \(1\).

*Proof.* If it had, \(\Lambda_D=\mathbf ZR\) for some \(R\in\Lambda_D\smallsetminus\{O\}\) (torsion-free of rank one, finitely generated), and \(P_i=[n_i]R\) with \(n_i\ne0\). By Lemma 3.5(2), \(\widehat h(R)\ge K_D>x_1L\); by (5.1)(i), \(n_i^2\widehat h(R)=h_i<H_0L\). So \(n_i^2<H_0/x_1<4\) (Lemma 5.3(4)), \(n_i=\pm1\), and \(P_{-1}=\pm P_0\); contradiction with (1.1). \(\square\)

### Lemma 7.3 (positive definiteness in rank two)
Let \(\Lambda\subset E(\mathbf Q)\) be a subgroup which is free of rank \(2\) with basis \(R_1,R_2\), and suppose \(\widehat h\ge c_0>0\) on \(\Lambda\smallsetminus\{O\}\). Put \(\alpha=\widehat h(R_1)\), \(\gamma=\widehat h(R_2)\), \(\beta=\langle R_1,R_2\rangle\). Then \(\alpha\gamma-\beta^2>0\).

*Proof.* \(q(a,b):=\widehat h(aR_1+bR_2)=\alpha a^2+2\beta ab+\gamma b^2\) for integers \(a,b\) (E1), and \(\alpha q(a,b)=(\alpha a+\beta b)^2+(\alpha\gamma-\beta^2)b^2\), \(\alpha\ge c_0>0\). Let \(\theta=\beta/\alpha\). By (E5), for every \(N\ge1\) there are integers \(a,b\), \(1\le b\le N\), with \(|b\theta+a|<1/N\). Then \((a,b)\neq(0,0)\) and
\[c_0\alpha\le\alpha q(a,b)<\frac{\alpha^2}{N^2}+(\alpha\gamma-\beta^2)b^2 .\]
If \(\alpha\gamma-\beta^2\le0\) the right side is \(<\alpha^2/N^2\), which is \(<c_0\alpha\) for \(N\) large. Contradiction. \(\square\)

### Lemma 7.4 (covolume)
In the situation of Lemma 7.3 let \(\mu=\min\{\widehat h(R):R\in\Lambda\smallsetminus\{O\}\}\) and \(\Delta=\alpha\gamma-\beta^2\). Then \(\mu\) is attained, \(\Delta\) does not depend on the basis, and \(\Delta\ge\tfrac34\mu^2\).

*Proof.* \(q\) is a positive definite binary form (Lemma 7.3), so it takes only finitely many values below any bound on \(\mathbf Z^2\): the minimum is attained, at some \(v_1\). \(v_1\) is primitive in \(\Lambda\) (if \(v_1=nw\), \(n\ge2\), then \(\widehat h(w)=\mu/n^2<\mu\)), so it is part of a basis \(v_1,v_2\) of \(\Lambda\). A change of basis has determinant \(\pm1\) and multiplies the Gram determinant by its square: \(\Delta\) is basis-independent. Replacing \(v_2\) by \(v_2-nv_1\) with \(n\) the integer nearest to \(\langle v_1,v_2\rangle/\mu\), we get \(|\langle v_1,v_2\rangle|\le\mu/2\); and \(\widehat h(v_2)\ge\mu\). So \(\Delta=\mu\,\widehat h(v_2)-\langle v_1,v_2\rangle^2\ge\mu^2-\mu^2/4\). \(\square\)

### Proposition 7.5 (rank two)
If \(K_D>x_1L\) then \(\Lambda_D\) does not have rank \(2\).

*Proof.* Suppose it has. \(\Lambda_D\) is finitely generated and torsion-free, so free of rank \(2\); by Lemma 3.5(2), \(\widehat h\ge\mu\ge K_D>x_1L>0\) off \(O\). Take a basis \(v_1,v_2\) and write \(P_k=a_kv_1+b_kv_2\) (\(k=-1,0,1\)). Let
\[n_{-1}=a_0b_1-a_1b_0,\qquad n_0=a_1b_{-1}-a_{-1}b_1,\qquad n_1=a_{-1}b_0-a_0b_{-1}\]
(the cross product of the vectors \((a_k)\) and \((b_k)\)). Then \(\sum_kn_ka_k=\sum_kn_kb_k=0\), so \(\sum_kn_kP_k=O\); and \(n\ne0\) because the \(3\times2\) integer matrix \((a_k,b_k)\) has rank \(2\) (the \(P_k\) generate \(\Lambda_D\)). For \(k\) and the complementary pair \(\{i,j\}\), the Gram determinant of \((P_i,P_j)\) equals \(n_k^2\Delta\), so
\[n_k^2\Delta=h_ih_j-\langle P_i,P_j\rangle^2\le h_ih_j<(H_0L)^2 .\]
With \(\Delta\ge\tfrac34\mu^2>\tfrac34x_1^2L^2\) (Lemma 7.4): \(n_k^2<4H_0^2/(3x_1^2)<9\) by Lemma 5.3(4). So \(|n_k|\le2\). Dividing \(n\) by the gcd of its entries gives a relation \(c\ne0\), primitive, with \(\max|c_k|\le2\). This contradicts Corollary 6.4. \(\square\)

### Proof of the Theorem
By Lemmas 1.1–1.3 we may assume the board primitive with \(D,S>0\); by Lemma 1.6, \(e\ge65\). Suppose, for contradiction, that \(\operatorname{rank}\Lambda_D\le2\) and \(\operatorname{rank}\Lambda_S\le2\). Three elements of a torsion-free abelian group of rank \(\le2\) satisfy a nontrivial integral relation; so there is \(c\in\mathbf Z^3\smallsetminus\{0\}\) with \(\sum c_iP_i=O\), and \(c^{\mathsf T}G_Dc=\widehat h(\sum c_iP_i)=0\): \(G_D\) is not positive definite. Likewise \(G_S\). By Proposition 5.4(3), \(K_D>x_1L\). By Lemma 7.1 the rank of \(\Lambda_D\) is \(1\) or \(2\); Lemma 7.2 excludes \(1\) and Proposition 7.5 excludes \(2\). Contradiction. Hence one of the two ranks is \(3\), i.e. one of the two triples of marks is independent over \(\mathbf Z\); by Lemma 1.3 this holds for the original (possibly non-primitive) board as well. \(\blacksquare\)

*What the proof does not give.* (a) It does not say which axis has rank three. (b) It does not show that *each* axis has rank at least two; when one axis has rank three the argument gives no information on the other beyond rank \(\ge1\) (Lemma 7.1). (c) It does not decide the existence of a magic square of nine distinct squares.

---

## Appendix A. The numerical statements and where each is used

| Statement | Used in | Verification |
| --- | --- | --- |
| \(T(e)^2-e^3=7e^3-20e^2+16e-4>0\) for \(e\ge2\) | Lemma 1.7 | by hand; `constants_exact.py` (identity, and all \(e\le10^6\)) |
| \(65>2^6\); \(13/12<H_0\) | Lemma 5.3(1) | by hand |
| \(\varphi(65)=2113536/274625>7\); \(6^6<9\cdot7^3\cdot2^4\); \(9^4<2^{13}\); \(85/576<19/125\); \(6^6>2^{13}\) | Lemma 5.3(1) | by hand |
| \(u(2-u-H_0)H_0-2b^2(1+b)=22269801/10^{10}\) | Lemma 5.3(2) | by hand; `constants_exact.py` |
| \(F(x_0)=109214991/(5\cdot10^9)\), \(F(x_1)=165617313/(2\cdot10^{12})\), coefficients of the subtracted cubic | Lemma 5.3(3) | `constants_exact.py` (exact rationals) |
| \(4\cdot11091^2<27\cdot4269^2\), \(11091<4\cdot4269\) | Lemma 5.3(4) | by hand |
| (source only) \(2^{5000}<24^{1091}\), \(\beta(24)<19/125\), monotonicity | Remark after Lemma 5.3 | `constants_exact.py` (integer comparisons; decimal scan of \(2\le e\le2\cdot10^5\) and \(e=2^k+1\), \(k<3000\)) |

The margin in Lemma 5.3(3) at \(x_1\) is \(8.3\cdot10^{-5}\) and the margin in \(4H_0^2<27x_1^2\) is \(1.7\cdot10^{-4}\) (relative \(3.4\cdot10^{-5}\)); these are tight by design of the constants (chosen for \(e\ge24\)) and exact. With the caps \(13/12\) and \(85/576\) valid for \(e\ge65\) the same two steps hold with much larger margins, but the proof above keeps the source's constants so that they are checked.

## Appendix B. Correspondence with the source

| Source (`squares/THEOREM.md`) | Here |
| --- | --- |
| §1, first paragraph | Lemmas 1.1–1.3 |
| §1, marks and halving | Lemma 1.4 |
| §1, contents, crossing products | Lemma 1.5 |
| §1, centre floor and step bound | Lemmas 1.6, 1.7 |
| §2, local group facts | (E2), (E3), Lemmas 2.1, 2.2 |
| §2, height comparison | Lemmas 3.1–3.6 |
| §2, finite pairings | Lemma 4.1, Propositions 4.2, 4.3, Corollary 4.4 |
| §2, the real term | Proposition 4.5, Corollary 4.6 |
| §2, spectral test and centre threshold | §5 |
| §2, short relations | §6 |
| §2, ranks zero, one and two; conclusion | §7 |

The differences between this derivation and the source, and the gaps filled, are listed in `REVIEW.md`.
