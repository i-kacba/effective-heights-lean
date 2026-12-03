# Referee report: the packet estimates behind the rank-one `gram` field

Subject: [`classical/rank-one/PROOF.md`](../../classical/rank-one/PROOF.md), section "Classification dependencies", subsection "Gram provenance" (main at 88521a8). That subsection names three packet estimates, at 2, at 3 and at the real place, from the same owner's earlier attack, plus their assembly into the interval for \(\rho_i\). I referee these four items. Sources compared: [`reviews/sameaxis`](../sameaxis/REVIEW.md) §2, [`reviews/general`](../general/REVIEW.md) §1, [`reviews/prior-cubes-vectors/DIGEST.md`](../prior-cubes-vectors/DIGEST.md#gram-formula-for-a-line), [`reviews/identity-audit`](../identity-audit/REVIEW.md), and, read-only, the earlier attack's Gram referee (§§2–3) and cyclic-packet referee (§1).

## Verdict

**All three packet estimates are correct as stated, and so is the assembly.** I re-derived each one with my own case analysis (Lemmas 1–3 below). None needs scalenity or nontorsion marks: each holds for every primitive integral \((a,b,c)\) with \(abcD\ne0\), every choice of the opposite mark, and both signs of \(D\).

| Estimate | Verdict | Sharp? |
|---|---|---|
| \(0\le R_2\le\frac23\log2\) | **Proved.** \(R_2/\log 2\in\{0,\frac13,\frac23\}\), nonzero in one parity case only. | Yes, both endpoints are attained. |
| \(-\log3\le R_3\le0\) | **Proved.** \(R_3/\log 3\in\{0,-\frac12,-\frac23,-1\}\), nonzero in one residue case only. | Yes, both endpoints are attained. |
| \(-\frac16\log(65536\cdot20J^2)\le\delta_\infty\le\frac16\log(4\cdot5324)\) | **Proved**, for all real \((a,b,c)\) with \(D\ne0\). | No. The observed range is about \([-0.7445,0.9901]\) against \([-2.8725,1.6610]\). |
| Assembly \(\rho_i\in[-4.488378,2.752168]\), \(\xi_i\ge-0.521588\), constants \(1.897672\), \(5.009966\) | **Correct.** Exact endpoints are enclosed by rational bounds and lie strictly inside the decimals. | No (inherits the real slack). |

The numerical replay found no violation. It covered 4,008 lines and 12,024 orderings; every line has three nontorsion marks, so every curve tested has positive rank. Heights came from PARI `ellheight`. Every local term was computed from its definition, and the identity \(B-2X_i+3X_i^\omega=R_2+R_3+\Delta\Xi_\infty+\delta_\infty\) held to \(2.7\cdot10^{-55}\). A further 225,717 orderings without heights reproduce the exact value sets and case formulas of Lemmas 1 and 2. They cover every line with \(|a|,|b|,|c|\le40\) and 6,003 lines with \(v_2(D)\) up to 121 or \(v_3(D)\) up to 84. On genuine lines the two projected inequalities are far from tight: the observed maxima are \(B/2-d=0.375\) (bound 1.898) and \(-B-d=0.152\) (bound 5.010).

I found **no clear defect**. With this report, every input of `gram` is refereed in this repository: the local decomposition and pointwise corrections (`reviews/sameaxis` §2), the leading coefficients at \(p\ge5\) (`reviews/general` §1, re-derived in §5 here), the three packet estimates and the assembly (here). The projection itself is the Lean theorem `gram_bounds_of_local`. The field can therefore be relabelled; the sentence is at the end.

## 1. Definitions and the identity being bounded

A line is a primitive \((a,b,c)\in\mathbb Z^3\) with \(abcD\ne0\), \(D=(a^3-b^3-c^3)^2-4b^3c^3\) (symmetric in \(a,b,c\)), on \(E:y^2=x^3+16D\) with marks \(P_a=(4bc,4(a^3-b^3-c^3))\) and cyclically. Put \(t(Q)=x(Q)^3/(16D)\). I single out the opposite coefficient \(c\) and the pair \(P_a,P_b\); the other orderings follow by renaming, and every statement below is invariant under \(a\leftrightarrow b\). Then \(S=P_a+P_b\) is affine with \(x(S)=4N/c^2\), \(N=(a^2+ab+b^2)^2-c^3(a+b)\), and

\[
t(P_a)=\frac{4b^3c^3}{D},\quad t(P_b)=\frac{4a^3c^3}{D},\quad t(P_c)=\frac{4a^3b^3}{D},\quad t(S)=\frac{4N^3}{c^6D},\quad t(Q)+1=\frac{y(Q)^2}{16D}.
\]

With \(e_v=\frac16\log^+|t|_v\), \(k_v=\min_i e_{v,i}\), \(x_{v,i}=e_{v,i}-k_v\) and the representatives above,
\[
\mu_c(v)=e_v(S)-e_v(P_a)-e_v(P_b)+\log|c|_v-\tfrac16\log|D|_v ,
\]
which is the definition \(6\mu_c(v)=\log\max|4N^3,c^6D|_v-\log\max|4b^3c^3,D|_v-\log\max|4a^3c^3,D|_v\) rewritten. Theorem A, \(\hat h(Q)=\frac16h(t(Q))+\sum_v\Xi_v(t(Q))\), is refereed in `reviews/sameaxis` §2. Summing over places gives the exact transversal identity
\[
2\langle P_a,P_b\rangle=\sum_v\big(\mu_c(v)+\Delta\Xi_v\big),\qquad \Delta\Xi_v=\Xi_v(S)-\Xi_v(P_a)-\Xi_v(P_b),
\]
because \(\sum_v(\log|c|_v-\frac16\log|D|_v)=0\). Here \(2\langle P,Q\rangle=\hat h(P+Q)-\hat h(P)-\hat h(Q)\), which is Lean's `QuadraticMap.polar`. With \(\Xi_p=0\) and \(\mu_c(p)=\varepsilon_px_{p,c}\) at \(p\ge5\) (§5), and \(X_c^\omega\) the sum of \(x_{p,c}\) over \(p\ge5\) of type \(\omega\),
\[
B:=2\langle P_a,P_b\rangle=2X_c-3X_c^\omega+\rho_c,\qquad \rho_c=R_2+R_3+\Delta\Xi_\infty+\delta_\infty,
\]
\[
R_p=\mu_c(p)-2x_{p,c}+\Delta\Xi_p\ (p=2,3),\qquad \delta_\infty=\mu_c(\infty)-2x_{\infty,c}.
\]

**Local notation.** At a prime \(p\), in units of \(\log p\): \(V=v_p(D)\), \(f=v_p(4)\), \((\alpha,\beta,\gamma)=v_p(a,b,c)\), \(\nu=v_p(N)\) (\(+\infty\) if \(N=0\)), and
\[
r_a=f+3\beta+3\gamma-V,\quad r_b=f+3\alpha+3\gamma-V,\quad r_c=f+3\alpha+3\beta-V,\quad r_S=f+3\nu-6\gamma-V
\]
are the valuations of the four \(t\)'s, \(e_\bullet=(-r_\bullet)^+/6\), and
\[
\mu_c(p)/\log p=e_S-e_a-e_b-\gamma+V/6. \tag{1.1}
\]
The refereed closed forms (`reviews/sameaxis` §2) are \(\Xi_2/\log2=\varphi(r)\) with \(\varphi=\frac13,\frac16,0\) for \(r\le0,\ r=1,\ r\ge2\) (\(t=0\) counts as \(r=\infty\)), and \(\Xi_3/\log3=\psi(t)\), which is \(-\frac16\) or \(-\frac14\) when \(v_3(t)=0\) and \(v_3(t+1)=1\) or \(\ge2\), and \(0\) otherwise. For integers \(r\) put
\[
g(r)=\tfrac16(-r)^++\varphi(r)=\tfrac16(2-r)^+ ,
\]
the full 2-adic local term. Two identities are used repeatedly:
\[
N=(a+b)W+ab(a^2+3ab+b^2),\qquad W=a^3+b^3-c^3,\qquad W^2=D+4a^3b^3 . \tag{1.2}
\]
Both follow by expansion, and \(D=(c^3-a^3-b^3)^2-4a^3b^3\) by symmetry.

## 2. Lemma 1 (the place 2)

**Lemma 1.** Let \((a,b,c)\in\mathbb Z^3\) be primitive with \(abcD\ne0\), and let \(c\) be the opposite coefficient. If exactly one of \(a,b,c\) is even and it is \(c\), then
\[
R_2/\log2=\tfrac23-2\varphi(2+3\gamma-V)=\begin{cases}\tfrac23,&V\le3\gamma,\\ \tfrac13,&V=3\gamma+1,\\ 0,&V\ge3\gamma+2.\end{cases}
\]
In every other parity case \(R_2=0\). Hence \(0\le R_2\le\frac23\log 2\), and both endpoints are attained.

*Proof.* Here \(f=2\). Primitivity excludes three even coefficients.

- **All odd.** \(a^3-b^3-c^3\) is odd, so \(D\) is odd and \(V=0\). All \(r_a,r_b,r_c\) equal \(2\), so every \(e=0\) and \(x_c=0\). \(N\) is odd, since \(a^2+ab+b^2\) is odd and \(c^3(a+b)\) even, so \(r_S=2\). All four \(\varphi\) vanish and (1.1) gives \(\mu_c(2)=0\). So \(R_2=0\).
- **Only \(c\) even.** \(a^3-b^3-c^3\) is even, so both \((a^3-b^3-c^3)^2\) and \(4b^3c^3\) are divisible by \(4\) and \(V\ge2\). Then \(r_a=r_b=2+3\gamma-V\), \(r_c=2-V\le0\), and \(N\) is odd, so \(r_S=2-6\gamma-V<0\). Hence \(e_c=(V-2)/6\), \(e_a=e_b=(V-2-3\gamma)^+/6\), \(x_c=\min(V-2,3\gamma)/6\), and \(e_S=(6\gamma+V-2)/6\). By (1.1),
  \[
  \mu_c(2)/\log2-2x_c=\tfrac{2V-2-2(V-2-3\gamma)^+}{6}-\tfrac{2(V-2)-2(V-2-3\gamma)^+}{6}=\tfrac13 .
  \]
  Since \(\varphi(r_S)=\frac13\) and \(\varphi(r_a)=\varphi(r_b)\), \(R_2/\log2=\frac23-2\varphi(2+3\gamma-V)\).
- **Only \(a\) even** (only \(b\) is symmetric). \(a^3-b^3-c^3\) is even and \(v_2(4b^3c^3)=2\), so \(V\ge2\). Then \(r_a=2-V\le0\), \(r_b=r_c=2+3\alpha-V\), so \(x_c=0\), and \(r_S=2+3\nu-V\). Inserting \(\varphi(r_a)=\frac13\) and \(e_a=(V-2)/6\) in (1.1) gives \(R_2/\log2=g(r_S)-g(r_b)=\frac16\big((V-3\nu)^+-(V-3\alpha)^+\big)\). It remains to show \(\min(V,3\nu)=\min(V,3\alpha)\). By (1.2), \(v_2(ab(a^2+3ab+b^2))=\alpha\), \(a+b\) is odd, and \(2v_2(W)=v_2(D+4a^3b^3)\) with \(v_2(4a^3b^3)=2+3\alpha\).
  - If \(V<2\alpha\), then \(v_2(W)=V/2<\alpha\), so \(\nu=V/2\), and both minima equal \(V\).
  - If \(V>2\alpha\), then \(v_2(W)\ge\min(V,2+3\alpha)/2>\alpha\), so \(\nu=\alpha\).
  - If \(V=2\alpha\), then \(\nu\ge\alpha\) and \(3\alpha\ge V\), so both minima equal \(V\).

  This includes \(N=0\), which can only occur when \(V\le2\alpha\).
- **Two even.** Then \(D\) is odd, \(V=0\), every \(r_a,r_b,r_c\ge2\), so all \(e\), \(x\) and \(\varphi\) at the marks vanish, and \(R_2/\log 2=g(r_S)-\gamma\) with \(r_S=2+3\nu-6\gamma\).
  - If \(c\) is odd, then \(a,b\) are even, \(\nu\ge1\), and \(g(r_S)=0=\gamma\).
  - If \(c\) is even and one of \(a,b\) is odd, then \(N\) is odd and \(g(r_S)=(6\gamma)/6=\gamma\).

  Either way \(R_2=0\).

Both endpoints occur on genuine lines: the line \((-12,-11,-9)\) with opposite coefficient \(-12\) has \(R_2=\frac23\log2\), and \(R_2=0\) on every all-odd line. \(\square\)

This agrees with the earlier referee's set \(\{0,\frac13,\frac23\}\log2\) and with the digest's \(\delta_2\) cases (\(+\frac13\) for one even coefficient, \(-\frac13\) for two including \(c\)), which the polarized corrections cancel except in the case displayed.

## 3. Lemma 2 (the place 3)

**Lemma 2.** Let \((a,b,c)\) be primitive with \(abcD\ne0\). If \(3\mid c\), \(3\nmid ab\) and \(a\equiv b\pmod 3\), then
\[
R_3/\log3=-1-2\psi(t(P_a)),\qquad \psi(t(P_a))=\psi(t(P_b))\in\{0,-\tfrac16,-\tfrac14\},
\]
and \(\psi(t(P_a))\ne0\) requires \(V=3\gamma\). In every other case \(R_3=0\). Hence \(R_3/\log3\in\{0,-\frac12,-\frac23,-1\}\) and \(-\log3\le R_3\le0\), with both endpoints attained.

*Proof.* Here \(f=0\), and \(\psi(t)\ne0\) needs \(v_3(t)=0\). Cubes of units are \(\pm1\bmod 9\).

- **All units.**
  - If \(a\equiv b\equiv c\), then \(a^3\equiv b^3\equiv c^3\bmod9\) gives \(D\equiv3-6\bmod9\), so \(V=1\). All \(r=-1\), \(x_c=0\), and no \(\psi\) is active. \(3\mid a^2+ab+b^2\), so \(N\equiv-c^3(a+b)\equiv-2\equiv1\pmod3\) is a unit, \(r_S=-1\), and (1.1) gives \(\mu_c(3)=0\).
  - Otherwise \(V=0\), every \(r=0\), and there is a unique minority coefficient. Since \(t(P_a)+1=(a^3-b^3-c^3)^2/D\), the valuation \(v_3(t+1)=2v_3(y)\) is even. So \(\psi\in\{0,-\frac14\}\), and \(\psi(t(P_a))\ne0\) exactly when \(a\) is the minority.
    - If \(c\) is the minority, \(N\equiv2\), \(t(S)\equiv1\bmod3\), and every \(\psi\) vanishes.
    - If \(a\) is the minority, \(N\equiv1\), \(t(S)\equiv-1\bmod3\), and \(v_3(t(S)+1)\) is even and positive, so \(\psi(t(S))=-\frac14=\psi(t(P_a))\).

    Either way \(R_3=0\).
- **Only \(c\) divisible by 3.**
  - If \(a\equiv-b\), then \(D\equiv(2a^3)^2\) is a unit, \(r_a=r_b=3\gamma\), \(r_c=0\), and \(x_c=0\). Also \(a^2+ab+b^2\equiv1\) and \(3\mid a+b\), so \(N\) is a unit, \(e_S=\gamma\), no \(\psi\) is active, and \(R_3=0\).
  - If \(a\equiv b\), then \(v_3(a^2+ab+b^2)=v_3((a-b)^2+3ab)=1\) and \(v_3(c^3(a+b))=3\gamma\ge3\), so \(\nu=2\). Also \(V\ge3\), since \(v_3(4b^3c^3)=3\gamma\) and \(v_3(a^3-b^3)\ge2\). Then \(r_S=6-6\gamma-V<0\), \(e_S=(6\gamma+V-6)/6\), \(e_c=V/6\), \(e_a=e_b=(V-3\gamma)^+/6\), and \(x_c=\min(V,3\gamma)/6\). Formula (1.1) gives \(\mu_c(3)/\log 3-2x_c=-1\), and \(\psi(t(S))=\psi(t(P_c))=0\), so \(R_3/\log3=-1-\psi(t(P_a))-\psi(t(P_b))\).

    A nonzero \(\psi\) needs \(r_a=0\), that is \(V=3\gamma\). Put \(u=a^3-b^3\), \(m=v_3(u)\ge2\). Then \(v_3(t(P_a)+1)=2v_3(u-c^3)-V\) and \(v_3(t(P_b)+1)=2v_3(u+c^3)-V\). With \(V=3\gamma\) one has \(2m\ge3\gamma\).
    - If \(2m=3\gamma\), both valuations are \(0\).
    - If \(3\gamma/2<m<3\gamma\), both equal \(2m-3\gamma\).
    - If \(m\ge3\gamma\), both are at least \(3\gamma\ge2\), since \(v_3(u\pm c^3)\ge 3\gamma\).

    So \(\psi(t(P_a))=\psi(t(P_b))\).
- **Only \(a\) divisible by 3** (only \(b\) is symmetric).
  - If \(b\equiv-c\), then \(D\equiv1\), \(r_a=0\), \(r_b=r_c=3\alpha\), and \(x_c=0\). \(v_3(t(P_a)+1)=2v_3(a^3-b^3-c^3)\ge2\) gives \(\psi(t(P_a))=-\frac14\). \(N\equiv b^4-c^3b\equiv2\) gives \(r_S=0\) and \(t(S)\equiv2/D\equiv-1\bmod3\), with even positive \(v_3(t(S)+1)\), so \(\psi(t(S))=-\frac14\). These cancel: \(R_3=0\).
  - If \(b\equiv c\), then \(D=(b^3-c^3)^2-2a^3(b^3+c^3)+a^6\) has \(V\ge1\). Here \(r_a=-V\), \(r_b=r_c=3\alpha-V\), \(x_c=0\), and \(R_3/\log3=\frac16\big((V-3\nu)^+-(V-3\alpha)^+\big)+\psi(t(S))-\psi(t(P_b))\). By (1.2), exactly as for Lemma 1, \(\nu=V/2\) if \(V<2\alpha\), \(\nu=\alpha\) if \(V>2\alpha\), and \(\nu\ge\alpha\) if \(V=2\alpha\). So the first bracket vanishes.
    - If \(V\le2\alpha\), both \(r_S\) and \(r_b\) are positive, so neither \(\psi\) is active.
    - If \(V>2\alpha\), then \(r_S=r_b\) and \(t(S)/t(P_b)=(N/(c^3a))^3\). Since \(v_3(W)>\alpha\), (1.2) gives \(N/(c^3a)\equiv b^3/c^3\equiv1\bmod3\). Its cube is \(\equiv1\bmod 9\), so \(\min(v_3(t+1),2)\) agrees for \(t(S)\) and \(t(P_b)\), and \(\psi(t(S))=\psi(t(P_b))\).

    So \(R_3=0\).
- **Two divisible by 3.** Then \(V=0\), all \(r_a,r_b,r_c\ge3\), and every \(e\), \(x\) and \(\psi\) at the marks vanishes.
  - If \(c\) is the unit, \(\nu\ge1\) and \(e_S=\psi(t(S))=0\).
  - Otherwise \(N\equiv b^4\) is a unit and \(e_S=\gamma\).

  Either way \(R_3=0\).

Endpoints: \(R_3=-\log3\) whenever \(V\ne3\gamma\) in the active case, for example on the line \((-11,-9,-8)\) with opposite coefficient \(-9\). \(R_3=0\) on every line with \(3\nmid abc\) and \(V=0\). The intermediate values \(-\frac12,-\frac23\) also occur (§7). \(\square\)

The earlier referee states the same set and the equality of the two \(\Xi_3\) values; the case split above is my own.

## 4. Lemma 3 (the real place)

**Lemma 3.** Let \((a,b,c)\in\mathbb R^3\) with \(D\ne0\), \(c\) opposite, \(J=2+\sqrt8\). Then
\[
-\tfrac16\log(65536\cdot20J^2)\ \le\ \delta_\infty\ \le\ \tfrac16\log(4\cdot5324),
\]
that is \(-2.8725214\ldots\le\delta_\infty\le1.6610457\ldots\). This covers every line, both signs of \(D\) and all orderings. The bound is not sharp (§7).

*Proof.* Put \(B_a=\max(|D|,4|bc|^3)\) and cyclically, \(B_*=\min_iB_i\), and \(M=\max(4|N|^3,c^6|D|)\). From \(e_{\infty,i}=\frac16\log(B_i/|D|)\),
\[
e^{6\delta_\infty}=\frac{M\,B_*^2}{B_aB_bB_c^2}. \tag{4.1}
\]
This is homogeneous of degree \(0\) (\(M\) has degree 12, each \(B\) degree 6), so normalize \(H=\max(|a|,|b|,|c|)=1\), and by the \(a\leftrightarrow b\) symmetry take \(|a|\ge|b|\). Write \(A=a^3\) and so on, so \(D=\sum A^2-2\sum AB\). Five facts follow.

- **(F1)** \(-3\le D\le5\). The upper bound holds because \(D\) is convex in each of \(A,B,C\) separately and equals \(5\) or \(-3\) at the vertices of \([-1,1]^3\). The lower bound follows from \(\sum AB\le\sum A^2\le3\).
- **(F2)** \(\max_iB_i\ge\frac12\). If a second coefficient has modulus \(\ge\frac12\), use a product. Otherwise, writing the dominant one first, \(D=(A-B-C)^2-4BC\ge(\frac34)^2-\frac4{64}=\frac12\). In that case all \(B_i\ge|D|>\frac12\).
- **(F3)** Every \(B_i\le5\), \(|N|\le9+2=11\), and \(M\le\max(4\cdot11^3,5)=5324\).
- **(F4)** The two smallest \(B_i\) differ by a factor at most \(J\). Order the cubed moduli as \(\lambda\ge1\ge w\) after dividing by the middle one. The ratio of the two smallest is at most \(\max(1,\min(\lambda,4\lambda w/|D|))\). If \(\lambda\ge J\), then \(D\ge(\lambda-1-w)^2-4w>0\). This lower bound decreases in \(w\le1\), and \(4\lambda w\) divided by it increases, so the worst case is \(w=1\): \(4\lambda w/D\le4\lambda/(\lambda(\lambda-4))=4/(\lambda-4)\le4/(J-4)=J\).
- **(F5)** If \(|D|\le|ab|^3\), then \(ab>0\) by (1.2), since \(W^2\ge0\). With \(z=|a+b|/\sqrt{ab}\ge2\) and \(|W|\le\sqrt5\,|ab|^{3/2}\), (1.2) gives \(N/(ab)^2\ge z^2+1-\sqrt5z\ge z^2/8\). Equality fails at \(z=2\) because \(81>80\), and the difference increases thereafter. So \(N\ge ab(a+b)^2/8\).

**Case I: \(|c|\le|b|\).** Then \(B_c\) is the largest and \(B_a,B_b\) are the two smallest. So \(B_*^2/(B_aB_b)\in[1/J,1]\) by (F4) and \(B_c\in[\frac12,5]\) by (F2) and (F3). Hence \(e^{6\delta}\in[M/(25J),4M]\), and \(4M\le4\cdot5324\).

- If \(|c|<\frac12\), then \(|a|=1\), \((a^2+ab+b^2)^2\ge(\frac34)^2\) and \(|c^3(a+b)|\le\frac14\). So \(N\ge\frac5{16}\) and \(M\ge4(\frac5{16})^3\).
- If \(|c|\ge\frac12\), then \(\frac12\le|c|\le|b|\le|a|=1\).
  - If \(|D|>|ab|^3\), then \(M\ge c^6|D|\ge\frac1{64}\cdot\frac18\).
  - Otherwise (F5) gives \(N\ge ab(a+b)^2/8\ge\frac9{64}\).

So \(M\ge2^{-13}\), and \(e^{6\delta}\ge1/(25J\,2^{13})\).

**Case II: \(|c|>|b|\).** Then \(B_b\) is the largest and \(B_a,B_c\) are the two smallest. From (4.1), checking \(B_*=B_a\) and \(B_*=B_c\) separately,
\[
\frac{M}{J^2B_aB_b}\le e^{6\delta}\le\frac{M}{B_bB_c}.
\]

- **II.1: one of \(|a|,|c|\) is below \(\frac12\).** Then \(b\) and that coefficient are both below \(\frac12\), so \(|D|>\frac12\) and all \(B_i\in[\frac12,5]\). If \(|c|\ge\frac12\), then \(M\ge c^6|D|\ge\frac1{128}\). Otherwise \(|a|=1\) and \(M\ge4(\frac5{16})^3\) as in Case I. The ratio lies in \([1/(128\cdot25J^2),\,4\cdot5324]\).
- **II.2: \(|a|,|c|\ge\frac12\).** Put \(\beta_0=\max(|D|,|b|^3)\). Then \(B_a,B_c\in[\beta_0/2,4\beta_0]\), using \(4|bc|^3,4|ab|^3\in[|b|^3/2,4|b|^3]\). Also \(|W|\le\sqrt{5\beta_0}\le5^{2/3}\beta_0^{1/3}\), which gives \(|N|\le(2\cdot5^{2/3}+5)\beta_0^{1/3}\le11\beta_0^{1/3}\), since \(5^{2/3}\le3\). So \(M\le5324\beta_0\), and the upper bound is \(5324\beta_0/(\frac12\cdot\frac{\beta_0}2)=4\cdot5324\). For the lower bound:
  - if \(|D|>|ab|^3\ge|b|^3/8\), then \(|D|\ge\beta_0/8\) and \(M\ge c^6|D|\ge\beta_0/512\);
  - otherwise \(\beta_0=|b|^3\), and (F5) with \(|b|\le|a|\) and \(|a|\ge\frac12\) gives \(N\ge|ab|(|a|+|b|)^2/8\ge|b|\,|a|^3/8\ge|b|/64\), so \(M\ge\beta_0/65536\).

  Thus \(e^{6\delta}\ge(\beta_0/65536)/(J^2\cdot4\beta_0\cdot5)=1/(65536\cdot20J^2)\).

The smallest lower bound over the cases is \(1/(65536\cdot20J^2)\). Every upper bound is \(4\cdot5324\). \(\square\)

This is the chain of the earlier cyclic-packet referee's §1. I re-derived each inequality, and `real.gp` tests each of (F1)–(F5) and every case inequality on 600,000 random and adversarial real triples. Two of the sub-bounds are sharp: (F4) is the supremum of the real defect, and (F2) is attained. The product of the case bounds is not sharp.

## 5. The places \(p\ge5\) (input to the assembly)

The assembly needs \(\Xi_p=0\) (refereed: the forms have no common zero mod \(p\ge5\)) and \(\mu_c(p)=\varepsilon_px_{p,c}\) exactly. Here \(\varepsilon_p=2\) if \(a\equiv b\bmod p\) and \(-1\) otherwise, and \(x_{p,c}>0\) only if \(p\mid c\) and \(V>0\). The general referee checked this. Briefly, from (1.1) with \(f=0\):

- **All units.** All \(e\) equal \(V/6\) and \(\mu_c=(V-3\nu)^+/6-V/6\), so it suffices that \(N\) is a unit when \(V>0\). This holds because both marks reduce to smooth points of \(y^2=x^3\) (their abscissae are units), the smooth locus of any integral Weierstrass model is a subgroup on which reduction is additive, and \(x(S)=4N/c^2\) is integral, so \(S\) reduces to a smooth affine point and \(x(S)\) is a unit.
- **Only \(c\) a nonunit.**
  - \(V=0\) forces \(a^3\not\equiv b^3\), so \(N\equiv(a^2+ab+b^2)^2\) is a unit and \(\mu_c=\gamma-\gamma=0\).
  - \(V>0\), type 1 (\(a\equiv b\)): \(N\equiv9a^4\) is a unit and \(\mu_c=2\min(V,3\gamma)/6=2x_{p,c}\).
  - \(V>0\), type \(\omega\): with \(m=v_p(a^3-b^3)=v_p(a^2+ab+b^2)\), the three sub-cases \(V<3\gamma\) (\(2m=V\), \(\nu=V\)), \(V=3\gamma\) (\(\nu\ge3\gamma\)) and \(V>3\gamma\) (\(2m=3\gamma\), \(\nu=3\gamma\)) all give \(\min(3\nu,6\gamma+V)=3\min(3\gamma,V)\). So \(\mu_c=-x_{p,c}\).
- **Only \(a\) a nonunit.** \(\min(V,3\nu)=\min(V,3\alpha)\) by the argument of Lemma 1, so \(\mu_c=0\).
- **Two nonunits.** \(V=0\) and \(\mu_c=e_S-\gamma=0\).

`lines.gp` checks \(\mu_c(p)=\varepsilon_px_{p,c}\) from the definition at every \(p\ge5\) dividing \(abc\) (§7). The global identity in §7 also confirms that primes \(p\nmid6abc\) contribute nothing.

## 6. Assembly

Lemmas 1–3 and the refereed pointwise bounds \(-L_+\le\Xi_\infty\le U_0\) on the real line give the following. Here \(L_+=\frac13(\log2+\frac12\log\frac{11}{10})\) and \(U_0=\frac13\log\frac32\). For \(D<0\) the lower bound is \(-\frac13\log2>-L_+\).
\[
-\log3-L_+-2U_0-\tfrac16\log(65536\cdot20J^2)\ \le\ \rho_c\ \le\ \tfrac23\log2+U_0+2L_++\tfrac16\log(4\cdot5324).
\]
The diagonal error is \(\xi_i=\Xi_2+\Xi_3+\Xi_\infty\in[-\frac14\log3-L_+,\frac13\log2+U_0]\). `constants.py` encloses every logarithm and \(\sqrt8\) by exact rationals and proves:

| Quantity | Exact value | Rounded claim | Margin |
|---|---|---|---|
| lower end of \(\rho\) | \(-4.4883779005\ldots\) | \(\ge-4.488378\) | \(9.9\cdot10^{-8}\) |
| upper end of \(\rho\) | \(2.7521670934\ldots\) | \(\le2.752168\) | \(9.1\cdot10^{-7}\) |
| lower end of \(\xi\) | \(-0.5215871623\ldots\) | \(\ge-0.521588\) | \(8.4\cdot10^{-7}\) |
| upper end of \(\xi\) | \(0.3662040962\ldots\) | \(\le0.366205\) | \(9.0\cdot10^{-7}\) |

The projection in `gram_bounds_of_local` reads \(B/2-d=\rho/2-\xi-K-\frac32X^\omega\) and \(-B-d=-\rho-\xi-K-3(X-X^\omega)\). It needs only \(K\ge0\), \(0\le X^\omega\le X\) (sums of nonnegative local depths), \(\xi\ge-0.521588\) and the \(\rho\) interval. In exact decimals it gives \(0.521588+2.752168/2=1.897672\) and \(0.521588+4.488378=5.009966\). I read the Lean statement and its `linarith` proof; the hypotheses match these quantities one to one. The assembled constants are correct.

## 7. Numerical replay

`lines.gp` takes heights from PARI `ellheight`, halved: I checked that PARI's value is twice \(\lim\log H(x([2^n]P))/(2\cdot4^n)\). Every local term comes from its definition. \(\Xi_2,\Xi_3\) are computed both in closed form and by the defining series iterated \(p\)-adically. \(\Xi_\infty\) is the series iterated projectively. Families:

- (A) every line with \(|a|,|b|,|c|\le12\) up to permutation;
- (B) random lines of sizes \(10^2\) to \(10^6\);
- (C) one even coefficient with \(D\) close to a 2-adic root;
- (D) \(3\mid c\), \(a\equiv b\bmod 3\), near and away from a 3-adic root;
- (E) real stress directions: cusp \(a\approx b\) with \(c\) small, the sextic ratio \(\lambda\approx J\), \(D<0\) near \((1,1,4^{1/3})\), the earlier referee's witnesses, and rational approximations of the extremizers found by `real.gp`.

| Family | Lines (all with three nontorsion marks) |
|---|---:|
| A: box \(|a|,|b|,|c|\le12\) | 1,748 |
| B: random, sizes \(10^2\)–\(10^6\) | 508 |
| C: 2-adic, one even coefficient | 284 |
| D: 3-adic, \(3\mid c\), \(a\equiv b\bmod 3\) | 921 |
| E: real stress directions | 547 |
| **Total** | **4,008 lines, 12,024 orderings** (11,253 with \(D>0\), 771 with \(D<0\)) |

The active cases are well represented:

- 2,057 orderings fall in the active case of Lemma 1 and 1,637 in that of Lemma 2.
- 1,038 excess places \(p\ge5\) are of type 1 and 529 of type \(\omega\). At every prime \(p\ge5\) dividing \(abc\), \(\mu_c(p)=\varepsilon_px_{p,c}\) held exactly.

| Discrepancy between independent routes | Max |
|---|---|
| Theorem A at marks and at pair sums: \(\hat h-\frac16h(t)-\sum\Xi\) | \(1.5\cdot10^{-55}\) |
| Diagonal: \(\hat h(P_i)-K-X_i-(\Xi_2+\Xi_3+\Xi_\infty)\) | \(1.5\cdot10^{-55}\) |
| \((B-2X_i+3X_i^\omega)-(R_2+R_3+\Delta\Xi_\infty+\delta_\infty)\) | \(2.7\cdot10^{-55}\) |
| \(\Xi_2\), \(\Xi_3\): closed form vs. 40-term series (tail \(<10^{-24}\)) | \(2.8\cdot10^{-25}\) |

| Quantity | Observed min (line, opposite index) | Observed max | Claimed |
|---|---|---|---|
| \(R_2/\log2\) | \(0\) (e.g. \((-12,-11,-10)\)) | \(\frac23\) at \((-12,-11,-9)\), opposite \(-12\) | \([0,\frac23]\) |
| \(R_3/\log3\) | \(-1\) at \((-11,-9,-8)\), opposite \(-9\) | \(0\) | \([-1,0]\) |
| \(\delta_\infty\), \(D>0\) | \(-0.744495\) at \((-622260,-632907,-10^6)\), opposite \(-10^6\) | \(0.990056\) at \((2230,2231,4461)\), opposite \(2230\) | \([-2.872521,1.661046]\) |
| \(\delta_\infty\), \(D<0\) | \(-0.693031\) at \((2045,2046,3247)\), opposite \(3247\) | \(0.851718\) at \((-104552,-277563,-272164)\), opposite \(-104552\) | same |
| \(\Delta\Xi_\infty\) | \(-0.398308\) | \(0.418156\) | \([-0.517244,0.629023]\) |
| \(\rho_i\) | \(-1.532759\) at \((31,-41,9)\), opposite \(9\) | \(1.324126\) at \((2045,2046,3247)\), opposite \(2046\) | \([-4.488378,2.752168]\) |
| \(\xi_i\) | \(-0.501872\) on \((2158,2156,3)\) | \(0.326576\) on \((2119,2120,4239)\) | \([-0.521588,0.366205]\) |
| \(B/2-d\) | | \(0.375267\) at \((-3,-2,1)\), opposite \(1\) | \(\le1.897672\) |
| \(-B-d\) | | \(0.152440\) at \((-3,-1,2)\), opposite \(-1\) | \(\le5.009966\) |

`local.gp` evaluates \(R_2,R_3\) alone, without heights. It covers every line with \(|a|,|b|,|c|\le40\) and lines with \(v_2(D)\) up to 121 and \(v_3(D)\) up to 84: 225,717 orderings. It checks the case formulas of Lemmas 1 and 2 and the closed forms against the series on a 2% sample. Observed sets: \(R_2/\log2\in\{0,\frac13,\frac23\}\), \(R_3/\log3\in\{0,-\frac12,-\frac23,-1\}\).

`real.gp` checks (F1)–(F5) and all case inequalities of Lemma 3 on 600,000 (triple, ordering) evaluations, then refines the extremes locally. Every proof step held. The case split was I: 200,000 (170,102 with \(|c|<\frac12\)), II.1: 154,526, II.2: 245,474. The search finds \(\delta_\infty\) between about \(-0.744495\) and \(0.990124\).

- **Supremum candidate.** It lies in the non-scalene direction \((1,1,2)\), with a unit opposite. There all \(B_i=32\), \(N=46\), and \(\delta_\infty=\frac16\log(4\cdot46^3/32^2)=\frac12\log23-\frac56\log2=0.9901244575\ldots\). The earlier Gram referee found the same value. Scalene lines \((m,m+1,2m\pm1)\) approach it (0.990056 at \(m=2230\)).
- **Infimum candidate.** It is \(-0.744495\), on the positive branch near \(a\approx b\) in the direction \((0.6223,0.6329,1)\). Its rational approximations are in family E.
- **Defect ratio.** \(B_{\rm mid}/B_{\min}\) tends to \(J\) along \(a^3\downarrow J\), \(b=c=1\), so (F4) is sharp.

These extremes are numerical, not proved. The real-place interval of the claim is valid but loose, by about 2.13 below and 0.67 above.

All of this is numerical evidence only. The proofs are §§2–6.

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. **Citation chain in `PROOF.md`.** The dependency table and "Gram provenance" still send the reader to the earlier attack for the three estimates. After this review they can cite Lemmas 1–3 here, with `reviews/sameaxis` §2 for Theorem A and the pointwise corrections and `reviews/general` §1 plus §5 here for \(p\ge5\).

**(c) Weak concerns.**

1. **Inward-rounded display.** [`reviews/identity-audit/REVIEW.md`](../identity-audit/REVIEW.md) (table row for `classical/rank-one/PROOF.md`) prints \(\delta_\infty\in[-2.872521,1.661046]\). The exact lower end is \(-2.8725214\ldots\), so the safe six-decimal display is \(-2.872522\). The earlier rank-one referee already said so. No constant is affected, because the assembly adds exact endpoints before rounding.
2. **Slack.** The real estimate is far from sharp (§7). A sharp real bound would lower both projected constants, but nothing in the rank-one proof needs that.

**(d) Optional.**

1. Lemmas 1 and 2 give exact values, not just bounds. A future packet interface could carry \(R_2\in\{0,\frac13,\frac23\}\log 2\) and \(R_3\in\{0,-\frac12,-\frac23,-1\}\log 3\) with their case conditions.

## What I did not check

- The published canonical-height theory behind the `height` and `canonicalLimit` fields (Milne, Voutier–Yabuta), and the derived `floor` and `naiveComparison`.
- Theorem A and the closed forms of \(\Xi_2,\Xi_3\) and the real bounds on \(\Xi_\infty\) were taken from `reviews/sameaxis` §2 as refereed. I only re-checked them numerically, closed form against series and Theorem A against `ellheight`.
- I did not compile the Lean files. I read `gram_bounds_of_local` and the `gram` field and compared them with the mathematics.

## Reproduction

PARI/GP 2.17 must be on the path as `gp`, or set its path in the shell variable `GP`. Run from the repository root with a scratch copy:

~~~sh
scratch="$(mktemp -d)"; cp reviews/rank-one-gram/*.gp reviews/rank-one-gram/constants.py "$scratch"; cd "$scratch"
python3 -B constants.py                                        # exact certificate, prints ALL PASS
nice -n 19 "${GP:-gp}" -q real.gp  < /dev/null > real.out      # writes real_witnesses.gp, prints PASS
nice -n 19 "${GP:-gp}" -q local.gp < /dev/null > local.out     # prints PASS
nice -n 19 "${GP:-gp}" -q lines.gp < /dev/null > lines.out     # prints PASS
~~~

Run times on one core: `real.gp` 85 s, `local.gp` 137 s, `lines.gp` 234 s. Peak memory is below 15 MiB. The committed outputs are [`constants.out`](constants.out), [`real.out`](real.out), [`local.out`](local.out) and [`lines.out`](lines.out).

## Replacement for the label "Prior" on the `gram` field

Status cell:

> **Refereed in this repository.** Written proof, independently refereed: the decomposition and pointwise corrections in [`reviews/sameaxis`](../../reviews/sameaxis/REVIEW.md) §2, the leading coefficients at \(p\ge5\) in [`reviews/general`](../../reviews/general/REVIEW.md) §1, and the packet estimates at 2, 3 and \(\infty\) with the assembly \(\rho_i\in[-4.488378,2.752168]\), \(\xi_i\ge-0.521588\) in [`reviews/rank-one-gram`](../../reviews/rank-one-gram/REVIEW.md). Lean verifies the projection `gram_bounds_of_local`. Numerical replay on 4,008 genuine lines found no violation.

Suggested source cell: keep Silverman (1994) and Silverman (1988) for the published local decomposition, and replace the two earlier-attack referee reports by the three repository reviews above, with "first derived in prior unpublished work by the same owner".
