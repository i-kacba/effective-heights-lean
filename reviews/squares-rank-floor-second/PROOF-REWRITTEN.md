# Both axes have rank at least two: the proof, rewritten

Second referee's own derivation of the statements of `squares/sector23/PART2.md`, §§1–3 (rank floor on each axis; relation bounds; spectral margin on the opposite axis). Level of evidence: written proof, re-derived line by line by this referee; every numerical comparison is reduced to exact integer or rational arithmetic in `constants_exact.py` (this folder). Nothing here is Lean-verified.

Notation and conventions are those of the rewritten proof of the main theorem, [`../squares-theorem-second/PROOF-REWRITTEN.md`](../squares-theorem-second/PROOF-REWRITTEN.md), cited as **[MR]** with its lemma numbers. [MR] was refereed twice and is used here as a trusted list of inequalities; at each use I state the exact form proved there.

## 0. Statements, conventions, inputs

### 0.1 Setting

A board is a \(3\times3\) magic square of nine pairwise distinct integer squares, written \(m+iS+jD\), \(i,j\in\{-1,0,1\}\) ([MR] Lemma 1.1). The marks are \(P_i=(M_i,y_i)\in E_D(\mathbf Q)\), \(M_i=m+iS\), and \(Q_j=(N_j,y'_j)\in E_S(\mathbf Q)\), \(N_j=m+jD\), with \(E_N:y^2=x^3-N^2x\); \(\Lambda_D=\langle P_{-1},P_0,P_1\rangle\), \(\Lambda_S=\langle Q_{-1},Q_0,Q_1\rangle\). *Rank of an axis* means the rank of \(\Lambda_D\) (resp. \(\Lambda_S\)). A board is *primitive* if its nine roots are coprime; then (after reflecting the additive axes) \(D,S>0\), \(m=e^2\), \(L:=\log e\), \(H:=L+\tfrac12\log2\), and
\[
h_i=\widehat h(P_i),\quad k_j=\widehat h(Q_j),\quad G_D=(\langle P_i,P_{i'}\rangle),\quad G_S=(\langle Q_j,Q_{j'}\rangle),
\]
\[
g_i=\gcd(M_i,D),\quad g'_j=\gcd(N_j,S),\quad K_D=\tfrac12\log\frac{D}{\prod_ig_i},\quad K_S=\tfrac12\log\frac{S}{\prod_jg'_j}.
\]
**Normalisation.** \(\widehat h(P)=\tfrac12\lim_{\ell}4^{-\ell}h(x([2^\ell]P))\) (Silverman's), and \(\langle P,Q\rangle=\tfrac12(\widehat h(P+Q)-\widehat h(P)-\widehat h(Q))\), so \(\langle P,P\rangle=\widehat h(P)\) ([MR] §0.2). PARI's `ellheight` is twice this. Every determinant and eigenvalue bound below refers to this normalisation; in PARI's normalisation the determinant bound reads \(5L^2/12\) and the eigenvalue bound \(L/100\).

### 0.2 The statements proved

**Theorem A (rank floor).** Let the board be primitive, and on the \(D\)-axis choose distinct indices \(a,b,c\) with \(h_a\ge h_b\ge h_c\) (ties broken in any way). Then
\[
 h_ah_b-\langle P_a,P_b\rangle^2>\tfrac5{48}L^2 .
\]
The same holds on the \(S\)-axis. Consequently, for every board (primitive or not), both \(\Lambda_D\) and \(\Lambda_S\) have rank at least two, and with the main theorem the pair of ranks is \((2,3)\), \((3,2)\) or \((3,3)\).

**Theorem B (relation bounds).** Let the board be primitive and suppose \(\Lambda_D\) has rank two. Its relation module \(\{c\in\mathbf Z^3:\sum c_iP_i=O\}\) is \(\mathbf Zc\) with \(c\) primitive, and
\[
 5\ \le\ \|c\|_\infty\ <\ \frac{2H}{\sqrt3\,\max\bigl(K_D,f(\operatorname{sf}D)\bigr)}\ \le\ \frac{8H}{\sqrt3\log1201}\ <\ 0.652\,L+0.226 ,
\]
with \(f\) as in Lemma 3.2. If \(c\) has a zero entry, then \(\|c\|_\infty<2\sqrt{H/\log1201}\). The same holds on the \(S\)-axis. For a non-primitive board the relation module and the Gram matrices are those of its primitive reduction (Lemma 1.1), so the upper bounds hold with the primitive \(L\), hence also with the (larger) logarithm of the original centre root.

**Theorem C (spectral margin).** Let the board be primitive and suppose \(\Lambda_D\) has rank two. Then
\[
 K_S>0.23\,L,\qquad K_D<\frac{2H}{5\sqrt3},\qquad G_S-\frac L{200}I_3\ \text{is positive definite}.
\]
The same holds with the axes exchanged.

### 0.3 Inputs

From [MR] (proved there for every primitive board with \(D,S>0\); the \(S\)-axis versions follow by the transposition symmetry stated after [MR] (1.1)):

| | Statement used | Where proved |
|---|---|---|
| I1 | \(m>D+S\); \(\gcd(m,D,S)=1\); roots prime to 6; \(24\mid D,S\); reduction to primitive boards by \((x,y)\mapsto(x/k^2,y/k^3)\) | [MR] Lemmas 1.2, 1.3 |
| I2 | centre floor \(e\ge65\); step bound \(D,S\ge T(e)=2(e-1)\sqrt{2e-1}\) | [MR] Lemmas 1.6, 1.7 |
| I3 | \(\tfrac12\log(M_i/g_i)\le h_i<\tfrac12\log((M_i+D)/g_i)<H\) | [MR] Lemma 3.4 |
| I4 | \(\widehat h(R)\ge K_D\) for every \(R\in\Lambda_D\smallsetminus\{O\}\); in particular \(h_i\ge K_D\) | [MR] Lemma 3.5 |
| I5 | \(\sum_ih_i>2L+K_D\); \(h_i\ge\tfrac16(\log S-2K_S)\) | [MR] Lemma 3.6 |
| I6 | for \(i\ne i'\): \(|\langle P_i,P_{i'}\rangle|<\tfrac12K_S+\tfrac14\log\frac{2(2m+S)}{S}-\tfrac16\log2\le\tfrac12K_S+\tfrac14\log\frac{6m}{S}-\tfrac16\log2\) | [MR] Lemma 4.1, Cor. 4.4, Prop. 4.5, Cor. 4.6 (the first form is the middle inequality of Prop. 4.5 inserted in the proof of Cor. 4.6) |
| I7 | for \(e\ge65\): \(H/L<13/12\) and \(\beta(e)<85/576<19/125\), where \(\beta(e)L=\tfrac14\log(6e^2/T(e))-\tfrac16\log2\); so \(|\langle P_i,P_{i'}\rangle|<\tfrac12K_S+\beta(e)L\) | [MR] Lemma 5.3(1), (5.1)(iv) |
| I8 | duplication \(X\mapsto(X^2+1)^2/(4X(X^2-1))\), reduced output has odd numerator and even denominator; for a nonzero double \(R\): \(\widehat h(R)\ge\tfrac12h(X(R))\), \(R\) is not torsion, and the forms of all further duplications are already reduced | [MR] Lemmas 3.1, 3.2 |
| I9 | criterion \(b\sum_i(d_i+b)^{-1}<1\Rightarrow\) positive definite; its product form; the vertex bound | [MR] Lemma 5.2 |
| I10 | \(\Lambda_D\) torsion-free; in rank two the height form is positive definite, its minimum \(\mu\) is attained and the covolume satisfies \(\Delta\ge\tfrac34\mu^2\); the Gram determinant of \(P_i,P_j\) equals \(n_k^2\Delta\) (\(n\) the vector of \(2\times2\) minors) | [MR] Lemmas 7.1, 7.3, 7.4, Prop. 7.5 |
| I11 | parity of relations; no unit pair \((0,1,1)\); no group progression \((1,1,2)\) | [MR] Lemmas 6.1–6.3 |
| I12 | depth subgroups, formal-group additivity \(z(A+B)\equiv z(A)+z(B)\bmod p^{2r}\) on \(E^{(r)}\), \(z(-A)=-z(A)\); reduction at good primes | [MR] (E1)–(E3), Lemma 2.1 |

Re-derived here in full (they are in `squares/THEOREM.md` §§3 and 5, refereed twice, but not rewritten in [MR]): the class floor (Lemma 3.2), the cusp chart and the aligned coefficient tests (Lemmas 4.1, 4.2), the content lemma (4.3), the norm-five lemma (4.4), and \(K_S>0.23L\) (Lemma 5.1).

Also used: quadratic reciprocity for the Legendre symbol \((3/p)\).

No primitive-divisor theorem, no third-party paper, no computer search.

## 1. Reductions

**Lemma 1.1.** Let a board have root gcd \(k\), and let the primitive board be obtained by dividing the roots by \(k\) and reflecting the axes so that \(D,S>0\).
1. The isomorphism \(\phi:(x,y)\mapsto(x/k^2,y/k^3)\), \(E_D\to E_{D/k^2}\), maps the marks to the marks, preserves canonical heights and pairings, and maps \(\Lambda_D\) isomorphically onto the primitive \(\Lambda_D\). Hence ranks, relation modules and Gram matrices coincide.
2. Reflection \(S\mapsto-S\) exchanges \(P_{-1}\leftrightarrow P_1\): ranks unchanged, Gram matrix conjugated by a permutation, relation vectors reversed. Likewise \(D\mapsto-D\) for the \(S\)-axis.
3. Changing the sign of an ordinate replaces a mark by its negative: ranks unchanged, one coordinate of each relation and one row and column of the Gram matrix change sign; determinants of principal minors and eigenvalues are unchanged.

*Proof.* (1) [MR] Lemma 1.3 for the group isomorphism. Heights: \(|h(x/k^2)-h(x)|\le2\log k\) for rational \(x\), so the limits defining \(\widehat h\) agree, and pairings are differences of heights. (2), (3) are [MR] Lemma 1.2(3) and §0.1. \(\square\)

Only \(L\) depends on the scaling: for a non-primitive board with centre root \(ke\) the Gram matrices are those of the primitive board, whose centre root is \(e\). Theorem A's determinant bound is stated with the primitive \(e\) (with \(\log(ke)\) it can fail). The transposition \((D,S,P_i,Q_j)\leftrightarrow(S,D,Q_j,P_i)\) is a symmetry of the whole setting ([MR] §1); every statement proved for one axis holds for the other.

## 2. Theorem A

Assume the board primitive, \(D,S>0\).

**Step 1 (pairing cap).** For \(i\ne i'\),
\[
|\langle P_i,P_{i'}\rangle|<\tfrac12L+\tfrac1{12}\log54-\tfrac14\log\prod_jg'_j\ \le\ \tfrac12L+\tfrac1{12}\log54\ <\ \tfrac7{12}L .
\]
*Proof.* Insert \(K_S=\tfrac12\log S-\tfrac12\log\prod_jg'_j\) in the second form of I6: \(\tfrac14\log S-\tfrac14\log\prod g'_j+\tfrac14\log6+\tfrac14\log m-\tfrac14\log S-\tfrac16\log2\). The two \(\log S\) cancel, \(\tfrac14\log m=\tfrac12L\), and \(\tfrac14\log6-\tfrac16\log2=\tfrac1{12}\log(6^3/2^2)=\tfrac1{12}\log54\). Since \(\prod g'_j\ge1\) the middle bound follows, and \(\tfrac1{12}\log54<\tfrac1{12}L\) because \(e\ge65>54\) (I2). \(\square\)

**Step 2 (the two largest heights).** Put \(A=h_a\ge B=h_b\ge C=h_c\). Then \(AB>\tfrac49L^2\).

*Proof.* By I5 and \(K_D\ge0\), \(A+B+C>2L\), so \(A>\tfrac23L\). By I3, \(A<H\), and \(H<\tfrac43L\) because \(\tfrac12\log2<\tfrac13L\iff e^2>8\). Then \(B\ge\tfrac12(B+C)>\tfrac12(2L-A)>0\), so \(AB>\tfrac12A(2L-A)\). The function \(A\mapsto\tfrac12A(2L-A)\) is concave and takes the value \(\tfrac49L^2\) at both ends of \([\tfrac23L,\tfrac43L]\), which contains \(A\); so it is \(\ge\tfrac49L^2\) there. \(\square\)

**Step 3.** \(AB-\langle P_a,P_b\rangle^2>\tfrac49L^2-\tfrac{49}{144}L^2=\tfrac5{48}L^2\). \(\square\)

**Step 4 (rank).** The \(2\times2\) Gram matrix of \(P_a,P_b\) has positive diagonal and positive determinant, so it is positive definite. If \(xP_a+yP_b\) were a torsion point with \((x,y)\in\mathbf Z^2\smallsetminus\{0\}\), then \(0=\widehat h(xP_a+yP_b)=(x,y)\,G_{ab}\,(x,y)^{\mathsf T}>0\) by (E1), a contradiction. So \(P_a,P_b\) are independent modulo torsion and \(\operatorname{rank}\Lambda_D\ge2\). Torsion-freeness of \(\Lambda_D\) is not needed. By transposition \(\operatorname{rank}\Lambda_S\ge2\); by Lemma 1.1 this holds for every board. Each rank is at most 3 (three generators), and the main theorem says one of them is 3. Since \(\Lambda_D\subset E_D(\mathbf Q)\cong E_{\operatorname{sf}D}(\mathbf Q)\), both step classes \(\operatorname{sf}D\), \(\operatorname{sf}S\) have Mordell–Weil rank at least two. \(\blacksquare\)

*Remarks.* (i) The centre floor is used only in Step 1, and only as \(e>54\); Step 2 needs \(e\ge3\). A positive determinant alone (hence the rank conclusion) needs only \(\tfrac12L+\tfrac1{12}\log54<\tfrac23L\), i.e. \(e>\sqrt{54}\). (ii) Ties among the heights do not matter: Steps 2–3 use only \(A\ge B\ge C\). The pair of the two *smallest* heights does not satisfy any such bound. (iii) Sharpness. After Step 1 is relaxed to \(|\langle P_a,P_b\rangle|<\tfrac7{12}L\), Step 3 is sharp: data with \(h_i\to\tfrac23L\) and pairing \(\to\tfrac7{12}L\) meet every relaxed input and the determinant tends to \(\tfrac5{48}L^2\) (`envelope.py`). With the exact cap of Step 1 the same argument gives \(\bigl(\tfrac49-(\tfrac12+\tfrac{\log54}{12L})^2\bigr)L^2\), which is \(0.10847\ldots L^2\) at \(e=65\) and tends to \(\tfrac7{36}L^2\) (`constants_exact.py`, A6). So \(\tfrac5{48}=0.10417\) is close to the best these inputs give at the centre floor. Whether boards come near the envelope is irrelevant to the statement.

## 3. Lattice floors

Throughout \(n=\operatorname{sf}(D)>0\) is the squarefree part, \(D=nk^2\), and
\[
 b_n=4n\Bigl(\frac6{\gcd(6,n)}\Bigr)^2,\qquad f(n)=\tfrac14\log\bigl((b_n+1)^2+b_n^2\bigr).
\]

**Lemma 3.1 (common-depth floor).** Every \(R\in\Lambda_D\smallsetminus\{O\}\) has \(\widehat h(R)\ge K_D\). This is I4.

**Lemma 3.2 (class floor).** (1) Every nontorsion \(R\in E_n(\mathbf Q)\) has \(\widehat h(R)\ge f(n)/4\), and every nonzero \(R\in2E_n(\mathbf Q)\) has \(\widehat h(R)\ge f(n)\). (2) \(b_n\ge24\), with equality only for \(n=6\); hence \(f(n)\ge\tfrac14\log1201\). (3) Every \(R\in\Lambda_D\smallsetminus\{O\}\) has \(\widehat h(R)\ge\max(K_D,f(n))\ge\tfrac14\log1201\).

*Proof.* (1) Let \(R\) be nontorsion, \(X(R)=x/n=A/B\) in lowest terms, \(B>0\). From \(y^2=n^3A(A^2-B^2)/B^3\), \((yB^2)^2=n^3AB(A^2-B^2)\), so \(nAB(A^2-B^2)\) is the square of the rational \(yB^2/n\), hence of an integer \(J\). As \(n\) is squarefree and \(n\mid J^2\), \(n\mid J\); with \(J=nj\): \(AB(A^2-B^2)=nj^2\). Here \(j\ne0\) because \(R\) is not 2-torsion, and \(AB(A^2-B^2)>0\).

By I8 the reduced form of \(X(2R)=(A^2+B^2)^2/(4nj^2)\) is \(A_1/B_1\) with the common factor \(g^2\), \(g=2\) if \(A,B\) are both odd and \(g=1\) otherwise; so \(B_1=4n(j/g)^2\). If \(g=2\), \(8\mid A^2-B^2\) gives \(v_2(nj^2)\ge3\), so \(2\mid j\), and \(4\mid j\) when \(n\) is odd. If \(g=1\) and \(n\) is odd, one of \(A,B\) is even, so \(2\mid j\). If \(3\nmid n\): \(3\mid AB(A-B)(A+B)\) always, so \(3\mid j\). Hence \(j/g\) is an integer divisible by \(6/\gcd(6,n)\), and \(B_1\ge b_n\). Next \(A_1-B_1=(A^2-2AB-B^2)^2/g^2\ge0\) by [MR] (3.1), and \(A^2-2AB-B^2\ne0\) because \(1\pm\sqrt2\notin\mathbf Q\); so \(A_1\ge B_1+1\). Since \(2R\) is a nonzero double, the next duplication is already reduced (I8): \(X(4R)=A_2/B_2\) with \(A_2=(A_1^2+B_1^2)^2\ge((b_n+1)^2+b_n^2)^2\). As \(4R\) is a nonzero double, I8 gives \(16\,\widehat h(R)=\widehat h(4R)\ge\tfrac12\log A_2\ge4f(n)\). For a nonzero double \(R=2R'\), \(R'\) is nontorsion (I8: \(R\) is not torsion), so \(\widehat h(R)=4\widehat h(R')\ge f(n)\).

(2) With \(d=\gcd(6,n)\): \(b_n=144\,(n/d)/d\ge144/d\ge24\), with equality iff \(d=6\) and \(n/d=1\). The map \(b\mapsto(b+1)^2+b^2\) increases, and equals \(1201\) at \(b=24\).

(3) \(D=nk^2\); \((x,y)\mapsto(x/k^2,y/k^3)\) is an isomorphism \(E_D\to E_n\) preserving \(\widehat h\) (Lemma 1.1) and doubles. \(\Lambda_D\subset2E_D(\mathbf Q)\) ([MR] Lemma 1.4). Combine (1), (2) and Lemma 3.1. \(\square\)

**Lemma 3.3 (relation from the covolume).** If \(\Lambda_D\) has rank two, its relation module is \(\mathbf Zc\) with \(c\) primitive, and with \(\mu=\min\{\widehat h(R):R\in\Lambda_D\smallsetminus\{O\}\}\),
\[
 \|c\|_\infty\le\frac{2\max_ih_i}{\sqrt3\,\mu}.
\]
*Proof.* \(\Lambda_D\) is finitely generated and torsion-free (I10), so free of rank two; take a basis \(v_1,v_2\) and write \(P_k=a_kv_1+b_kv_2\). A vector \(c\in\mathbf Z^3\) is a relation iff \(\sum c_ka_k=\sum c_kb_k=0\). The columns \((a_k),(b_k)\) are independent (the \(P_k\) generate a group of rank two), so the relations form a rank-one subgroup of \(\mathbf Z^3\); it is saturated because \(\mathbf Z^3/\{\text{relations}\}\cong\Lambda_D\) is torsion-free, hence equals \(\mathbf Zc\) with \(c\) primitive. The cross product \(n\) of the two columns is a nonzero relation, so \(n=tc\) with \(t\in\mathbf Z\smallsetminus\{0\}\) and \(|c_k|\le|n_k|\). By I10, \(n_k^2\Delta=h_ih_j-\langle P_i,P_j\rangle^2\le h_ih_j\le(\max h)^2\) for \(\{i,j,k\}=\{-1,0,1\}\), and \(\Delta\ge\tfrac34\mu^2>0\). \(\square\)

## 4. Theorem B

### 4.1 Local tools

**Lemma 4.1 (cusp chart).** Let \(p\mid D\), \(d=v_p(D)\ge1\), \(a=-D^2\). Let \(G_0\subset E_D(\mathbf Q_p)\) consist of \(O\) and the points with \(y\ne0\) for which \(t=x/y\) and \(w=1/y\) lie in \(\mathbf Z_p\). Then \(G_0\) is a subgroup; \(t(O)=0\), \(t(-P)=-t(P)\), and for \(P,Q\in G_0\)
\[
 t(P+Q)\equiv t(P)+t(Q)\pmod{p^{2d}}\ (p\text{ odd}),\qquad \pmod{2^{2d+1}}\ (p=2).
\]
A point of \(G_0\smallsetminus\{O\}\) has \(v(t)>0\) iff it lies in \(E^1\); then \(v(t)\) is its depth, since \(t=-z\). Every point with \(x\in\mathbf Z_p\) and \(y\in\mathbf Z_p^\times\) lies in \(G_0\).

*Proof.* Dividing \(y^2=x^3+ax\) by \(y^3\) gives the affine curve \(w=t^3+atw^2\) in the coordinates \((t,w)=(x/y,1/y)\), with \(O\) at \((0,0)\); lines correspond to lines. For \(t\in\mathbf Z_p\) the map \(w\mapsto t^3+atw^2\) is a contraction of \(\mathbf Z_p\) (its increments carry the factor \(at(w+w')\), of valuation \(\ge2d\)), so the integral \(w\) on the curve over a given integral \(t\) is unique. For two points of \(G_0\), subtracting their equations gives
\[
 (w_2-w_1)\bigl(1-at_1(w_1+w_2)\bigr)=(t_2-t_1)\bigl(t_1^2+t_1t_2+t_2^2+aw_2^2\bigr),
\]
so the slope \(\lambda=(w_2-w_1)/(t_2-t_1)\) is integral (the bracket on the left is a unit); for a tangent, \(dw/dt=(3t^2+aw^2)/(1-2atw)\) is integral. With \(\kappa=w_1-\lambda t_1\in\mathbf Z_p\), the line \(w=\lambda t+\kappa\) meets the curve where \((1+a\lambda^2)t^3+2a\lambda\kappa t^2+(a\kappa^2-\lambda)t-\kappa=0\); the leading coefficient is a unit, so the third root \(t_3=-t_1-t_2-2a\lambda\kappa/(1+a\lambda^2)\) and \(w_3=\lambda t_3+\kappa\) are integral. The three points sum to \(O\) and negation is \((t,w)\mapsto(-t,-w)\); so \(P+Q=(-t_3,-w_3)\in G_0\) and \(t(P+Q)=t_1+t_2+2a\lambda\kappa/(1+a\lambda^2)\), where the last term has valuation \(\ge2d\) (\(\ge2d+1\) at 2). If \(v(t)>0\), then \(v(w)\ge\min(3v(t),\,2d+v(t)+2v(w))>0\), so \(v(y)<0\) and \(v(x)<0\); conversely a point of \(E^1\) of depth \(r\) has \(v(t)=r\), \(v(w)=3r\) ([MR] (E2)). The last claim is clear. \(\square\)

**Lemma 4.2 (aligned coefficient tests).** Let \(p\mid S\), \(s=v_p(S)\ge1\), with \(y_0=y(P_0)\) a \(p\)-adic unit; if \(p=2\) assume \(s\ge2\). Choose signs \(\varepsilon_{\pm1}\) with \(\varepsilon_iy_i\equiv y_0\) modulo \(p\) (odd \(p\)) or modulo 4 (\(p=2\)), and let \(c\) be a relation written in these aligned marks. Put \(C=c_{-1}+c_0+c_1\), \(\Delta=c_1-c_{-1}\). Then
- if \(C=0\): \(p^s\mid\Delta\) for odd \(p\), \(2^{s-2}\mid\Delta\) for \(p=2\);
- if \(C\ne0\) and \(p\mid D\): \(p^s\mid C\) for odd \(p\), \(2^{s-1}\mid C\) for \(p=2\).

*Proof.* Alignment is possible: \(y_i^2-y_0^2=iS\,(M_i^2+M_im+m^2-D^2)\equiv0\bmod p^s\), and \(y_0\) is a unit (at 2, \(y_i,y_0\) are odd). Then \(v(y_i+y_0)=0\) for odd \(p\) (it is \(\equiv2y_0\)) and \(=1\) for \(p=2\), and \(v(y_i-y_0)=v(y_i^2-y_0^2)-v(y_i+y_0)\ge s\), resp. \(\ge s-1\). Let \(T_i=P_i-P_0\) (\(i=\pm1\)). The chord through \(P_i\) and \(-P_0=(m,-y_0)\) has slope \(\ell_i=(y_i+y_0)/(iS)\) of valuation \(-r_0\), \(r_0=s\) (odd \(p\)) or \(s-1\) (\(p=2\)), \(r_0\ge1\). Then \(x(T_i)=\ell_i^2-M_i-m\) has valuation \(-2r_0\), and \(-y(T_i)=\ell_i(x(T_i)-M_i)+y_i\), so
\[
 z(T_i)=\frac{x(T_i)}{\ell_i(x(T_i)-M_i)+y_i}=\ell_i^{-1}\,\frac{1-(M_i+m)\ell_i^{-2}}{1-(2M_i+m)\ell_i^{-2}+y_i\ell_i^{-3}}\equiv\ell_i^{-1}\pmod{p^{3r_0}} .
\]
Also \(\ell_i^{-1}-\frac{iS}{2y_0}=\frac{iS(y_0-y_i)}{2y_0(y_i+y_0)}\) has valuation \(\ge2s\) (odd \(p\)), \(\ge2s-3\) (\(p=2\)). So \(z(T_i)\equiv iS/(2y_0)\) modulo \(p^{2s}\), resp. \(2^{2s-3}\). The relation gives \([C]P_0=-W\), \(W=[c_{-1}]T_{-1}+[c_1]T_1\in E^{(r_0)}\), and by I12, \(z(W)\equiv c_{-1}z(T_{-1})+c_1z(T_1)\equiv\Delta S/(2y_0)\) modulo \(p^{2s}\) (odd), \(2^{2s-3}\) (\(p=2\)).

If \(C=0\), \(W=O\), so \(v(\Delta)+s\ge2s\), resp. \(v(\Delta)+s-1\ge2s-3\).

If \(C\ne0\) and \(p\mid D\): \(P_0\in G_0\) with \(t(P_0)=m/y_0\) a unit (Lemma 4.1). For \(Q\in G_0\) with \(t(Q)\) a unit and \(p\nmid k\), \(t([k]Q)\equiv kt(Q)\) is a unit, so \([k]Q\notin E^1\); and \(t([p]Q)\equiv pt(Q)\bmod p^2\) (also at 2, as \(2d+1\ge2\)), so \([p]Q\) has depth exactly 1. On \(E^1\) the series \([p](z)\) is odd (it commutes with \(z\mapsto-z\), [MR] Lemma 2.1(1)) with integral coefficients and linear term \(pz\), so at depth \(r\ge1\) it raises the depth by exactly one (\(r+1<3r\)); a unit multiple keeps the depth. Writing \(C=p^\alpha k\), \(p\nmid k\), the depth of \([C]P_0\) is \(\alpha\) (and \([C]P_0\notin E^1\) if \(\alpha=0\)). Since \(P_0\) is not torsion, \(W\ne O\), and \(W\) has depth \(\ge r_0\). Hence \(\alpha\ge r_0\). \(\square\)

**Lemma 4.3 (contents and \(\chi_{12}\)).** Let \(\chi_{12}\) be the character modulo 12 with \(\chi_{12}(\pm1)=1\), \(\chi_{12}(\pm5)=-1\), and let \(d_i>0\) be the gcd of the three roots of the \(D\)-line through \(M_i\) (so \(d_i^2=g_i\)). Then \(\chi_{12}(y_i)=\chi_{12}(d_i)\) for each \(i\). If some relation has \(|c_i|\in\{1,3\}\), then \(\chi_{12}(d_i)=1\) (and \(d_i=1\) if \(|c_i|=1\)).

*Proof.* Write the roots of the line as \(d_i(a',b',c')\) with \(\gcd(a',b',c')=1\); \(y_i=\pm d_i^3a'b'c'\) and \(\chi_{12}\) is even. Since \(a'^2+c'^2=2b'^2\) with \(a',c'\) odd, \(X=(c'+a')/2\), \(Y=(c'-a')/2\) are integers of opposite parity with \(X^2+Y^2=b'^2\), and a common prime of \(X,Y\) would divide \(a',b',c'\). So \(b'=r^2+s^2\), \(\{|X|,|Y|\}=\{|r^2-s^2|,2rs\}\) with \(r,s\) coprime of opposite parity, and \(a'b'c'=\pm(X^2-Y^2)b'=\pm(r^4-6r^2s^2+s^4)(r^2+s^2)\). Both factors are \(1\bmod4\); modulo 3 both are \(2\) if \(3\nmid rs\) and both are \(1\) otherwise; so the product is \(\pm(1\bmod12)\) and \(\chi_{12}(y_i)=\chi_{12}(d_i)^3=\chi_{12}(d_i)\).

Let \(p\mid d_i\). Then \(p\ge5\) (roots prime to 6), \(p\mid g_i\mid D\) and \(p\mid M_i\), so \(p\nmid S\) (primitivity), and the other two middles \(M_i\pm S,M_i\pm2S\) are units at \(p\). Let \(U=D/d_i^2\) and \(\phi:E_D\to E_U\), \((x,y)\mapsto(x/d_i^2,y/d_i^3)\). Then \(\phi(P_i)=(b'^2,\pm a'b'c')\) with \(\gcd(b'^2,U)=1\) (a common prime would divide \(a',c'\)), while the other two marks go to points with \(v_p(x)=-2v_p(d_i)<0\), i.e. into \(E^1\). If \(p\mid U\): \(b'\) and \(a'^2=b'^2-U\) are units, so \(\phi(P_i)\in G_0\) with unit \(t\) (Lemma 4.1 on \(E_U\)); reducing the relation through the homomorphism \(t\bmod p:G_0\to\mathbf F_p\), which kills \(E^1\), gives \(p\mid c_i\), impossible for \(|c_i|\in\{1,3\}\), \(p\ge5\). So \(p\nmid U\), \(E_U\) has good reduction at \(p\), and reduction is a homomorphism with kernel \(E^1\) (I12, (E3)); the relation gives \(c_i\widetilde{\phi P_i}=O\) with \(\widetilde{\phi P_i}\ne O\). This is impossible for \(|c_i|=1\). For \(|c_i|=3\) the reduced point has order 3, so it is not 2-torsion and \(x(2Q)=x(Q)\): \((x^2+U^2)^2=4x(x^3-U^2x)\), i.e. \(3x^4-6U^2x^2-U^4=0\), i.e. \((U^2+3x^2)^2=12x^4\) in \(\mathbf F_p\), with \(x\ne0\) (else \(U\equiv0\)). So 3 is a nonzero square mod \(p\), and \((3/p)=(p/3)(-1)^{(p-1)/2}=\chi_{12}(p)\) gives \(\chi_{12}(p)=1\). \(\square\)

### 4.2 The norm-five lemma

**Lemma 4.4.** Every nonzero primitive relation \(c\) on one axis of a primitive board has \(\|c\|_\infty\ge5\).

*Proof.* Let \(a\) be \(c\) written in the marks aligned at 3 and \(b\) the same relation in the marks aligned at 2 (Lemma 4.2 applies at \(p=3\): \(3\mid D,S\), \(3\nmid m\) so \(y_0\) is a unit; and at \(p=2\): \(s=v_2(S)\ge3\)). With \(P_0\) unchanged, the two alignments differ in the sign of mark \(i\) by \(\chi_3(y_iy_0)\chi_4(y_iy_0)=\chi_{12}(y_i)\chi_{12}(y_0)\), so \(b_i=\chi_{12}(y_i)\chi_{12}(y_0)\,a_i\). The tests read:

* (T3) \(3\mid\Sigma a\); if \(\Sigma a=0\), \(3\mid a_1-a_{-1}\);
* (T2) if \(\Sigma b\ne0\), \(4\mid\Sigma b\);
* (S) if \(|c_i|,|c_j|\in\{1,3\}\) (\(i\ne j\)), then \(a_ia_j\) and \(b_ib_j\) have the same sign (Lemma 4.3: \(\chi_{12}(y_i)=\chi_{12}(y_j)=1\)).

By parity (I11) a primitive relation has exactly two odd entries. Suppose \(\|c\|_\infty\le4\): the odd magnitudes are \(\{1,1\},\{1,3\},\{3,3\}\) and the even one is \(0,2,4\). Signs below are up to a common sign.
* \((0,1,1)\), \((1,1,2)\): excluded by I11.
* \((3,3,0)\): not primitive. \((3,3,2)\), \((3,3,4)\), \((1,3,0)\): no signed sum is divisible by 3 (the sums are \(\pm8,\pm4,\pm2\); \(\pm10,\pm4,\pm2\); \(\pm4,\pm2\)), contradicting (T3).
* \((1,1,4)\): the signed sums are \(\pm6,\pm4,\pm2\); (T3) forces \(\pm6\), so the two 1's have the same sign in \(a\); (T2) forces \(\pm4\), so they have opposite signs in \(b\); contradicting (S).
* \((1,2,3)\): the sums divisible by 3 are \(0\) and \(\pm6\). If \(\Sigma a=0\) the entries are \(1,2,-3\) up to sign, whose pairwise differences \(1,4,5\) are prime to 3, so (T3) fails for every placement. So \(\Sigma a=\pm6\), the 1 and the 3 agree in sign in \(a\), hence in \(b\) by (S), and \(\Sigma b=\pm4\pm2\in\{\pm2,\pm6\}\), contradicting (T2).
* \((1,3,4)\): the sums divisible by 3 are \(0\) (entries \(1,3,-4\), differences \(2,5,7\), excluded as before) and \(\pm6\) (entries \(1,-3,-4\)): the 1 and the 3 have opposite signs in \(a\). In \(b\), \(4\mid\Sigma b\) or \(\Sigma b=0\) leaves \(\pm8\) or \(0\), i.e. \(1,3\) of the same sign. Contradiction with (S). \(\square\)

(`rows_norm5.py` enumerates all primitive rows with exactly these rules: none of sup-norm at most 4 survives; at sup-norm 5, 42 rows in 7 magnitude shapes survive, so the lemma cannot be pushed to 6 by these tests alone.)

### 4.3 Proof of Theorem B

Assume \(\Lambda_D\) has rank two. By Lemma 3.3 the relations are \(\mathbf Zc\) with \(c\) primitive and \(\|c\|_\infty\le2\max_ih_i/(\sqrt3\mu)\). By I3, \(\max h_i<H\); by Lemma 3.2(3), \(\mu\ge\max(K_D,f(n))\ge\tfrac14\log1201\). Hence
\[
\|c\|_\infty<\frac{2H}{\sqrt3\max(K_D,f(n))}\le\frac{8H}{\sqrt3\log1201}=\frac{8}{\sqrt3\log1201}L+\frac{4\log2}{\sqrt3\log1201}<0.652L+0.226,
\]
the last step by \(8/(\sqrt3\log1201)<0.652\) and \(4\log2/(\sqrt3\log1201)<0.226\), both checked with rational enclosures of \(\log2\), \(\log1201\) and \(\sqrt3\) (`constants_exact.py`, B3, B4; the numerical values are \(0.651369\ldots\) and \(0.225747\ldots\)). Lemma 4.4 gives \(\|c\|_\infty\ge5\).

*Two-support.* If, say, \(c_k=0\), the relation reads \(\alpha P_i=\beta P_j\) after sign changes, with \(\alpha,\beta>0\) coprime (primitivity). Choose \(u,v\) with \(u\alpha+v\beta=1\) and \(R=uP_j+vP_i\in\Lambda_D\). Then \(\beta R=u\alpha P_i+v\beta P_i=P_i\) and \(\alpha R=P_j\), so \(R\ne O\), \(h_i=\beta^2\widehat h(R)\), \(h_j=\alpha^2\widehat h(R)\), and with \(q=\max(\alpha,\beta)=\|c\|_\infty\): \(q^2\widehat h(R)=\max(h_i,h_j)<H\). With \(\widehat h(R)\ge\max(K_D,f(n))\ge\tfrac14\log1201\): \(q<2\sqrt{H/\log1201}\). \(\blacksquare\)

*Remarks.* (i) Theorem B uses no centre floor. (ii) Together, \(5\le\|c\|_\infty<8H/(\sqrt3\log1201)\) forces \(L>\tfrac{5\sqrt3}{8}\log1201-\tfrac12\log2=7.3296\ldots\), i.e. **an axis of rank two needs \(e\ge1525\)**; and a two-support relation has \(5\le q<2\sqrt{H/\log1201}\), which forces \(L>\tfrac{25}4\log1201-\tfrac12\log2=43.97\ldots\), i.e. \(e>1.2\cdot10^{19}\) (`constants_exact.py`, B5, B7; not claimed in the source). (iii) The two-support bound is the smaller of the two whenever \(H>\tfrac3{16}\log1201\), i.e. always. (iv) Only the class floor \(f(n)\) and the common-depth floor \(K_D\) are used; the Voutier–Yabuta floor mentioned in the source is not needed.

## 5. Theorem C

Assume the board primitive, \(e\ge65\), and \(t:=(\log2)/L\in(0,\tfrac16)\) (as \(2^6<65\)).

**Lemma 5.1 (opposite depth).** If \(G_D\) is not positive definite (in particular if \(\operatorname{rank}\Lambda_D\le2\)), then \(K_S>0.23L\).

*Proof.* Suppose \(K_S\le0.23L\). *Step bound.* \(\log S\ge\log T(e)=\tfrac32L+\tfrac12\log\varphi(e)\) with \(\varphi(e)=4(2-\tfrac1e)(1-\tfrac1e)^2\) increasing, and \(\varphi(65)^{50}>2^{147}\), so \(\log S\ge\tfrac32L+\tfrac{147}{100}\log2\). *Pair cap.* In the first form of I6, \(2(2m+S)/S=4m/S+2\) decreases in \(S\), so it is at most \(4m/T+2=(m/T)(4+2T/m)\) with \(T=T(e)\); and \(2T/m<4\sqrt{2/e}\le4\sqrt{2/65}<\tfrac34\). Hence
\[
\frac{|\langle P_i,P_{i'}\rangle|}{L}<\frac{K_S}{2L}+\frac{\tfrac14\log\frac{19}4+\tfrac14\log m-\tfrac14\log T-\tfrac16\log2}{L}\le\frac{23}{200}+\frac18+\Bigl(\tfrac14\log_2\tfrac{19}4-\tfrac{147}{400}-\tfrac16\Bigr)t<\frac6{25}+\frac{17}{600}t=:b,
\]
using \(\log_2(19/4)<9/4\) (\(19^4<2^{17}\)) and \(\tfrac9{16}-\tfrac{147}{400}-\tfrac16=\tfrac{17}{600}\). *Diagonals.* By I5, \(h_i/L\ge\tfrac16(\tfrac32+\tfrac{147}{100}t-\tfrac{46}{100})=\tfrac{13}{75}+\tfrac{49}{200}t=:u\); by I3, \(h_i/L<1+\tfrac t2=:H_t\); by I5, \(\sum h_i/L>2\). *Vertex.* \(u<2-u-H_t<H_t\) at \(t=0\) and \(t=\tfrac16\), hence on \([0,\tfrac16]\) (affine). By I9 the reciprocal sum of \(G_D/L\) is at most its value at the vertex \((u,2-u-H_t,H_t)\), and the criterion there is \(P(t):=u(2-u-H_t)H_t-2b^2(1+b)>0\). In \(s=6t\in[0,1]\), \(P\) is a cubic with Bernstein coefficients \(\tfrac{62}{140625},\tfrac{130487}{20250000},\tfrac{10760929}{972000000},\tfrac{324247609}{23328000000}\), all positive (`constants_exact.py`, C9, recomputed by exact interpolation). So \(G_D\) is positive definite, a contradiction. \(\square\)

**Proof of Theorem C.** Let \(\Lambda_D\) have rank two.

*Step 1.* \(K_S>0.23L\) by Lemma 5.1 (rank two means a nonzero relation \(c\), and \(c^{\mathsf T}G_Dc=\widehat h(O)=0\)).

*Step 2.* \(K_D<2H/(5\sqrt3)\): if \(K_D=0\) this is clear; otherwise Theorem B gives \(5\le\|c\|_\infty<2H/(\sqrt3K_D)\).

*Step 3.* Normalise by \(L\). On the \(S\)-axis, I3, I4, I5 (transposed) and Step 1 give \(\tfrac{23}{100}<K_S/L\le k_j/L<H/L<\tfrac{13}{12}\) and \(\sum_jk_j/L>2+K_S/L>2+\tfrac{23}{100}\). I7 (transposed; it uses \(D\ge T(e)\)) and Step 2 give, for \(j\ne j'\),
\[
\frac{|\langle Q_j,Q_{j'}\rangle|}{L}<\beta(e)+\frac{K_D}{2L}<\frac{19}{125}+\frac{H}{5\sqrt3L}<\frac{19}{125}+\frac{13}{60\sqrt3}<\frac{19}{125}+\frac{63}{500}=\frac{139}{500}=:b,
\]
using \(6500^2<3\cdot3780^2\). Let \(d_j=k_j/L-\tfrac1{200}\), the diagonal of \(G_S/L-\tfrac1{200}I\), whose off-diagonal entries are those of \(G_S/L\). Then \(u'<d_j<H'\) and \(\sum d_j>T'\) with \(u'=\tfrac{23}{100}-\tfrac1{200}\), \(H'=\tfrac{13}{12}-\tfrac1{200}\), \(T'=\tfrac{223}{100}-\tfrac3{200}\); \(T'-u'-H'=\tfrac{11}{12}-\tfrac1{200}\) lies strictly between \(u'\) and \(H'\). By I9 the reciprocal sum is at most its value at the vertex \((u',v',w')=(\tfrac{23}{100},\tfrac{11}{12},\tfrac{13}{12})-\tfrac1{200}(1,1,1)\), and there
\[
u'v'w'-b^2(u'+v'+w'+2b)=\frac{7039161}{10^9}>0 .
\]
So \(G_S/L-\tfrac1{200}I\) is positive definite, i.e. \(\lambda_{\min}(G_S)>L/200\). \(\blacksquare\)

*Remarks.* (i) Uses of \(e\ge65\): \(t<\tfrac16\), \(\varphi(e)\ge\varphi(65)\), \(4\sqrt{2/e}<\tfrac34\) (Lemma 5.1); \(H/L<\tfrac{13}{12}\) and \(\beta(e)<\tfrac{19}{125}\) (Step 3). (ii) The margin \(\tfrac1{200}\) is not the best these inputs give: the same vertex certificate stays positive for the shift \(\tfrac{109}{10000}\) and turns negative at \(0.01094\) (`constants_exact.py`, D9), and a floating-point search over the scalar envelope finds matrices with least eigenvalue \(0.01094\,L\) at that vertex (`envelope.py`, diagnostic). So about \(L/92\) is the limit of this envelope, and the reciprocal test is essentially sharp there. (iii) Steps 1–3 use rank two on \(D\) only through Lemma 5.1 (singularity) and Theorem B (the relation \(c\)).

## 6. Gaps I had to fill

Each item: what the source (PART2 §§1–3, with THEOREM §§3, 5) leaves implicit; size; where it is filled.

1. *Where the centre floor enters Theorem A* (one line). PART2 writes "\(6\log2<L\)" without saying that it is \(e>64\), i.e. the centre floor; the step actually needs only \(e>54\). (Step 1.)
2. *Ties and the meaning of "largest height"* (one line). Any tie-breaking works; the argument uses only \(A\ge B\ge C\). (Step 2.)
3. *From a positive determinant to rank two* (two lines). PART2 says "in particular rank one is impossible"; the step is: a positive definite \(2\times2\) Gram matrix makes the two marks independent modulo torsion; torsion-freeness is not needed. (Step 4.)
4. *Non-primitive boards* (two lines). PART2 states invariance of rank only. Heights, pairings and relations are also invariant; \(L\) must be the primitive one in Theorems A and C, while Theorem B's upper bounds survive with the original \(L\). (Lemma 1.1.)
5. *Strictness.* PART2 lists the pairing bound with "\(\le\)"; it is strict in [MR]. Not needed: Step 2 is strict anyway.
6. *Covolume comparison* (three lines). PART2 cites "the covolume comparison" for \(\|c\|_\infty\le2\max h_i/(\sqrt3\mu)\); the identification of the primitive generator with the minor vector divided by its content, and \(|c_k|\le|n_k|\), are written out. (Lemma 3.3.)
7. *Class floor* (four lines). THEOREM §3 proves "\(4\widehat h(R)\ge f(n)\)" for nontorsion \(R\) and asserts the floor for doubles; I add: \(AB(A^2-B^2)=nj^2>0\) with \(j\ne0\); \(g\mid j\) in the case \(g=2\); strictness \(A_1\ge B_1+1\) from \(1\pm\sqrt2\notin\mathbf Q\); the half point of a nonzero double is nontorsion; transfer from \(E_D\) to \(E_n\). (Lemma 3.2.)
8. *The two decimal constants of (1)* (exact certificate). PART2 states \(8H/(\sqrt3\log1201)<0.652L+0.226\) without a certificate. Margins: \(0.00063\) on the slope and \(0.00025\) on the constant (both about \(0.1\%\) relative); both verified with rational enclosures. (Theorem B.)
9. *Two-support Bézout step* (two lines). Written out, with \(R\ne O\) and \(q=\|c\|_\infty\). (§4.3.)
10. *Cusp chart* (one paragraph). THEOREM §3 derives integrality of the slope from a power series; I replaced it by the identity \((w_2-w_1)(1-at_1(w_1+w_2))=(t_2-t_1)(t_1^2+t_1t_2+t_2^2+aw_2^2)\), which needs no series. (Lemma 4.1.)
11. *Depth of \([C]P_0\)* (two lines). That \([p]\) raises depth by exactly one needs the series \([p](z)\) to be odd (no \(z^2\) term), which follows from \([p]\circ[-1]=[-1]\circ[p]\). (Lemma 4.2.)
12. *Content lemma: the case \(p\mid U\)* (three lines). THEOREM §3 says "a nonzero point on the cusp would have order \(p\)"; for a possibly non-minimal \(E_U\) I derive it from the cusp chart (the map \(t\bmod p\) is a homomorphism on \(G_0\) killing \(E^1\)). (Lemma 4.3.)
13. *The sign link between alignments at 3 and 2* (one line): \(b_i=\chi_{12}(y_i)\chi_{12}(y_0)a_i\) with \(P_0\) fixed. (Lemma 4.4.)
14. *\(K_S>0.23L\) needs only a non-positive-definite \(G_D\)*, and "rank two" supplies it through \(c^{\mathsf T}G_Dc=0\) (one line). (Lemma 5.1, Theorem C Step 1.)
15. *\(K_D<2H/(5\sqrt3)\) when \(K_D=0\)* (trivial case). (Theorem C Step 2.)
16. *Subtracting \(1/200\)* (two lines). The criterion is applied to \(G_S/L-\tfrac1{200}I\), whose diagonal box, trace and vertex are written out; \(u'<T'-u'-H'<H'\) is checked. (Theorem C Step 3.)

None needed a new idea. No step failed.

## Appendix. Numerical statements

| Statement | Used in | Check |
|---|---|---|
| \(6^3/2^2=54<65\); source route \(6^3<2^8\), \(2^6<65\) | Thm A Step 1 | `constants_exact.py` A1, A2 |
| \(8<e^2\) for \(e\ge3\); \(\tfrac12A(2L-A)=\tfrac49L^2\) at \(A=\tfrac23L,\tfrac43L\); \(\tfrac49-\tfrac{49}{144}=\tfrac5{48}\) | Thm A Steps 2–3 | A3–A5 |
| \(b_n=144(n/d)/d\ge24\); \(25^2+24^2=1201\) | Lemma 3.2 | B1 (also all squarefree \(n\le20000\)), B2 |
| \(8/(\sqrt3\log1201)<0.652\); \(4\log2/(\sqrt3\log1201)<0.226\) | Thm B | B3, B4 (rational enclosures) |
| \(e\ge1525\) for a rank-two axis; \(e>1.2\cdot10^{19}\) for a two-support relation | remarks | B5, B7 |
| envelope value \(0.10847\ldots\) at \(e=65\); positive determinant for \(e>\sqrt{54}\); certificate up to shift \(109/10000\) | remarks | A6, A7, D9 |
| \(2^6<65\); \(\varphi(65)=2113536/274625\), \(\varphi(65)^{50}>2^{147}\); \(512<585\); \(19^4<2^{17}\); \(\tfrac9{16}-\tfrac{147}{400}-\tfrac16=\tfrac{17}{600}\); vertex inequalities; Bernstein coefficients | Lemma 5.1 | C1–C11 |
| \(6500^2<3\cdot3780^2\); \(85\cdot125<19\cdot576\); \(\tfrac{19}{125}+\tfrac{63}{500}=\tfrac{139}{500}\); vertex; \(7039161/10^9\) | Thm C Step 3 | D1–D8 |
