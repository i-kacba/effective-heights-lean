# Referee report on the general theorem (Stage III)

**Subject:** [`general/theorem/THEOREM.md`](../../general/theorem/THEOREM.md), with
[`TwistClass.lean`](../../general/theorem/TwistClass.lean), [`surfaces.gp`](../../general/theorem/surfaces.gp) and the newly cited
[`Packing.lean`](../../general/theorem/Packing.lean).

**Background, taken as refereed:**
- [`general/gram-formula/REPORT.md`](../../general/gram-formula/REPORT.md) with [`reviews/general/REVIEW.md`](../general/REVIEW.md);
- the bound (1) and its constants;
- the Lang-type slopes;
- the lattice lemma;
- the floor \(\mu_0=N^{-2}\).

**Version reviewed.** The author revised the file while this review was running. This report covers the revision headed "Changes following the specialization audit":
- 313 lines, md5 `3a210022f7cd3050e76a84670dc5693c`;
- that revision cites Colliot-Thélène, states the order of quantifiers explicitly, and adds §5.1 and `Packing.lean`.

I checked the earlier revision too: everything below holds for it as well. The one exception is the quantifier remark in point 4 of the verdict, which the revision fixed.

**Status at commit `5dd7c13`.** That commit is the current text (md5 `551b8705d47a3e2f3753afa25e0eae5a`, 317 lines). An earlier note here called it a paragraph split only; that understated the change. Compared with the revision reviewed above, it also:
- rewords the abstract, which now says "equality or doubling up to the stated symmetries describes dependence in the indicated large-class sectors". The new wording is accurate.
- proves in §5.1 that \(D_m\le1+m^2\) for the taxicab graph curves, so that \(c_Z=2/(1+m^2)\) on both surfaces. I checked the argument:
  - \(s,t,s',t'\) lie in \(L(I+[m]^*I)\), which has degree \(3(1+m^2)\);
  - the map factors through \(u=s/t\), which has degree 3;
  - hence \(3D_m\le3(1+m^2)\).
- splits a paragraph in §7.

The verdict applies to `5dd7c13` unchanged. The table below compares the first committed version (`8406e49`) with `5dd7c13`, against the findings of this report.

| Finding | Status at `5dd7c13` |
|---|---|
| Thinness attributed to the classical theorem; thinness of \(V\) by containment, not by the count | **Resolved** (Proposition 3 cites Colliot-Thélène 2.4; §3.1 explains containment) |
| Quantifier order \(\forall\eta\,\exists Z_\eta\) explicit, and its necessity | **Resolved** (statement of Theorem 5a; §5.1 proves necessity) |
| Class-group step, packing exponent, fibre count, generic independence | **Resolved** (exact sequence, explicit packing, `Packing.lean`, §1 definition) |
| (b1) "generically finite … suffices … treating it separately" (§3.1, also §1) | **Remains**: line 150 and line 11 unchanged |
| (c1) constants effective but astronomical, not stated in the text | **Remains** |
| (c2) fibre-size Bézout bound only sketched | **Remains** |
| (c3) the count does not use dependence (framing) | **Remains** (stated in the proof, not in the abstract) |
| (d1) \(\mu_0\) can be removed from \(C\) | **Remains** |
| (d2) smaller torsion exponents than 2520 | **Remains** |
| (d3) notation overloads | **Remains** |
| (d4) Wong does not say "logarithmic" | **Remains** (§7) |
| (d5) Corollary 7 rank bound \(2\omega(2|d|)\) | **Remains** |
| (d6) README row outdated | **Resolved** (README updated by the orchestrator) |

**Not reviewed:** `INSTANCES.md` and `instances.py`. They appeared during the review and are outside this task.

## Verdict

**No clear defects found.** Every proof I checked is correct as written. Every number I recomputed agrees with the report.

1. **Section 1 (Theorems 1 and 2, bound (5)): correct.** Theorem 1 combines the Masser-type lattice lemma with the Lang-type floor, applied in the class-dominant region. Theorem 2 is a clean intersection-theory bound.
2. **Section 2 and the §3 counterexample: correct.** Both constructions and the density computation (6) check out. Proposition 3 is the classical Néron–Serre theorem, as the revision now says. It is Colliot-Thélène's Theorem 2.4, which I checked at the source.
3. **Theorem 5a: correct as stated, over every fixed number field and for all three twist families.**
   - Every step of the proof holds. That includes:
     - the rank bound linear in the class height (via Minkowski; no Brauer–Siegel needed);
     - the packing exponent;
     - the passage from tuples to base points;
     - effectivity.
   - Two qualifications concern the strength of the result, not its truth.
     - The thinness of \(V\) is inherited from Proposition 3 by containment. It is not proved by the count, and it adds nothing to the classical theorem.
     - The constants are effective but astronomically large (§3.6).
4. **Quantifiers: correct.** \(Z\) must depend on \(\eta\). Two arguments show it:
   - §5.1 proves this on both example surfaces;
   - I checked it independently: the relation curve of the word \((k,-1)\) carries \(\gg T^{2/(k^2+1)}\) dependent points.
5. **Sections 4–6: correct.**
   - The thresholds 192, 40, 32 and 16 have positive margins. They first become positive at \(185.2\), \(34.8\), \(26.8\) and \(12.9\).
   - Both worked examples are independent. I confirmed this with height computations that do not use Corollaries 6 and 7:
     - congruent pair: regulator \(78.83\), using `ellheight`;
     - taxicab pair: regulator \(\ge 59{,}704\). Here `ellheight` did not finish within 120 s, so I used rigorous doubling intervals.
6. **Lean: both files compile.** There is no `sorry`. The only axioms are `propext`, `Classical.choice` and `Quot.sound`.
   - `TwistClass.lean` proves exactly the three field identities and the divisibility of the reduced class.
   - `Packing.lean` proves the separated-ball count and the fibre count.
   - Neither file proves anything about heights.
7. **Novelty.** The ingredients are standard. I found no statement of the form of Theorem 5a in the sources consulted, so it is best called an apparently new, corollary-level statement.
   - **Masser 1989 primary text: still not consulted.** The publisher site returns HTTP 403 to direct requests and stays on a verification page in a browser session. The caveat stays.

## 1. Section 1: specialisation and the finite union

**Checked by hand.**

**Twist models and (2).**
- The three untwistings:
  - sextic: \(X=x/w^2\), \(Y=y/w^3\), \(w^6=F\), so \(t=X^3\);
  - quartic: \(X=x/w^2\), \(Y=y/w^3\), \(w^4=F\), so \(t=X^2\);
  - quadratic: \(X=x\), \(Y=wy\).
- The bound \(h(t_i(b))\le d_ih_B(b)+\sum n_v\log c_{iv}\) needs only the upper triangle inequality, and the forms having no common zero.
- With (1), this gives (2). \(c_4\ge0\), as Theorem 1 needs.

**Lang-type floors over \(\mathbf Q\).**
- The table of \(c_1,c_2\) follows from \(|a^2b(a+b)^3|\le8H^6\), \(|ab(a+b)^2|\le4H^4\) and \(|b(a^3+Aab^2+B_0b^3)|\le(1+|A|+|B_0|)H^4\).
- These are the refereed bounds.

**Number-field floors.** The identities proved in `TwistClass.lean` hold in any field, so for \(t\in k\):
- \(F\equiv t^2(t+1)^3\equiv t^2/(t+1)^3 \pmod{k^{\times6}}\);
- \(F\equiv t/(t+1)^2 \pmod{k^{\times4}}\);
- \(F\equiv t^3+At+B_0 \pmod{k^{\times2}}\).

So \(\tau_m([F])\le e\,h(t)+c\) with \(e=3,2,3\), and \(\widehat h\ge(\tau_m-c)/(2qe)-L\). This is correct. These slopes (\(1/18\), \(1/8\), \(1/6\) against \(\tau_m\)) are not comparable to the slopes over \(\mathbf Q\) (against \(\log|d|\)), because \(\tau_m\) can be much smaller than \(\log|d|\). Both are valid lower bounds.

**Theorem 1.**
- With \(h_B\ge h_0(\delta)\), \(M=c_1x_b-c_2\ge c_1\delta h_B/2\).
- With \(h_B\ge1\), \(H/M\le2(c_3+c_4)/(c_1\delta)\).
- The lattice lemma (refereed) then gives \(n-r\) independent relations with sup norm at most \((\gamma_rH/M)^{r/2}\).
- Dividing a primitive relation by its content keeps it a relation modulo torsion.

**Correct.**

**Theorem 2 and (5).**
- \(Z_\lambda(k)=B_\lambda(k)\) because \(e_k\) kills every rational fibre torsion. Over \(\mathbf Q\), \(e_k=2520=\operatorname{lcm}(1,\dots,10,12)\), and \(8\mid2520\) covers \(\mathbf Z/2\times\mathbf Z/8\).
- \(Z_\lambda\) is closed because it is the pull-back of the zero section. It is a Cartier divisor or empty, and it is proper by generic independence.
- The quadratic form \(Q(z)\):
  - \(z\mapsto(\sum z_if_i)^*\mathcal O_E(O)\) is quadratic in \(\mathrm{NS}\) by the theorem of the cube, since \(\mathcal O_E(O)\) is symmetric;
  - intersecting with \(H^{a-1}\) for nef \(H\) makes it nonnegative;
  - so \(\sqrt Q\) is a seminorm, which gives the triangle-inequality step.
- The bound on \(Q(e_i)\):
  - on the resolution, \(t_i=X^q\circ f_i\) is a morphism to \(\mathbf P^1\);
  - so \(d_iH=t_i^*(\infty)+\mathrm{Fix}=2q\,f_i^*(O)+\mathrm{Fix}\) with \(\mathrm{Fix}\) effective;
  - hence \(Q(e_i)\le d_iH^a/(2q)=d_i\nu D_B/(2q)\).
- Over \(U\) the cover is finite étale of degree \(\nu\), and the zero condition is invariant under untwisting. So the zero divisor pushes forward to at least \(\nu[\overline{Z_\lambda}]\), giving (5).

**Correct.** In a small example, worked by hand (the genus-two cover \(w^2=u^6+1\) of the refereed Theorem 4), \(Q(e_i)=2\) attains the bound \(d_i\nu D_B/(2q)\) exactly.

**Finite list.** In \(U(\delta)\) a dependent point lies on \(Z_\lambda\) for a primitive \(\lambda\) in the box \(\|\lambda\|_\infty\le C(\delta,n-1)\). In rank 0 it lies on a coordinate word. **Correct.**

## 2. Section 2 and the counterexample of §3

**Proposition 3.**
- Colliot-Thélène, *Point générique et saut du rang du groupe de Mordell–Weil*, Acta Arith. 196 (2020), arXiv:1906.06670, Théorème 2.4, read at the source. Setting: \(k\) a number field, \(X\) a smooth geometrically integral \(k\)-variety, \(Y\to X\) an abelian scheme. Statement: the set of \(m\in X(k)\) at which the specialisation map is not injective is thin. Colliot-Thélène attributes it to Serre (*Lectures on the Mordell–Weil theorem*, §11) and Néron. He remarks that the rationality of \(X\) in Serre's statement plays no role.
- The marked case follows, as the revision says: a torsion word at \(b\) is a nonzero generic element killed by specialisation.
- The report's own division-cover proof is also correct:
  - \(\ell\nmid e_k\) makes the specialised torsion \(\ell\)-divisible;
  - a primitive relation has a nonzero reduction mod \(\ell\);
  - by the choice of \(\ell\), no component of \([\ell]Q=\sum a_iP_i\) has degree one.

**Proposition 3 adds nothing to the classical theorem except explicit covers.** The report now says so.

**Proposition 4 (small classes not thin): correct.**
- **Generic independence.** The involution \(u\mapsto-u\) on \(w^2=u^6+1\) fixes \(f_1\) and negates \(f_2\), so a relation \(af_1+bf_2=\) const forces \(2bf_2=\) const, hence \(b=0\), hence \(a=0\). The refereed Theorem 4 (rank 2 at every \(t\ne\pm1\)) confirms this independently.
- **Non-thinness.** This is the standard fibration argument (as in Bary-Soroker–Fehm–Petersen): a thin set has thin fibres over a Hilbertian set of \(u\), while every fibre here is cofinite in \(\mathbf P^1(\mathbf Q)\).
- **Density (6).** \(|d|\le2H(u)^6\). The pairs with \(H(u)\le T^\alpha\) make up a proportion \(\alpha\) of all pairs, because the main term is \(2c^2\alpha T^2\log T\). For \(6\alpha<\delta\) they lie in the small-class set once \(H_B\ge T/\log T\). So \(\liminf\ge\min(1,\delta/6)\).

**The §3 counterexample (positive density of dependent points off any finite \(Z\)): correct.** `verify.gp`, section D, checks the following.
- \(G=(-4,6)\in E_5\): \(x(2G)=1681/144\) and \(\widehat h(G)=0.9497\).
- The map \(x=X_1/5\), \(z=X_2/5\), \(w=5(Y_1/25)(Y_2/25)\) lands on \(S\), and the class is 5.
- Under \(F y^2=X^3-X\to E_5\), \((X,y)\mapsto(5X,25sy)\), the two marks become exactly \([i]G\) and \([j]G\). So \(j P-iQ=O\).
- Counting on \(S\times\mathbf P^1\): the total is \(O(T^2)\) when \(2K>N+1\), and a single vertical fibre outside \(Z\) contributes \(\gg_ZT^2\). Correct.

## 3. Theorem 5a, step by step

### 3.1 Uniform rank bound (9b)

- **Twist embedding.** \(E_\alpha(k)\hookrightarrow E(L')\), with \(L'=K_0(\alpha^{1/m})\), because the twist is trivialised over \(k(\alpha^{1/m})\). Here \(K_0\supset E[2]\).
- **Discriminant.**
  - \(h(w)=x/m\);
  - the leading coefficient satisfies \(c\le M(w)\le e^{Dx/m}\);
  - \(u=cw\) is integral with \(h(u)\le(D+1)x/m\);
  - \(\xi=\theta+ju\) is primitive for some \(0\le j\le D^2\), since each pair of embeddings forbids at most one \(j\);
  - \(\log|\mathrm{disc}\,\mathbf Z[\xi]|\le n'(n'-1)(\log2+2h(\xi))\) for integral \(\xi\);
  - so \(\log|\Delta_{L'}|\le a_D+b_Dx\). **Correct.**
- **Selmer bound.**
  - \(E(L')/2E(L')\hookrightarrow L'(S,2)^2\), unramified outside \(S\) (primes over \(S_0\)), with \(|S|\le D|S_0|\).
  - The exact sequence \(1\to\mathcal O_S^\times/2\to L'(S,2)\to\mathrm{Cl}_S[2]\to1\) is right, and \(\dim\mathcal O_S^\times/2=r_1+r_2+|S|\le D+|S|\).
- **The question in the brief: is the class-group term linear in \(x\), uniformly?** Yes, and no Brauer–Siegel input is needed.
  - Minkowski gives \(h_{L'}\le Y^2\zeta_{L'}(2)\) with \(Y=(4/\pi)^{D/2}\sqrt{|\Delta|}\), so \(h_{L'}\le(2\pi/3)^D|\Delta|\le4^D|\Delta|\).
  - Then \(\dim\mathrm{Cl}[2]\le\log_2h_{L'}\le2D+(a_D+b_Dx)/\log2\).
  - This is linear in \(x\), with constants depending only on \(k\), \(m\) and \(E\).
  - The trivial \(h\ll|\Delta|\) is all that is used. Any \(|\Delta|^{1/2+\epsilon}\) bound would only improve \(B'\).
- **Constants.** \(A'\) and \(B'\) as stated follow. For the record (`verify.gp`, section F):

  | Family over \(\mathbf Q\) | \(D\) | \(A'\) | \(B'\) |
  |---|---:|---:|---:|
  | sextic | 12 | 4,698 | 1,650 |
  | quartic | 8 | 1,744 | 727 |

### 3.2 Packing count and its exponent

- **Packing.** Points of \(E_\alpha(k)\) with \(\widehat h\le H\): at most \(N(1+2\sqrt{H/M})^{r_\alpha}\), with \(M\ge a_0(1+x)\). `Packing.lean` formalises this volume argument for an abstract finite-dimensional normed space.
- **Log of the count per class.** With \(C=2\sqrt{(c_3+c_4/\log2)/a_0}\), \(\log(1+z)\le z\) and \(x/\sqrt{1+x}\le\sqrt x\), the log of the count per class of \(n\)-tuples is at most
  \[n\log N+nA'\log(1+C\sqrt{L_T})+nB'C\sqrt{xL_T}.\]
  For \(x\le\delta L_T\) the last term is \(\le nB'C\sqrt\delta\,L_T\). **Correct: the per-class exponent is \(O(\sqrt\delta)\).**
  - The true exponent is even \(O(\delta\log(1/\delta))\), since \((C\sqrt{L/x})^{B'x}\) at \(x=\delta L\) is \(T^{B'\delta\log(C/\sqrt\delta)}\).
- **Completing the square.** \(nA'C\sqrt{L}\le(\eta/3)L+3(nA'C)^2/(4\eta)\). This is AM–GM with \(\epsilon=\eta/3\). **Correct.**
- **Classes.** Representatives of height \(\le\delta\log T\) are roots of primitive polynomials of degree \(\le d_k\) with coefficients \(\le2^{d_k}T^{d_k\delta}\), so there are \(O(T^{d_k(d_k+1)\delta})\) classes. Over \(\mathbf Q\) the count is \(\le2T^\delta\). **Correct.**
- **Choice of \(\delta\).** With the stated \(\delta\), each of the three factors contributes at most \(T^{\eta/3}\). **Correct.**

### 3.3 From tuples to base points (finite fibres)

- For \(b\) in a class \([\alpha]\), the isomorphism \(E_{F(b)}\cong E_\alpha\) over \(k\) preserves the invariant coordinates \(t_i\).
- So \(b\mapsto(P_i(b))\mapsto(t_i(b))\) sends base points of one class to tuples of points of \(E_\alpha(k)\) of height \(\le H\). Each tuple of invariants has \(\le J\) preimages.
- This is exactly `countTuples` in `Packing.lean`.
- A quasi-finite morphism has bounded fibre cardinality (constructibility), so the uniform \(J\) is automatic once fibres are finite.

**Correct.**

### 3.4 Thinness of \(V\): proved, but not by the count, and not needed for it

- \(V=(\mathcal K_\ell\cap\mathrm{Small}_\delta)\cup\{h_B<h_0(\delta)\}\) is thin because it is contained in \(\mathcal K_\ell\) together with a finite set.
- The brief worries that \(O(T^\eta)\) does not imply thinness. That worry is right: on a base whose rational points are themselves sparse, a set of size \(O(T^\eta)\) can fail to be thin, and a thin base makes "thin" vacuous. But the report does not argue that way. Its last paragraph says so explicitly.
- Since \(\mathrm{Dep}\subset\mathcal K_\ell\) already (Proposition 3), the thinness clause carries **no information beyond the classical theorem**. The content of Theorem 5a lies in two things:
  - the effective, \(\eta\)-dependent finite family \(Z_\eta\) of relation loci with the degree bound (5);
  - the count \(O_\eta(T^\eta)\), which in fact holds for **all** small-class points, dependent or not.

### 3.5 Generic independence and "over any fixed number field"

**Generic independence.** §1 states it with an explicit equivalent. Its uses:
- Theorem 2: properness of \(Z_\lambda\);
- Proposition 3: the choice of \(\ell\);
- not used in Theorem 1 or in the count.

**Every number-field step is uniform for a fixed \(k\):**

| Step | Source of uniformity |
|---|---|
| floor | \(c_1\tau_m-c_2\), with (1) field-independent |
| \(\mu_0\) and the torsion count \(N\) | depend only on \(m[k:\mathbf Q]\) |
| \(e_k\) | \(\operatorname{lcm}(1,\dots,N)\) |
| rank bound | constants from \(K_0=k(E[2],\mu_m)\) |
| class count | Northcott for absolute heights on \(k\) |
| minimal representative | exists by Northcott |
| finiteness of \(\{h_B<h_0\}\) | Northcott on \(U(k)\) |

I found no step that uses \(k=\mathbf Q\) silently.

### 3.6 Effectivity and the size of the constants

- **Effectivity: yes.** Every constant is explicit, and the threshold beyond which the logarithmic terms are absorbed is explicit.
- **Magnitudes** (`verify.gp`, section F; rough orders of magnitude only).
  - Over \(\mathbf Q\), sextic family: \(N\approx10^{78}\), so \(\mu_0\approx10^{-156}\).
  - Because \(a_0\) involves \(\mu_0\), \(C\approx10^{79}\).
  - For \(\eta=1/2\), \(n=2\) this gives \(\delta\approx10^{-167}\) and an additive constant of size about \(\exp(10^{166})\).
  - Over a number field, \(e_k=\operatorname{lcm}(1,\dots,N)\) makes the degree bound (5) of size \(e^{O(N)}\).
- **Optional improvement**, which I checked; see (d).

### 3.7 Quantifiers

- **The statement is correct as written.** The revision states \(\forall\eta\,\exists Z_\eta,V_\eta,C_\eta\,\forall T\).
- **The earlier revision** wrote "for every \(\eta>0\) one can compute a fixed finite union \(Z\)". That was correct, but less explicit.
- **Reversing the quantifiers is false.** §5.1 proves this on both surfaces, and I checked it independently. On the congruent surface, the image of the graph of \([k]\) is the rational curve \(x\mapsto(x,\,x([k]P),\,f(x)y_k(x))\). Its points:
  - have \(H_B\ll_kH(x)^{k^2+1}\);
  - are all dependent;
  - lie on no \(Z_\mu\) with \(\mu\notin\mathbf Z(k,-1)\).
- So any fixed finite \(Z\) misses \(\gg T^{2/(k^2+1)}\) dependent points for some \(k\). `verify.gp`, section E, checks the points for \(k=3,4\). The ratio \(\log H_B/\log H(x)\) is \(9.5\)–\(12.4\) for \(k=3\) and \(15.7\)–\(21.5\) for \(k=4\), as expected at small height.
- The §5.1 argument for taxicab pairs is also correct:
  - the \(\mu_3\)-scalings fix the origin, so they commute with \([m]\);
  - the fixed field is \(\mathbf Q(u)\), \(u=s/t\);
  - odd \([m]\) fixes the real 2-torsion point \(s=t\), which keeps both points positive near \(u=1\).

### 3.8 Theorem 5 (over \(\mathbf Q\), with hypothesis (7))

**Correct.** It is the same argument with \(16\) (Mazur) and \(\omega(j)\le\pi(P)+\log j/\log P\). Hypothesis (7) holds for all three families by the elementary descents of §§4–5 and (9b).

## 4. Sections 4–6: the two surfaces

**Corollary 6 (sums of two cubes).**
- **Constants.**
  - \(A_1=0.78036\), \(A_2=0.77054\).
  - The algebra \(9M-H\ge h/24-9A_2-A_1\) and \(4M-H\ge h/9-4A_2-A_1\) is checked symbolically.
  - The margins are \(0.285\) at \(h=192\) and \(0.582\) at \(h=40\).
- **Torsion and rank one.**
  - Torsion is trivial: \(X=0\) is impossible since \(F<0\), and \(Y=0\) forces \(d=-27\).
  - Rank one with \(H<9M\) gives coefficients \(\le2\).
  - The eight primitive words correspond to identity, interchange (\(\iota\)), doubling (\(\psi\)), \(\iota\psi\) and their reverses.
  - The doubling formula (10) is checked against the Weierstrass doubling (script, and `verify.gp`, section H: \(\psi(2,1)=(-17/7,20/7)\), regulator \(10^{-96}\)).
  - For unequal positive \(s,t\), the two entries of \(\psi(s,t)\) have opposite signs, so a positive distinct pair cannot be related by doubling.
- **Count.**
  - The 1-isogeny descent over \(\mathbf Q(\omega)\) is correct: \(E[1-\omega]\subset E(K)\) because \(F\in-3\,\mathbf Q^{\times2}\), and \(\dim K(\mathcal S,3)=|\mathcal S|+1\). In fact \(r_d\le6+4\omega(|d|)\), so the stated \(10+4\omega\) has slack.
  - \(J=12\) over \(\bar{\mathbf Q}\) (4 over \(\mathbf Q\)).
  - (8) with \(\delta=3/2\) gives \(O(T^{3/2+\epsilon})\).
  - `ellrank` upper bounds respect \(6+4\omega\) on \(y^2=x^3+d\), \(d\le150\) (section I).
- **Thin covers with \(\ell=11\).** This is correct, because the marks are the two projections on \(C_1^2\).

**Corollary 7 (two right triangles of the same area).**
- **Sharper constants.** \(L=\log8/6\) and \(U_E=\log4/6\) for rational points.
  - The real place contributes \([0,\log4]\), the place 2 contributes \([-3\log2,0]\), and odd primes contribute nothing (the resultant is a power of 2).
  - For rational \(u\) the 2-adic lower bound is even \(|4|\).
  - On 450 points of congruent twists, \(\widehat h-h(X)/2\) lies in \([-0.173,0.173]\), inside \([-0.347,0.231]\) (section G).
- **Margins.** \(0.650\) at \(h=32\) and \(0.383\) at \(h=16\).
- **The 2-torsion translations.** They give exactly \(\mathcal A\setminus\{t\}\) (script), and \(g\) is the doubling abscissa.
- **Count.** The rank bound \(r_d\le2+2\omega(2|d|)\) is correct; the sharp elementary bound is \(2\omega(2|d|)\). Section I confirms it with `ellrank` for squarefree \(n\le150\). So \(O(T^{1/2+\epsilon})\) follows.

**The examples of §6, checked independently of the corollaries.**

*Congruent pair.* On \(Y^2=X^3-d^2X\) with \(d=74{,}074{,}075{,}185{,}185{,}174{,}074{,}074\), the marks are \(P'=(dx,d^2s)\) and \(Q'=(dz,d^2sw/f(x))\), where \(f(x)=ds^2\).
- `ellheight`, divided by 2: \(\widehat h(P)=8.8343\), \(\widehat h(Q)=8.9321\), \(\langle P,Q\rangle=0.2746\), **regulator 78.83**.
- Torsion is \(\mathbf Z/2\times\mathbf Z/2\).
- (11) holds at both marks.
- The pair is in the sector: \(h=35.34\ge16\) and \(\log|d|=52.66\ge h\).

*Taxicab pair.*
- \(h=734.72\). The class valuations at \(p\) and \(p'\) are both 2, so \(\log|d|\ge1444.5\ge3h/2\).
- PARI's `ellheight` did not finish within 120 s on this curve (presumably because it factors the discriminant). Instead I used \(t\mapsto t(t-8)^3/(64(t+1)^3)\) five times, with the refereed interval (1):
  - \(\widehat h(P)\in[244.3088,244.3099]\);
  - \(\widehat h(Q)\in[244.3828,244.3839]\);
  - \(\langle P,Q\rangle\in[0.4370,0.4376]\);
  - **regulator \(\ge59{,}704\).**
- Both heights lie below \(h/3+A_1=245.69\), as Corollary 6 uses.
- The eight short words are also excluded by exact group arithmetic.

## 5. Lean

**`TwistClass.lean`** (compiles, no `sorry`, standard axioms only). It proves:
- the three field identities:
  - \(a^2b(a+b)^3=F(bxy/F)^6\) from \(y^2=x^3+F\), \(aF=bx^3\);
  - \(ab(a+b)^2=F(by/F)^4\), which needs \(x\ne0\);
  - \(b(a^3+Aab^2+Bb^3)=F(b^2y)^2\);
- `abs_dvd_of_quotient_power`: if \(N=dz^m\) with \(z\in\mathbf Q^\times\), \(N\ne0\) and every prime exponent of \(d\) below \(m\), then \(|d|\mid|N|\);
- the three integer corollaries.

What it **assumes**:
- the curve and coordinate equations;
- \(F=ds^m\) with \(d\) reduced, so the existence and uniqueness of the reduced class are not proved;
- the non-vanishing of \(N\).

Nothing about heights, ranks, the lattice argument or the loci is formalised. The report's §7 describes this accurately.

**`Packing.lean`** (compiles, standard axioms). It proves:
- `separatedBall`: in a finite-dimensional real normed space, an \(s\)-separated finite set in the closed ball of radius \(R\) has at most \((1+2R/s)^{\dim}\) points;
- `countTuples`: if the coordinate map to \(n\)-tuples over a finite type \(P\) has fibres \(\le J\), then the number of points is \(\le|P|^nJ\).

The link to Néron–Tate lattices is not formalised. "Kernel-checked packing and tuple counting" is accurate for this combinatorial core.

## 6. Literature (report §7)

**Colliot-Thélène 2020.** Theorem 2.4 and Theorem 1.1 were checked at the source (arXiv:1906.06670v3). The report's description is accurate. Theorem 2.4 is Serre's form of Néron's theorem for any smooth geometrically integral base over a number field.

**Wong, arXiv:1409.3255.** I read the introduction at the source. It states that Masser proved "the set of \(t\in V(k)\) with Weil height bounded by \(h\) and such that \(\sigma_t\) is not injective lies on a hypersurface of degree bounded by a constant power of \(h\)". Wong does not say "logarithmic". The report's word "logarithmic" is an interpretation; see (d).

**Masser 1989 primary text.** Not obtained. A plain fetch of the AMS PDF returns HTTP 403. A background browser session stays on the publisher's verification page. I did not try to get past it. **The caveat stays.**

**Novelty.**
- **Theorems 1–2.** The ingredients are the Masser-type lattice lemma, Lang-type twist floors and the intersection-theoretic degree bound. All are standard.
- **What is not standard.** The specific deduction is a fixed box of relations in the class-dominant region, \(\eta\)-independent once \(\delta\) is fixed. It uses the isotrivial structure, and I have not seen it stated.
- **Comparison with Masser.** Masser's theorem, in Wong's formulation, has a different shape: a hypersurface whose degree grows with the height range, and no count. It needs neither finite fibres nor the twist structure. It does not imply Theorem 5a. Conversely, Theorem 5a does not imply Masser's theorem.
- **The count \(O(T^\eta)\) under finite fibres.** It combines rank \(\ll\) class height (2-descent and Minkowski) with sphere packing, a technique familiar from Helfgott–Venkatesh-type point counts. A web search found no precedent for this statement.
- **Verdict.** Theorem 5a is an apparently new, corollary-level combination of standard tools. That is a described search, not certainty. Priority cannot be asserted until Masser 1989 is read.

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps** (wording; the mathematics is unaffected).

1. **"A generically finite boundary map suffices after removing the closed positive-dimensional-fiber locus and treating it separately"** (§3.1). §1 has a similar sentence about the removed boundary. Nothing in the report treats these loci. The §3 counterexample shows that such a locus can carry a positive proportion of \(\mathrm{Dep}\).
   - Repair: state the conclusion for \(U\setminus W\) only, and say explicitly that nothing is claimed on \(W\) or on the removed boundary.

**(c) Weak concerns.**

1. **The constants of Theorem 5a are effective only in principle** (§3.6). Over number fields this applies even to the degree bound (5), through \(e_k=\operatorname{lcm}(1,\dots,N)\). The report does say "effective", not "practical". A sentence on orders of magnitude would prevent misreading.
2. **The fibre-size bound \(D_B(\max d_i)^{\dim B}\) is only sketched.** It is a standard Bézout inequality for isolated points (refined Bézout or Heintz), and the report allows any directly proved \(J\). A citation would close it.
3. **Theorem 5a's count does not use dependence at all.** It bounds all small-class points. The theorem's novelty therefore rests on Theorems 1–2 plus rarity of small classes, and the abstract could say this more plainly.

**(d) Optional remarks.**

1. **\(\mu_0\) can be removed from \(C\).** Treat the \(O(1)\) classes with \(x\le x_0=\max(1,2c_2/c_1)\) separately:
   - each has rank \(\le A'+B'x_0\);
   - each contributes \((\log T)^{O(1)}\) points;
   - so \(a_0=c_1/4\) suffices for \(x>x_0\).

   Then \(C=4\sqrt{(c_3+c_4/\log2)/c_1}\) no longer involves \(\mu_0\), and \(\delta\) improves from about \(10^{-167}\) to about \(10^{-12}\) (sextic over \(\mathbf Q\), \(\eta=1/2\), \(n=2\), \(c_3+c_4/\log2\) of order 1).
2. **Smaller \(e_k\).** Over \(\mathbf Q\), the CM families have far smaller torsion exponents than 2520: they divide 6 for sextic twists, 4 for quartic twists and 2 for congruent twists. Using these would shrink (5) considerably.
3. **Notation is overloaded.** \(H\) is both the height bound and \(\pi^*\mathcal O(1)\). \(D\) is a degree, \((a^3+b^3)/e^3\) and \(m[K_0:\mathbf Q]\). \(t\) is the invariant coordinate and a parameter in §6.
4. **Wong attribution.** Wong writes "Weil height bounded by \(h\)" without saying "logarithmic"; adjust the wording or flag it as an interpretation.
5. **Rank bound in Corollary 7.** It can be sharpened to \(r_d\le2\omega(2|d|)\), because the full 2-torsion takes two dimensions of \(E(\mathbf Q)/2E(\mathbf Q)\).
6. **README.** The Stage III row still says "Open (in progress)" and describes only the class-dominant statement.

## Verdict per claim

| Claim | Verdict |
|---|---|
| 1. Specialisation, finite union, bound (5) | Correct |
| 2a. Small classes not thin; density \(\ge\min(1,\delta/6)\) | Correct |
| 2b. Positive density of dependent points off any finite \(Z\), on \(S\times\mathbf P^1\) | Correct |
| 3. Theorem 5a | Correct as stated, over any fixed number field, for all three families. \(Z\) depends on \(\eta\), necessarily (§5.1). Thinness is classical and adds nothing. Constants effective but astronomical |
| 3'. Theorem 5 (over \(\mathbf Q\), with (7)) | Correct |
| 4. Corollaries 6 and 7 and the two examples | Correct. Both examples independent (regulators \(78.83\) and \(\ge59{,}704\)) |
| 5. Lean | Correct and accurately described; formalises only the identities, the divisibility and the packing/fibre combinatorics |
| 6. Literature | Accurate, with the Masser 1989 caveat retained. Theorem 5a: apparently new as a statement, standard in method |

## Safe statements

Level: written proof, independently refereed here, unless marked otherwise.

**Setting** (used by statements 1, 2 and 4):
- \(U\) is a smooth geometrically integral quasi-projective variety over a number field \(k\), with \(F\in\mathcal O(U)^\times\);
- the sections \(P_1,\dots,P_n\) of one of the three twist families are independent modulo torsion over \(k(U)\);
- \(x_b=\tau_m([F(b)])\) (over \(\mathbf Q\): \(x_b=\log|d(b)|\)).

1. **Theorem 1.** If \(h_B(b)\ge h_0(\delta)\) and \(x_b\ge\delta h_B(b)\), then at marked rank \(0<r<n\) there are \(n-r\) independent primitive relations modulo torsion with \(\|\lambda\|_\infty\le\lfloor(2\gamma_r(c_3+c_4)/(c_1\delta))^{r/2}\rfloor\).
2. **Theorem 2.** \(Z_\lambda=([e_k]\sum\lambda_iP_i)^{-1}(O)\) is a proper closed subset with \(Z_\lambda(k)=\{b:\sum\lambda_iP_i(b)\text{ torsion}\}\) and \(\deg\overline{Z_\lambda}\le D_Be_k^2(\sum|\lambda_i|\sqrt{d_i})^2/(2q)\). Over \(\mathbf Q\), \(e_k=2520\).
3. **Proposition 3.** \(\mathrm{Dep}\) is thin. Classical: Néron–Serre; Colliot-Thélène, Theorem 2.4.
4. **Theorem 5a.** If moreover the map to the invariant coordinates has fibres of size \(\le J\) on the chart, then **for every** \(\eta>0\) there are an effectively computable finite union \(Z_\eta\) of the loci in statement 2 and a set \(V_\eta\) such that:
   - \(\mathrm{Dep}\subset Z_\eta(k)\cup V_\eta\);
   - \(\#\{b\in V_\eta:H_B(b)\le T\}\le C_\eta T^\eta\) for all \(T\ge2\), with \(C_\eta\) effective;
   - \(V_\eta\) is thin, by containment in the classical exceptional set.

   In fact all points with \(x_b<\delta h_B(b)\) number \(O(T^\eta)\). On both example surfaces, no single finite \(Z\) works for all \(\eta\).
5. **Proposition 4.** On \(\mathbf G_m^2\) with the Segre height and \(F=u^6+1\), the small-class set is not thin and has lower density \(\ge\min(1,\delta/6)\). On (congruent-pair surface)\(\times\mathbf P^1\), the dependent points off any finite union of proper closed subsets have positive lower density.
6. **Corollary 6.** On \(a^3+b^3=c^3+e^3\), if \(h\ge192\) and \(\log|d|\ge3h/2\), the two marks are dependent iff the representations agree up to interchange or one is the double of the other up to interchange. Two distinct unordered positive representations in this range give independent marks.
7. **Corollary 7.** On \(w^2=f(x)f(z)\), if \(h\ge16\) and \(\log|d|\ge h\), then dependence holds iff \(z\in\{x,-1/x,(x+1)/(x-1),(1-x)/(x+1)\}\). If \(h\ge32\) and \(\log|d|\ge h/2\), it holds iff (12).
8. **The two examples of §6 have independent marks.** Level: exact arithmetic plus rigorous height intervals; checked numerically here, independently of Corollaries 6 and 7.

## Files and reproduction

| File | Content |
|---|---|
| `verify.gp`, `verify.out` | Sections A–I: thresholds; congruent pair via `ellheight`; taxicab pair via rigorous doubling intervals; the class-5 counterexample; relation curves \(Q=[k]P\); constants of (9b), \(N\), \(\mu_0\); constants (11) on 450 points; the doubling curve and 1729; rank bounds against `ellrank` |
| `lean.out` | Axiom audit of `TwistClass.lean` and `Packing.lean` |
| `report-scripts.out` | Output of the report's `surfaces.gp` (PASS) |

With a PARI/GP 2.17.4 binary in the shell variable `GP`:

~~~sh
# from this folder (under 5 seconds)
nice -n 19 "$GP" -q < verify.gp > verify.out
# from the repository root
nice -n 19 ~/.elan/bin/lake env lean general/theorem/TwistClass.lean
nice -n 19 ~/.elan/bin/lake env lean general/theorem/Packing.lean
nice -n 19 "$GP" -fq general/theorem/surfaces.gp < /dev/null
~~~
