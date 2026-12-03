# Depth, part 3: the coupled test with one common step

**Outcome: no exclusion. Neither word of norm five is excluded; the smallest surviving norm on the depth route stays five.** The coupled test turns out to be an exact statement, and it has no content beyond the equation of one plane curve:

1. For a full-support word \(c\) the boards carrying the relation are the rational points \((m:D:S)\) of an explicit plane curve \(\Gamma_c\) of degree \(n_c=2W-2-z\) (73 for both words of norm five). The digits of the first report, at every prime and to every order, are the Taylor expansion of its equation along the line \(S=0\); the four phases are the four groups of points of \(\Gamma_c\) on that line. Restricting the equation to the three sides gives three exact divisibilities, for the integers \(S\), \(D\) and \(m\) (§1.2). For \((2,3,5)\): \(S\mid56\,m(m^2-D^2)\Psi_4\Psi_6\Psi_{10}(m,D)\) and \(D^2\mid m^{16}(m-S)^6(m+S)^{48}(81S^3-378S^2m+1201Sm^2-840m^3)\).
2. Sizes are rigid. The masses of the four phases are determined by the three row contents (an identity for every board, §1.4), and on \(\Gamma_c\) every mass is the height of a boundary point, hence a fixed multiple of \(\log e\) up to \(O(\sqrt{\log e})\). The resulting profile is unique up to two archimedean deficits. **It satisfies every inequality of the size model, for all 14,560 full-support residual words**, with equality only in identities and in one floor that it attains for 188 words (§1.5). So the size inequalities available, in any combination, exclude no full-support word at leading order; the linear and semidefinite relaxations returned "feasible" because the true profile is a point of their feasible sets.
3. For \((2,3,5)\) and \((2,5,3)\) the conditions that remain are listed in §2, as congruences and sizes on \((m,D,S)\). They are consistent with the 43-adic discs of the curve report (for \((2,3,5)\) the disc is a boundary point of the side \(D=0\), which forces \(43\mid D\)) and with the row-content restrictions of the full-support report. No contradiction arises.
4. The same data for the 29 full-support residual words of norm at most ten are in §3.

What would exclude a word is the arithmetic of \(\Gamma_c\) itself, which is the subject of the curve reports; a depth argument cannot add to it.

Labels as in the first report. Everything here is **unrefereed** unless a review is cited. The repairs required by the second review are in [Part 2, §0](PART2.md#0-corrections).

## 1. The exact coupled test

### 1.1 The relation curve

A board with cells \(m+iS+jD\) has marks \(P_i=(m+iS,y_i)\) on \(E_D\). Fix a primitive word \(c=(c_-,c_0,c_+)\) with all \(c_i\ne0\). Put \(W=\sum c_i^2\), \(C_\epsilon=c_0+\epsilon_-c_-+\epsilon_+c_+\), \(\Delta_\epsilon=\epsilon_+c_+-\epsilon_-c_-\), and let \(z\) be the number of sign pairs with \(C_\epsilon=0\) (\(z\le1\) for a board word, and then \(\Delta_\epsilon\ne0\)).

The condition "\(\pm c_-P_-\pm c_0P_0\pm c_+P_+=O\) for some signs" depends only on \((m:D:S)\) and is one polynomial equation: the Kummer relation among the abscissae of \([c_i]P_i\). Its factor of largest degree is a form \(F_c(m,D,S)\in\mathbf Z[m,D,S]\), primitive; \(\Gamma_c=\{F_c=0\}\subset\mathbf P^2\). A board with a relation of magnitudes \(c\) on its \(D\)-axis is a point of \(\Gamma_c(\mathbf Q)\) with \(m>D+S>0\) and nine square cells.

**Exact computation** (16 words: the nine smallest, both words of norm five, \((1,6,5)\), \((1,7,6)\), \((2,5,7)\), \((3,4,7)\), \((3,7,4)\)).
\[
 \deg F_c=n_c:=2W-2-z,\qquad F_c\ \text{is even in }D .
\]
For \((2,3,5)\) and \((2,5,3)\): \(n_c=73\), in agreement with the curve report. The formula is **not proved here in general**; in §3 it is used for words on which it was not computed, and that is marked. [part3_curves.py](part3_curves.py) · [output](part3_curves.out) · [Kummer relation, heights tools](../effective/curves.py) · [Curve report](../profile-curves/PART2.md)

### 1.2 The three sides

**Exact computation on the same 16 words; the interpretation of each factor is proved here.** Let \(\Psi_C(m,D)\), for even \(C\ge4\), be the primitive form of degree \((C^2-4)/2\) whose roots \(m/D\) are the abscissae of the points of \(E_1\) of order dividing \(C\) and larger than two. Then, with integers \(A_c,B_c,E_c\):

| side | restriction of \(F_c\) | points, with multiplicity on that side | what a prime near the point is |
|---|---|---|---|
| \(S=0\) | \(A_c\,[m(m^2-D^2)]^{2-z}\prod_{C_\epsilon\ne0}\Psi_{\lvert C_\epsilon\rvert}(m,D)\) | \((C_\epsilon^2-4)/2\) simple points for each nonzero phase; the three points \(m+jD=0\), each \(2-z\) | a unit prime of the phase \(\epsilon\): the central mark has order dividing \(C_\epsilon\) modulo \(p\); a prime of the column content \(g'_j\) |
| \(D=0\) | \(B_c\,m^{2(c_0^2-1)}(m-S)^{2(c_-^2-1)}(m+S)^{2(c_+^2-1)}K_c(m,S)\) | the three points \(m+iS=0\), each \(2(c_i^2-1)\); \(4-z\) simple points | a prime of the row content \(g_i\); a prime of \(D_K:=D/(g_-g_0g_+)\) |
| \(m=0\) | \(E_c\,D^{u}S^{2-z}G_c(D,S)^2\) | \(m=D=0\): \(u\); \(m=S=0\): \(2-z\); \(\deg G_c\) points, each double | a prime of \(\gcd(m,D)=g_0\); of \(\gcd(m,S)=g'_0\); a prime of \(e\) prime to \(DS\) |

Here \(s^zK_c(1,s)\) is the norm of \(c_0\pm c_-(1-s)^{-1/2}\pm c_+(1+s)^{-1/2}\) cleared of denominators,
\[
 s^z K_c(1,s)=\big(c_0^2(1-s^2)-c_-^2(1+s)-c_+^2(1-s)\big)^2-4c_-^2c_+^2(1-s^2),
\]
and for odd \(c_0\): \(u=2(c_0^2-1)\), \(\deg G_c=c_-^2+c_+^2-1\); for even \(c_0\): \(u=2c_0^2\), \(\deg G_c=c_-^2+c_+^2-2\). In all 16 cases \(B_c=1\).

*Why these are the points.* On \(S=0\) the three marks coincide, so \(C_\epsilon P_0=O\) for the phase in which they are aligned; the points \(m+jD=0\) are where the common mark is of order two. On \(D=0\) the curve \(E_D\) is cuspidal and a mark with \(M_i\ne0\) lies in its additive group with parameter \(\pm M_i^{-1/2}\): the relation becomes \(\sum\pm c_iM_i^{-1/2}=0\), whose norm is \(K_c\); the factor \(s^z\) removed is the zero phase, which lies on \(S=0\). At \(M_i=D=0\) the mark \(P_i\) tends to a nonzero point \(\tau\) of \(E_1[c_i]\) in the coordinate \(M_i/D\) (there are none if \(|c_i|=1\)). On \(m=0\) the central mark is \((0,0)\) and \(P_-=[\pm i]P_+\) under the automorphism \([i](x,y)=(-x,iy)\), so \((c_+\pm ic_-)P_+=c_0\,(0,0)\); the local parameter there is \(e=\sqrt m\), which is why these points are double.

**Proposition 1.2 (proved here).** For every board with a relation of magnitudes \(c\) on its \(D\)-axis:
\[
 S\ \big|\ F_c(m,D,0),\qquad D^2\ \big|\ F_c(m,0,S),\qquad m\ \big|\ F_c(0,D,S).
\]
*Proof.* \(F_c(m,D,S)=0\), \(F_c\) has integer coefficients, and \(F_c\) is even in \(D\). \(\square\)

Read prime by prime with the table, these are: the first digit of every phase (Theorem A of the first report), now including the constant; the cusp relation at the primes of \(D\), to the modulus \(D^2\); and a statement on the primes of the central root, which I have not seen in the other reports:

**Corollary 1.2 (proved here).** Let \(c_0\) be odd and \(p\mid e\), \(p\nmid2DS(S^2-D^2)\). Then \(p\equiv1\bmod4\), and \(\gcd(c_+\pm ic_-,\ \pi-1)\ne1\) in \(\mathbf Z[i]\) for the Frobenius \(\pi\) of \(E_D\) at \(p\) and one of the two signs. If \(c_-^2+c_+^2\) is prime it divides \(\#E_D(\mathbf F_p)\).

*Proof.* Modulo \(p\): \(P_0=(0,0)\), \(x(P_-)=-x(P_+)\), \(y_-^2=-y_+^2\ne0\), so \(-1\) is a square and \(P_-=[\pm i]P_+\). The relation gives \(\alpha P_+=(0,0)\), \(\alpha=\pm c_+\pm ic_-\) of odd norm. \(E_D(\mathbf F_p)\cong\mathbf Z[i]/(\pi-1)\). If \(\alpha\) were prime to \(\pi-1\) it would act invertibly, and \(P_+\) would be the unique point with annihilator \((1+i)\), which is \((0,0)\); but \(x(P_+)=S\not\equiv0\). \(\square\)

The constant \(A_c\) carries the part of Theorem A that is not a division polynomial. In the 16 words \(A_c=\pm2^a\cdot(\text{odd part of }\Delta\text{ of the zero phase, or }1)\): \(56\) for \((2,3,5)\) (\(\Delta=7\)), \(8\) for \((2,5,3)\) and \((1,6,5)\), \(40\) for \((1,7,6)\) and \((3,4,7)\), \(72\) for \((2,5,7)\), \(16\) for \((3,7,4)\). This agrees with the zero-phase entries of the table in Part 2, and with its dyadic column: for the two words of norm five \(\Psi_4,\Psi_6,\Psi_{10}\) have odd leading coefficients \(1,3,5\), so they are odd at \(m\) odd, \(D\) even, and the divisibility gives \(v_2(S)\le3\), hence \(v_2(S)=3\); for \((3,7,4)\) it allows \(v_2(S)=4\), the value in the table. **This is an independent derivation of those entries.** [Part 2, §2.2](PART2.md#22-the-table)

### 1.3 The digits are the Taylor expansion

**Proved here, in outline.** Write \(F_c(m,D,S)=\sum_{k\ge0}F_k(m,D)S^k\). The equation modulo \(S^{k+1}\) is
\[
 F_0\equiv0\ (S),\qquad F_0/S\equiv-F_1\ (S),\qquad\dots
\]
At a unit prime \(p^s\,\|\,S\) of the phase \(\epsilon\) the point \(m/D\) is \(p\)-adically within \(p^{-s}\) of a root \(\xi_\tau\) of \(\Psi_{|C_\epsilon|}\), and the board lies on the branch of \(\Gamma_c\) through \((\xi_\tau,0)\). That branch is transversal to \(S=0\): along it \([C_\epsilon]P_0=-(c_-\epsilon_-T_-+c_+\epsilon_+T_+)\), and by Proposition 1 of the first report the right side has formal parameter \(-\Delta_\epsilon S/(2y_0)\) plus a term of order \(S^2\) with the factor \(3m^2-D^2\). So the congruences of the first report modulo \(p^{2s}\), \(p^{3s}\), \(p^{5s}\) are the first coefficients of that branch, and the range condition of its Corollary 1.2 is the statement of which coefficient leads. Taken over all primes of \(S\) at once they are the equation modulo \(S^2,S^3,\dots\).

**So the coupled test "one integer \(S\) for the four phases" is exactly: \(F_c(m,D,S)=0\).** The coupling is visible already modulo \(S^2\): the cofactor \(F_0(m,D)/S\), which contains the other three phase factors and the contents, is prescribed modulo \(S\) by \((m,D)\). There is no further condition to extract from the local identity: a triple \((m,D,S)\) satisfying all the digit congruences to all orders satisfies the equation.

### 1.4 Sizes: the phases are determined by the row contents

**Proved here.** Let \(g_i=\gcd(M_i,D)\), \(N_\epsilon\) the phase factors, \(k_\epsilon=\tfrac12\log N_\epsilon\), \(K_S=\sum k_\epsilon\), \(L=\log e\).

(a) \(\widehat h(P_i)=\tfrac12\log(M_i/g_i)+O(1)\), with an absolute constant: \(E_D\) is a twist of \(E_1\), the twist preserves the canonical height, on the fixed curve \(E_1\) the canonical height is half the height of the abscissa up to \(O(1)\) over \(\overline{\mathbf Q}\), and the abscissa is \(M_i/D\).

(b) The relation gives \(2c_ic_jG_{ij}=c_k^2h_k-c_i^2h_i-c_j^2h_j\) for the Gram matrix of the marks. So **the Gram matrix of a deficient axis is determined by its three row contents.**

(c) The size model of the first report (refereed there) writes each pairing as \(2G_{ij}=-\sum_\epsilon\epsilon_i\epsilon_jk_\epsilon+a_{ij}\), with an archimedean term \(|a_{ij}|\le\tfrac12\log(m/S)+O(1)\) and bounded terms dropped. The four sign characters are independent, so
\[
 4k_\epsilon=K_S-\sum_{i<j}\epsilon_i\epsilon_j\,(2G_{ij}-a_{ij}).
\]
**The masses of the four phases are determined by the three row contents, \(K_S\) and the archimedean terms.** In particular
\[
 \sum_\epsilon C_\epsilon^2\,k_\epsilon=W\,K_S+2\sum_ic_i^2\,\widehat h(P_i)+O\big(\|c\|^2\log(m/S)\big)+O(1).
\]
The zero phase has \(k_\epsilon=O(\log\|c\|)\), which is one linear equation among \(\log g_-,\log g_0,\log g_+,K_S\). [First report, §3.2](REPORT.md)

### 1.5 The unique leading-order profile

**Proved here from the standard height machine; asymptotic, the constant in \(O(\sqrt L)\) is not computed.** On the normalisation of \(\Gamma_c\), heights with respect to two divisors of the same degree differ by \(O(\sqrt h)+O(1)\) (their difference has degree zero). The board is a point of height \(\log m=2L\) with respect to a line. For a boundary point \(b\) on a side (a Galois orbit of them), the sum of \(v_p(\text{coordinate})\log p\) over the primes at which the board is \(p\)-adically close to \(b\) is the multiplicity of \(b\) on that side times the finite part of the height of \(b\), up to \(O(1)\) in total; the archimedean local height is bounded below and is large only if the real point \((D/m,S/m)\) is close to \(b\). Hence every mass of §1.2 is its multiplicity times \(2L/n_c\), minus an archimedean deficit, up to \(O(\sqrt L)\):
\[
\begin{aligned}
 \log N_\epsilon&=\frac{C_\epsilon^2-4}{n_c}L,&\log g'_j&=\frac{2(2-z)}{n_c}L,&K_S&=\Big(1-\frac{3(2-z)}{n_c}\Big)L,\\
 \log g_i&=\frac{4(c_i^2-1)}{n_c}L,&\log D_K&=\frac{2(4-z)}{n_c}L,&\widehat h(P_i)&=\Big(1-\frac{2(c_i^2-1)}{n_c}\Big)L .
\end{aligned}
\]
(The first vanishes for \(|C_\epsilon|=2\): the empty phases of Theorem A.) The deficits are \(\log(m/S)\), taken from the one boundary point of \(S=0\) that the real point approaches, and \(\log(m/D)\) likewise on \(D=0\); each is at most the multiplicity of that point times \(2L/n_c\). When \(S\) and \(D\) are both \(m^{1-o(1)}\) the profile has no free parameter. In that case the limiting height form on the marked lattice is
\[
 n_c\,\widehat h(v)/L\ \to\ 2\big(W|v|^2-(c\cdot v)^2\big)-\sum_{C_\epsilon=0}(\sigma_\epsilon\cdot v)^2,\qquad\sigma_\epsilon=(\epsilon_-,1,\epsilon_+),
\]
in the basis in which the relation has positive coefficients: for \(z=0\) the marks behave like the projections of an orthonormal basis to \(c^\perp\).

**Two checks of the multiplicities (exact).** (i) The profile satisfies the Gram relation of §1.4 identically: with the masses above, \(2h_ic_i+c_iK_S=\sum_\epsilon\epsilon_ik_\epsilon C_\epsilon\) reduces to \(c_i(6W-4c_i^2-8)=2c_i(3W-2c_i^2-4)\). This ties the multiplicities on \(S=0\) (phases) to those on \(D=0\) (row contents), which were computed separately. Verified with exact fractions on all 14,560 full-support residual words. (ii) The two sides meeting at a vertex give the same mass: \(g_0=\gcd(m,D)\) has multiplicity \(2(c_0^2-1)\) on \(D=0\) and on \(m=0\) (odd \(c_0\)), and \(g'_0=\gcd(m,S)\) has \(2-z\) on both.

**The size model at the profile (exact fractions for the equalities, floating point for the inequalities).** The profile was inserted in the linear model of the first report at its strongest level (all refereed inequalities and Theorems A and B), for every full-support residual word:

| words | Gram relation and identity of §1.4 fail | equalities of the model fail | words with a violated inequality |
|---:|---:|---:|---:|
| 14,560 | 0 | 0 | 0 |

Equality holds in the rows that are identities at the profile (\(\sum h_i=2+K_D\) when \(\log D=2L\); \(k_\epsilon=0\) for \(|C_\epsilon|\le2\); zero archimedean terms), and in the floor \(\widehat h\ge K_D\), which the profile attains exactly when \(z=0\) and two magnitudes are equal (188 words, for instance \((1,1,38)\) and \((4,7,7)\)): \(n_c\widehat h(v)/L\ge4-6/W\) for every lattice vector, and \(=2|c\times v|^2\ge4\) for \(z=0\). For the words of norm at most ten the smallest remaining slack is listed in §3; for \((2,3,5)\) it is \(3/73\), the three column contents. [part3_profile.py](part3_profile.py) · [output](part3_profile.out)

**Consequence.** The profile is the shape that any board of the word has, up to \(O(\sqrt L)\), and none of the size inequalities available (the refereed estimates and Theorems A and B, as collected in the model) fails at it. So these inequalities, in any combination, exclude no full-support residual word at leading order. An inequality outside the model that failed at the profile by a margin proportional to \(L\) would exclude the word for all large \(e\); I know of none. Otherwise an exclusion by sizes has to come from the error term, for which no bound is computed here; for the 188 words on the floor it would be decided there.

### 1.6 What the relaxations dropped

Against the exact statement, the linear and semidefinite models of the first report dropped:

1. **Equalities.** They kept \(K_D\le h_i\le1\), \(\sum h_i\ge2+K_D\), \(k_\epsilon\ge0\). The truth is \(h_i=L-\tfrac12\log g_i\), \(\sum_\epsilon\log N_\epsilon+\sum_j\log g'_j=\log S\), \(\sum_i\log g_i+\log D_K=\log D\), and one fixed value for each of these masses. Their feasible set is a polytope of positive dimension; the truth is one point of it, with two archimedean parameters.
2. **The row contents and the central root.** The models had no variable for \(g_i\) or for the factorisation of \(m\). The contents carry most of \(D\): for \((2,3,5)\), \(g_-g_0g_+\approx D^{70/73}\).
3. **Atoms.** A mass is a product of prime powers, and the primes are restricted: a unit prime of \(S\) is at least 11 and has a central order dividing \(C_\epsilon\); a prime of \(g_i\) needs a point of order dividing \(c_i\) with rational abscissa on a twist of \(E_1\) modulo \(p\); a prime of \(D_K\) divides \(K_c(m,S)\); a prime of \(e\) satisfies Corollary 1.2. The models used real numbers.
4. **Digits.** The models contain no congruence. All of them are in \(F_c=0\) (§1.3).
5. **The nine squares.** Each column is a progression of three squares with difference \(S\), so \(S=4k_j^2p_jq_j(p_j^2-q_j^2)\) in three ways, and likewise \(D\) in three ways by rows. The size models used this only through the Gram estimates.

## 2. The two words of norm five

Orientation: the coefficient 2 is on \(P_-=(m-S,\cdot)\); the list word also stands for its mirror image, which is obtained by \(S\mapsto-S\), so in this section \(S\) may have either sign and \(|S|\) is the step. All sizes are in units of \(L=\log e\), up to \(O(\sqrt L)\) and the two archimedean deficits.

### 2.1 The data

| | \((2,3,5)\) | \((2,5,3)\) |
|---|---|---|
| signed sums; zero phase | \(10,6,0,-4\); \(\Delta=7\) | \(10,6,4,0\); \(\Delta=1\) |
| \(\deg F_c\); \(F_c(1,0,0)\) | 73; \(-840\) | 73; \(120\) |
| side \(S=0\) | \(56\,m(m^2-D^2)\,\Psi_4\Psi_6\Psi_{10}\) | \(8\,m(m^2-D^2)\,\Psi_4\Psi_6\Psi_{10}\) |
| side \(D=0\) | \(m^{16}(m-S)^{6}(m+S)^{48}K\), \(K=81S^3-378S^2m+1201Sm^2-840m^3\) | \(m^{48}(m-S)^{6}(m+S)^{16}K\), \(K=625S^3-250S^2m-431Sm^2+120m^3\) |
| side \(m=0\) | \(D^{16}\,S\,G^2\), \(G\) irreducible of degree 28 | \(D^{48}\,S\,G^2\), \(G\) irreducible of degree 12 |
| \(\alpha=c_+\pm ic_-\); its norm | \(5\pm2i\); 29 | \(3\pm2i\); 13 |
| phase factors \(N_{10},N_6,N_4\) | \(96/73,\ 32/73,\ 12/73\) | the same |
| column contents, each | \(2/73\) | \(2/73\) |
| row contents \(g_-,g_0,g_+\) | \(12/73,\ 32/73,\ 96/73\) | \(12/73,\ 96/73,\ 32/73\) |
| \(D_K=D/(g_-g_0g_+)\) | \(6/73\) | \(6/73\) |
| heights of the marks | \(67/73,\ 57/73,\ 25/73\) | \(67/73,\ 25/73,\ 57/73\) |
| least height on the lattice | \(6/73\) | \(6/73\) |

Here \(\Psi_4=(m^2+D^2)(m^4-6m^2D^2+D^4)\), \(\deg\Psi_6=16\), \(\deg\Psi_{10}=48\); \(6+16+48+3=73\). Both values \(F_c(1,0,0)\) agree with the curve report.

### 2.2 What remains for \((2,3,5)\)

A board with this word is a triple \((m,D,S)\), \(m=e^2\), with nine square cells and:

1. **The equation.** \(F_{235}(m,D,S)=0\).
2. **The step \(S\).** \(S\mid56\,m(m^2-D^2)\Psi_4(m,D)\Psi_6(m,D)\Psi_{10}(m,D)\). Hence \(v_2(S)=3\). \(v_3(S)=1\), with 3 in the phase \(C=6\) (Part 2; consistent: the leading coefficient of \(\Psi_6\) is 3 and \(3\mid D\)). The prime 7 can divide \(S\) only together with a cell. Every other prime power \(p^s\,\|\,S\) with unit cells has \(p\ge11\) and divides one of \(\Psi_4,\Psi_6,\Psi_{10}\) at \((m,D)\), to the exponent \(s+v_p(\Delta_\epsilon)\) in the range of the first report. Sizes: \(N_{10}\approx m^{48/73}\), \(N_6\approx m^{16/73}\), \(N_4\approx m^{6/73}\), each column content \(\approx m^{1/73}\).
3. **The step \(D\).** \(D^2\mid m^{16}(m-S)^6(m+S)^{48}\,(81S^3-378S^2m+1201Sm^2-840m^3)\). Every prime of \(D_K\) divides the cubic form to at least twice its exponent in \(D\). Sizes: \(g_-\approx m^{6/73}\), \(g_0\approx m^{16/73}\), \(g_+\approx m^{48/73}\), \(D_K\approx m^{3/73}\).
4. **The prime 43.** \(43\mid D_K\): the only residue disc of the curve report at 43 is \((D/m,S/m)\equiv(0,3)\), which is the boundary point of the side \(D=0\) at the root \(\rho\equiv3\) of the cubic (\(K(1,3)=1548=36\cdot43\)); its refinement \(S/m\equiv1078\bmod43^2\) is the lift of that root, as item 3 requires (checked: the root above 3 modulo \(43^2\) is 1078). So \(S/m\equiv\rho\bmod43^{2v_{43}(D)}\).
5. **Row contents** (full-support report, as stated there): the content of the coefficient-2 row has its square dividing the ordinate of that mark; the primes of the content of the coefficient-3 row are \(\equiv1\bmod12\). Seen from the side \(D=0\): at a prime of \(g_i\) the ratio \(M_i/D\) reduces to the abscissa of a nonzero point of \(E_1[c_i]\); for the coefficient-5 row this needs a root of the 5-division polynomial modulo \(p\).
6. **The central root.** Every prime \(p\mid e\) prime to \(2DS(S^2-D^2)\) is \(\equiv1\bmod4\) and has \(29\mid\#E_D(\mathbf F_p)\); the part of \(m\) made of such primes is \(\approx m^{56/73}\); \(\gcd(m,D)=g_0\), \(\gcd(m,S)\approx m^{1/73}\).
7. **Heights.** \(\widehat h(P_-),\widehat h(P_0),\widehat h(P_+)\approx(67,57,25)L/73\); the marked lattice has a vector of height \(\approx6L/73\) and covolume\(^2\) \(\approx2L^2/73\); with the refereed class floor, \(\operatorname{sf}(D)\le m^{6/73+o(1)}\).

[Curve report, discs at 43](../profile-curves/PART2.md) · [Full-support report](../full-support/REPORT.md)

### 2.3 What remains for \((2,5,3)\)

The same list with: \(S\mid8\,m(m^2-D^2)\Psi_4\Psi_6\Psi_{10}(m,D)\), so again \(v_2(S)=3\), \(v_3(S)=1\) in the phase \(C=6\), and no prime in the zero phase; \(D^2\mid m^{48}(m-S)^6(m+S)^{16}(625S^3-250S^2m-431Sm^2+120m^3)\); row contents \(g_-\approx m^{6/73}\), \(g_0\approx m^{48/73}\), \(g_+\approx m^{16/73}\), the primes of the coefficient-3 row \(\equiv1\) or \(23\bmod24\) (full-support report); every prime of \(e\) prime to \(2DS(S^2-D^2)\) is \(\equiv1\bmod4\) with \(13\mid\#E_D(\mathbf F_p)\), and that part of \(m\) is \(\approx m^{24/73}\); heights \((67,25,57)L/73\).

The discs of the curve report are of two kinds. At 43 they are \((D/m,S/m)\equiv(\pm20,20)\), interior points: nothing in this part applies beyond the equation. At 11 they are \((\pm3,0)\): **every \((2,5,3)\)-board has \(11\mid S\)**, and since \(E_D(\mathbf F_{11})\cong\mathbf Z/2\times\mathbf Z/6\) for every \(D\), the central mark has order 3 or 6 there, so 11 is a unit prime of the phase \(C=6\) (the three rows are \((9,1,4)\) modulo 11). The discs at 67 and 283 are interior.

### 2.4 Is there a contradiction?

**No.** Each condition is met by the others:

- the sizes of §2.1 satisfy the Gram identity and every inequality of the size model (§1.5), the tightest being the column contents;
- the 43-adic disc of \((2,3,5)\) is a point of the side \(D=0\) and needs \(D_K\ge43\), which the profile provides (\(D_K\approx m^{3/73}\)); with an explicit error term this would be a lower bound for \(e\) of the shape \(\tfrac{6}{73}L+O(\sqrt L)\ge\log43\), and without one it is nothing;
- the row-content restrictions concern the primes of the contents, and the profile requires nontrivial contents exactly in the rows with \(|c_i|\ge2\): "\(|c_i|=1\Rightarrow g_i=1\)" of the full-support report is the multiplicity \(2(c_i^2-1)=0\);
- the dyadic and triadic digits are contained in the constants and leading coefficients of the side \(S=0\) (§1.2).

So the coupled test does not exclude \((2,3,5)\) or \((2,5,3)\). What it produces is the reduction of the depth route to the curves \(\Gamma_{235}\), \(\Gamma_{253}\): every digit and every size is a statement about one of their rational points. The curve report finds their quotients of least genus to be of genus 25 with no certified rank; that is where an exclusion has to come from.

## 3. The words of norm at most ten

**Formulae of §1.5; the curve itself was computed for the first seven rows only.** Sizes are numerators over \(n\), in units of \(L\). "Least height" is the minimum of the limiting form on the lattice (complete enumeration). \(N(\alpha)=c_-^2+c_+^2\) is the modulus of Corollary 1.2 when \(c_0\) is odd. The last column is the smallest slack of the size model at the profile outside the identity rows; it is positive for every word.

| word | \(n\) | \(z\) | row contents \(g_-,g_0,g_+\) | \(D_K\) | phase factors, \(\lvert C\rvert\): mass | column content, each | heights of the marks | least height | attained at | \(N(\alpha)\) | smallest slack |
|---|---:|---:|---|---:|---|---:|---|---:|---|---:|---:|
| (2,3,5) | 73 | 1 | 12, 32, 96 | 6 | 10: 96; 6: 32; 4: 12; 0: 0 | 2 | 67, 57, 25 | 6 | (-1, -2, -3) | 29 | 0.0411 |
| (2,5,3) | 73 | 1 | 12, 96, 32 | 6 | 10: 96; 6: 32; 4: 12; 0: 0 | 2 | 67, 25, 57 | 6 | (-1, -3, -2) | 13 | 0.0411 |
| (1,6,5) | 121 | 1 | 0, 140, 96 | 6 | 12: 140; 10: 96; 2: 0; 0: 0 | 2 | 121, 51, 73 | 6 | (-1, -5, -4) | 26 | 0.0248 |
| (1,7,6) | 169 | 1 | 0, 192, 140 | 6 | 14: 192; 12: 140; 2: 0; 0: 0 | 2 | 169, 73, 99 | 6 | (0, -1, -1) | 37 | 0.0178 |
| (2,5,7) | 153 | 1 | 12, 96, 192 | 6 | 14: 192; 10: 96; 4: 12; 0: 0 | 2 | 147, 105, 57 | 6 | (-1, -3, -4) | 53 | 0.0196 |
| (3,4,7) | 145 | 1 | 32, 60, 192 | 6 | 14: 192; 8: 60; 6: 32; 0: 0 | 2 | 129, 115, 49 | 6 | (-2, -3, -5) | 58 | 0.0207 |
| (3,7,4) | 145 | 1 | 32, 192, 60 | 6 | 14: 192; 8: 60; 6: 32; 0: 0 | 2 | 129, 49, 115 | 6 | (-2, -5, -3) | 25 | 0.0207 |
| (4,7,7) | 226 | 0 | 60, 192, 192 | 8 | 18: 320; 10: 96; 4: 12 | 4 | 196, 130, 130 | 4 | (-3, -5, -5) | 65 | 0.0265 |
| (6,1,7) | 169 | 1 | 140, 0, 192 | 6 | 14: 192; 12: 140; 2: 0; 0: 0 | 2 | 99, 169, 73 | 6 | (-1, 0, -1) | 85 | 0.0178 |
| (6,5,7) | 218 | 0 | 140, 96, 192 | 8 | 18: 320; 8: 60; 6: 32; 4: 12 | 4 | 148, 170, 122 | 12 | (-5, -4, -6) | 85 | 0.0275 |
| (1,3,8) | 146 | 0 | 0, 32, 252 | 8 | 12: 140; 10: 96; 6: 32; 4: 12 | 4 | 146, 130, 20 | 18 | (0, -1, -2) | 65 | 0.0411 |
| (3,5,8) | 193 | 1 | 32, 96, 252 | 6 | 16: 252; 10: 96; 6: 32; 0: 0 | 2 | 177, 145, 67 | 6 | (-2, -3, -5) | 73 | 0.0155 |
| (3,8,5) | 193 | 1 | 32, 252, 96 | 6 | 16: 252; 10: 96; 6: 32; 0: 0 | 2 | 177, 67, 145 | 6 | (-2, -5, -3) | 34 | 0.0155 |
| (5,3,8) | 193 | 1 | 96, 32, 252 | 6 | 16: 252; 10: 96; 6: 32; 0: 0 | 2 | 145, 177, 67 | 6 | (-3, -2, -5) | 89 | 0.0155 |
| (1,9,2) | 170 | 0 | 0, 320, 12 | 8 | 12: 140; 10: 96; 8: 60; 6: 32 | 4 | 170, 10, 164 | 10 | (0, -1, 0) | 5 | 0.0353 |
| (2,1,9) | 170 | 0 | 12, 0, 320 | 8 | 12: 140; 10: 96; 8: 60; 6: 32 | 4 | 164, 170, 10 | 10 | (0, 0, -1) | 85 | 0.0353 |
| (4,5,9) | 241 | 1 | 60, 96, 320 | 6 | 18: 320; 10: 96; 8: 60; 0: 0 | 2 | 211, 193, 81 | 6 | (-1, -1, -2) | 97 | 0.0124 |
| (4,7,9) | 290 | 0 | 60, 192, 320 | 8 | 20: 396; 12: 140; 6: 32; 2: 0 | 4 | 260, 194, 130 | 18 | (-2, -4, -5) | 97 | 0.0207 |
| (4,9,5) | 241 | 1 | 60, 320, 96 | 6 | 18: 320; 10: 96; 8: 60; 0: 0 | 2 | 211, 81, 193 | 6 | (-1, -2, -1) | 41 | 0.0124 |
| (4,9,7) | 290 | 0 | 60, 320, 192 | 8 | 20: 396; 12: 140; 6: 32; 2: 0 | 4 | 260, 130, 194 | 18 | (-2, -5, -4) | 65 | 0.0207 |
| (5,4,9) | 241 | 1 | 96, 60, 320 | 6 | 18: 320; 10: 96; 8: 60; 0: 0 | 2 | 193, 211, 81 | 6 | (-1, -1, -2) | 106 | 0.0124 |
| (7,2,9) | 265 | 1 | 192, 12, 320 | 6 | 18: 320; 14: 192; 4: 12; 0: 0 | 2 | 169, 259, 105 | 6 | (-4, -1, -5) | 130 | 0.0113 |
| (7,8,9) | 386 | 0 | 192, 252, 320 | 8 | 24: 572; 10: 96; 8: 60; 6: 32 | 4 | 290, 260, 226 | 12 | (-6, -7, -8) | 130 | 0.0155 |
| (7,9,8) | 386 | 0 | 192, 320, 252 | 8 | 24: 572; 10: 96; 8: 60; 6: 32 | 4 | 290, 226, 260 | 12 | (-6, -8, -7) | 113 | 0.0155 |
| (1,10,7) | 298 | 0 | 0, 396, 192 | 8 | 18: 320; 16: 252; 4: 12; 2: 0 | 4 | 298, 100, 202 | 22 | (0, -1, -1) | 50 | 0.0201 |
| (3,5,10) | 266 | 0 | 32, 96, 396 | 8 | 18: 320; 12: 140; 8: 60; 2: 0 | 4 | 250, 218, 68 | 10 | (-2, -3, -6) | 109 | 0.0226 |
| (3,10,7) | 313 | 1 | 32, 396, 192 | 6 | 20: 396; 14: 192; 6: 32; 0: 0 | 2 | 297, 115, 217 | 6 | (-2, -7, -5) | 58 | 0.0096 |
| (5,3,10) | 266 | 0 | 96, 32, 396 | 8 | 18: 320; 12: 140; 8: 60; 2: 0 | 4 | 218, 250, 68 | 10 | (-3, -2, -6) | 125 | 0.0226 |
| (7,3,10) | 313 | 1 | 192, 32, 396 | 6 | 20: 396; 14: 192; 6: 32; 0: 0 | 2 | 217, 297, 115 | 6 | (-5, -2, -7) | 149 | 0.0096 |

The three two-support words \((0,5,1)\), \((0,5,7)\), \((1,0,7)\) are not in the table: with one coefficient zero the relation involves two marks, the relation curve is rational (\(S\) is a rational function of \(m/D\)) and the boundary structure is different. Two of them are reported excluded elsewhere.

Reading: for every word with a zero phase the lattice has a vector of height \(6L/n\) and \(D_K\approx m^{3/n}\); the row of the largest coefficient carries a content of size \(m^{2(c_i^2-1)/n}\), which is \(m^{48/73}\) for the two words of norm five; the phase of the largest signed sum carries most of \(S\). None of these is in conflict with a refereed inequality.

## 4. Files, reproduction, evidence

~~~sh
# needs cypari2 and python-flint (the environment of squares/effective/curves.py); about 10 s
nice -n 19 python3 -B squares/depth/part3_curves.py --five --words "1,6,5;1,7,6;2,5,7;3,4,7;3,7,4"
# needs numpy and scipy (through phase_lp.py); about 1 min
nice -n 19 python3 -B squares/depth/part3_profile.py
~~~

| Claim | Level |
| --- | --- |
| Degree \(2W-2-z\), evenness in \(D\), the three side factorisations, the constants \(A_c\), \(B_c=1\) | exact computation on 16 words; not proved in general |
| Proposition 1.2 | proved here (immediate from the equation) |
| Corollary 1.2 (primes of \(e\)) | proved here, unrefereed |
| §1.3 (digits as Taylor coefficients) | proved here in outline, from Proposition 1 of the first report (refereed) |
| §1.4 (a)–(c) | proved here; (c) uses the pairing decomposition of the size model (refereed in the first review) |
| §1.5 profile | standard height machine; asymptotic, error constant not computed; unrefereed |
| Gram relation at the profile | algebraic identity; exact check on 14,560 words |
| Size model at the profile | 0 violations on 14,560 words; inequalities in floating point with margins listed |
| §2.2–2.3 items 4, 5 and the discs | quoted from the curve and full-support reports at their own evidence levels; the identification of the 43-adic disc of \((2,3,5)\) with a boundary point is checked here |
| §3 table beyond the first seven rows | formulae, not recomputed curves |

**Cross-checks kept in the replay.** \(F_c(1,0,0)=-840,\ 120\) against the curve report; the constants \(A_c\) against the zero-phase and dyadic columns of Part 2; the 43-adic root 1078; the Gram identity, which links two sides computed separately.

**Not done.** A general proof of the degree and side formulae. An explicit constant in \(O(\sqrt L)\); with one, items such as \(D_K\ge43\) would give lower bounds for \(e\), and the 188 words on the floor \(\widehat h\ge K_D\) could be examined. The two-support words. The side \(m=0\) for even \(c_0\) is computed only on three small words.

**Open.** Any exclusion of \((2,3,5)\) or \((2,5,3)\).

**Suggested next steps.**

1. Use Proposition 1.2 and Corollary 1.2 as sieve conditions in the curve work on the two words: \(43\mid D\) and the cubic congruence modulo \(43^2\) for \((2,3,5)\); \(11\mid S\) in the phase \(C=6\) for \((2,5,3)\); \(29\) (resp. \(13\)) dividing \(\#E_D(\mathbf F_p)\) at the primes of \(e\).
2. If an effective comparison of heights on \(\Gamma_c\) is wanted, do it on the genus-25 quotient, where the degrees are smaller.
3. The depth route has no further door: the remaining work on these words is on the curves.
