# The depth identity beyond its first digit, and the global inequality it gives

**Outcome: a precise obstruction, not the theorem.** The identity is true and is proved below at every prime of the opposite step, with one more digit than the sieve uses. The global inequality it gives is also true. As a test on relation profiles it is **vacuous**: at leading order in \(\log e\) it excludes none of the 20,349 single-axis survivors of norm at most 74, and none of the 14,663 profiles left by the strengthened sieve. The reason is exact and is stated in §3: the inequality is the positivity of the remaining local heights of the rational point \([C]P_0\), it has a slack factor \(C^2\ge16\) wherever a phase carries primes, and on the two-support family of the heights report it holds with a slack of 20 to 25 while both sides exceed 2,000. Rank one is excluded on each axis without the third-party paper, but by the refereed Gram estimate alone, not by this identity (§4).

**What is new here**, as far as the files of this repository go:

- the identity as an exact congruence modulo \(p^{3s}\) at good primes, and the statement that it is the *complete* content of a relation at a prime of the opposite step (§1.2);
- the formulation of the whole opposite step as four pairwise coprime phase factors, each of which is a common divisor of the denominators of a rank-two lattice of rational points, of index \(|C_\epsilon|\) in the marked lattice (§2); the height, lattice and Hermite forms of the inequality; a two-sided bound for the covolume of the marked lattice;
- the verdict on the inequality (§3), with the computation on the table and the test on the family \(E_{4896}\);
- the identification of the missing input as an elliptic greatest-common-divisor bound for two independent points (§3.4).

Statements that also appear in the parallel reports of the same day are marked as such; they were derived independently here and agree.

Labels: **proved here** (awaiting independent review), **refereed elsewhere** (with the review), **unrefereed elsewhere** (a parallel report), **exact computation**, **numerical**, **conditional**, **open**.

## 0. Setting

**Refereed elsewhere.** A primitive board has cells \(m+iS+jD\), \(i,j\in\{-1,0,1\}\), \(m=e^2>D+S\), \(D,S>0\), \(\gcd(m,D,S)=1\), \(24\mid D,S\), all nine roots prime to six. Put \(M_i=m+iS\), \(N_j=m+jD\), \(g_i=\gcd(M_i,D)\), \(g'_j=\gcd(N_j,S)\), \(F_S=S/\prod_jg'_j=\exp(2K_S)\), \(K_D=\tfrac12\log(D/\prod_ig_i)\), \(L=\log e\). The marks \(P_i=(M_i,y_i)\) lie on \(E_D:y^2=f(x)\), \(f(x)=x^3-D^2x\); fix \(y_i>0\). They are nonzero rational doubles and the group they generate is torsion-free. With \(\widehat h\sim h(x)/2\), every nonzero rational double \(R\) of \(E_D\) satisfies \(\widehat h(R)=\tfrac12h(X(R))+\xi(R)\), \(X=x/D\), \(0\le\xi\le\tfrac13\log2\). [Theorem §§1–2](../THEOREM.md) · [Standalone review](../../reviews/squares-theorem/REVIEW.md)

**Notation.** The parameter at the origin is \(z=-x/y\) on the physical model \(E_D\). For a prime \(p\) and \(r\ge1\), \(E^{(r)}=\{O\}\cup\{v_p(z)\ge r\}=\{O\}\cup\{v_p(x)\le-2r\}\) is the subgroup of formal depth at least \(r\); the *depth* of a point of \(E^{(1)}\) is \(v_p(z)\). For a prime \(p\mid S\) write \(s=v_p(S)\) and \(l=\max_jv_p(N_j)\); the prime occurs in \(F_S\) exactly when \(l<s\), with exponent \(s-l\).

Suppose the \(D\)-axis has an exact relation \(\sum_ic_iP_i=O\), \(c\in\mathbf Z^3\) primitive. For signs \(\epsilon=(\epsilon_-,\epsilon_+)\), \(\epsilon_0=1\), put
\[
 C_\epsilon=c_0+\epsilon_-c_-+\epsilon_+c_+,\qquad
 \Delta_\epsilon=\epsilon_+c_+-\epsilon_-c_-,\qquad
 \Sigma_\epsilon=\epsilon_+c_++\epsilon_-c_-=C_\epsilon-c_0 .
\]
Every \(C_\epsilon\) is even (parity, refereed), \(\sum_\epsilon C_\epsilon^2=4W\) with \(W=c_-^2+c_0^2+c_+^2\), and \(\sum_\epsilon|C_\epsilon|=\max(4\|c\|_\infty,2\|c\|_1)\in[4\|c\|_\infty,6\|c\|_\infty]\).

**Three facts used throughout.**

- **F1 (formal group).** The formal group law of \(y^2=x^3+a_4x\) in the parameter \(z\) is \(z_1+z_2+{}\)terms of degree \(4k+1\), \(k\ge1\), with coefficients in \(a_4^k\mathbf Z\): the law has coefficients in \(\mathbf Z[a_1,\dots,a_6]\) and is homogeneous when \(a_i\) has weight \(i\) and \(z\) weight \(-1\). Hence for \(P,Q\in E^{(r)}\), \(z(P+Q)\equiv z(P)+z(Q)\bmod p^{5r+2v_p(D)}\), and \(v_p(z([n]P))=v_p(z(P))+v_p(n)\) for every prime \(p\), every \(n\ne0\), every \(r\ge1\) (multiplication by a unit keeps the depth, multiplication by \(p\) raises it by exactly one because \(r+1<5r\); induct on \(v_p(n)\)). [Silverman, AEC, IV §§1–2](https://doi.org/10.1007/978-0-387-09494-6)
- **F2 (secant).** For finite \(P_1\ne\pm P_2\) let \(\lambda=(y_1+y_2)/(x_1-x_2)\) and \(x_3=\lambda^2-x_1-x_2=x(P_1-P_2)\). Then
 \[ z(P_1-P_2)=\frac{x_3}{\lambda(x_3-x_2)-y_2}=\frac1\lambda\Big(1-\frac{x_2}{x_3}-\frac{y_2}{\lambda x_3}\Big)^{-1}. \]
 This is the chord through \(P_1\) and \(-P_2\); the third point is \((x_3,\lambda(x_3-x_2)-y_2)\).
- **F3 (smooth cusp).** If \(p\mid D\) and \(x,y\) are units, the point lies in the group \(E_0\) of points of nonsingular reduction, \(E_0/E^{(1)}\) is the additive group of \(\mathbf F_p\) (odd \(p\)), and \(v_p(z([n]P))=v_p(n)\) when \(z(P)\) is a unit. **Refereed elsewhere.** [Theorem §3](../THEOREM.md#3-further-one-axis-estimates)

## 1. The local identity

Everything in §1 is **proved here** unless marked. §§1.4–1.5 overlap with [the profile report, §2](../profiles/REPORT.md) (**unrefereed elsewhere**), which obtains the same valuations at 2 and 3 from a cusp logarithm; the two derivations are independent.

### 1.1 Alignment and the three differences

Let \(p\mid S\) with \(l<s\). There are unique signs \(\epsilon_\pm=\epsilon_\pm(p)\), the **phase** of \(p\), such that the aligned ordinates \(y_i'=\epsilon_iy_i\) agree with \(y_0\) more closely than their size:

| prime | condition defining \(\epsilon_i\) | then |
| --- | --- | --- |
| \(p\) odd, \(l=0\) (unit ordinate; \(p\nmid D\) or \(p\mid D\)) | \(y_i'\equiv y_0\bmod p\) | \(y_i'\equiv y_0\bmod p^s\) |
| \(p\) odd, \(p\nmid D\), \(0<l<s\) | \(v_p(y_i'-y_0)>l/2\) | \(v_p(y_i'-y_0)=s-l/2\) |
| \(p=2\) | \(y_i'\equiv y_0\bmod 4\) | \(v_2(y_i'-y_0)\ge s-1\) |

Put \(P_i'=\epsilon_iP_i\) and \(T_i=P_i'-P_0\) for \(i=\pm1\). The relation reads, exactly,
\[
 [C]P_0=-\big([c_-']T_-+[c_+']T_+\big),\qquad c_i'=\epsilon_ic_i,\quad C=C_{\epsilon(p)} .\tag{1.1}
\]

### 1.2 Odd primes of the opposite step with unit central ordinate

Let \(p\) be odd, \(s=v_p(S)\ge1\), \(p\nmid y_0\). The prime may or may not divide \(D\). Write \(f'=f'(m)=3m^2-D^2\).

**Proposition 1.** (a) \(T_\pm\) have depth exactly \(s\), and
\[
 z(T_i)\equiv\frac{iS}{y_i'+y_0}\pmod{p^{3s}},\qquad z(T_i)\equiv\frac{iS}{2y_0}\pmod{p^{2s}} .
\]
(b) \(z(T_+)-z(T_-)\equiv S/y_0\bmod p^{3s}\) and \(z(T_+)+z(T_-)\equiv-f'S^2/(4y_0^3)\bmod p^{4s}\). So the second difference \(P_+'+P_-'-2P_0\) lies in \(E^{(2s)}\), at depth exactly \(2s+v_p(f')\) when \(v_p(f')<2s\).

(c) For all integers \(c_-',c_+'\), with \(\Delta=c_+'-c_-'\) and \(\Sigma=c_+'+c_-'\) (no relation is assumed here),
\[
 z\big([c_-']T_-+[c_+']T_+\big)\equiv\frac{S}{2y_0}\Big(\Delta-\frac{\Sigma f'S}{4y_0^2}\Big)
 \pmod{p^{3s+\min(s,v_p(\Delta))}} .\tag{1.2}
\]

*Proof.* (a) \((y_i'-y_0)(y_i'+y_0)=f(m+iS)-f(m)\in p^s\mathbf Z_p\) and \(y_i'+y_0\equiv2y_0\) is a unit, so \(v_p(y_i'-y_0)\ge s\). In F2, \(\lambda_i=(y_i'+y_0)/(iS)\) has valuation \(-s\), \(x_3\) has valuation \(-2s\), so \(x_0/x_3\in p^{2s}\mathbf Z_p\), \(y_0/(\lambda x_3)\in p^{3s}\mathbf Z_p\) and
\(z(T_i)=\lambda_i^{-1}+x_0\lambda_i^{-3}+O(p^{4s})\).
(b) Write \(y_\pm'=y_0\sqrt{1+u_\pm}\), \(u_\pm=(\pm f'S+3mS^2\pm S^3)/y_0^2\), the square root being \(1+u/2-u^2/8+\dots\). Then \(y_+'+y_-'=2y_0+O(S^2)\) and \(y_-'-y_+'=-f'S/y_0+O(S^3)\), the terms of even order cancelling in the difference. Since \((y_+'+y_0)(y_-'+y_0)=4y_0^2+O(S^2)\),
\[
 \lambda_+^{-1}-\lambda_-^{-1}=S\,\frac{y_+'+y_-'+2y_0}{(y_+'+y_0)(y_-'+y_0)}=\frac S{y_0}+O(S^3),\qquad
 \lambda_+^{-1}+\lambda_-^{-1}=S\,\frac{y_-'-y_+'}{(y_+'+y_0)(y_-'+y_0)}=-\frac{f'S^2}{4y_0^3}+O(S^4),
\]
while \(\lambda_+^{-3}+\lambda_-^{-3}=O(S^4)\) and \(\lambda_+^{-3}-\lambda_-^{-3}=O(S^3)\). By F1 the parameter of \(T_++T_-\) is the sum of the parameters modulo \(p^{5s}\).
(c) By F1, \(z([c_-']T_-+[c_+']T_+)\equiv c_-'z(T_-)+c_+'z(T_+)=\tfrac\Delta2(z(T_+)-z(T_-))+\tfrac\Sigma2(z(T_+)+z(T_-))\) modulo \(p^{5s}\); insert (b). \(\square\)

**Corollary 1 (good prime, \(p\nmid D\)).** Let \(n_p\) be the order of \(P_0\) in \(E(\mathbf Q_p)/E^{(s)}(\mathbf Q_p)\). It is at least three: \(P_0\notin E^{(1)}\), and \(2\bar P_0\ne O\) because \(\bar y_0\ne0\). For an exact relation:

1. \(C=0\): by (1.1) the left side of (1.2) vanishes. Modulo \(p^{3s}\) this gives \(p^s\mid\Delta\), the sieve's first digit; the modulus is then \(p^{4s}\), so \(\Delta\equiv\Sigma f'S/(4y_0^2)\bmod p^{3s}\), and \(v_p(\Delta)=s+v_p(c_0f')\) when this is less than \(3s\) (here \(\Sigma=-c_0\)).
2. \(C\ne0\): \(n_p\mid C\), so \(|C|\ge3\) and \(|C|\ge4\) on a board, and
 \[ z([C]P_0)\equiv-\frac S{2y_0}\Big(\Delta-\frac{\Sigma f'S}{4y_0^2}\Big)\pmod{p^{3s}} .\tag{1.3} \]
 So \([C]P_0\) has depth exactly \(s+v_p(\Delta)\) when \(v_p(\Delta)<s\), and at least \(2s\) otherwise; in general its depth is \(s+v_p\big(\Delta-\Sigma f'S/(4y_0^2)\big)\) whenever this is below \(3s\). The formulation in the task, "depth at least \(s+v_p(\Delta)\)", is therefore correct when \(v_p(\Delta)\le s+v_p(\Sigma f')\) and false beyond: for \(\Delta=0\) the depth is \(2s+v_p(\Sigma f')\), which is finite.
3. **Conversely**, if \(n_p\mid C\) and (1.3) holds modulo \(p^{K}\), \(K\le3s\), then \(\sum c_iP_i\in E^{(K)}\). Thus at a good prime of the opposite step the relation says, to this order, exactly two things: *the central mark has order dividing \(C_{\epsilon(p)}\) modulo depth \(s\)*, and *the next \(2s\) digits of \(S\) are determined by \((m,D,c)\)* through (1.3) (when \(p\nmid\Delta\); fewer digits otherwise). There is no condition on which primes occur or on \(s\).

A phase with \(|C_\epsilon|=2\) contains no prime of this type. A phase with \(C_\epsilon=0\) contains them only to the extent that \(p^s\mid\Delta_\epsilon\).

### 1.3 Odd primes of the opposite step where the central ordinate vanishes

Let \(p\) be odd, \(p\nmid D\), \(p\mid N_j\) for the unique such \(j\), \(l=v_p(N_j)=v_p(y_0^2)\), and \(0<l<s\). Put \(T=(-jD,0)\in E_D[2]\) and \(G=f'(-jD)=(3j^2-1)D^2\), a unit.

**Proposition 2.** \(l\) is even and the three cells of column \(j\) have valuation \(l\). The points \(F_i=P_i+T\) have depth exactly \(l/2\). \(T_\pm\) have depth exactly \(s-l/2\) and \(z(T_i)\equiv iS/(2y_0)\bmod p^{2s-3l/2}\). For an exact relation, \(C\) is even, and
\[
 C\ne0\ \Longrightarrow\ v_p(C)\ge s-l,\qquad C=0\ \Longrightarrow\ v_p(\Delta)\ge s-l .
\]
More precisely \([C]P_0=[C]F_0\) has depth exactly \(l/2+v_p(C)\).

*Proof.* \(N_j\pm S\) have valuation \(l\) and are squares. \(x(P+T)=-jD+G/(x(P)+jD)\) gives the depth of \(F_i\). Since \(f(x)=(x+jD)\big((x+jD)^2-3jD(x+jD)+G\big)\), \(v_p(y_i)=l/2\), and \((y_i'-y_0)(y_i'+y_0)=f(M_i)-f(m)\) has valuation exactly \(s\) because \(f'(m)\equiv G\). As \(p\) is odd, exactly one sign makes \(v_p(y_i'-y_0)>l/2\); then \(v_p(y_i'+y_0)=l/2\) and \(v_p(y_i'-y_0)=s-l/2\). So \(\lambda_i\) has valuation \(l/2-s\), F2 gives depth \(s-l/2\) and \(z(T_i)=\lambda_i^{-1}(1+O(p^{2s-l}))=(iS/2y_0)(1+O(p^{s-l}))\). All three marks reduce to \(\bar T\ne O\), so (1.1) forces \(C\) even, and then \([C]P_0=[C]F_0\); F1 gives its depth, which by (1.1) is at least \(s-l/2\). If \(C=0\), F1 and the congruence for \(z(T_i)\) give \(\Delta S/(2y_0)\equiv0\bmod p^{2s-3l/2}\). \(\square\)

The exponent \(s-l\) is the exponent of \(p\) in \(F_S\). Hence the part of \(F_S\) at these primes divides the signed sums. The same bound is in [the profile report, §4](../profiles/REPORT.md) (**unrefereed elsewhere**).

### 1.4 Odd primes dividing both steps; the prime 3

Let \(p\) be odd with \(p\mid D\), \(p\mid S\); \(d=v_p(D)\). Then \(m\), the \(M_i\) and the \(y_i\) are units and the marks lie in \(E_0\). Proposition 1 holds verbatim. For the left side of (1.1) use \(\ell_p(P)=p^{-1}\log_F z([p]P)\) on \(E_0(\mathbf Q_p)\), with \(\log_F(z)=\sum_{k\ge0}(-1)^k\binom{2k}kD^{2k}z^{4k+1}/(4k+1)\) the formal logarithm. It is a homomorphism to \(\mathbf Z_p\), \(v_p(\ell_p(P))=v_p(z(P))\) on \(E^{(1)}\), \(\log_F z\equiv z\bmod p^{5r+2d-v_p(5)}\) at depth \(r\), and \(\ell_p(P_0)\) is a unit by F3.

**Proposition 3.** For an exact relation and a shared odd prime,
\[
 C\,\ell_p(P_0)\equiv-\frac S{2y_0}\Big(\Delta-\frac{\Sigma f'S}{4y_0^2}\Big)\pmod{p^{3s}},\qquad \ell_p(P_0)\in\mathbf Z_p^\times .
\]
Consequently:

- \(C\ne0\) and \(v_p(\Delta)<s\): \(v_p(C)=s+v_p(\Delta)\). \(C\ne0\) and \(v_p(\Delta)\ge s\): \(v_p(C)\ge2s\).
- \(C=0\): \(\Delta\equiv\Sigma f'S/(4y_0^2)\bmod p^{3s}\), and \(v_p(\Delta)=s+v_p(f')\) exactly. Here \(p\nmid c_0\): otherwise \(p\) divides \(\Delta\) and \(\Sigma=-c_0\), hence both endpoints, against primitivity.
- \(v_p(f')=v_p(3m^2-D^2)\) is \(1\) at \(p=3\) and \(0\) at \(p\ge5\).

So **at 3 a zero signed sum forces \(v_3(\Delta)=v_3(S)+1\)**, one more power than the sieve uses, and at shared primes \(p\ge5\) it forces \(v_p(\Delta)=v_p(S)\) with no extra power. This proves the claim relayed from the curve report. The extra power is **not** special to the additive cusp: it is the factor \(f'(m)=3m^2-D^2\) in the second-order term of (1.2). It occurs at 3 because \(3\mid D\); it occurs at a good prime of \(S\) exactly when \(p\mid3m^2-D^2\) (Corollary 1.1); it does not occur at shared primes \(p\ge5\). In particular the profile \((1,4,5)\) with middle coefficient 4 has signed sums \(10,8,0,-2\), none divisible by 3 except the zero sum, whose \(\Delta=\pm6\) has \(v_3=1<s+1\): excluded at every height, in agreement with the two parallel reports.

### 1.5 The prime 2

**Refereed elsewhere.** \(s=v_2(S)\ge3\); with \(y_i'\equiv y_0\bmod4\), \(T_\pm\) have depth \(s-1\) and \(z(T_i)\equiv iS/(2y_0)\bmod2^{2s-3}\); \(C\ne0\Rightarrow2^{s-1}\mid C\); \(C=0\Rightarrow2^{s-2}\mid\Delta\). [Theorem §3](../THEOREM.md#3-further-one-axis-estimates)

**Proved here.** On the integral model \(y'^2=x'^3-(D/4)^2x'\), \(x=4x'\), \(y=8y'\), the parameter is \(z'=2z\) and the marks lie at depth one. Its formal logarithm has only terms of degree \(4k+1\) with odd denominators, converges at depth one and is additive there (the identity \(\log F(z_1,z_2)=\log z_1+\log z_2\) of formal series may be evaluated, all terms tending to zero). With \(\Lambda=\log\circ z'\): \(v_2(\Lambda(P_0))=1\), \(\Lambda(T_i)\equiv iS/y_0\bmod2^{2s-2}\), and (1.1) gives \(C\Lambda(P_0)\equiv-\Delta S/y_0\bmod2^{2s-2}\). Hence
\[
 C\ne0,\ v_2(\Delta)<s-2\ \Longrightarrow\ v_2(C)=s-1+v_2(\Delta);\qquad C\ne0,\ v_2(\Delta)\ge s-2\ \Longrightarrow\ v_2(C)\ge2s-3 .
\]
**Unrefereed elsewhere, numerical here.** For \(C=0\): \(v_2(\Delta)=s-2+v_2(c_0)\), which with primitivity forces \(c_0\equiv2\bmod4\), odd endpoints and \(v_2(\Delta)=s-1\). The proof is in [the profile report, §2](../profiles/REPORT.md). Here it is only checked, in the form \(\Delta\equiv\Sigma f'S/(4y_0^2)\bmod2^{3s-6}\), on 136 boards over \(\mathbf Z_2\) with an exact relation.

### 1.6 Checks

All **exact** (rational or \(p\)-adic arithmetic with a precision guard), no failures. No rational board with a relation exists to test on, so each part is tested where its own hypotheses hold.

| Data | What is checked | Count |
| --- | --- | ---: |
| The rational triple \((-528,-363,-198)\) on \(E_{1254}\) (the only triple with abscissae in progression among points of height \(\le3000\) on \(E_n\), \(n\le3000\) squarefree; independent, so no relation) | Prop. 1(a), 1(b) at \(p=5\) | 3 |
| 10 rational pairs of doubles on rank-one twists (two full lines of a board, exact relation \(3P_0=\pm P_1\)) | Prop. 1(a), (1.3) mod \(p^{2s}\), \(n_p\mid C\), \(|C|\ge3\); the squared forced depth divides the denominator of \(X([C]P_0)\) | 36 primes, 10 pairs |
| 1,152 boards over \(\mathbf Z_p\), \(5\le p\le59\), unit and nonunit ordinates, every \(c\) with \(|c_i|\le14\) and \(\sum c_iP_i\in E^{(2s)}\) | first digit: \(C=0\Rightarrow p^s\mid\Delta\); \(C\ne0\Rightarrow[C]P_0\in E^{(s)}\) and (1.3) mod \(p^{2s}\); Prop. 2 | 39,824 vectors |
| 12,995 boards over \(\mathbf Z_p\), \(5\le p\le43\), with a **prescribed exact word** (solved for \(S\) by a secant iteration to 140 digits) | (1.2) and (1.3) modulo \(p^{3s}\) | 3,327 with \(C=0\), 9,668 with \(C\ne0\) |
| 5,172 boards over \(\mathbf Z_3\) and 5,752 over \(\mathbf Z_2\) with a prescribed exact word | Prop. 3 and §1.5 | all |
| 126 boards over \(\mathbf Z_2,\mathbf Z_3\), every \(c\) in the box at formal level \(\ge4s\) (resp. \(3s\) at 2) | necessity of the valuations of §§1.4–1.5 | 2,241 vectors |
| 636 boards over \(\mathbf Z_p\), \(3\le p\le47\), \(s=1,2,3\), good and cusp reduction; no relation | Prop. 1(a), (b) with the moduli \(p^{3s},p^{3s},p^{4s}\); (1.2) with modulus \(p^{3s+\min(s,v_p(\Delta))}\) for all \(|c_\pm'|\le7\) | 142,464 pairs |

The fourth line is also the existence statement relayed from the profile report: for a prescribed word with \(C\ne0\) and a central mark of order dividing \(C\) modulo \(p\), an exact local board exists, here constructed 9,668 times. The identity does not contradict those families; by Corollary 1.3 it describes them. [local.gp](local.gp) · [output](local.out) · [digits.gp](digits.gp) · [output](digits.out) · [secant.gp](secant.gp) · [output](secant.out)

## 2. Global statements

### 2.1 Four phase factors

**Proved here** (the factorisation itself, without the link to the word, is in [the heights report, §4](../sector23/PART2.md), **unrefereed elsewhere**). For \(\epsilon\in\{\pm1\}^2\) let
\[
 N_\epsilon=\prod_{p\,:\,\epsilon(p)=\epsilon}p^{\,s_p-l_p},\qquad F_S=\prod_\epsilon N_\epsilon=\exp(2K_S),
\]
pairwise coprime. This needs no relation and no rank hypothesis: on **every** board, at every prime of \(N_\epsilon\) the three aligned differences \(\epsilon_iP_i-\epsilon_jP_j\) lie in the formal group, at depth \(s\) (unit and shared primes), \(s-l/2\) (nonunit), \(s-1\) (at 2). Equivalently the lattice
\[
 \Lambda_\epsilon=\Big\{\sum a_iP_i:\ \sum\epsilon_ia_i=0\Big\}=\langle T_-^\epsilon,T_+^\epsilon\rangle
\]
reduces to the identity modulo \(N_\epsilon\) (modulo \(N_\epsilon/2\) if \(\epsilon=\epsilon(2)\)). The coupling identity of the theorem is the statement about the three generators: the finite part of \(2\langle P_i,P_j\rangle\) is \(-\tfrac12\sum_\epsilon\epsilon_i\epsilon_j\log N_\epsilon\) up to the dyadic correction.

What a relation adds is one fact: \(\Lambda_\epsilon\) has **finite index \(|C_\epsilon|\)** in the marked lattice \(\Lambda\cong\mathbf Z^3/\mathbf Zc\) when \(C_\epsilon\ne0\) (the map \(a\mapsto\epsilon\cdot a\bmod C_\epsilon\) is onto with kernel \(\Lambda_\epsilon\)), and rank one when \(C_\epsilon=0\). The statement "\([C_\epsilon]P_0\) is deep" is the membership \([C_\epsilon]P_i\in\Lambda_\epsilon\), which is (1.1).

### 2.2 Theorem A: the support of the opposite step

**Proved here.** Let the \(D\)-axis have the exact primitive relation \(c\). For each phase \(\epsilon\):

1. If \(C_\epsilon=0\) then \(N_\epsilon\mid4\Delta_\epsilon\), and \(N_\epsilon\mid\Delta_\epsilon\) unless \(\epsilon=\epsilon(2)\).
2. If \(C_\epsilon\ne0\), write \(N_\epsilon=N_\epsilon^{\rm u}N_\epsilon^{\rm b}\), the first factor collecting the odd primes prime to \(D\) with unit central ordinate. Then \(N_\epsilon^{\rm b}\mid2C_\epsilon\), and for \(i\in\{-,0,+\}\)
 \[ (N_\epsilon^{\rm u})^2\ \Big|\ \operatorname{den}x\big([C_\epsilon]P_i\big). \]
 At each prime of \(N_\epsilon^{\rm u}\) the central mark has order dividing \(C_\epsilon\), at least three, modulo depth \(s_p\). \(N_\epsilon^{\rm u}=1\) if \(|C_\epsilon|=2\).

*Proof.* §§1.2–1.5 prime by prime; for \(i=\pm\), \([C]P_i'=[C]P_0+[C]T_i\). \(\square\)

So all of \(F_S\) except a factor at most \(4\prod_\epsilon(|C_\epsilon/2|\text{ or }|\Delta_\epsilon|)\) divides \(\prod_{C_\epsilon\ne0}B_{|C_\epsilon|}(P_0)\), where \(B_n(P)^2=\operatorname{den}x([n]P)\) is the elliptic divisibility sequence of the central mark. For two-support words this is the classical identity \(x([q]P)-x(P)=-\psi_{q-1}\psi_{q+1}/\psi_q^2\). In general it is the arithmetic form of a geometric remark, not used below: on the relation curve of the profile, setting \(S=0\) makes the three marks coincide up to sign, so the relation degenerates to \([C_\epsilon]P_0=O\) for some \(\epsilon\).

### 2.3 Theorem B: the depth inequality

**Proved here.** With \(\delta_\epsilon=\log2\) if \(\epsilon=\epsilon(2)\) and \(0\) otherwise:

1. **Mark form.** For every phase with \(C_\epsilon\ne0\) and every \(i\),
 \[ C_\epsilon^2\,\widehat h(P_i)\ \ge\ K_D+\log N_\epsilon-\delta_\epsilon .\tag{2.1} \]
 The difference of the two sides is the sum of the remaining local heights of \([C_\epsilon]P_i\): its poles at primes outside \(N_\epsilon\) beyond the common depth, \(\tfrac12\log|X([C_\epsilon]P_i)|_\infty\ge0\), and \(\xi\ge0\).
2. **Lattice form.** For every \(a\in\mathbf Z^3\setminus\mathbf Zc\),
 \[ \widehat h\Big(\sum a_iP_i\Big)\ \ge\ K_D+\sum_{\epsilon\,:\,\epsilon\cdot a\in C_\epsilon\mathbf Z}\big(\log N_\epsilon-\delta_\epsilon\big), \tag{2.2}\]
 where for \(C_\epsilon=0\) the condition is \(\epsilon\cdot a=0\). It contains (2.1) (\(a=C_\epsilon e_i\)) and the pair inequalities behind the coupling identity (\(a=e_i\mp e_j\)).
3. **Hermite form.** Let \(A\) be the covolume of \(\Lambda\) for \(\widehat h\); \(A|c_k|=\sqrt{h_ih_j-\langle P_i,P_j\rangle^2}<L+\tfrac12\log2\). For \(C_\epsilon\ne0\),
 \[ K_D+\log N_\epsilon-\delta_\epsilon\ \le\ \frac2{\sqrt3}\,|C_\epsilon|\,A\ <\ \frac2{\sqrt3}\,\frac{|C_\epsilon|}{\|c\|_\infty}\,\big(L+\tfrac12\log2\big).\tag{2.3} \]

*Proof.* Let \(R=\sum a_iP_i\ne O\) with \(\epsilon\cdot a\in C_\epsilon\mathbf Z\). Then \(R=[\epsilon\cdot a]P_0+\sum_\pm[\epsilon_ia_i]T_i\) lies in \(\Lambda_\epsilon\), so at each prime of \(N_\epsilon\) it has at least the depth of §2.1. Its normalised abscissa \(X=x/D\) therefore has pole depth \(\tfrac12\log^+|X|_p\) at least \(s\log p\) at a unit prime, \((s-l/2)\log p\) at a nonunit prime, \((s+d/2)\log p\) at a shared odd prime, and \((s-1+d/2)\log2\) at 2; at primes of \(D\) outside the phase it keeps the common depth (refereed closure of the depth subgroups). Summing, \(\tfrac12\log\operatorname{den}X(R)\ge K_D+\log N_\epsilon-\delta_\epsilon\), and several phases add because the \(N_\epsilon\) are coprime. \(R\) is a nonzero rational double, so \(\widehat h(R)\ge\tfrac12h(X(R))\ge\tfrac12\log\operatorname{den}X(R)\), with zero error (refereed). (2.3): the minimum of \(\Lambda_\epsilon\) is at most \(2/\sqrt3\) times its covolume \(|C_\epsilon|A\), and the area of two marks is \(A|c_k|\). \(\square\)

This is the global inequality asked for, and it does couple places: the left side of (2.1) is a canonical height, the right side a sum over all primes of the opposite step in one phase, and the slack is archimedean plus the other primes. It is not a statement at one place.

### 2.4 Corollaries

**Proved here.**

1. **Sum over phases.** With \(h_{\min}=\min_i\widehat h(P_i)\), at most one zero-sum phase when \(c\) has full support, and \(|\Delta_\epsilon|\le2\|c\|_\infty\):
 \[ 2K_S\ \le\ \sum_{C_\epsilon\ne0}\big(C_\epsilon^2h_{\min}-K_D\big)+\log(64\|c\|_\infty)\ \le\ 4W\,h_{\min}+\log(64\|c\|_\infty). \]
2. **No small mark for a fixed word.** Some phase with \(C_\epsilon\ne0\) has \(\log N_\epsilon\ge\tfrac14(2K_S-\log(8\|c\|_\infty))\). With \(K_S>0.23L\) (refereed) and \(|C_\epsilon|\le\|c\|_1\), every mark satisfies
 \[ \widehat h(P_i)\ >\ \frac{0.115\,L-\tfrac14\log(128\|c\|_\infty)}{\|c\|_1^{2}} . \]
 For the central mark, \(\widehat h(P_0)<\log(e/\sqrt{g_0})+\tfrac12\log2\), so the root content \(\sqrt{g_0}\) of the central line is less than \(\sqrt2\,e\,(N_\epsilon/2)^{-1/C_\epsilon^2}\): the central line cannot be a bounded progression scaled by almost all of \(e\). The existing lower bounds \(K_D\), \(f(\operatorname{sf}D)\), \((\log S-2K_S)/6\) can all stay bounded as \(e\to\infty\); this one cannot, for a fixed word.
3. **Two-sided covolume.** Summing (2.3) over the phases with \(C_\epsilon\ne0\) and using \(\sum_\epsilon|C_\epsilon|\le6\|c\|_\infty\):
 \[ \frac{\sqrt3}{12}\Big(2K_S-\log(64\|c\|_\infty)\Big)\ \le\ A\,\|c\|_\infty\ <\ L+\tfrac12\log2 . \]
 With \(K_S>0.23L\) the left side exceeds \(0.0663L-0.145\log(64\|c\|_\infty)\). The previous lower bound \(A\ge\tfrac{\sqrt3}2\max(K_D,f(\operatorname{sf}D))\) need not grow with \(e\); this one does, and it is the stronger of the two when \(\|c\|_\infty\max(K_D,f)<0.076L\). Since \(h_ih_j\ge(Ac_k)^2\) and \(h_i<L+\tfrac12\log2\), for a fixed word and large \(e\) the two marks other than the one of largest coefficient have height at least \(0.004L\), and the third at least \(0.004L\,(c_{\rm mid}/c_{\max})^2\), where \(c_{\rm mid}\) is the second largest coefficient.
4. **Small phases are small.** By (2.3), \(N_\epsilon<2\exp\!\big(1.155\,(|C_\epsilon|/\|c\|_\infty)(L+0.35)\big)\). A phase whose signed sum is a small fraction of the norm carries a correspondingly small part of the opposite step. Since \(\sum_\epsilon|C_\epsilon|\ge4\|c\|_\infty\), the four bounds together allow \(F_S\) up to \(e^{4.6}\), above the trivial \(F_S<e^2\).

## 3. Conclusion: the inequality is vacuous on profiles, and why

### 3.1 The term that kills it

**Proved here.** For a phase that carries unit primes, \(|C_\epsilon|\ge4\) (Corollary 1). In (2.1), \(\log N_\epsilon\le\log F_S\le\log S<2L\) trivially, and \(K_D\le\widehat h(P_i)\) (refereed). So (2.1) is implied by trivial bounds as soon as
\[
 (C_\epsilon^2-1)\,\widehat h(P_i)\ \ge\ 2L,\quad\text{in particular whenever } \min_i\widehat h(P_i)\ge 2L/15 .
\]
The comparison proposed in the task, \(C^2(\log e+\tfrac12\log2)\) against a multiple of \(K_{\rm opp}\), is therefore always satisfied: the multiple is \(2\) (a formal depth \(s\) is a pole of order \(2s\) of the abscissa, and \(K_{\rm opp}\) counts \(s/2\)), \(K_{\rm opp}<\log e\), and \(C^2\ge16\). The inequality bites only on boards with a line \(i\) whose root content is within a factor \(e^{2/15}\) of its maximum \(\sqrt{M_i}\), and there it gives Corollary 2.4.2 and nothing contradictory. The phases with \(|C_\epsilon|\le2\) are empty or bounded (Theorem A); the mass \(K_S>0.23L\) then sits in the phases of large \(|C_\epsilon|\), which is where the Gram relation wants it and where (2.1)–(2.3) are weakest.

### 3.2 The count on the table

**Numerical (floating-point linear and semidefinite programming).** The question "how many of the 20,349 survive" has the answer **all of them**.

The model divides every quantity by \(L\) and lets \(L\to\infty\) for a fixed profile: unknowns \(h_i\), the four masses \(\kappa_\epsilon=\tfrac12\log N_\epsilon\), the archimedean pair terms \(0\le r_{ij}\le(2-\sigma)/2\), \(K_D\), \(\sigma=\log S/L\in[\tfrac32,2]\). The constraints are the refereed Gram facts (\(Gc=0\) with \(2G_{ij}=-\sum_\epsilon\epsilon_i\epsilon_j\kappa_\epsilon\pm r_{ij}\); \(K_D\le h_i\le1\); \(\sum h_i\ge2+K_D\); \(h_i\ge(\sigma-2K_S)/6\); \(0.23\le K_S\le\sigma/2\)) and the new ones (\(\kappa_\epsilon=0\) when \(C_\epsilon\in\{0,\pm2\}\); (2.1); (2.3)).

| Constraint set (linear relaxation) | Feasible profiles of the 20,349 |
| --- | ---: |
| Gram facts only | 20,349 |
| + empty phases \(C_\epsilon\in\{0,\pm2\}\) | 20,349 |
| + mark form (2.1) | 20,349 |
| + Hermite form (2.3) | 20,349 |

1,689 survivors have a zero signed sum and 1,207 a signed sum \(\pm2\) (2,770 have one or the other); for them one or two phases are emptied and the others still carry the mass. Restricted to the 14,663 profiles of the strengthened sieve the four counts are 14,663. The relaxation replaces positive semidefiniteness and the area by linear consequences, so "feasible" there is weaker than feasibility of the model. The unrelaxed model, a semidefinite programme with the lattice form (2.2) imposed on **every** vector of \(\mathbf Z^3/\mathbf Zc\) by cutting planes (solve, enumerate all short vectors, add the violated ones), was run on two subsets:

| Subset | Profiles | Feasible | Infeasible | Undecided |
| --- | ---: | ---: | ---: | ---: |
| every survivor with a signed sum in \(\{0,\pm2\}\) | 2,770 | 2,770 | 0 | 0 |
| every tenth survivor in table order | 2,035 | 2,035 | 0 | 0 |

The run over all 20,349 was not completed (about an hour with four workers); the command is in §6. So the precise statement is: no profile is excluded by the linear relaxation, and none of the 4,535 distinct profiles tested is excluded by the full depth-lattice inequality at leading order. [phase_lp.py](phase_lp.py) · [output](phase_lp.out) · [per-profile table](phase-lp-74.csv.gz) · [phase_sdp.py](phase_sdp.py) · [output, small sums](phase_sdp_small.out) · [output, sample](phase_sdp_sample.out)

**Smallest examples** (unrelaxed model, all lattice vectors satisfied; heights in units of \(L\)):

| Profile | Signed sums | Heights \(h_-,h_0,h_+\) | \(K_S\) | Phase masses \(\kappa_\epsilon\) | \(K_D\) |
| --- | --- | --- | ---: | --- | ---: |
| \((0,5,1)\) | \(6,6,4,4\) | \(1.00,\ 0.040,\ 1.00\) | 0.705 | \(0.291,0.210,0.111,0.094\) | 0.015 |
| \((2,3,5)\) | \(10,6,0,-4\) | \(0.93,\ 0.89,\ 0.36\) | 0.742 | \(0.639,0.094,0,0.009\) | 0.061 |
| \((2,5,3)\) | \(10,6,4,0\) | \(0.93,\ 0.36,\ 0.89\) | 0.742 | \(0.639,0.094,0.009,0\) | 0.061 |
| \((1,4,5)\) | \(10,8,0,-2\) | \(0.98,\ 0.65,\ 0.42\) | 0.798 | \(0.557,0.242,0,0\) | 0.019 |

These are points of a necessary-condition model. They are not boards and prove nothing about existence. \((1,4,5)\) is excluded by the 3-adic digit of §1.4, which the size model does not see.

### 3.3 The test on the family \(E_{4896}\)

**Exact computation and numerical table.** On the family of [the heights report, §5](../sector23/PART2.md): \(P=(145^2,127\cdot145\cdot161)\) on \(E_{4896}\), \(P_0=P\), \(P_+=[q]P\), word \((0,q,-1)\), signed sums \(q\mp1\). For odd \(3\le q\le23\) every odd prime of \(S\) prime to \(D\) with unit ordinate has a phase \(\eta\) with \([q-\eta]P\) at depth at least \(v_p(S)\); \(N_\eta\) divides \(B_{q-\eta}(P)\); the nonunit primes met (six) satisfy \(p^{s-l}\mid q-\eta\); the phase \(C=2\) at \(q=3\) is empty. The two sides of (2.1) for the central mark:

| \(q\) | \(\log e\) | \(K_S/\log e\) | \(\eta\) | \(\log N_\eta\) | \((q-\eta)^2\widehat h(P)\) | slack |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 124.7 | 0.887 | \(+1\) | 59.38 | 80.41 | 21.03 |
| 5 | 124.7 | 0.887 | \(-1\) | 158.73 | 180.93 | 22.20 |
| 13 | 849.9 | 0.982 | \(-1\) | 963.08 | 985.08 | 22.00 |
| 23 | 2658.9 | 0.994 | \(+1\) | 2411.02 | 2432.55 | 21.53 |
| 23 | 2658.9 | 0.994 | \(-1\) | 2872.41 | 2894.93 | 22.52 |

The slack stays between 20.1 and 24.3 over the whole range \(3\le q\le23\) while both sides grow like \(q^2\). **The inequality does not exclude this family, for any \(q\), and cannot:** on it \(S\,b^{-2}=x([q]P)-x(P)=-\psi_{q-1}\psi_{q+1}/\psi_q^2\), so the two phase factors *are* the denominators \(B_{q\mp1}(P)\) up to bounded factors, and (2.1) is the decomposition of \(\widehat h([q\mp1]P)\) into local heights with the archimedean and bad-prime terms dropped. Those terms are nonnegative and are small compared with \(q^2\) (the archimedean one is, up to a constant, minus the logarithm of the real distance from \([q\mp1]P\) to the origin). Two-support words saturate the inequality. The family fails to be a board only in its reflected row, which (2.1) for \(P_0\) never sees; the lattice form (2.2) sees it through \(P_-\), but only as the pair inequalities and the Gram relation that the heights report already analyses (its equation (10)). [family.gp](family.gp) · [output](family.out)

### 3.4 What the identity says the missing input is

**Proved here (the reformulation); conditional and open (its use).** By §2.1 a board gives, for each phase, two rational points \(T_-^\epsilon,T_+^\epsilon\in E_D(\mathbf Q)\) with
\[
 N_\epsilon^2\ \big|\ \gcd\big(\operatorname{den}x(T_-^\epsilon),\ \operatorname{den}x(T_+^\epsilon)\big)\quad(\text{up to a factor }4),\qquad \prod_\epsilon N_\epsilon=F_S .
\]
When the axis has rank two and \(C_\epsilon\ne0\) the two points are independent, their heights are below \(4L+2\log2\), and by §2.4.2 one phase has \(\log N_\epsilon>0.115L-O(\log\|c\|)\). So a rank-two axis produces **two independent rational points with a common denominator \(N_\epsilon\) whose logarithm is at least 2.7% of their canonical heights** (\(0.115/4.2\); for large \(e\)). Height inequalities cannot forbid this: they bound a common divisor by the height (that is (2.2)), and the Gram and Hermite arguments are height inequalities. Single-place tests cannot forbid it either (Corollary 1.3 and the local families). What would forbid it is a bound of greatest-common-divisor type for two independent points.

**Literature.** For a fixed curve over \(\mathbf Q\) and independent points, such a bound, \(\log\gcd(B_n(P),B_n(Q))\le\varepsilon n^2+O(1)\), is known only conditionally on Vojta's conjecture for the blow-up of \(E^2\) at the origin. Unconditional results exist over function fields and for the multiplicative group. I found no unconditional statement over number fields for two independent points. [Silverman, Monatsh. Math. 145 (2005)](https://arxiv.org/abs/math/0407415) · [Silverman, function fields](https://arxiv.org/abs/math/0402016) · [Ghioca–Hsia–Tucker](https://arxiv.org/abs/1703.01343) · [Bugeaud–Corvaja–Zannier](https://doi.org/10.1007/s00209-002-0449-z) · [Barroero–Capuano–Turchet](https://doi.org/10.1007/s40993-023-00494-2)

**Conditional, heuristic, not a result.** Here the curve varies in the twist family, so the pair \((T_-^\epsilon,T_+^\epsilon)\) is a point of degree two on the blow-up of \(E_1^2\), \(E_1:y^2=x^3-x\), and Vojta's inequality for algebraic points has the discriminant term \(\tfrac12\log|{\rm disc}\,\mathbf Q(\sqrt D)|\le\tfrac12\log(4n_D)\), \(n_D=\operatorname{sf}(D)\). Outside the unknown exceptional set it would give \(\log N_\epsilon\le\tfrac12\log(4n_D)+\varepsilon L+O_\varepsilon(1)\), hence \(K_S\le\log(4n_D)+\dots\), hence \(\log n_D\ge(0.23-\varepsilon)L\), hence by the refereed coefficient bound \(\|c\|_\infty<4(L+0.35)/(\sqrt3\log n_D)\): norm at most 10 for large \(e\). That would leave the 32 residual profiles of norm at most ten (50 before the strengthened sieve), each a curve. This is a reading of where a proof would have to come from, with an ineffective constant and an undetermined exceptional set; it is not offered as evidence. Conjectures of the same family already predict that the surface of nine squares has finitely many rational points outside finitely many curves of genus at most one. [Bruin–Thomas–Várilly-Alvarado](https://arxiv.org/abs/1912.08908)

## 4. Rank one

**Proved here; the same statement is in [the heights report, §1](../sector23/PART2.md) (unrefereed elsewhere), found independently.** Rank one is impossible on either axis, with no assumption on the other. The identity is not needed, and gives nothing more.

*Proof.* Refereed: \(h_i<H=L+\tfrac12\log2\); \(\sum_ih_i>2L\); and for \(i\ne j\), \(|\langle P_i,P_j\rangle|\le\tfrac12K_S+\tfrac14\log(6m/S)-\tfrac16\log2\le b:=\tfrac12L+\tfrac14\log6-\tfrac16\log2\), using \(K_S\le\tfrac12\log S\). In rank one \(\langle P_i,P_j\rangle^2=h_ih_j\). Order \(h_1\ge h_2\ge h_3\). Then \(h_2\le\min(h_1,b^2/h_1)\) and \(\sum h_i\le h_1+2\min(h_1,b^2/h_1)\le\max(3b,\ H+2b^2/H)\) by convexity on \([b,H]\). Now \(3b<2L\) for \(L>1.995\), and \(H+2b^2/H<2L\) for \(L>1.726\). Every board has \(e\ge13\), because \(m\) is the median of nine distinct squares of integers prime to six; \(L>2.56\). \(\square\)

With a relation of rank-one type the identity reads: \(P_i=[n_i]R\), and at a unit prime of phase \(\epsilon\) the order of \(R\) modulo depth \(s\) divides \(n_i-\epsilon_in_0\) for both \(i\). The global form is \((n_i-\eta n_j)^2\,\widehat h(R)\ge K_D+\sum_{\epsilon_i\epsilon_j=\eta}\log N_\epsilon\), which is the pair inequality \(\widehat h(P_i-\eta P_j)\ge\dots\) already contained in the coupling identity. So the answer to the fourth question is: yes, rank one is excluded without the working paper, but by Cauchy–Schwarz on the refereed Gram bound; the depth identity adds no information in rank one.

## 5. Answers to the relayed questions

1. **Exact local families at a good prime, arbitrary depth** ([profile report, §5](../profiles/REPORT.md)). Consistent with §1.2: Corollary 1.3 says a good prime of the opposite step imposes exactly "order of \(P_0\) divides \(C_\epsilon\)" and a formula for the next digits of \(S\); both are solvable at every depth, and digits.gp constructs 9,668 such boards. The summed inequality survives as a constraint on sizes, \(\sum_{p\in\epsilon}s_p\log p\le C_\epsilon^2\widehat h(P_i)-K_D\), but it is weaker than \(p^{s_p}\le S\) unless a mark is small (§3.1).
2. **The extra power at 3** ([curve report](../profile-curves/REPORT.md)). True; Proposition 3. It is the factor \(3m^2-D^2\) of the second-order term, so it is forced at 3, absent at shared primes \(p\ge5\), and present at a good prime exactly when \(p\mid3m^2-D^2\).
3. **Does the statement beyond the first digit couple places?** The digit statements of §1 are single-place and, like every single-place statement, cannot exclude the sector. The inequality of §2.3 does couple places: all primes of one phase of the opposite step against a canonical height, with archimedean slack. It still excludes nothing (§3), because a sum of local heights of one rational point is never more than its height, and nothing forces it to be less.
4. **The family on \(E_{4896}\)** ([heights report, §5](../sector23/PART2.md)). Not excluded, for any \(q\): on it the inequality is the height decomposition of \([q\mp1]P\) (§3.3). The 14,663 residual profiles: none excluded (§3.2).
5. **Rank one** ([heights report, §1](../sector23/PART2.md)). Confirmed by an independent derivation (§4).

## 6. Files, reproduction, evidence

Run from the repository root; `gp` is PARI/GP 2.17, Python 3 with numpy, scipy, cvxpy, clarabel (a virtual environment in this folder is git-ignored).

~~~sh
nice -n 19 gp -q squares/depth/local.gp  < /dev/null      # about 7 min
nice -n 19 gp -q squares/depth/digits.gp < /dev/null      # about 3 min
nice -n 19 gp -q squares/depth/secant.gp < /dev/null      # seconds
nice -n 19 gp -q squares/depth/family.gp < /dev/null      # seconds
nice -n 19 python3 -B squares/depth/phase_lp.py --residual squares/profiles/residual-74.csv.gz --out squares/depth/phase-lp-74.csv.gz   # about 6 min
nice -n 19 python3 -B squares/depth/phase_sdp.py --show 0 5 1 --show 2 3 5 --show 2 5 3 --show 1 4 5
nice -n 19 python3 -B squares/depth/phase_sdp.py --only-small --workers 4       # about 9 min
nice -n 19 python3 -B squares/depth/phase_sdp.py --limit 1850 --workers 3       # every tenth survivor
nice -n 19 python3 -B squares/depth/phase_sdp.py --workers 4 --out squares/depth/phase-sdp-74.csv.gz   # all 20,349; not run to completion
~~~

| Claim | Level |
| --- | --- |
| Propositions 1–3, Corollary 1, §1.5 for \(C\ne0\) | written proof here, unrefereed; exact checks of §1.6 |
| §1.5 for \(C=0\) | proved in the profile report (unrefereed); exact check on 136 boards here |
| Theorems A, B, corollaries 2.4 | written proof here, unrefereed; inputs refereed (height comparison with zero error, closure of depth subgroups, torsion-freeness, parity, \(K_S>0.23L\)) |
| §3.1 | written proof here |
| §3.2 | numerical (floating-point LP on all 20,349; SDP with all lattice vectors on 2,770 + 2,035 profiles (4,535 distinct); a necessary-condition model at leading order) |
| §3.3 | exact divisibility checks; heights numerical |
| §3.4 reformulation | written proof here; the Vojta paragraph is conditional and heuristic |
| §4 | written proof here, unrefereed; same result unrefereed in the heights report |

**Open.** Exclusion of the mixed sector. A bound for the common divisor of the denominators of the two aligned differences of a phase, in terms of the heights and \(n_D\). Whether the higher digits of (1.2)–(1.3) at good primes, which determine \(S\) modulo \(N_\epsilon^3\) from \((m,D,c)\), can be combined across the four phases into a size statement: the Chinese remainder theorem makes the four congruences independent, and I see no contradiction.

**Suggested next steps.**

1. Referee Propositions 1–3 and Theorems A, B; they are short.
2. Use Theorem A profile by profile on the 32 words of norm at most ten: each unit prime of \(S\) has central order in the explicit divisor set of the four \(C_\epsilon\), and the zero-sum and \(\pm2\) phases are bounded with the exact valuations of §§1.2–1.5. This is the curve-by-curve form of the obstruction.
3. Look for an unconditional common-divisor bound in the special situation at hand: complex multiplication by \(\mathbf Z[i]\), points of a fixed rank-two lattice, and the additional rational structure of the halves.
