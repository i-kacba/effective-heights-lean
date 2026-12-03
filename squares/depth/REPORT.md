# The depth identity beyond its first digit, and the global inequality it gives

**Outcome: no exclusion, and a precise statement of what was and was not tested.** The identity is true and is proved below at every prime of the content-adjusted opposite step, with one more digit than the sieve uses. The global inequality it gives is also true (Theorems A and B, refereed). Used as a comparison of sizes it excludes nothing that was tested: for a mark whose height is at least \(2\log e/15\) the inequality follows from trivial bounds, and the leading-order size models built from it returned "feasible" for all 20,349 single-axis survivors of norm at most 74, both in the linear relaxation and in the unrelaxed semidefinite model with every lattice vector imposed (§3.2; numerical, floating point). **This is not an impossibility theorem for depth arguments:** an exact board fixes the prime powers, the local orders and all digits of one common \(S\), and the size models use none of that. Rank one is excluded on each axis without the third-party paper, by the refereed Gram estimate alone and not by this identity (§4).

**Status.** Refereed by an adversarial referee of another model family, who accepted Proposition 1, the shared-prime and dyadic valuations in their stated ranges, Theorems A and B, the corollaries of §2.4 and §4, and found five defects in the first version: the valuation range after (1.3); the phrase "complete content of a relation"; two chart statements; a truncated enumeration in the semidefinite checker; and the description of the family table. All five are corrected in this text, and the conclusions are stated in the referee's narrower form. [Review](../../reviews/squares-depth/REVIEW.md) · [Continuation: the missing input made precise, and the words of norm at most ten](PART2.md) · [Part 3: the coupled test with one common step](PART3.md) · [Part 4: the value curve of a word and the size model](PART4.md)

**What is in this report**, as far as the files of this repository go:

- the identity as an exact congruence modulo \(p^{3s}\) at odd primes of \(S\) with unit central ordinate, and its converse at finite precision (§1.2);
- the content-adjusted opposite step as four pairwise coprime phase factors, each a common divisor of the denominators of a lattice of rational points which, on a rank-two axis and for a nonzero signed sum, has rank two and index \(|C_\epsilon|\) in the marked lattice (§2); the height, lattice and Hermite forms of the inequality; a two-sided bound for the covolume of the marked lattice;
- what the size comparison does and does not exclude (§3), with the computation on the table and the test on the family \(E_{4896}\);
- the identification of one possible missing input: a bound of greatest-common-divisor type for two independent points (§3.4, continued in [Part 2](PART2.md)).

Statements that also appear in the parallel reports are marked as such; they were derived independently here and agree.

Labels: **proved here** (now refereed unless marked), **refereed elsewhere** (with the review), **unrefereed elsewhere** (a parallel report), **exact computation**, **numerical**, **conditional**, **open**.

## 0. Setting

**Refereed elsewhere.** A primitive board has cells \(m+iS+jD\), \(i,j\in\{-1,0,1\}\), \(m=e^2>D+S\), \(D,S>0\), \(\gcd(m,D,S)=1\), \(24\mid D,S\), all nine roots prime to six. Put \(M_i=m+iS\), \(N_j=m+jD\), \(g_i=\gcd(M_i,D)\), \(g'_j=\gcd(N_j,S)\), \(F_S=S/\prod_jg'_j=\exp(2K_S)\), \(K_D=\tfrac12\log(D/\prod_ig_i)\), \(L=\log e\). \(F_S\) is the **content-adjusted** opposite step; everything below concerns its primes only. The marks \(P_i=(M_i,y_i)\) lie on \(E_D:y^2=f(x)\), \(f(x)=x^3-D^2x\); fix \(y_i>0\). They are nonzero rational doubles and the group they generate is torsion-free. With \(\widehat h\sim h(x)/2\), every nonzero rational double \(R\) of \(E_D\) satisfies \(\widehat h(R)=\tfrac12h(X(R))+\xi(R)\), \(X=x/D\), \(0\le\xi\le\tfrac13\log2\). [Theorem §§1–2](../THEOREM.md) · [Standalone review](../../reviews/squares-theorem/REVIEW.md)

**Notation.** On the physical integral model \(E_D\), for a prime \(p\) and \(r\ge1\),
\[
 E^{(r)}=\{O\}\cup\{R:\ v_p(x(R))\le-2r\}
\]
is the subgroup of formal depth at least \(r\), and the *depth* of \(R\in E^{(1)}\setminus\{O\}\) is \(-v_p(x(R))/2=v_p(z(R))\), \(z=-x/y\). (The condition \(v_p(z)>0\) alone does not define this subgroup: the translate of a formal point by \((0,0)\) has the same parameter valuation and an integral abscissa.) For a prime \(p\mid S\) write \(s=v_p(S)\) and \(l=\max_jv_p(N_j)\); the prime occurs in \(F_S\) exactly when \(l<s\), with exponent \(s-l\). Primes of \(S\) with \(l\ge s\) get no phase and no statement.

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

Everything in §1 is **proved here and refereed** unless marked. §§1.4–1.5 overlap with [the profile report, §2](../profiles/REPORT.md), which obtains the same valuations at 2 and 3 from a cusp logarithm; the two derivations are independent.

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
(d) **Next order.** Modulo \(p^{5s}\),
\[
 z(T_+)-z(T_-)\equiv\frac S{y_0}+c_3S^3,\qquad z(T_+)+z(T_-)\equiv-\frac{f'S^2}{4y_0^3}+q_4S^4,
\]
with \(c_3=\dfrac{f'^2}{8y_0^5}-\dfrac m{2y_0^3}\) and \(q_4=-\dfrac1{8y_0^3}+\dfrac{9mf'}{16y_0^5}-\dfrac{5f'^3}{64y_0^7}\). In particular \(q_4\) is a **unit when \(p\mid f'\)**.

*Proof.* (a) \((y_i'-y_0)(y_i'+y_0)=f(m+iS)-f(m)\in p^s\mathbf Z_p\) and \(y_i'+y_0\equiv2y_0\) is a unit, so \(v_p(y_i'-y_0)\ge s\). In F2, \(\lambda_i=(y_i'+y_0)/(iS)\) has valuation \(-s\), \(x_3\) has valuation \(-2s\), and expanding,
\(z(T_i)=\lambda_i^{-1}+m\lambda_i^{-3}+y_0\lambda_i^{-4}+O(p^{5s})\).
(b), (d) Write \(y_\pm'=y_0\sqrt{1+u_\pm}\), \(u_\pm=(\pm f'S+3mS^2\pm S^3)/y_0^2\), the square root being \(1+u/2-u^2/8+u^3/16-\dots\). Then \(y_+'+y_-'=2y_0+O(S^2)\) and \(y_-'-y_+'=-f'S/y_0+O(S^3)\), the terms of even order cancelling in the difference, and \((y_+'+y_0)(y_-'+y_0)=4y_0^2+O(S^2)\). Hence
\[
 \lambda_+^{-1}-\lambda_-^{-1}=\frac S{y_0}+O(S^3),\qquad
 \lambda_+^{-1}+\lambda_-^{-1}=-\frac{f'S^2}{4y_0^3}+O(S^4),
\]
while \(\lambda_+^{-3}+\lambda_-^{-3}=O(S^4)\), \(\lambda_+^{-3}-\lambda_-^{-3}=O(S^3)\), \(\lambda_+^{-4}+\lambda_-^{-4}=O(S^4)\). Carrying the expansions one order further gives (d). By F1 the parameter of a sum is the sum of the parameters modulo \(p^{5s}\).
(c) By F1, \(z([c_-']T_-+[c_+']T_+)\equiv c_-'z(T_-)+c_+'z(T_+)=\tfrac\Delta2(z(T_+)-z(T_-))+\tfrac\Sigma2(z(T_+)+z(T_-))\) modulo \(p^{5s}\); insert (b). \(\square\)

**Corollary 1 (good prime, \(p\nmid D\)).** Let \(n_p\) be the order of \(P_0\) in \(E(\mathbf Q_p)/E^{(s)}(\mathbf Q_p)\). It is at least three: \(P_0\notin E^{(1)}\), and \(2\bar P_0\ne O\) because \(\bar y_0\ne0\). For an exact relation:

1. \(C=0\): by (1.1) the left side of (1.2) vanishes. Modulo \(p^{3s}\) this gives \(p^s\mid\Delta\), the sieve's first digit; the modulus is then \(p^{4s}\), so \(\Delta\equiv\Sigma f'S/(4y_0^2)\bmod p^{3s}\), and \(v_p(\Delta)=s+v_p(c_0f')\) when this is less than \(3s\) (here \(\Sigma=-c_0\)).
2. \(C\ne0\): \(n_p\mid C\), so \(|C|\ge3\) and \(|C|\ge4\) on a board, and
 \[ z([C]P_0)\equiv-\frac S{2y_0}\Big(\Delta-\frac{\Sigma f'S}{4y_0^2}\Big)\pmod{p^{3s+\min(s,v_p(\Delta))}} .\tag{1.3} \]
 **The depth of \([C]P_0\).** By (1.3) it is exactly \(s+v_p(\Delta)\) when \(v_p(\Delta)<s\), and at least \(2s\) otherwise. The exact statement, valid at all coefficient sizes, uses the formal logarithm: with \(O_s\) and \(V_s\) the odd and even parts in \(S\) of \(\log_Fz(T(S))\), one has \(-\log_F z([C]P_0)=\Delta\,O_s+\Sigma\,V_s\) exactly, \(v_p(O_s)=s\), and \(V_s=-f'S^2/(8y_0^3)+O(p^{4s})\) with quartic coefficient \(\equiv-1/(16y_0^3)\) modulo \(f'\). Hence the depth is \(\min\big(s+v_p(\Delta),\ v_p(\Sigma V_s)\big)\) when the two differ, and
 \[ \text{depth of }[C]P_0\ \ge\ s+v_p(\Delta)\quad\text{whenever}\quad v_p(\Delta)\le v_p(\Sigma)+\min\big(s+v_p(f'),\,3s\big). \]
 The formulation in the task, "depth at least \(s+v_p(\Delta)\)", is correct in that range and **can fail outside it** (it need not: at a tie of the two leading valuations the even part can cancel further). Two exact boards over \(\mathbf Z_{59}\) with \(s=1\), \(v(f')=5\), \(v(\Sigma)=0\) show it: for \(v(\Delta)=4\) and for \(\Delta=0\) the depth of \([C]P_0\) is \(4\), because the quartic term is a unit times \(p^{4}\). (The first version of this report claimed the range \(v_p(\Delta)\le s+v_p(\Sigma f')\), which would give 5 and 7; the referee found the two examples and the corrected range.) [Referee's derivation and examples](../../reviews/squares-depth/REVIEW.md#local-proof-and-counterexamples) · [Reconstruction](part2_range.gp)
3. **Converse at finite precision.** Fix the aligned branch, and let \(s\le K\le3s\). Then \(\sum c_iP_i\in E^{(K)}\) if and only if \(n_p\mid C\) and (1.3) holds modulo \(p^{K}\). So, *to precision \(3s\)*, the relation says two things at such a prime: the central mark has order dividing \(C_{\epsilon(p)}\) modulo depth \(s\), and, when \(p\nmid\Delta\), the right side of (1.3) determines \(S\) modulo \(p^{3s}\) from \((m,D,c)\). An exact relation is membership at every depth and says more: for instance at \(p=11\), on the rational pair \(P,[5]P\) of the family of §3.3 with \(s=1\), replacing \(S\) by \(S+11^3\) keeps the order condition and the displayed digits and leaves a nonzero residual of depth exactly 3 (referee). Moreover, for fixed central data the depth \(s\) is not free: if \(C\ne0\) and \(p\nmid\Delta\), exactness forces \(s=v_p(z([C]P_0))\). These are conditions at one prime; they are not a lifting theorem at every prime.

A phase with \(|C_\epsilon|=2\) contains no prime of this type. A phase with \(C_\epsilon=0\) can contain such primes, each with \(p^s\mid\Delta_\epsilon\).

### 1.3 Odd primes of the opposite step where the central ordinate vanishes

Let \(p\) be odd, \(p\nmid D\), \(p\mid N_j\) for the unique such \(j\), \(l=v_p(N_j)=v_p(y_0^2)\), and \(0<l<s\). Put \(T=(-jD,0)\in E_D[2]\) and \(G=f'(-jD)=(3j^2-1)D^2\), a unit.

**Proposition 2.** \(l\) is even and the three cells of column \(j\) have valuation \(l\). The points \(F_i=P_i+T\) have depth exactly \(l/2\). \(T_\pm\) have depth exactly \(s-l/2\) and \(z(T_i)\equiv iS/(2y_0)\bmod p^{2s-3l/2}\). For an exact relation, \(C\) is even, and
\[
 C\ne0\ \Longrightarrow\ v_p(C)\ge s-l,\qquad C=0\ \Longrightarrow\ v_p(\Delta)\ge s-l .
\]
More precisely \([C]P_0=[C]F_0\) has depth exactly \(l/2+v_p(C)\).

*Proof.* \(N_j\pm S\) have valuation \(l\) and are squares. \(x(P+T)=-jD+G/(x(P)+jD)\) gives the depth of \(F_i\). Since \(f(x)=(x+jD)\big((x+jD)^2-3jD(x+jD)+G\big)\), \(v_p(y_i)=l/2\), and \((y_i'-y_0)(y_i'+y_0)=f(M_i)-f(m)\) has valuation exactly \(s\) because \(f'(m)\equiv G\). As \(p\) is odd, exactly one sign makes \(v_p(y_i'-y_0)>l/2\); then \(v_p(y_i'+y_0)=l/2\) and \(v_p(y_i'-y_0)=s-l/2\). So \(\lambda_i\) has valuation \(l/2-s\), F2 gives depth \(s-l/2\) and \(z(T_i)=\lambda_i^{-1}(1+O(p^{2s-l}))=(iS/2y_0)(1+O(p^{s-l}))\). All three marks reduce to \(\bar T\ne O\), so (1.1) forces \(C\) even, and then \([C]P_0=[C]F_0\); F1 gives its depth, which by (1.1) is at least \(s-l/2\). If \(C=0\), F1 and the congruence for \(z(T_i)\) give \(\Delta S/(2y_0)\equiv0\bmod p^{2s-3l/2}\). \(\square\)

The exponent \(s-l\) is the exponent of \(p\) in \(F_S\). Hence the part of \(F_S\) at these primes divides the signed sums. (The points themselves are deeper, \(s-l/2\); recording only \(s-l\) discards positive information.) The same bound is in [the profile report, §4](../profiles/REPORT.md).

### 1.4 Odd primes dividing both steps; the prime 3

Let \(p\) be odd with \(p\mid D\), \(p\mid S\); \(d=v_p(D)\). Then \(m\), the \(M_i\) and the \(y_i\) are units and the marks lie in \(E_0\). Proposition 1 holds verbatim. For the left side of (1.1) use \(\ell_p(P)=p^{-1}\log_F z([p]P)\) on \(E_0(\mathbf Q_p)\), with \(\log_F(z)=\sum_{k\ge0}(-1)^k\binom{2k}kD^{2k}z^{4k+1}/(4k+1)\) the formal logarithm. It is a homomorphism to \(\mathbf Z_p\), \(v_p(\ell_p(P))=v_p(z(P))\) on \(E^{(1)}\), \(\log_F z\equiv z\bmod p^{5r+2d-v_p(5)}\) at depth \(r\), and \(\ell_p(P_0)\) is a unit by F3.

**Proposition 3.** For an exact relation and a shared odd prime,
\[
 C\,\ell_p(P_0)\equiv-\frac S{2y_0}\Big(\Delta-\frac{\Sigma f'S}{4y_0^2}\Big)\pmod{p^{3s}},\qquad \ell_p(P_0)\in\mathbf Z_p^\times .
\]
Consequently:

- \(C\ne0\) and \(v_p(\Delta)<s\): \(v_p(C)=s+v_p(\Delta)\). \(C\ne0\) and \(v_p(\Delta)\ge s\): \(v_p(C)\ge2s\).
- \(C=0\): \(\Delta\equiv\Sigma f'S/(4y_0^2)\bmod p^{3s}\), and \(v_p(\Delta)=s+v_p(f')\) exactly. Here \(p\nmid c_0\): otherwise \(p\) divides \(\Delta\) and \(\Sigma=-c_0\), hence both endpoints, against primitivity.
- \(v_p(f')=v_p(3m^2-D^2)\) is \(1\) at \(p=3\) and \(0\) at \(p\ge5\); both are below \(2s\), so the quartic term of §1.2 does not interfere here.

So **at 3 a zero signed sum forces \(v_3(\Delta)=v_3(S)+1\)**, one more power than the sieve uses, and at shared primes \(p\ge5\) it forces \(v_p(\Delta)=v_p(S)\) with no extra power. The extra power is **not** special to the additive cusp: it is the factor \(f'(m)=3m^2-D^2\) in the second-order term of (1.2). It occurs at 3 because \(3\mid D\); it occurs at a good prime of \(S\) exactly when \(p\mid3m^2-D^2\) (Corollary 1.1); it does not occur at shared primes \(p\ge5\). In particular the profile \((1,4,5)\) with middle coefficient 4 has signed sums \(10,8,0,-2\), none divisible by 3 except the zero sum, whose \(\Delta=\pm6\) has \(v_3=1<s+1\): excluded at every height, in agreement with the two parallel reports.

### 1.5 The prime 2

**Refereed elsewhere.** \(s=v_2(S)\ge3\); with \(y_i'\equiv y_0\bmod4\), the centre-to-end differences \(T_\pm\) have depth \(s-1\) and \(z(T_i)\equiv iS/(2y_0)\bmod2^{2s-3}\); \(C\ne0\Rightarrow2^{s-1}\mid C\); \(C=0\Rightarrow2^{s-2}\mid\Delta\). [Theorem §3](../THEOREM.md#3-further-one-axis-estimates)

**Proved here, refereed.** On the integral model \(y'^2=x'^3-(D/4)^2x'\), \(x=4x'\), \(y=8y'\), the parameter is \(z'=2z\) and the marks lie at depth one. Its formal logarithm has only terms of degree \(4k+1\) with odd denominators, converges at depth one and is additive there (the identity \(\log F(z_1,z_2)=\log z_1+\log z_2\) of formal series may be evaluated, all terms tending to zero). With \(\Lambda=\log\circ z'\): \(v_2(\Lambda(P_0))=1\), \(\Lambda(T_i)\equiv iS/y_0\bmod2^{2s-2}\), and (1.1) gives \(C\Lambda(P_0)\equiv-\Delta S/y_0\bmod2^{2s-2}\). Hence
\[
 C\ne0,\ v_2(\Delta)<s-2\ \Longrightarrow\ v_2(C)=s-1+v_2(\Delta);\qquad C\ne0,\ v_2(\Delta)\ge s-2\ \Longrightarrow\ v_2(C)\ge2s-3 .
\]
**Proved in the profile report and by the referee; checked here.** For \(C=0\): \(v_2(\Delta)=s-2+v_2(c_0)\), which with primitivity forces \(c_0\equiv2\bmod4\), odd endpoints and \(v_2(\Delta)=s-1\). Here it is checked, in the form \(\Delta\equiv\Sigma f'S/(4y_0^2)\bmod2^{3s-6}\), on 136 boards over \(\mathbf Z_2\) with a relation to working precision. [Profile report, §2](../profiles/REPORT.md) · [Review](../../reviews/squares-depth/REVIEW.md#nonunit-ordinate-shared-primes-and-2)

### 1.6 Checks

All in exact rational arithmetic or \(p\)-adic arithmetic with a precision guard; no failures. No rational board with a relation exists to test on, so each part is tested where its own hypotheses hold.

| Data | What is checked | Count |
| --- | --- | ---: |
| The rational triple \((-528,-363,-198)\) on \(E_{1254}\) (the only triple with abscissae in progression among points of height \(\le3000\) on \(E_n\), \(n\le3000\) squarefree; independent, so no relation) | Prop. 1(a), 1(b) at \(p=5\) | 3 |
| 10 rational pairs of doubles on rank-one twists (two full lines of a board, exact relation \(3P_0=\pm P_1\)) | Prop. 1(a), (1.3) mod \(p^{2s}\), \(n_p\mid C\), \(|C|\ge3\); the squared forced depth divides the denominator of \(X([C]P_0)\) | 36 primes, 10 pairs |
| 1,152 boards over \(\mathbf Z_p\), \(5\le p\le59\), unit and nonunit ordinates, every \(c\) with \(|c_i|\le14\) and \(\sum c_iP_i\in E^{(2s)}\) | first digit: \(C=0\Rightarrow p^s\mid\Delta\); \(C\ne0\Rightarrow[C]P_0\in E^{(s)}\) and (1.3) mod \(p^{2s}\); Prop. 2 | 39,824 vectors |
| 12,995 boards over \(\mathbf Z_p\), \(5\le p\le43\), with a prescribed word whose relation holds to the working precision (a secant iteration in \(S\), residual at depth at least 40 of 140 digits) | (1.2) and (1.3) modulo \(p^{3s}\) | 3,327 with \(C=0\), 9,668 with \(C\ne0\) |
| 5,172 boards over \(\mathbf Z_3\) and 5,752 over \(\mathbf Z_2\), same construction | Prop. 3 and §1.5 | all |
| 126 boards over \(\mathbf Z_2,\mathbf Z_3\), every \(c\) in the box at formal level \(\ge4s\) (resp. \(3s\) at 2) | necessity of the valuations of §§1.4–1.5 | 2,241 vectors |
| 636 boards over \(\mathbf Z_p\), \(3\le p\le47\), \(s=1,2,3\), good and cusp reduction; no relation | Prop. 1(a), (b) with the moduli \(p^{3s},p^{3s},p^{4s}\); (1.2) with modulus \(p^{3s+\min(s,v_p(\Delta))}\) for all \(|c_\pm'|\le7\) | 142,464 pairs |
| 888 boards over \(\mathbf Z_p\), \(5\le p\le61\), including boards with \(p^3\mid f'\); no relation | Prop. 1(d) modulo \(p^{5s}\) | 106,560 pairs |
| The referee's two boards over \(\mathbf Z_{59}\) (\(D=153732358\), \(C=54\cdot15\cdot59^3\), words \((1,C-2-59^4,1+59^4)\) and \((1,C-2,1)\)), relation to depth \(\ge80\) | depth of \([C]P_0\) is 4 in both; Prop. 1(d) | 2 |

The boards "with a prescribed word" are numerical solutions of the relation to a stated precision. The count 9,668 is a check of (1.2)–(1.3) on such boards; it is not a lifting theorem (no Hensel condition is verified in the script), and a designated working prime for a profile is a different statement from local families at every prime. [local.gp](local.gp) · [output](local.out) · [digits.gp](digits.gp) · [output](digits.out) · [secant.gp](secant.gp) · [output](secant.out) · [part2_range.gp](part2_range.gp) · [output](part2_range.out)

## 2. Global statements

### 2.1 Four phase factors

**Proved here, refereed** (the factorisation itself, without the link to the word, is in [the heights report, §4](../sector23/PART2.md)). For \(\epsilon\in\{\pm1\}^2\) let
\[
 N_\epsilon=\prod_{p\,:\,\epsilon(p)=\epsilon}p^{\,s_p-l_p},\qquad F_S=\prod_\epsilon N_\epsilon=\exp(2K_S),
\]
pairwise coprime. This needs no relation and no rank hypothesis: on **every** board, at every prime of \(N_\epsilon\) the three aligned differences \(\epsilon_iP_i-\epsilon_jP_j\) lie in the formal group. Their depths are \(s\) at unit and shared odd primes, \(s-l/2\) at nonunit primes; at 2 the two centre-to-end differences have depth \(s-1\) and the end-to-end difference depth \(s\) (its abscissa increment is \(2S\)). Equivalently every point of
\[
 \Lambda_\epsilon=\Big\{\sum a_iP_i:\ \sum\epsilon_ia_i=0\Big\}=\langle T_-^\epsilon,T_+^\epsilon\rangle
\]
has \(v_p(x)\le-2(s_p-l_p)\) at each odd prime of \(N_\epsilon\), and \(v_2(x)\le-2(s_2-1)\) at 2 if \(\epsilon=\epsilon(2)\). The coupling identity of the theorem is the statement about the three generators: the finite part of \(2\langle P_i,P_j\rangle\) is \(-\tfrac12\sum_\epsilon\epsilon_i\epsilon_j\log N_\epsilon\) up to the dyadic correction.

What a relation adds is one fact. If the axis has rank two and \(C_\epsilon\ne0\), then \(\Lambda_\epsilon\) has rank two and **finite index \(|C_\epsilon|\)** in the marked lattice \(\Lambda\cong\mathbf Z^3/\mathbf Zc\) (the map \(a\mapsto\epsilon\cdot a\bmod C_\epsilon\) is onto with kernel \(\Lambda_\epsilon\)); if \(C_\epsilon=0\) it has rank one. The statement "\([C_\epsilon]P_0\) is deep" is the membership \([C_\epsilon]P_i\in\Lambda_\epsilon\), which is (1.1).

### 2.2 Theorem A: the support of the content-adjusted opposite step

**Proved here, refereed.** Let the \(D\)-axis have the exact primitive relation \(c\). For each phase \(\epsilon\):

1. If \(C_\epsilon=0\) then \(N_\epsilon\mid4\Delta_\epsilon\), and \(N_\epsilon\mid\Delta_\epsilon\) unless \(\epsilon=\epsilon(2)\). Such a phase can carry primes, including good unit primes.
2. If \(C_\epsilon\ne0\), write \(N_\epsilon=N_\epsilon^{\rm u}N_\epsilon^{\rm b}\), the first factor collecting the odd primes prime to \(D\) with unit central ordinate. Then \(N_\epsilon^{\rm b}\mid2C_\epsilon\), and for \(i\in\{-,0,+\}\)
 \[ (N_\epsilon^{\rm u})^2\ \Big|\ \operatorname{den}x\big([C_\epsilon]P_i\big). \]
 At each prime of \(N_\epsilon^{\rm u}\) the central mark has order dividing \(C_\epsilon\), at least three, modulo depth \(s_p\).
3. If \(|C_\epsilon|=2\) then \(N_\epsilon=1\): no unit prime, no odd prime of the other kinds (it would divide \(C_\epsilon\)), and not the prime 2 (it would need \(2^{s-1}\mid2\) with \(s\ge3\)).

*Proof.* §§1.2–1.5 prime by prime; for \(i=\pm\), \([C]P_i'=[C]P_0+[C]T_i\). \(\square\)

So all of \(F_S\) except a factor at most \(4\prod_\epsilon(|C_\epsilon/2|\text{ or }|\Delta_\epsilon|)\) divides \(\prod_{C_\epsilon\ne0}B_{|C_\epsilon|}(P_0)\), where \(B_n(P)^2=\operatorname{den}x([n]P)\) is the elliptic divisibility sequence of the central mark. For two-support words this is the classical identity \(x([q]P)-x(P)=-\psi_{q-1}\psi_{q+1}/\psi_q^2\). In general it is the arithmetic form of a geometric remark, not used below: on the relation curve of the profile, setting \(S=0\) makes the three marks coincide up to sign, so the relation degenerates to \([C_\epsilon]P_0=O\) for some \(\epsilon\).

### 2.3 Theorem B: the depth inequality

**Proved here, refereed.** With \(\delta_\epsilon=\log2\) if \(\epsilon=\epsilon(2)\) and \(0\) otherwise:

1. **Mark form.** For every phase with \(C_\epsilon\ne0\) and every \(i\),
 \[ C_\epsilon^2\,\widehat h(P_i)\ \ge\ K_D+\log N_\epsilon-\delta_\epsilon .\tag{2.1} \]
 The difference of the two sides is the sum of the remaining local heights of \([C_\epsilon]P_i\): excess depth at the primes of the phase itself, its poles at other primes beyond the common depth, \(\tfrac12\log|X([C_\epsilon]P_i)|_\infty\ge0\), and \(\xi\ge0\).
2. **Lattice form.** For every \(a\in\mathbf Z^3\setminus\mathbf Zc\),
 \[ \widehat h\Big(\sum a_iP_i\Big)\ \ge\ K_D+\sum_{\epsilon\,:\,\epsilon\cdot a\in C_\epsilon\mathbf Z}\log N_\epsilon-\delta, \tag{2.2}\]
 where for \(C_\epsilon=0\) the condition is \(\epsilon\cdot a=0\), and \(\delta=\log2\) if the phase of 2 occurs in the sum and \(0\) otherwise (the loss is charged once). It contains (2.1) (\(a=C_\epsilon e_i\)) and the pair inequalities behind the coupling identity (\(a=e_i\mp e_j\)).
3. **Hermite form.** Let \(A\) be the covolume of \(\Lambda\) for \(\widehat h\); \(A|c_k|=\sqrt{h_ih_j-\langle P_i,P_j\rangle^2}<L+\tfrac12\log2\). For \(C_\epsilon\ne0\),
 \[ K_D+\log N_\epsilon-\delta_\epsilon\ \le\ \frac2{\sqrt3}\,|C_\epsilon|\,A\ <\ \frac2{\sqrt3}\,\frac{|C_\epsilon|}{\|c\|_\infty}\,\big(L+\tfrac12\log2\big).\tag{2.3} \]

*Proof.* Let \(R=\sum a_iP_i\ne O\) with \(\epsilon\cdot a\in C_\epsilon\mathbf Z\). Then \(R=[\epsilon\cdot a]P_0+\sum_\pm[\epsilon_ia_i]T_i\) lies in \(\Lambda_\epsilon\), so at each prime of \(N_\epsilon\) it has at least the depth of §2.1. Its normalised abscissa \(X=x/D\) therefore has pole depth \(\tfrac12\log^+|X|_p\) at least \(s\log p\) at a unit prime, \((s-l/2)\log p\) at a nonunit prime, \((s+d/2)\log p\) at a shared odd prime, and \((s-1+d/2)\log2\) at 2; at primes of \(D\) outside the phase it keeps the common depth (refereed closure of the depth subgroups). Summing, \(\tfrac12\log\operatorname{den}X(R)\ge K_D+\log N_\epsilon-\delta_\epsilon\), and several phases add because the \(N_\epsilon\) are coprime. \(R\) is a nonzero rational double, so \(\widehat h(R)\ge\tfrac12h(X(R))\ge\tfrac12\log\operatorname{den}X(R)\), with zero error (refereed). (2.3): the minimum of \(\Lambda_\epsilon\) is at most \(2/\sqrt3\) times its covolume \(|C_\epsilon|A\), and the area of two marks is \(A|c_k|\). \(\square\)

This is the global inequality asked for, and it does couple places: the left side of (2.1) is a canonical height, the right side a sum over all primes of \(F_S\) in one phase. It is not a statement at one place.

### 2.4 Corollaries

**Proved here, refereed.**

1. **Sum over phases.** With \(h_{\min}=\min_i\widehat h(P_i)\): a two-support word has no zero phase, a full-support word at most one, and in it \(\Delta_\epsilon\ne0\), \(|\Delta_\epsilon|\le2\|c\|_\infty\). Hence
 \[ 2K_S\ \le\ \sum_{C_\epsilon\ne0}\big(C_\epsilon^2h_{\min}-K_D\big)+\log(64\|c\|_\infty)\ \le\ 4W\,h_{\min}+\log(64\|c\|_\infty). \]
2. **No small mark for a fixed word.** Some phase with \(C_\epsilon\ne0\) has \(\log N_\epsilon\ge\tfrac14(2K_S-\log(8\|c\|_\infty))\). With \(K_S>0.23L\) (refereed) and \(|C_\epsilon|\le\|c\|_1\), every mark satisfies
 \[ \widehat h(P_i)\ >\ \frac{0.115\,L-\tfrac14\log(128\|c\|_\infty)}{\|c\|_1^{2}} . \]
 For the central mark, \(\widehat h(P_0)<\log(e/\sqrt{g_0})+\tfrac12\log2\), so the root content \(\sqrt{g_0}\) of the central line is less than \(\sqrt2\,e\,(N_\epsilon/2)^{-1/C_\epsilon^2}\): the central line cannot be a bounded progression scaled by almost all of \(e\). The existing lower bounds \(K_D\), \(f(\operatorname{sf}D)\), \((\log S-2K_S)/6\) can all stay bounded as \(e\to\infty\); this one cannot, for a fixed word. This is a genuine necessary condition.
3. **Two-sided covolume.** Summing (2.3) over the phases with \(C_\epsilon\ne0\) and using \(\sum_\epsilon|C_\epsilon|\le6\|c\|_\infty\):
 \[ \frac{\sqrt3}{12}\Big(2K_S-\log(64\|c\|_\infty)\Big)\ \le\ A\,\|c\|_\infty\ <\ L+\tfrac12\log2 . \]
 With \(K_S>0.23L\) the left side exceeds \(0.0663L-0.145\log(64\|c\|_\infty)\). The previous lower bound \(A\ge\tfrac{\sqrt3}2\max(K_D,f(\operatorname{sf}D))\) need not grow with \(e\); the new one is the stronger of the two exactly when \(2K_S-\log(64\|c\|_\infty)>6\|c\|_\infty\max(K_D,f)\), which for large \(L\) holds when \(\|c\|_\infty\max(K_D,f)<0.076L\). Since \(h_ih_j\ge(Ac_k)^2\) and \(h_i<L+\tfrac12\log2\), for a fixed word and large \(e\) the two marks other than the one of largest coefficient have height at least \(0.004L\), and the third at least \(0.004L\,(c_{\rm mid}/c_{\max})^2\), where \(c_{\rm mid}\) is the second largest coefficient.
4. **Small phases are small.** By (2.3), for \(C_\epsilon\ne0\), \(N_\epsilon<2\exp\!\big(1.155\,(|C_\epsilon|/\|c\|_\infty)(L+0.35)\big)\). A phase whose signed sum is a small fraction of the norm carries a correspondingly small part of \(F_S\). Since \(\sum_\epsilon|C_\epsilon|\ge4\|c\|_\infty\), the four bounds together allow \(F_S\) up to \(e^{4.6}\), above the trivial \(F_S<e^2\).

## 3. What the size comparison excludes: nothing that was tested

### 3.1 The comparison of the task is implied by trivial bounds on a large range

**Proved here, refereed.** For a phase with \(C_\epsilon\ne0\) that is not empty, \(|C_\epsilon|\ge4\). In (2.1), \(\log N_\epsilon\le\log F_S\le\log S<2L\) trivially, and \(K_D\le\widehat h(P_i)\) (refereed). So the *individual* mark inequality (2.1) follows from these bounds as soon as
\[
 (C_\epsilon^2-1)\,\widehat h(P_i)\ \ge\ 2L,\quad\text{in particular whenever } \widehat h(P_i)\ge 2L/15 .
\]
The comparison proposed in the task, \(C^2(\log e+\tfrac12\log2)\) against a multiple of \(K_{\rm opp}\), is therefore always satisfied: the multiple is \(2\) (a formal depth \(s\) is a pole of order \(2s\) of the abscissa, and \(K_{\rm opp}\) counts \(s/2\)), \(K_{\rm opp}<\log e\), and \(C^2\ge16\). The sufficient condition is \((C_\epsilon^2-1)\widehat h(P_i)\ge2L\); it can hold below \(2L/15\) as well (for instance \(|C_\epsilon|=10\), \(\widehat h(P_i)=L/20\)). Where it fails, which requires a mark on a line whose root content is within a factor \(e^{2/15}\) of its maximum \(\sqrt{M_i}\), the inequality is not implied by these trivial bounds and gives Corollary 2.4.2; this argument supplies neither a contradiction nor a redundancy statement there. A zero phase has no inequality of this form. The phases with \(|C_\epsilon|=2\) are empty and a zero phase is bounded by \(4|\Delta_\epsilon|\) (Theorem A); the mass \(K_S>0.23L\) then sits in the phases of large \(|C_\epsilon|\), which is where the Gram relation wants it and where (2.1)–(2.3) are weakest.

### 3.2 The size models on the table

**Numerical (floating-point linear and semidefinite programming).** The question "how many of the 20,349 survive this inequality" has the answer: all of them, in the following sense.

*The model.* Every quantity is divided by \(L\) and \(L\to\infty\) for a fixed magnitude profile. The unknowns are real: \(h_i\), the four masses \(\kappa_\epsilon=\tfrac12\log N_\epsilon\), the archimedean pair terms \(0\le r_{ij}\le(2-\sigma)/2\), \(K_D\), \(\sigma=\log S/L\in[\tfrac32,2]\). The constraints are the refereed Gram facts (\(Gc=0\) with \(2G_{ij}=-\sum_\epsilon\epsilon_i\epsilon_j\kappa_\epsilon\pm r_{ij}\); \(K_D\le h_i\le1\); \(\sum h_i\ge2+K_D\); \(h_i\ge(\sigma-2K_S)/6\); \(0.23\le K_S\le\sigma/2\)) and the new ones (\(\kappa_\epsilon=0\) when \(C_\epsilon\in\{0,\pm2\}\); (2.1); (2.3) or (2.2)). The question asked is whether **there exists** such a real point. An exact board fixes much more: the masses are logarithms of coprime integers, each prime has a local order dividing its signed sum, all phases share the digits of one \(S\), the reflected row and the exact real terms are determined. None of this is in the model. A feasible point is not a board and proves nothing about existence; a model with no infeasible profile shows only that **this comparison of sizes** does not exclude.

| Constraint set (linear relaxation, all 20,349) | Feasible |
| --- | ---: |
| Gram facts only | 20,349 |
| + empty phases \(C_\epsilon\in\{0,\pm2\}\) | 20,349 |
| + mark form (2.1) | 20,349 |
| + Hermite form (2.3) | 20,349 |

1,689 survivors have a zero signed sum and 1,207 a signed sum \(\pm2\) (2,770 have one or the other); for them one or two phases are emptied and the others still carry the mass. Restricted to the 14,663 profiles of the strengthened sieve the four counts are 14,663. The referee re-solved the strongest LP and matched the saved table.

The unrelaxed model is a semidefinite programme with the lattice form (2.2) imposed on **every** vector of \(\mathbf Z^3/\mathbf Zc\) by cutting planes: solve, enumerate all vectors with \(a^{\mathsf T}Ga\le K_D+2K_S\) (above that bound (2.2) holds automatically in the model), add the violated ones, repeat. The enumeration is complete: the basis of \(\mathbf Z^3/\mathbf Zc\) is Lagrange-reduced for the solution's form, which bounds the coordinates of every such vector, and the script reports any truncation of that box. (The first version enumerated in an unreduced basis with a cap of 400 and did not report truncation; the referee found a profile whose sufficient radius there exceeded 4,000, and repeated both subsets with an uncapped enumeration.)

| Set (unrelaxed model, every lattice vector) | Profiles | Feasible | Infeasible | Undecided | Box truncated |
| --- | ---: | ---: | ---: | ---: | ---: |
| all single-axis survivors | 20,349 | 20,349 | 0 | 0 | 0 |
| of which: a signed sum in \(\{0,\pm2\}\) (separate run) | 2,770 | 2,770 | 0 | 0 | 0 |
| every tenth survivor (separate run) | 2,035 | 2,035 | 0 | 0 | 0 |

The largest box needed was 167 (cap 400), so no enumeration was truncated. The referee's independent replay, with its own separation routine, covers the two smaller sets (4,535 distinct profiles) and agrees.

The verdicts are floating-point, at tolerance \(10^{-6}\); there is no exact certificate. [phase_lp.py](phase_lp.py) · [output](phase_lp.out) · [per-profile table](phase-lp-74.csv.gz) · [phase_sdp.py](phase_sdp.py) · [outputs](phase_sdp_small.out), [sample](phase_sdp_sample.out), [all](phase_sdp_all.out) · [per-profile verdicts](phase-sdp-74.csv.gz) · [referee's independent checker](../../reviews/squares-depth/models.py)

**Smallest examples** (unrelaxed model, all lattice vectors satisfied; heights in units of \(L\)):

| Profile | Signed sums | Heights \(h_-,h_0,h_+\) | \(K_S\) | Phase masses \(\kappa_\epsilon\) | \(K_D\) |
| --- | --- | --- | ---: | --- | ---: |
| \((0,5,1)\) | \(6,6,4,4\) | \(1.00,\ 0.040,\ 1.00\) | 0.705 | \(0.291,0.210,0.111,0.094\) | 0.015 |
| \((2,3,5)\) | \(10,6,0,-4\) | \(0.93,\ 0.89,\ 0.36\) | 0.742 | \(0.639,0.094,0,0.009\) | 0.061 |
| \((2,5,3)\) | \(10,6,4,0\) | \(0.93,\ 0.36,\ 0.89\) | 0.742 | \(0.639,0.094,0.009,0\) | 0.061 |
| \((1,4,5)\) | \(10,8,0,-2\) | \(0.98,\ 0.65,\ 0.42\) | 0.798 | \(0.557,0.242,0,0\) | 0.019 |

\((1,4,5)\) has a feasible point in the size model and is nevertheless excluded at every height by the 3-adic digit of §1.4. This is the plainest illustration that the size model is weaker than the identity it was built from.

### 3.3 The two rational rows on \(E_{4896}\)

**Exact divisibility checks; the table is numerical.** On the family of [the heights report, §5](../sector23/PART2.md): \(P=(145^2,127\cdot145\cdot161)\) on \(E_{4896}\), \(P_0=P\), \(P_+=[q]P\), word \((0,q,-1)\) on the two rational rows, signed sums \(q\mp1\). For odd \(3\le q\le23\): every odd prime of \(S\) prime to \(D\) with unit ordinate has a sign \(\eta\) with \([q-\eta]P\) at depth at least \(v_p(S)\); the product \(N_\eta^{\rm u}\) of these prime powers divides \(B_{q-\eta}(P)\); the nonunit primes met (six) satisfy \(p^{s-l}\mid q-\eta\); the sign with \(q-\eta=2\) at \(q=3\) carries no prime.

**What the table measures.** The statistic is \((q-\eta)^2\widehat h(P)-\log N_\eta^{\rm u}\): the **unit-part slack**, pooled by the sign on the two rational rows. It omits \(K_D\), the dyadic correction, the nonunit and shared primes and the split of each sign into two phases by the third row, so it is not the slack of (2.1) for a board.

| \(q\) | \(\log e\) | \(K_S/\log e\) | \(\eta\) | \(\log N_\eta^{\rm u}\) | \((q-\eta)^2\widehat h(P)\) | unit-part slack |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 124.7 | 0.887 | \(+1\) | 59.38 | 80.41 | 21.03 |
| 5 | 124.7 | 0.887 | \(-1\) | 158.73 | 180.93 | 22.20 |
| 13 | 849.9 | 0.982 | \(-1\) | 963.08 | 985.08 | 22.00 |
| 23 | 2658.9 | 0.994 | \(+1\) | 2411.02 | 2432.55 | 21.53 |
| 23 | 2658.9 | 0.994 | \(-1\) | 2872.41 | 2894.93 | 22.52 |

Over the eleven odd \(q\) from 3 to 23 the unit-part slack lies between 20.10 and 24.21. **It is not bounded in \(q\):** the referee computed 27.18 at \(q=53\), \(\eta=-1\), and it is unbounded for a structural reason (\(2^{v_2(q-1)}\) divides \(B_{q-1}(P)\) and is not in the odd \(N^{\rm u}\)). What holds for every \(q\) is the divisibility and the sign of the slack: on these two rows \(S\,b^{-2}=x([q]P)-x(P)=-\psi_{q-1}\psi_{q+1}/\psi_q^2\), so the unit parts of the two sign classes are divisors of \(B_{q\mp1}(P)\), and (2.1) for the central mark is the decomposition of \(\widehat h([q\mp1]P)\) into local heights with nonnegative terms dropped. The slack is small compared with either side in the range tested. **What is proved for every \(q\) is that the unit-part slack on these two rows is nonnegative.** This is a statement about two rows: with no rational reflected row there is no assignment of the primes to four phases, so (2.1) as a statement about a board is not tested on this configuration. The construction fails to be a board in its reflected row; the heights report's single-sign-per-prime test, which uses the exact real term, rejects it for all large indices. [family.gp](family.gp) · [output](family.out) · [Reflected-row test](../sector23/PART2.md#6-what-the-unsplit-prime-test-adds-on-this-family)

### 3.4 One possible missing input

**Proved here, refereed (the lower bound).** By §2.1 a board gives, for each phase, two rational points \(T_-^\epsilon,T_+^\epsilon\in E_D(\mathbf Q)\) whose root denominators \(B(T)\), \(B(T)^2=\operatorname{den}x(T)\), satisfy
\[
 N_\epsilon\ \big|\ \gcd\big(B(T_-^\epsilon),B(T_+^\epsilon)\big)\quad(\text{or }N_\epsilon/2\text{ in the phase of 2}),\qquad \prod_\epsilon N_\epsilon=F_S .
\]
When the axis has rank two and \(C_\epsilon\ne0\) the two points are independent, their heights are below \(4L+2\log2\), and some nonzero phase has
\[ \log\gcd\big(B(T_-),B(T_+)\big)>0.115L-\tfrac14\log(8\|c\|_\infty)-\log2 . \]
With the refereed \(\|c\|_\infty<0.652L+0.226\) the error is controlled also for varying words. So a rank-two axis produces **two independent rational points with a common root denominator whose logarithm exceeds 2.7% of the larger canonical height**, for all sufficiently large \(e\) (the asymptotic ratio is at least \(0.115/4\)). This is a lower bound for a common divisor. Height inequalities bound a common divisor by the height (that is (2.2)); independence alone gives no upper bound. A bound of greatest-common-divisor type for two independent points would.

**Literature and the conditional theorem, in brief** (details in [Part 2, §1](PART2.md)). For a fixed curve over \(\mathbf Q\) and fixed independent points, the bound \(\log\gcd(B_{jP},B_{jQ})\le\varepsilon j^2+O(1)\) is a conjecture of Silverman, which follows from Vojta's conjecture for the blow-up of \(E^2\) at the origin. Unconditional results exist over function fields and for the multiplicative group. The referee and I found no unconditional bound of the required strength over number fields for two independent points. **A bound uniform in the quadratic twist for all independent rational doubles, with twist coefficient below 1, is false** (an explicit family, found by the second referee). What suffices for the rank statement is the bound restricted to the pairs that a deficient axis of a board produces, with twist coefficient below \(23\sqrt3/40\); that restricted bound is open and cannot be tested, since no board is known. [Silverman, Conjecture 1](https://arxiv.org/abs/math/0402016) · [Silverman, Monatsh. Math. 145 (2005), Theorem 3](https://arxiv.org/abs/math/0407415) · [Ghioca–Hsia–Tucker](https://arxiv.org/abs/1703.01343) · [Bugeaud–Corvaja–Zannier](https://doi.org/10.1007/s00209-002-0449-z) · [Barroero–Capuano–Turchet](https://arxiv.org/abs/2205.05562)

**Strongest negative statement that is justified** (the referee's wording): the stated trivial comparison cannot cut a mark in its height range; the tested size models gave no numerical exclusions on their stated sets. No impossibility theorem for depth arguments follows. A coupled use of the same local identity, with actual prime powers, higher digits and all marks of the same board, is not ruled out by anything here.

## 4. Rank one

**Proved here, refereed; the same statement is in [the heights report, §1](../sector23/PART2.md) (refereed), found independently.** Rank one is impossible on either axis, with no assumption on the other. The identity is not needed, and gives nothing more.

*Proof.* Refereed: \(h_i<H=L+\tfrac12\log2\); \(\sum_ih_i>2L\); and for \(i\ne j\), \(|\langle P_i,P_j\rangle|\le\tfrac12K_S+\tfrac14\log(6m/S)-\tfrac16\log2\le b:=\tfrac12L+\tfrac14\log6-\tfrac16\log2\), using \(K_S\le\tfrac12\log S\). In rank one \(\langle P_i,P_j\rangle^2=h_ih_j\). Order \(h_1\ge h_2\ge h_3\). Then \(h_2\le\min(h_1,b^2/h_1)\) and \(\sum h_i\le h_1+2\min(h_1,b^2/h_1)\le\max(3b,\ H+2b^2/H)\) by convexity on \([b,H]\). Now \(3b<2L\) for \(L>1.995\), and \(H+2b^2/H<2L\) for \(L>1.726\). Every board has \(e\ge13\), because \(m\) is the median of nine distinct squares of integers prime to six; \(L>2.56\). \(\square\)

With a relation of rank-one type the identity reads: \(P_i=[n_i]R\), and at a unit prime of phase \(\epsilon\) the order of \(R\) modulo depth \(s\) divides \(n_i-\epsilon_in_0\) for both \(i\). The global form is \((n_i-\eta n_j)^2\,\widehat h(R)\ge K_D+\sum_{\epsilon_i\epsilon_j=\eta}\log N_\epsilon-\log 2\), which is the pair inequality already contained in the coupling identity. So the answer to the fourth question is: yes, rank one is excluded without the working paper, but by Cauchy–Schwarz on the refereed Gram bound; the depth identity adds no information in rank one.

## 5. Answers to the relayed questions

1. **Exact local families at a good prime, arbitrary depth** ([profile report, §5](../profiles/REPORT.md)). Consistent with §1.2: to precision \(3s\) a good prime of \(F_S\) imposes "order of \(P_0\) divides \(C_\epsilon\)" and (1.3). The scripts here solve the relation numerically on 9,668 such boards and check (1.3) on them; that is a check of the congruence, not a proof that such families exist at every prime. The summed inequality survives as a constraint on sizes, \(\sum_{p\in\epsilon}(s_p-l_p)\log p\le C_\epsilon^2\widehat h(P_i)-K_D+\delta_\epsilon\), implied by trivial bounds whenever \((C_\epsilon^2-1)\widehat h(P_i)\ge2L\) (§3.1).
2. **The extra power at 3** ([curve report](../profile-curves/REPORT.md)). True; Proposition 3. It is the factor \(3m^2-D^2\) of the second-order term, so it is forced at 3, absent at shared primes \(p\ge5\), and present at a good prime exactly when \(p\mid3m^2-D^2\).
3. **Does the statement beyond the first digit couple places?** The digit statements of §1 are single-place. The inequality of §2.3 couples all primes of one phase against a canonical height. As a comparison of sizes it excluded nothing that was tested (§3); it does not use the digits.
4. **The family on \(E_{4896}\)** ([heights report, §5](../sector23/PART2.md)). On its two rational rows the unit-part slack of (2.1) is nonnegative for every \(q\) (§3.3); the two rows alone carry no four-phase assignment, so this is not a test of a board. The 14,663 residual profiles: none excluded by the size models (§3.2).
5. **Rank one** ([heights report, §1](../sector23/PART2.md)). Confirmed by an independent derivation (§4).

## 6. Files, reproduction, evidence

Run from the repository root; `gp` is PARI/GP 2.17, Python 3 with numpy, scipy, cvxpy, clarabel (a virtual environment in this folder is git-ignored).

~~~sh
nice -n 19 gp -q squares/depth/local.gp  < /dev/null      # about 7 min
nice -n 19 gp -q squares/depth/digits.gp < /dev/null      # about 3 min
nice -n 19 gp -q squares/depth/secant.gp < /dev/null      # seconds
nice -n 19 gp -q squares/depth/part2_range.gp < /dev/null # about 1 min
nice -n 19 gp -q squares/depth/family.gp < /dev/null      # seconds
nice -n 19 python3 -B squares/depth/phase_lp.py --residual squares/profiles/residual-74.csv.gz --out squares/depth/phase-lp-74.csv.gz   # about 6 min
nice -n 19 python3 -B squares/depth/phase_sdp.py --show 0 5 1 --show 2 3 5 --show 2 5 3 --show 1 4 5
nice -n 19 python3 -B squares/depth/phase_sdp.py --only-small --workers 4
nice -n 19 python3 -B squares/depth/phase_sdp.py --limit 1850 --workers 4       # every tenth survivor
nice -n 19 python3 -B squares/depth/phase_sdp.py --workers 4 --out squares/depth/phase-sdp-74.csv.gz   # all 20,349; about 13 min
~~~

| Claim | Level |
| --- | --- |
| Propositions 1(a)–(c), 2, 3, Corollary 1 as stated here, §1.5 | written proof, independently refereed (range of Corollary 1.2 corrected by the referee); exact checks of §1.6 |
| Proposition 1(d) (next order) | written here after the review, not refereed; exact check on 888 boards and on the referee's two examples |
| Theorems A, B, corollaries 2.4 | written proof, independently refereed |
| §3.1 | written proof, independently refereed |
| §3.2 | numerical (floating-point LP on all 20,349, matched by the referee; SDP with complete enumeration on all 20,349, of which 4,535 independently replayed by the referee); a necessary-condition model at leading order |
| §3.3 | exact divisibility checks; heights numerical; the statistic is the unit-part slack |
| §3.4 lower bound | written proof, independently refereed; its use is conditional and open ([Part 2](PART2.md)) |
| §4 | written proof, independently refereed |

**Open.** Exclusion of the mixed sector. A coupled test with actual prime powers, higher digits and all marks of the same board. A bound for the common divisor of the root denominators of the two aligned differences of a phase, uniform in the squarefree class of \(D\).
