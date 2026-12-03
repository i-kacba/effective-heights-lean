# Depth, part 4: the value curve of a word, an explicit size estimate, and the size model

**Outcome.** Three results, of different strength, and one case left open.

1. **Proved for every board word** (Theorem 1). The triples \((m:D:S)\) that carry a relation of magnitudes \(c\) for some signs form a reduced plane curve \(\Gamma_c\), the *value curve*, of degree \(n=2W-2-z\), even in \(D\), whose intersections with the three sides \(S=0\), \(D=0\), \(m=0\) are the ones computed in Part 3 on 16 words: division polynomials on \(S=0\), a quartic (or its cubic factor) on \(D=0\), Gaussian torsion on \(m=0\), with the multiplicities stated there. The six vertices have ordinary multiplicities \(2(c_i^2-1)\) and \(2-z\). Proposition 1.2 of Part 3 therefore holds for every board word. **Not proved: that \(\Gamma_c\) is irreducible.** It is computed on 17 words.
2. **Proved for every word whose curve is irreducible, with an explicit constant** (Theorem 2). For every primitive integral point of \(\Gamma_c\) in the board chart, square cells or not,
\[
 \Big|\log\frac{M_i}{g_i}-\Big(1-\frac{2(c_i^2-1)}{n}\Big)2L\Big|\le E_c(L),\qquad\Big|\log\frac{J_j}{g'_j}-\Big(1-\frac{2-z}{n}\Big)2L\Big|\le E_c(L),
\]
with \(E_c(L)=5\sqrt{2n\eta_cL}+26n\eta_c\), \(\eta_c=4n\log2+2\log(n+1)+\log\|F_c\|_1\). This is Habegger's explicit comparison of heights applied six times. It fixes the three mark heights and the six contents. It does **not** fix the sizes of \(D\) and \(S\) or the phase masses: those keep the freedom listed in §2.4.
3. **The size model** (Theorem 3). (a) For **every** board word the candidate point of Part 3 satisfies every row of the model, linear and lattice; the lattice rows are intersection inequalities on an abelian surface, and the candidate height form is an intersection form. This is a theorem about the model: for no board word is any combination of its inequalities infeasible. (b) On an irreducible curve, for \(\log e\ge L_0(c)=5000\,n\,\eta_c/\sigma_c^2\) the rows that involve only mark heights and contents hold, with a margin, at every primitive integral point of the chart; they cannot separate boards from other points of the value curve. \(L_0=4.1\cdot10^9\) for \((2,3,5)\) and \(3.9\cdot10^9\) for \((2,5,3)\). (c) **No word violates a row at its candidate point, so no word is excluded.** For the 188 words that attain the floor \(\widehat h\ge K_D\), the floor is an exact inequality for every point, error term or not; they fall on the feasible side.
4. **Proposition 1.4 of Part 2, even multiples: not closed.** §4 says what blocks it.

The statement asked for, "for \(e>e_0(c)\) no combination of the size inequalities is violated on \(\Gamma_c\)", is proved in the form (a) for every word and in the form (b) for the rows named there on irreducible curves. It is **not** proved for rows that involve the size of \(S\) or the phase masses of an actual point, and nothing here is a statement about the square-cell lift.

Labels as before. Everything in this part is **unrefereed**. Part 3 is refereed, and its five defects are corrected in its text; the consequences are taken into account here: the object is the board chart of a value curve, the component statement is proved where it can be and otherwise restricted to computed words, and real corrections are carried. [Review of Part 3](../../reviews/squares-depth/REVIEW-PART3.md)

## 0. Setting

A **board word** is \(c=(c_-,c_0,c_+)\in\mathbf Z^3\) with all \(c_i\ne0\), \(\gcd=1\), even sum, and magnitudes different from \((1,2,1)\). (A relation on an axis of a board has even sum: refereed, from the phase of 2. The word \((1,2,1)\) is the excluded progression word.) Put \(W=\sum c_i^2\), \(C_\epsilon=c_0+\epsilon_-c_-+\epsilon_+c_+\), \(\Delta_\epsilon=\epsilon_+c_+-\epsilon_-c_-\), \(z=\#\{\epsilon:C_\epsilon=0\}\). Two zero sums would differ by \(2c_i\), so \(z\le1\); if \(C_\epsilon=0\) then \(\Delta_\epsilon\ne0\), since \(C_\epsilon=\Delta_\epsilon=0\) gives \((1,2,1)\). Put \(n=2W-2-z\), \(\sigma=(\epsilon_-,1,\epsilon_+)\) for the zero phase.

\(E:y^2=x^3-x\), \(T=(0,0)\), \([i](x,y)=(-x,iy)\). Let
\[
 A_c=\{P=(P_-,P_0,P_+)\in E^3:\ c_-P_-+c_0P_0+c_+P_+=O\},\qquad f=x(P_-)+x(P_+)-2x(P_0),
\]
an abelian surface (connected, since \(\gcd=1\)) and a rational function on it. Write \(B_i=\{P_i=O\}\subset A_c\) and, for \(v\in\mathbf Z^3\), \(B_v=\{v\cdot P=O\}\). If \(z=1\), the elliptic curve \(E_\sigma=\{(\epsilon_-R,R,\epsilon_+R)\}\) lies in \(A_c\) and \(f\equiv0\) on it. Let \(X\) be the divisor of zeros of \(f\) on \(A_c\) minus \(zE_\sigma\), and
\[
 \psi:X\dashrightarrow\mathbf P^2,\qquad P\mapsto(x(P_0):1:x(P_+)-x(P_0))=(m:D:S).
\]
**The value curve is \(\Gamma_c=\psi(X)\), with its reduced structure, and \(F_c\in\mathbf Z[m,D,S]\) is its primitive equation.** It depends only on the magnitudes: changing the sign of one \(P_i\) maps \(A_c\) to the surface of the word with that sign changed and does not change \(\psi\). By construction, for \(D\ne0\) and marks \(P_i\) with \(x(P_i)=(m+iS)/D\): a relation \(\sum\pm c_iP_i=O\) holds for some signs if and only if \((m:D:S)\in\Gamma_c\), or \(z=1\) and \(S=0\).

**Boards.** A board with a relation of magnitudes \(c\) on its \(D\)-axis gives a point of \(\Gamma_c(\mathbf Q)\) in the chart \(m>D+S\), \(D,S>0\), with nine distinct square cells. The converse fails: \(\Gamma_c\) has rational points that are not boards, such as \((1:1:0)\) when \(z=1\). Every statement below about "points of the chart" is about the value curve; a statement about boards says so. Notation at a primitive integral point: \(M_i=m+iS\), \(J_j=m+jD\), \(g_i=\gcd(M_i,D)\), \(g'_j=\gcd(J_j,S)\), \(m=e^2\) for a board and \(L=\tfrac12\log m\) in general.

## 1. The value curve of every board word

**Theorem 1 (proved here).** Let \(c\) be a board word.

1. \(\psi\) is two-to-one from \(X\) onto \(\Gamma_c\) (it identifies \(P\) and \(-P\)), \(\deg\Gamma_c=n=2W-2-z\), and \(F_c\) is even in \(D\).
2. \((1:0:0)\notin\Gamma_c\). Hence \(F_c(1,0,0)\ne0\), and at a primitive integral point \(\gcd(D,S)\) divides \(F_c(1,0,0)\).
3. Side \(S=0\): \(F_c(m,D,0)=A_c\,[m(m^2-D^2)]^{2-z}\prod_{C_\epsilon\ne0}\Psi_{|C_\epsilon|}(m,D)\), where \(\Psi_C\) is the primitive form of degree \((C^2-4)/2\) whose roots \(m/D\) are the abscissae of the points of order dividing \(C\) and larger than two.
4. Side \(D=0\): \(F_c(m,0,S)=B_c\,m^{2(c_0^2-1)}(m-S)^{2(c_-^2-1)}(m+S)^{2(c_+^2-1)}K_c(m,S)\), where \(K_c\) is the primitive part of \(m^4q(S/m)/S^z\) and
\[ q(s)=\big(c_0^2(1-s^2)-c_-^2(1+s)-c_+^2(1-s)\big)^2-4c_-^2c_+^2(1-s^2). \]
5. Side \(m=0\): \(F_c(0,D,S)=E_c\,D^uS^{2-z}G_c(D,S)^2\); the roots \(S/D\) of \(G_c\) are the abscissae of the points \(P\ne T\) with \((c_+\pm ic_-)P=c_0T\), \(x(P)\ne\infty\); \(u=2(c_0^2-1)\), \(\deg G_c=c_-^2+c_+^2-1\) for odd \(c_0\), and \(u=2c_0^2\), \(\deg G_c=c_-^2+c_+^2-2\) for even \(c_0\).
6. Vertices: the ordinary multiplicity of \(\Gamma_c\) at \(M_i=D=0\) is \(b_i=2(c_i^2-1)\), and \(D\) has the least order among the lines through that vertex on every branch; at \(J_j=S=0\) it is \(b'=2-z\), with the same property for \(S\).
7. The constants satisfy \(A_c\prod_{C_\epsilon\ne0}\ell_{|C_\epsilon|}=\pm B_c\,K_c(1,0)\), \(\ell_C\) the leading coefficient of \(\Psi_C\).

**Consequently, for every board word and every primitive integral point of \(\Gamma_c\):** \(S\mid F_c(m,D,0)\), \(D^2\mid F_c(m,0,S)\), \(m\mid F_c(0,D,S)\), with the side polynomials above.

**Not proved.** That \(\Gamma_c\) is irreducible; that \(B_c=1\) (true on the 17 computed words); the value of \(A_c\) beyond item 7. If \(q\) has a double root, items 1–7 stand as written, the double root being a point of multiplicity two on \(D=0\). This happens for some board words: the discriminant of \(q\) is a constant times \(c_-^6c_0^6c_+^6\big((2c_0^2-c_-^2-c_+^2)^3-54c_-^2c_0^2c_+^2\big)\) (exact computation), which vanishes for instance at \((1,250,343)\), a word that comes from the squares \(1,25,49\) in progression.

### 1.1 Local coordinates

Let \(t\) be the parameter \(-x/y\) of the formal group, so \(x=t^{-2}(1+O(t^4))\) and the group law is \(t_1+t_2+O(\deg5)\). Near a point \((\tau_-,\tau_0,\tau_+)\in A_c\) write \(P_i=\tau_i\oplus t_i\); then \(A_c\) is \(\sum_F[c_i]t_i=0\), a smooth surface on which any two of the \(t_i\) are coordinates and the third is \(-(c_jt_j+c_kt_k)/c_i\) plus terms of degree five. If \(\tau\notin E[2]\), \(x(\tau\oplus t)=x(\tau)+2y(\tau)t+O(t^2)\). If \(\tau\in E[2]\setminus O\), \(x(\tau\oplus t)=x(\tau)+\beta_\tau t^2+O(t^4)\) with \(\beta_\tau\ne0\). For a branch of a curve through such a point, its multiplicity \(\mu\) is the least order of the coordinates along it, and its tangent direction is their leading coefficients.

For a line \(\ell\), a point \(p\in\Gamma_c\) and a line \(\ell'\) not through \(p\): \(I_p(\Gamma_c,\ell)=\tfrac12\sum_\beta\operatorname{ord}_\beta\psi^*(\ell/\ell')\), the sum over the branches \(\beta\) of \(X\) above \(p\), because \(\psi\) has degree two on the normalisations.

### 1.2 Three lemmas

**Lemma A (no hidden components).** (i) \(E_\sigma\) is a simple component of the zeros of \(f\). (ii) No component of \(X\) lies in some \(B_i\), or is a translate of an elliptic curve \(\{(w_iR)\}\), \(w\in\mathbf Z^3\), or has \(x(P_+)-x(P_0)\) constant. (iii) For a general point \(P\) of any component of \(X\), the only points \(P'\in X\) with \(\psi(P')=\psi(P)\) are \(\pm P\).

*Proof.* (i) At \((\epsilon_-\tau,\tau,\epsilon_+\tau)\), \(\tau\notin E[2]\), the linear part of \(f\) is \(2y(\tau)c_0^{-1}\big[(c_0+2\epsilon_-c_-)t_-+(c_0+2\epsilon_+c_+)t_+\big]\), which is zero only for the progression word. (ii) \(f\) has a pole along \(B_i\). On a translate \(P_i=w_iR+p_i\), the function \(x(P_i)\) has double poles with leading coefficient \(w_i^{-2}\) at the \(w_i^2\) points \(w_iR=-p_i\). For \(f\equiv0\) the polar parts cancel at every pole; \(w_-^{-2}+w_+^{-2}=0\) and \(w_\pm^{-2}=2w_0^{-2}\) are impossible, so all three terms have the same poles, whence \(w_-^2=w_0^2=w_+^2\), \(w=(\eta_-,1,\eta_+)\) with \(C_\eta=0\), and then \(p_\pm=\eta_\pm p_0\): the curve is \(E_\sigma\). If \(x(P_+)-x(P_0)=s_0\) on a component, its image is a point or lies on the line \(S=s_0D\), which passes through \((1:0:0)\); for \(s_0\ne0\) this contradicts item 2 (proved below without this clause), and for \(s_0=0\) the component is \(E_\sigma\). (iii) \(\psi(P')=\psi(P)\) gives \(P'_i=\eta_iP_i\). If \(\eta\ne\pm(1,1,1)\), subtracting the two relations gives \(2c_iP_i=O\) for one \(i\), so \(P_i\) is constant on the component, which is then a translate as in (ii) with \(w_i=0\): excluded. \(\square\)

**Lemma B (the points over \(D=0\)).** The points of \(X\) with \(P_0=O\) or \(P_+=O\) are the origin \(\Omega\) and the points with two coordinates \(O\) and the third a nonzero point \(\tau\) of \(E[c_i]\). (a) At \(\Omega\), \(t_-^2t_0^2t_+^2f\) has leading form \(Q_4=t_0^2t_+^2+t_-^2t_0^2-2t_-^2t_+^2\), a nonzero quartic in two coordinates; \(X\) has multiplicity \(4-z\); the tangent directions correspond bijectively, with multiplicities, to the roots \(s=t_0^2/t_+^2-1\) of \(q(s)/s^z\), and none of them has \(t_0t_+(t_0^2-t_+^2)=0\). (b) At \((O,O,\tau)\) the leading form is \(t_0^2-2t_-^2\); at \((O,\tau,O)\) it is \(t_-^2+t_+^2\); at \((\tau,O,O)\) it is \(t_0^2-2t_+^2\). In each case \(X\) has two smooth branches with distinct tangents.

*Proof.* If \(P_0=O\) and \(f=0\), the pole of \(2x(P_0)\) must be met by a pole of \(x(P_-)\) or \(x(P_+)\); similarly for \(P_+=O\); with two coordinates \(O\) the relation gives \(c_iP_i=O\). The leading forms follow from \(x=t^{-2}(1+O(t^4))\) and §1.1. At \(\Omega\), the directions on \(Q_4=0\) are \(t_i=\pm(1+is)^{-1/2}\) with \(\sum c_it_i=0\), which is \(q(s)=0\); the map from directions to \(s\) is a local isomorphism there, and two sign choices cannot both satisfy the linear relation. \(t_0=0\) or \(t_+=0\) is not on the cone, and \(t_0^2=t_+^2\) forces \(t_-^2=t_0^2\), the direction of \(E_\sigma\), which is a simple root because \(\Delta\ne0\): along \((\epsilon_-+u,1)\), \(Q_4=-2\epsilon_-\epsilon_+\Delta_\epsilon c_+^{-1}u+O(u^2)\). \(\square\)

**Lemma C (the points over \(S=0\) and \(m=0\)).** (a) The points of \(X\) with \(x(P_+)=x(P_0)\ne\infty\) are \((\epsilon_-\tau,\tau,\epsilon_+\tau)\) with \(C_\epsilon\ne0\), \(\tau\in E[C_\epsilon]\setminus O\). For \(\tau\notin E[2]\), \(X\) is smooth there and \(x(P_+)-x(P_0)\) vanishes to order one: the two linear forms have determinant \(c_0C_\epsilon\ne0\). For \(\tau\in E[2]\), at \((\tau,\tau,\tau)\): if \(z=0\) the curves \(f=0\) and \(x(P_+)=x(P_0)\) have no common tangent and meet with multiplicity 4; if \(z=1\), \(X\) is smooth with a tangent different from that of \(E_\sigma\), and \(x(P_+)-x(P_0)\) and \(x(P_0)-x(\tau)\) vanish to order exactly two on it. (b) The points of \(X\) with \(P_0=T\), \(x(P_\pm)\) finite and nonzero are \((\pm[i]P,T,P)\) with \((c_+\pm ic_-)P=c_0T\); \(X\) is smooth there and \(x(P_0)\) vanishes to order two.

*Proof.* (a) \(x(P_+)=x(P_0)\) and \(f=0\) give \(P_\pm=\epsilon_\pm P_0\) and \(C_\epsilon P_0=O\). The linear parts are \(f\sim[(c_0+2\epsilon_-c_-)t_-+(c_0+2\epsilon_+c_+)t_+]\) and \(x(P_+)-x(P_0)\sim[(c_0+\epsilon_+c_+)t_++\epsilon_-c_-t_-]\), up to the factor \(2y(\tau)/c_0\). At a point of order two the leading forms are \(\beta_\tau(t_-^2+t_+^2-2t_0^2)\) and \(\beta_\tau(t_+^2-t_0^2)\); a common direction has \(t_-^2=t_0^2=t_+^2\), which needs a zero phase; \(t_0=0\) is not on the first cone. (b) \(x(P_0)=0\) and \(f=0\) give \(x(P_-)=-x(P_+)\). The linear part of \(f\) is \(-2y(P_-)c_0c_-^{-1}t_0+(2y(P_+)-2y(P_-)c_+c_-^{-1})t_+\); the second coefficient is nonzero because \(y(P_-)=\pm iy(P_+)\) and \(c_-\ne\pm ic_+\); so \(t_0\) is a parameter on the branch and \(x(T\oplus t_0)=-t_0^2+\dots\). \(\square\)

### 1.3 Proof of Theorem 1

*Item 2.* By Lemma B the points of \(X\) over \(D=0\) map to \((1:0:s^*)\) with \(q(s^*)/s^{*z}=0\), to \((1:0:\mp1)\), or to \((0:0:1)\). \(q(0)=\prod_\epsilon C_\epsilon\), and for \(z=1\) the root \(0\) is simple and removed; so \(s^*\ne0\). The divisibility: every monomial of \(F_c\) other than \(m^n\) contains \(D\) or \(S\).

*Item 1.* Put \(g=x(P_+)-x(P_0)=\psi^*(S/D)\). Its poles on \(X\) are at the points of Lemma B. On a branch of multiplicity \(\mu\) at \(\Omega\), \(g=(t_0^2-t_+^2)t_0^{-2}t_+^{-2}(1+\dots)\) has a pole of order \(2\mu\), and the multiplicities add up to \(4-z\). On each of the two branches at each of the \(W-3\) other points \(g\) has a pole of order two. So \(g\) has \(2(4-z)+4(W-3)=2n\) poles on \(X\). By Lemma A, \(\psi\) has degree two onto \(\Gamma_c\) on every component and distinct pairs \(\pm Y\) of components have distinct images; by item 2 the function \(S/D\) has degree \(\deg\Gamma_c\) on \(\Gamma_c\). Hence \(2\deg\Gamma_c=2n\). Evenness: \([i]\) acts on \(A_c\), changes the sign of \(f\), and \(\psi\circ[i]=(m:-D:S)\); the sign of \(F_c\) is fixed by \(F_c(1,0,0)\ne0\).

*Items 3–6.* On \(S=0\), by Lemma C(a) and §1.1 the point \((x(\tau):1:0)\), \(\tau\notin E[2]\), has intersection multiplicity equal to the number of \(\epsilon\) with \(C_\epsilon\tau=O\) (the two points \(\pm(\epsilon_-\tau,\tau,\epsilon_+\tau)\) of \(X\) contribute one each, and the factor is \(\tfrac12\)); the three points \((-j:1:0)\) have multiplicity \(\tfrac12\cdot4=2\) for \(z=0\) and \(\tfrac12\cdot2=1\) for \(z=1\). These add up to \(\sum_{C_\epsilon\ne0}(C_\epsilon^2-4)/2+3(2-z)=n\), so there is no other point, which is item 3. On \(D=0\), with \(D/S=1/g\): a root \(s^*\) has the multiplicity of its direction; the vertex \(M_i=D=0\) has \(\tfrac12\cdot(c_i^2-1)\cdot2\cdot2=2(c_i^2-1)\). This is item 4. At these vertices \(M_i/D=x(P_i)\) tends to \(x(\tau)\ne\infty\) on every branch, so \(D\) has the least order and the ordinary multiplicity is the intersection number with \(D=0\). At \(J_j=S=0\), \(S/D\) and \(J_j/D\) have the same order on every branch by Lemma C(a) (for \(z=0\) the direction \(t_+^2=t_0^2\) is not on the cone). This is item 6. On \(m=0\), Lemma C(b) gives the double points \((0:1:x(P))\); the vertex \(m=D=0\) is \((O,\tau,O)\), where \(x(P_0)/g\) has order 2 on each of the two branches if \(x(\tau)\ne0\) and order 4 if \(\tau=T\), which occurs for even \(c_0\); the vertex \(m=S=0\) is \((T,T,T)\), with \(x(P_0)\) of order two on each branch. Counting: \(2(c_0^2-1)+(2-z)+2(c_-^2+c_+^2-1)=n\) for odd \(c_0\), \(2c_0^2+(2-z)+2(c_-^2+c_+^2-2)=n\) for even \(c_0\). This is item 5.

*Item 7.* Evaluate items 3 and 4 at \((1,0,0)\). \(\square\)

### 1.4 What is computed

**Exact computation.** For 17 board words the Kummer form in the chart \(m=1\) factors over \(\mathbf Q\) as \(d^2s^z\) times **one** irreducible factor, of degree \(n\); by Theorem 1 that factor is \(F_c\), and \(\Gamma_c\) is irreducible over \(\mathbf Q\). The words: \((1,1,2)\), \((1,2,3)\), \((1,3,2)\), \((2,1,3)\), \((1,1,4)\), \((1,4,1)\), \((1,3,4)\), \((1,4,3)\), \((2,3,1)\), \((2,3,5)\), \((2,5,3)\), \((1,6,5)\), \((3,4,7)\), \((3,7,4)\), \((2,5,7)\), \((1,7,6)\), \((3,2,9)\). The partial degrees agree with item 6: \(\deg_SF_c=n-2(c_0^2-1)\), \(\deg_DF_c=n-(2-z)\). The script also prints \(\log\|F_c\|_1\) and \(F_c(1,0,0)\). One attempt on \((6,1,7)\), \((1,3,8)\), \((4,7,7)\) did not finish in 400 s; they are not counted and were not pursued. [part4_structure.py](part4_structure.py) · [output](part4_structure.out) · [Part 3 side checks](part3_curves.out)

## 2. An explicit comparison of heights

### 2.1 The tool

**Theorem (Habegger).** Let \(P\in\overline{\mathbf Q}[X,Y]\) be irreducible with \(p=\deg_XP\ge1\), \(q=\deg_YP\ge1\). If \(P(x,y)=0\) with \(x,y\) algebraic, then
\[
 \Big|\frac{h(x)}q-\frac{h(y)}p\Big|\le5\Big(\log\big(2^{\min\{p,q\}}(p+1)(q+1)\big)+h_p(P)\Big)^{1/2}\max\Big\{\frac{h(x)}q,\frac{h(y)}p\Big\}^{1/2},
\]
\(h_p(P)\) the projective height of the coefficient vector. [Habegger, *Quasi-equivalence of heights and Runge's theorem*, Theorem 1](https://arxiv.org/abs/1608.04206)

**Lemma 2.1 (proved here).** If \(P\in\mathbf Q[X,Y]\) is irreducible over \(\mathbf Q\), the same inequality holds with \(h_p(P)\) replaced by \(h_p(P)+(p+q)\log2\).

*Proof.* The \(r\) factors of \(P\) over \(\overline{\mathbf Q}\) are conjugate, with partial degrees \(p/r\), \(q/r\) and equal heights, and \(r\,h_p(P_1)\le h_p(P)+(p+q)\log2\) by the inequality for the height of a product. Apply the theorem to the factor vanishing at \((x,y)\) and divide by \(r\). \(\square\) [Bombieri–Gubler, *Heights in Diophantine Geometry*, Theorem 1.6.13](https://doi.org/10.1017/CBO9780511542879)

### 2.2 Theorem 2

**Hypothesis \(\mathrm{Irr}(c)\):** \(F_c\) is irreducible over \(\mathbf Q\). It holds for the 17 words of §1.4.

**Theorem 2 (proved here, under \(\mathrm{Irr}(c)\)).** Let \((m,D,S)\) be a primitive integral point of \(\Gamma_c\) with \(m>D+S\), \(D,S>0\), \(L=\tfrac12\log m\). Put \(\eta_c=4n\log2+2\log(n+1)+\log\|F_c\|_1\) and \(E_c(L)=5\sqrt{2n\eta_cL}+26n\eta_c\). Then
\[
 \Big|\log\frac{M_i}{g_i}-\Big(1-\frac{b_i}n\Big)2L\Big|\le E_c(L)\quad(i=-,0,+),\qquad\Big|\log\frac{J_j}{g'_j}-\Big(1-\frac{b'}n\Big)2L\Big|\le E_c(L)\quad(j=-,0,+),
\]
with \(b_i=2(c_i^2-1)\), \(b'=2-z\). Moreover \(\max(D,S)\ge m\,|F_c(1,0,0)|/\|F_c\|_1\).

*Proof.* The function \(y=S/D\) has degree \(n\) on \(\Gamma_c\) (Theorem 1.2), and \(x_i=M_i/D\) has degree \(n-b_i\), the degree of the projection from the vertex \(M_i=D=0\) (Theorem 1.6). They generate the function field and satisfy \(P_i(X,Y)=F_c(X-iY,1,Y)\), irreducible, with \(\deg_XP_i=n\) (the coefficient of \(X^n\) is \(F_c(1,0,0)\)) and \(\deg_YP_i=n-b_i\). Its coefficients are integers of size at most \(2^n\|F_c\|_1\). Likewise \(x'_j=J_j/S\) and \(y'=D/S\) satisfy \(F_c(X-jY,Y,1)\), of degrees \(n\) and \(n-b'\). In all six cases Lemma 2.1 gives the constant \(5\sqrt{\eta_c}\).

At the point: \(h(M_i/D)=\log(M_i/g_i)\) because \(M_i>D\), \(h(J_j/S)=\log(J_j/g'_j)\) because \(J_j>S\), and \(h(S/D)=\log\max(S,D)-\log\gcd(S,D)\). Write \(n\lambda=h(S/D)\). From \(F_c(1,D/m,S/m)=0\): \(|F_c(1,0,0)|\le\max(D,S)m^{-1}\|F_c\|_1\). With Theorem 1.2, \(2L-\log\|F_c\|_1\le n\lambda\le2L\).

If \(|A-\lambda|\le5\sqrt{\eta}\max(A,\lambda)^{1/2}\) then \(|A-\lambda|\le5\sqrt{\eta\lambda}+25\eta\). With \(A=h(x)/\deg x\), \(\deg x\le n\) and \(\lambda\le2L/n\): \(|h(x)-\deg x\cdot\lambda|\le5\sqrt{2n\eta L}+25n\eta\), and \(|\deg x\cdot\lambda-(\deg x/n)2L|\le\log\|F_c\|_1\le n\eta\). \(\square\)

### 2.3 The constant

**Exact computation.** \(\log\|F_c\|_1\) is \(56.6\) for \((2,3,5)\) and \(44.0\) for \((2,5,3)\), so \(\eta_c=267.6\) and \(255.0\); the other 15 words are in the output.

**Lemma 2.3 (proved here).** For every board word, \(\log\|F_c\|_1\le2n\log2+\log28+2W\log2+2\sum_i\beta(|c_i|)\), where \(\beta(k)=\log\max(\|\phi_k\|_1,\|\psi_k^2\|_1)\) and \(x([k]P)=\phi_k/\psi_k^2\) on \(E\).

*Proof.* \(F_c\) divides the Kummer form \(K=\mathrm{pairs}^2-4\,\mathrm{total}\cdot abc\) in \(\mathbf Z[d,s]\) (Gauss), built from the six homogenised polynomials \(\phi_{c_i},\psi_{c_i}^2\) at \(x=(1+is)/d\), each of norm at most \(2^{c_i^2}e^{\beta(|c_i|)}\). So \(\|K\|_1\le28\prod_i4^{c_i^2}e^{2\beta(|c_i|)}\). For a factor in two variables, \(\|F\|_1\le2^{\deg_dF+\deg_sF}M(F)\le2^{2n}M(K)\le2^{2n}\|K\|_1\), \(M\) the Mahler measure. \(\square\)

The lemma is crude: it gives 195.9 for \((2,3,5)\) against the true 56.6. \(\beta(k)\) is computed for \(k\le74\), which covers every residual word of the tables: \(\beta(k)\le0.5223\,k^2\) there, so \(\log\|F_c\|_1\le2n\log2+3.34+2.44\,W\) and \(\eta_c\le6n\log2+2\log(n+1)+3.34+2.44\,W\) for every board word with entries up to 74. Its growth is \(O(k^2)\) in general (the roots of \(\phi_k\) and \(\psi_k^2\) are abscissae of torsion translates), and I did not make that bound explicit for all \(k\). **So the dependence on the word is explicit through \(n\), \(W\) and \(\beta(|c_i|)\), and fully numerical for entries up to 74.**

### 2.4 What Theorem 2 fixes, and the freedom that remains

**Corollary 2 (proved here, under \(\mathrm{Irr}(c)\)).** At a point as in Theorem 2, with \(E=E_c(L)\):

1. *Contents.* \(\log g_i=\frac{2b_i}nL+\log\frac{M_i}m\pm E\) and \(\log g'_j=\frac{2b'}nL+\log\frac{J_j}m\pm E\). In particular \(\log(m/M_-)\le\frac{2b_-}nL+E\).
2. *Mark heights.* \(2\widehat h(P_i)=\log(M_i/g_i)+2\xi_i\) with \(0\le\xi_i\le\tfrac13\log2\) for a board (refereed), so \(\widehat h(P_i)=(1-b_i/n)L\pm(\tfrac12E+\tfrac13\log2)\). The Gram matrix of the marks follows from the relation, and the height form on the marked lattice is \((L/n)\big(2|c\times v|^2-z(\sigma\cdot v)^2\big)\) up to \(O(\|v\|^2WE)\).
3. *The two step masses.* \(2K_D=\log D-\sum_i\log g_i=\frac{2(4-z)}nL-\log\frac mD-\sum_i\log\frac{M_i}m\pm3E\), and \(2K_S=\log S-\sum_j\log g'_j=\big(2-\frac{6(2-z)}n\big)L-\log\frac mS-\sum_j\log\frac{J_j}m\pm3E\).
4. *A deficit bound for \(D\).* The \(g_i\) are pairwise coprime up to a factor 2 and divide \(D\), so \(\log\frac mD\le\frac{2(4-z)}nL+\log\frac m{M_-}+3E+2\).

**What is not fixed.** (i) The real deficits \(\log(m/D)\) and \(\log(m/S)\): at least one of them is at most \(\log\|F_c\|_1\), the first obeys item 4, and **nothing in Theorem 2 bounds \(\log(m/S)\)** beyond \(S\ge\prod g'_j/4\). For boards the refereed \(\log S\ge\tfrac32L\) applies. (ii) The position \(S/m\), through \(\log(M_-/m)=\log(1-S/m)\) and \(\log(J_-/m)=\log(1-D/m)\). (iii) The four phase masses: by the Gram relation they are determined by the mark heights, \(K_S\) and the three signed real terms \(a_{ij}\), \(|a_{ij}|\le\tfrac12\log(m/S)+O(1)\), so each \(k_\epsilon\) is known up to an amount of the order of \(\log(m/S)\) plus \(O(WE)\). **The size profile is therefore unique only up to these real parameters.** At zero leading deficit it is the candidate point of Part 3. No bound for a deficit in terms of the multiplicity of a nearby boundary point is claimed, except item 1 for \(M_-\), where the vertex is rational.

## 3. The size model

### 3.1 The rows

In units of \(L\), with unknowns \(h_i\), \(k_\epsilon\), \(r_{ij}\), \(K_D\), \(\sigma=\log S/L\), \(K_S=\sum k_\epsilon\), and \(G\) the symmetric matrix with diagonal \(h_i\), \(2G_{ij}=-\sum_\epsilon\epsilon_i\epsilon_jk_\epsilon\pm r_{ij}\):

| # | Row | Source |
|---|---|---|
| 1 | \(Gc=0\) | the relation |
| 2 | \(0\le r_{ij}\le(2-\sigma)/2\), \(\tfrac32\le\sigma\le2\) | real terms; refereed |
| 3 | \(0.23\le K_S\le\sigma/2\) | refereed depth floor; \(F_S\le S\) |
| 4 | \(K_D\le h_i\le1\), \(\sum h_i\ge2+K_D\), \(h_i\ge(\sigma-2K_S)/6\) | refereed Gram estimates |
| 5 | \(|G_{ij}|\le(h_i+h_j)/2\), \(K_D\le(h_i+h_j)/(\sqrt3|c_k|)\) | positivity; Hermite and the floor |
| 6 | \(k_\epsilon=0\) for \(|C_\epsilon|\le2\) | Theorem A |
| 7 | \(2k_\epsilon+K_D\le C_\epsilon^2h_i\), \(2k_\epsilon+K_D\le|C_\epsilon|(h_i+h_j)/(\sqrt3|c_k|)\) | Theorem B, Hermite |
| 8 | lattice rows: \(v^{\mathsf T}Gv\ge K_D+\sum_{\epsilon:\,C_\epsilon\ne0,\ C_\epsilon\mid\epsilon\cdot v}2k_\epsilon\) for \(v\notin\mathbf Zc\) | Theorem B, lattice form |

[First report, §3.2](REPORT.md) · [phase_lp.py](phase_lp.py) · [phase_sdp.py](phase_sdp.py)

**The candidate point** \(\pi_c\): \(h_i=1-\frac{2(c_i^2-1)}n\), \(k_\epsilon=\frac{\max(C_\epsilon^2-4,0)}{2n}\), \(K_D=\frac{4-z}n\), \(K_S=1-\frac{3(2-z)}n\), \(\sigma=2\), \(r_{ij}=0\).

### 3.2 Theorem 3(a): the candidate point satisfies the model, for every board word

**Theorem 3(a) (proved here).** For every board word, \(\pi_c\) satisfies rows 1–8. Row 8 holds because of an identity and an inequality on \(A_c\):
\[
 n\,v^{\mathsf T}G(\pi_c)v=2|c\times v|^2-z(\sigma\cdot v)^2=X\cdot B_v\ \ \ge\ \ (4-z)+\sum_{\epsilon:\,C_\epsilon\ne0,\ C_\epsilon\mid\epsilon\cdot v}(C_\epsilon^2-4)\qquad(v\notin\mathbf Zc).
\]

*Proof.* *Row 1.* With \(k_\epsilon\) as stated, \(2h_ic_i+c_iK_S=\sum_\epsilon\epsilon_ik_\epsilon C_\epsilon\) is \(c_i(6W-4c_i^2-8)=2c_i(3W-2c_i^2-4)\), using \(\sum_\epsilon\epsilon_iC_\epsilon^3=4c_i(3W-2c_i^2)\), \(\sum_\epsilon\epsilon_iC_\epsilon=4c_i\).

*The identity.* From row 1, \(n\,v^{\mathsf T}Gv=\sum_iv_i^2nh_i+\tfrac12nK_S|v|^2-\tfrac12\sum_\epsilon nk_\epsilon(\epsilon\cdot v)^2\), which evaluates to \(2|c\times v|^2-z(\sigma\cdot v)^2\). On \(A_c\): \(B_v\cdot B_i=(c\times v)_i^2\) (the number of solutions of two linear equations on \(E^2\)), \(B_v\cdot E_\sigma=(\sigma\cdot v)^2\), and \(X\equiv2(B_-+B_0+B_+)-zE_\sigma\), the divisor of poles of \(f\) minus \(zE_\sigma\). So \(X\cdot B_v=2|c\times v|^2-z(\sigma\cdot v)^2\).

*The inequality.* For \(v\notin\mathbf Zc\), \(B_v\) is a union of translates of an elliptic curve \(\{(w_iR)\}\), which is not a component of \(X\) (Lemma A). So \(X\cdot B_v\) is a sum of local intersection numbers. At \(\Omega\) it is at least the product of the multiplicities, \((4-z)\cdot1\). At each point \((\epsilon_-\tau,\tau,\epsilon_+\tau)\) with \(C_\epsilon\ne0\), \(\tau\in E[C_\epsilon]\setminus E[2]\) and \(C_\epsilon\mid\epsilon\cdot v\) it is at least one, since the point lies on \(B_v\); there are \(C_\epsilon^2-4\) such points for each \(\epsilon\), all distinct and different from \(\Omega\).

*Rows 5 and 7* follow from row 8 and positivity. \(G\) is positive semidefinite with kernel \(c\): \(nQ(v)\ge(2-3/W)|c\times v|^2\). The sublattice spanned by two marks has index \(|c_k|\), so Hermite's inequality and the floor \(Q\ge K_D\) give \(K_D\le\frac2{\sqrt3}\frac{\sqrt{h_ih_j-G_{ij}^2}}{|c_k|}\le\frac{h_i+h_j}{\sqrt3|c_k|}\). The first inequality of row 7 is row 8 at \(v=C_\epsilon e_i\). The second is Hermite on the sublattice \(\{\epsilon\cdot v=0\}\) of index \(|C_\epsilon|\), on which row 8 gives the floor \(K_D+2k_\epsilon\).

*Rows 2, 3, 4, 6* are immediate: \(K_S=1-3(2-z)/n\in[0.23,1]\) because \(n\ge9\) for \(z=1\) and \(n\ge10\) for \(z=0\); \(nh_i-nK_D=2(c_j^2+c_k^2)-4\ge0\); \(\sum nh_i=2n+(4-z)\); \(nh_i-(2-z)=2(c_j^2+c_k^2)-2\ge2\); \(h_i\le1\). \(\square\)

**Where equality holds at \(\pi_c\).** In row 2 (zero real terms, \(\sigma=2\)); in \(\sum h_i=2+K_D\); in row 6; in \(h_i\le1\) when \(|c_i|=1\); in \(K_D\le h_i\) when \(|c_j|=|c_k|=1\); and in row 8 exactly when \(X\) and \(B_v\) meet only at \(\Omega\) and transversally there. For \(z=0\) that is \(|c\times v|^2=2\), possible only when two magnitudes are equal (the 188 words of Part 3); for \(z=1\), \(nQ(v)\ge4-6/W>3\) when \(W>6\) and it does not occur, while for the three orderings of \((1,1,2)\) it occurs at a mark. Every other row is strict; for the rows that involve only mark heights and \(K_D\) or the contents the slack is at least
\[
 \sigma_c:=\min\Big(\tfrac{2(c_j^2+c_k^2)-4}n\ [\text{if}>0],\ \tfrac{2(c_j^2+c_k^2)-2}n,\ \tfrac{2(c_i^2+c_j^2)+4c_k^2-2z-(4-z)\sqrt3|c_k|}{\sqrt3|c_k|\,n}\Big)\ \ge\ \frac{0.46}{\|c\|_\infty\,n}.
\]

**Exact cross-check.** All rows 1–7, with the margins above, and rows 8 on a box of vectors, in integer arithmetic, for the 22,844 board words with entries up to 40: no failure. [part4_profile.py](part4_profile.py) · [output](part4_profile.out)

**Meaning.** For no board word is any combination of the rows of the model infeasible: \(\pi_c\) is a common solution, and it is not an artefact: its mark heights and contents are the multiplicities of \(\Gamma_c\) at its six vertices divided by its degree, and its height form is the intersection form \(v\mapsto X\cdot B_v\). This is a theorem about the model and about the curve. It is a statement about boards only through §3.3.

### 3.3 Theorem 3(b): points of an irreducible value curve

**Theorem 3(b) (proved here, under \(\mathrm{Irr}(c)\)).** Let \(L_0(c)=5000\,n\,\eta_c/\sigma_c^2\). For every primitive integral point of \(\Gamma_c\) in the chart \(m>D+S\), \(D,S>0\) with \(L\ge L_0(c)\), with \(h_i:=\tfrac12\log(M_i/g_i)\), \(K_D:=\tfrac12\log(D/g_-g_0g_+)\):

- \(K_D\le h_i-\tfrac35\sigma_cL\) whenever \(c_j^2+c_k^2\ge3\);
- \(6h_i\ge\sum_j\log g'_j+3\sigma_cL\), the row \(h_i\ge(\sigma-2K_S)/6\);
- \(K_D\le(h_i+h_j)/(\sqrt3|c_k|)-\tfrac12\sigma_cL\).

The point need not be a board. So for \(e>e_0(c)=\exp L_0(c)\) these rows are consequences of membership in the value curve, with a margin proportional to \(\log e\), and no argument that uses only them can separate boards from the other points of \(\Gamma_c\).

*Proof.* For \(L\ge L_0\), \(E_c(L)\le\sigma_cL/5\). By Corollary 2, \(2h_i-2K_D\ge\frac{2(n-b_i-4+z)}nL+\log\frac{M_-M_+}{mD}-4E\), and \(M_-M_+>mD\). The other two are the same computation, with \(\sum_j\log(J_j/m)\le\log2\). \(\square\)

| word | \(n\) | \(\log\lVert F_c\rVert_1\) | \(\eta_c\) | \(\sigma_c\) | \(L_0(c)\) |
|---|---:|---:|---:|---:|---:|
| \((2,3,5)\) | 73 | 56.6 | 267.6 | 0.155 | \(4.06\cdot10^{9}\) |
| \((2,5,3)\) | 73 | 44.0 | 255.0 | 0.155 | \(3.87\cdot10^{9}\) |
| \((1,6,5)\) | 121 | 82.1 | 427.2 | 0.129 | \(1.54\cdot10^{10}\) |
| \((3,2,9)\) | 186 | 157.5 | 683.6 | 0.099 | \(6.46\cdot10^{10}\) |

In general \(L_0(c)\le2.4\cdot10^4\,\|c\|_\infty^2\,n^3\,\eta_c\). These thresholds are far above the refereed floor on \(e\) in terms of the norm; that would matter for an exclusion, and there is none.

**What (b) does not cover.** Rows 2 and 3 involve the size of \(S\), which Theorem 2 does not bound from below; rows 6–8 involve phase masses, which are determined only up to the real terms (§2.4). For a board these rows are theorems. For a general point of the chart I did not define or estimate the phases. The rows that are equalities at \(\pi_c\) are decided by bounded and real terms, not by the comparison of heights.

### 3.4 The words on the floor

**Proved here.** For the 188 residual words with \(z=0\) and two equal magnitudes, and for the words with \(|c_j|=|c_k|=1\), the floor \(\widehat h(R)\ge K_D\) is attained at leading order at \(\pi_c\). The question is which side an actual point falls on. **The feasible side, always, and the error term plays no role.** For a mark, \(M_i/g_i\ge D/g_i\ge D/(g_-g_0g_+)\), so \(\widehat h(P_i)\ge\tfrac12\log(M_i/g_i)\ge K_D\) exactly, for every point of the chart. For a general lattice point the floor is the refereed lattice form of Theorem B, proved prime by prime from the primes of \(D\) that divide no \(M_i\); it holds for every board. Geometrically, equality at \(\pi_c\) says that \(X\) and \(B_v\) meet only at \(\Omega\): all the height of that lattice point comes from the primes of \(D_K\). This is a property of the curve and not a contradiction. **No word is excluded here.**

### 3.5 Summary of the theorem for the obstruction page

For every board word \(c\): the size model has the solution \(\pi_c\), whose coordinates are intersection numbers of \(\Gamma_c\) (Theorems 1 and 3(a), unconditional). If \(\Gamma_c\) is irreducible (17 words computed, including both of norm five and the word of norm six), then for \(e>e_0(c)=\exp(5000\,n\,\eta_c/\sigma_c^2)\) every primitive integral point of the board chart of \(\Gamma_c\) has mark heights and contents within \(E_c(L)\le\sigma_cL/5\) of \(\pi_c\), up to the real corrections of Corollary 2, and satisfies the rows of §3.3 with a margin. What is **not** a theorem: irreducibility for every word; control of \(\log(m/S)\) and of the phase masses of a point; anything about the square-cell lift. A size inequality outside the model that failed at \(\pi_c\) by a margin proportional to \(L\), for all admissible real corrections, would still exclude a word for large \(e\).

## 4. Proposition 1.4 of Part 2: the even multiples

**Not closed.** The proposition (refereed) separates each member \((U_1,U_2)\) of the counter-family and its odd multiples from every board pair by \(v_2(x/n)=-3\) against \(\le-5\). For \(([2^jr]U_1,[2^jr]U_2)\), \(j\ge1\), \(r\) odd, the value is \(-3-2j\), and:

- **The invariant at 2 allows it.** For the aligned pairs (A): both differences non-aligned at 2 with \(v_2(D)=1+2j\), or both aligned with \(2v_2(S)+v_2(D)=5+2j\), which needs \(j\ge2\). For the pairs (B), \(v_2(D)+2v_2(M)=3+2j\).
- **What a solution would be.** A board whose pair is \(2^jr\) times a member is a rational point, in the board chart and with nine square cells, on the pull-back of the curve \([2^{j+1}r]\Gamma\) of Part 2, §1.5 to the nine-squares surface. There is one such curve for each \((j,r)\). Closing the case means showing that none of these infinitely many curves carries a board; local conditions at 2 do not do it, and I have no global argument short of the non-existence of boards.
- **What the sizes give.** The family has \(\widehat h(U_1)=\widehat h(U_2)+O(1)\) and \(\langle U_1,U_2\rangle=O(1)\). On an irreducible \(\Gamma_c\) the aligned pair of a board has the fixed shape of §2.4, which is never asymptotically an orthogonal pair of equal norms for a board word with \(z=0\) (that would need \(W=(c_0-\epsilon_-c_-)(c_0-\epsilon_+c_+)\) and equal norms, which forces the magnitudes \((2,1,2)\), of odd sum). So for each fixed word and fixed multiplier only boards of bounded height could match. This is not uniform in the word or the multiplier, uses Theorem 2, and does not close the case.
- **Exact evidence.** For the members \(k=3,5\) the doubled pairs \((2U_1,2U_2)\) have no rational central point at all (Part 2, §1.4).

## 5. Files, reproduction, evidence

~~~sh
# cypari2 and python-flint; under a minute: the 17 words, the norms of the division polynomials, the discriminant
nice -n 19 python3 -B squares/depth/part4_structure.py
# standard library only; about 1 min
nice -n 19 python3 -B squares/depth/part4_profile.py --bound 40
~~~

| Claim | Level |
| --- | --- |
| Theorem 1 (degree, sides, vertices, every board word) | written proof here, unrefereed; agrees with the exact computations on 17 words |
| Irreducibility of \(\Gamma_c\) | exact computation on 17 words; **open in general** |
| \(B_c=1\), the value of \(A_c\) | computed on the words of Part 3; not proved |
| Habegger's theorem | published; statement read in the preprint |
| Lemma 2.1, Theorem 2, Corollary 2 | written proofs here, unrefereed; conditional on \(\mathrm{Irr}(c)\) |
| \(\log\lVert F_c\rVert_1\), \(\eta_c\), \(L_0(c)\) for 17 words | exact computation (floating point in the last digits) |
| Lemma 2.3 | written proof here; \(\beta(k)\le0.5223k^2\) computed for \(k\le74\), the general bound not made explicit |
| Theorem 3(a) | written proof here, unrefereed; exact check on 22,844 words; the 14,560 residual words checked exactly by the referee of Part 3 |
| Theorem 3(b), §3.4 | written proofs here, unrefereed; (b) conditional on \(\mathrm{Irr}(c)\) |
| §4 | not closed; the local statements are derivations here, unrefereed |

## 6. State at the pause

**Proved (written proofs in this text, unrefereed).**

- Theorem 1: for every board word, the value curve has degree \(2W-2-z\), is even in \(D\), and has the three sides and six vertex multiplicities stated; the three side divisibilities hold for every board word.
- Lemma 2.1, Theorem 2, Corollary 2: on an irreducible value curve, the three mark heights and six contents of every primitive integral point of the board chart, with the explicit error \(E_c(L)=5\sqrt{2n\eta_cL}+26n\eta_c\) and the real corrections \(\log(M_i/m)\), \(\log(J_j/m)\), \(\log(m/D)\), \(\log(m/S)\) written out.
- Theorem 3(a): for every board word the candidate point satisfies every row of the size model; the lattice rows are the inequality \(X\cdot B_v\ge(4-z)+\sum(C_\epsilon^2-4)\) on the abelian surface.
- Theorem 3(b) and §3.4: on an irreducible curve, three families of rows hold with a margin for \(L\ge L_0(c)=5000\,n\,\eta_c/\sigma_c^2\); the floor rows are exact and exclude nothing.

**Refereed earlier and unchanged.** Part 3: the side divisibilities and the condition on the primes of \(e\) for both words of norm five; the candidate point on 14,560 words. Part 2: Theorem C with the restricted hypothesis; Proposition 1.4 for odd multiples. The five defects of Part 3 are corrected in its text.

**Computed (exact).** Irreducibility over \(\mathbf Q\) and the degree for 17 words; \(\log\|F_c\|_1\), \(\eta_c\), \(\sigma_c\), \(L_0(c)\) for them; \(\beta(k)\le0.5223k^2\) for \(k\le74\); the discriminant of the quartic; the model rows at the candidate point for the 22,844 board words with entries up to 40.

**Open, and what blocks each.**

1. *Irreducibility of \(\Gamma_c\) for every board word.* Theorems 2 and 3(b) are conditional on it. Blocked by the lack of a description of the singular points of \(X\) away from the three sides: a decomposition \(X=Y_1+Y_2\) needs \(Y_1\cdot Y_2\ge4\sqrt W-2\) (Hodge index, once elliptic components are excluded as in Lemma A), and the known singular points do not rule that out.
2. *The size of \(S\) and the phase masses at a point of the value curve.* Theorem 2 does not bound \(\log(m/S)\); the phases are fixed only up to the real terms. Blocked by the need for the height of a function with poles at the boundary points of one phase.
3. *The even multiples of the counter-family* (§4). Blocked: one curve per multiplier, no local obstruction at 2.
4. *Any exclusion of a full-support word.* None found; the size model cannot give one at its candidate point (Theorem 3(a)).

**Exact next step when the work resumes.** Referee Theorem 1 and Theorem 3(a) (files: this text; checks `part4_structure.py`, `part4_profile.py`, and `part3_curves.py` for the sides). Then decide irreducibility for the remaining words of norm at most ten, word by word:

~~~sh
# one word at a time; each prints "Irr: True" when the Kummer form has a single factor that is not a side
nice -n 19 python3 -B squares/depth/part4_structure.py --words "6,1,7" --seconds 3600 --beta 0
nice -n 19 python3 -B squares/depth/part4_structure.py --words "1,3,8" --seconds 3600 --beta 0
nice -n 19 python3 -B squares/depth/part4_structure.py --words "4,7,7" --seconds 3600 --beta 0
~~~

No job is running. Nothing else was started.
