# Twenty-seven marks on a primitive cube grid

**Independently refereed, subject to the inputs identified below.** For every prescribed \(\eta>0\) there is an explicit finite union of proper relation loci such that the primitive positive nine-distinct grids of joint rank \(<27\) outside it number \(O_\eta(Z^\eta)\) up to largest root \(Z\). The union includes mixed cell–gap words in two explicit rational models. If only pure words are used, the corresponding alternative is *separate* independence of the nine and the eighteen marks. For one dependent three-reading gap packet the count is \(O_\varepsilon(Z^{1+\varepsilon})\), improving to \(O_\varepsilon(Z^{1/6+\varepsilon})\) at rank one. Already one row and one column packet of rank one give at most \(82\,944 N_Z^{10}=O((1+\log Z)^5)\) boards, where \(N_Z\) is the explicit index bound (6). This applies in particular to four rank-one packets. The trichotomy and both single-packet counts use purely asymptotic packing estimates. In (4), $(\max_m N_m)^4$ is about $Z^{6.1}$ at $\log Z=10^3$ and $Z^{3.0}$ at $\log Z=10^6$. In §4 only the unit-word branch and (9)–(10) avoid packing. [Part IV referee](../../reviews/programme-b/REVIEW-PART4.md) Sections 1–3 give finite-height envelopes and absolute constants. Sections 4–5 treat packet ranks and fixed classes.

## 1. A trichotomy for the cube problem

**Hypotheses and conventions.** Fix the labelled additive layout of a semi-magic square of cubes. Thus \(M_{ij}=c_{ij}^3=P_i-Q_j\) for \(1\le i,j\le3\), or equivalently all four independent rectangle differences vanish. Take nine pairwise distinct positive integer roots with \(\gcd_{ij}c_{ij}=1\), put \(z=\max c_{ij}\), \(2\le Z,\ z\le Z,\ \ell=\log z,\ t=\log Z\). Counts below allow all \(3!^2\) orderings of the two axes. A projective positive rational grid has a unique primitive representative. All logs are natural. We count each board once even when it satisfies many words.

**Refereed elsewhere.** Write \(s_j=e_j(P)-e_j(Q)\), \(D=s_2^2-4s_1s_3=d s^6\) in its signed sixth-power-free class, \(s>0\). On this chart \(D\ne0\). For each cell let \(a_{ij}\) be the product of its four arm roots and let \(b_{ij}\) be the sum of the two products of the cube values on its row arms and column arms, less \(s_1M_{ij}\). Its point is \((4a_{ij}/s^2,4b_{ij}/s^3)\) on \(E_d:y^2=x^3+16d\). Sort the axes. Each of the six positive pair gaps has three readings \(y_j^3-x_j^3=g=mn^3\), \(m\) positive cubefree. The three points \((x_j/n,y_j/n)\) on \(F_m:B^3-A^3=m\) have origin \([1:1:0]\) at infinity. Fix \(K=\mathbb Q(\omega)\), \(\omega^2+\omega+1=0\). Rank always means the dimension of the marked span after untwisting to the fixed CM curve, tensoring the group modulo torsion over \(\mathbb Z[\omega]\) with \(K\). The nine have one character, the gap classes have oriented characters indexed by \(m^2\) in \(K^\times/K^{\times6}\), and distinct characters contribute in direct sum. The embedding of rational cube classes into the cube classes of \(K\) is injective by the degree-two norm. In particular inverse nontrivial characters are different. [Cell dictionary and (C1)–(C3)](../../general/theorem/INSTANCES.md) · [Instances referee](../../reviews/general-theorem/REVIEW-INSTANCES.md) · [Stage 0 character calculation and referee](../../reviews/gap-index/REVIEW.md)

**Theorem (proved here).** Choose \(0<\delta_c,\alpha\le1\). On the smooth nonzero root chart define a finite union \(\mathcal A\) as follows. In each row of the next table and for every indicated integer \(k\), take all nonzero integral coefficient vectors on the specified coordinates with
\[
  \|\lambda\|_\infty\le B_k(C)=\lfloor(\Gamma_k C^k)^{1/2}\rfloor,\qquad
  \Gamma_1,\ldots,\Gamma_8=1,4/3,2,4,8,64/3,64,256,\qquad \Gamma_k=k^k\ (k>8).
  \tag{1}
\]
Take their word loci \([6]\sum_i[\lambda_i]T_i=O\) on the finite untwisting cover and their finite images. One can enumerate every allowed support without knowing the specialized characters. A row is extended by zeros on unused coordinates.

| Coordinates | Allowed support | \(k\) for a deficient block | \(C\) |
|---|---|---:|---:|
| Cell | nine cells | \(1,\ldots,8\) | \(339/\delta_c\) |
| Gap | at most four complete packets on the two axes, at most two per axis | \(1,\ldots,11\) | \(9/\alpha\) |
| Mixed | cells and one such group of packets, both kinds present, either presentation below | \(1,\ldots,20\) | \(56/\alpha\) |

Include the cell loci of Parts I–II with \(C=97\) and, for \(k\le6\), \(C=2000\) even if they enlarge the first row. For one packet only \(k=1,2\) are needed; on one axis only \(k\le5\). Define the three alternatives in order.

* **(A)** The board belongs to \(\mathcal A\). This gives an explicit finite list of proper algebraic subsets computed by elliptic addition, multiplication and finite projection. For the pure cell locus the degree of a word is at most \(5832(\sum|\lambda_i|)^2\) in the root chart. Positive-dimensional components can occur; one word does not give a dimension bound below three on a fourfold.
* **(B)** The 27 marks are jointly independent. The all-board count \(O_\varepsilon(Z^{4/3+\varepsilon})\) applies (Heath-Brown on a rectangle, followed by divisor completion). No stronger count for this full-rank sector, existence theorem or terminal height follows from these results. [Rectangle bound and referee](../../reviews/wildcard/REVIEW.md)
* **(C)** The board is outside \(\mathcal A\) and has joint rank \(<27\). It belongs to the explicitly testable arithmetic cover
  \[
    \{|d|<z^{\delta_c}\}\ \cup\
      \bigcup_{\text{six }g}\{m_g<z^\alpha\}.                         \tag{2}
  \]
  Outside the boxes, each deficient pure cell system or deficient merged gap block fails its own class and common-depth tests. A deficient mixed block which is needed when both pure systems are independent fails the mixed tests in §2. Thus (C) itself can be specified by the finite word exclusions and existence of a nonzero CM relation, or covered by (2) without a rank computation. For any requested \(\eta>0\) take \(\eta_0=\min(\eta,1)\), \(\alpha=\eta_0/2\), and \(\delta_c=2^{-j}\) with \(j\) the first nonnegative integer for which \((129+12j)/2^j\le0.9\eta_0\). Then \(\#(C)\le C_\eta Z^\eta\) effectively. Section 3 gives absolute \(C_\eta\) and every box at \(1/10,1/100\), as well as examples using literally the same exponent on all seven classes.

The refereed one-gap contribution to (2), per sorted gap, is at most \(Z^{\alpha+e(Z)}\), where
\[
 e(Z)=\tfrac4t\log(3{\cal N}(Z)),\qquad
 {\cal N}(Z)=\max_{m\le Z^3\ {\rm cubefree}}6
 \left(1+2\sqrt{\frac{t+.136}{\max(.2965,(\log m)/9-.496)}}\right)^{6+4\omega(m)} .
 \tag{3}
\]
The referee's primorial evaluation gives \(e\simeq10.5,5.19\) at \(t=10^3,10^6\), respectively. The approximation \(72/\log(3t)\) suggests \(e<1\) only around \(t\gtrsim5\cdot10^{30}\). This last scale is heuristic. The exponent in (3) improves on the all-board exponent only when \(e<4/3-\alpha\). The \(O_\varepsilon(Z^{\alpha+\varepsilon})\) description is purely asymptotic. The smaller source-lattice envelope and the absolute constants in §3 also serve as finite bounds; the enormous prefactors limit their numerical use. [Exact finite-envelope evaluation and review](../../reviews/programme-b/REVIEW-PART3.md)

**Logical scope (proved here).** Dropping the mixed row gives the same count for boards which are outside the pure union and have *either* pure rank deficient. Its alternative (B) reads \(r_c=9,\ r_g=18\). To infer \(r_{27}=27\) also requires independence between their spans. If \(d\) has a different character from each \(m_g^2\), the sum is direct and the two versions agree. If characters coincide, two separately independent lists in the same vector space can have intersecting spans. The known specialization theorems do not exclude that case for physical boards. The mixed row treats it. Similarly, a favourable full-rank block supplies no word. The count of (C) uses a **union**; the simultaneous failure of all seven certificates is a particular arithmetic **intersection** analyzed in §5. It can in principle occur in any rank alternative. No physical nine-distinct example is known.

## 2. Height tests and proof of properness

**Refereed elsewhere, with the improved gap coefficient deduced here.** Put \(L=\log|d|\), \(u=\log m\). In the table \(h\) is the largest marked canonical height and \(\mu\) the smallest positive height of the generated subgroup, both measured in the same normalization. For the cell points \(\widehat h\sim h(x)/2\); for the pure gap points use \(q=3\widehat h_F=\widehat h_{E^+}(\phi\,\cdot)\) where \(\phi\) is the rational degree-three isogeny to \(E^+_m:y^2=x^3+16m^2\). Flex translations have no effect modulo torsion.

| Source of smallness tested | Sufficient condition for bounded coefficients | What failure leaves |
|---|---|---|
| Sextic class of cells | \(L\ge\delta_c\ell\) gives \(h/\mu<339/\delta_c\), using \(h\le2\ell+.635,\ \mu\ge\max(.074,L/36-.265)\) | \(D=d s^6,\ |d|<z^{\delta_c}\). Count by (C2) or fixed-class (M2). |
| Cube class of a gap | \(u\ge\alpha\ell\) gives \(h/\mu<9/\alpha\) in any pure block of class \(m\), using \(h<\ell+.136,\ \mu\ge\max(.4467,(u-\log12)/3)\) | \(g=mn^3,\ m<z^\alpha\). One specified gap costs at most (3) times \(Z^\alpha\), in sorted order. |
| Common depths | Cell \(F\ge\delta_c\ell\) gives \(h/\mu<21/\delta_c\). Gap \(V\ge\alpha\ell\) gives \(h/\mu<2.1/\alpha\). Both use the formal-group floor. | \(F<\delta_c\ell\) or \(V<\alpha\ell\) in the relevant block. No separate cardinality estimate from depth alone. |

Here \(F\) is the log gcd of the nine reduced \(x\)-semidenominators (square roots of denominators) on \(E_d\). For each gap reading put \(b=y/k_0,\ a=x/k_0,\ v=n/k_0,\ k_0=\gcd(x,y)\); write \(d_2(w)=w/\gcd(2,w)\). The positive-model coordinates are \((-4mav/b^2,4m(2a^3-b^3)/b^3)\); subtract the flex \((0,4m)\) to get the origin-preserving isogeny \(\phi\). Over all readings in the **chosen block**, set \(U=\max_{w_j\in\{a_j,b_j,v_j\}}\gcd_jd_2(w_j)\), \(W=\gcd_jd_2(a_jb_jv_j)\), \(V=\max(\log U,(\log W)/3)\). The full proof of the two depth floors \(\mu\ge F-.354,\ \mu\ge V-.354\) uses the integral formal subgroup and the second 3-isogeny for \(W\). All points on \(F_m(\mathbb Q)\) other than the origin have \(\widehat h_F\ge\max(\log(4/3),\log(m/12))/9\) for physical \(m\ge3\), and \(\widehat h_F>.1489\). The first floor transfers with factor three to the reading image. For arbitrary rational nontorsion points of \(E^+_m\) the elementary dual-isogeny consequence has denominator **27**, while the stronger ambient estimate is \(\widehat h>\max(.2965,u/9-.496)\). These are different domains. The ratio \((u+.136)/\max(.4467,(u-\log12)/3)\) is largest at the corner \(u_*=\log12+3(.4467)\), where it is \(<9\). The Part III class constant \(18\) and the present \(9\) both apply. [Part III and height-floor certificate](PART3.md) · [Part III referee](../../reviews/programme-b/REVIEW-PART3.md) · [Stage 0 source-floor referee](../../reviews/gap-index/REVIEW-PART3.md)

For the extra cell tests choose the primitive transversal product triple of largest maximum coefficient \(H\), breaking ties by the largest sixth-power scale \(s_T\) in \(D_T=d s_T^6\). These triples are the three pairwise root products on retaining two parallel lines of the ordinary layout, divided by their common gcd. Put \(S=\log s_T-F,\ \rho=\log H-(\log|D_T|)/6,\ T=\max(1,L/6,F)\). The sector \(\max(S,\rho)\le T\) gives \(h/\mu<97\). In ranks \(1,\ldots,6\), either \(S\le T\) or \(\rho\ge.9\log H\) suffices for \(h/\mu<2000\). The .074 absolute floor used in these numerical arguments is a prior input from the earlier attack. [Part I referee](../../reviews/programme-b/REVIEW.md) · [Part II referee](../../reviews/programme-b/REVIEW-PART2.md)

**Mixed block (proved here).** The character collision means \(d/m^2\in(K^\times)^6\). If \(\beta\in K^\times\) has rational sixth power, \(\bar\beta/\beta\in\mu_6\). Multiplying by a sixth root of unity makes the quotient \(+1\) or \(-1\), since squares of the units are \(\mu_3\). Thus \(\beta\) is a unit times a rational or a rational times \(\sqrt{-3}\). Removing rational sixth powers, the possibilities are \(d=m^2\) and \(d=-27m^2/e^6\), \(e=1\) or \(3\) as required for sixth-power freeness. In the first case put both lists on \(E^+_m\) and use the rational isogeny on the gap points. The ambient floor is \(\max(.2965,u/9-.496)\), while the combined numerator is \(\le2\ell+.635\). At \(u\ge\alpha\ell\) the maximum of \((2u+.635)/\max(.2965,u/9-.496)\) is \(<51\). In the second case the common rational model is \(E^-_m:y^2=x^3-432m^2\), rationally isomorphic to \(E_d\). Use the origin-preserving map \(X=12m/(B-A),\ Y=36m(B+A)/(B-A)\) from \(F_m\). Now the gap heights are \(q/3\), and the combined minimum is at least \(\max(.1489,(u-\log12)/9)\). Evaluating \((2u+.635)\) divided by this maximum at \(u=\log12+9(.1489)\) gives \(<56\). Therefore the mixed ratio in either rational presentation is \(<56/\alpha\). An optional mixed depth test takes the log gcd \(F_{\rm mix}\) of *all* semidenominators after transport to that common integral model: \(F_{\rm mix}\ge\alpha\ell\) gives \(h/\mu<12/\alpha\), using \(\mu\ge F_{\rm mix}-.354\) and \(\mu>.1489\).

To define the loci before specialization, use a fixed sixth root of the cell twist parameter and one cube root per raw gap (divide homogeneous parameters by the appropriate powers of a pivot root in projective coordinates). Untwist each to constant coefficient 16 for a positive-model word. In the second presentation first untwist the Fermat points on the constant negative model with coefficient \(-432\), then divide coordinates by \((\sqrt{-3})^2,(\sqrt{-3})^3\) to reach coefficient 16. At a collision choose the compatible radical for \(d\); the common rational word is taken by one isomorphism to this word on the fixed curve. Different choices multiply coordinates of the tuple by CM units. The two gap presentations differ by a fixed isogeny up to a flex, so they give the same \(K\)-linear rank. On the common rational model conjugation splits any CM torsion relation with coefficients \(a_i+b_i\omega\) into the two integral relations modulo torsion: subtraction gives \([\omega-\bar\omega]\sum b_iP_i\) torsion, and hence both integer words are torsion. This justifies using real integral Hermite constants even for the negative collision. Without this change of rational model an arbitrary merged \(K\)-twist would require a height floor over \(K\).

**Proof of the trichotomy.** On each axis, \(g_{12}+g_{23}=g_{13}\) precludes three equal cube classes by Fermat at exponent three. Thus one gap block has at most twelve marks, a mixed one at most twenty-one. The integral-basis lemma applied to a rank \(k\) block with \(h/\mu\le C\) gives \(n-k\) rows of a saturated kernel basis modulo torsion of size (1). The first eight \(\Gamma_k\) are the exact powers of Hermite's constants; \(\gamma_k\le k\) suffices above eight. Multiplying by six kills rational torsion and yields exact words; this multiplication need not give a saturated basis of the exact kernel. Rank zero would already give a unit word. A deficient pure block passing its test supplies a pure word. In a deficient mixed block with both sublists independent every nonzero basis word has mixed support.

The original 27 sections are generically independent over the CM field by the Stage 0 differential-character calculation. Changing any coordinate by a fixed isogeny or a torsion translate preserves this independence. For each nonzero word its \([6]\)-multiple is thus nonzero generically on every sheet of the finite cover. Its zero locus is closed on the chart and its finite image is proper. At a specialized point any word witnessed on any sheet gives a CM dependence (adjust the units and rational isogenies modulo torsion); hence (A) and (B) are disjoint. If a board is outside (A) with a pure deficiency, the cell class test or one pure gap class test must have failed there. With both lists independent there must be a character collision, and if \(u\ge\alpha\ell\) the mixed row gives a word. This proves (2). [Generic independence referee](../../reviews/gap-index/REVIEW.md) · [Integral basis referee](../../reviews/programme-b/REVIEW-PART2.md)


## 3. Absolute counting constants and integer boxes

**Proved here.** One specified positive cube class \(m\) allows at most
\[
  N_m(t)=\left(1+8\sqrt{t/(1+\log m)}\right)^{2+2\omega(m)}             \tag{4}
\]
rational source readings of height compatible with \(z\le Z\), for each physical \(m\ge3\). Indeed the corner calculation in §2 gives \(q(P)\ge(1+u)/11\) for every nonidentity source point. The rational group on this source is torsion-free; \(h_q<t+.136\le1.2t\) on the readings. Packing in the free lattice gives \((1+2\sqrt{1.2\cdot11t/(1+u)})^{R(m)}\).

Here one can use the earlier sharper \(R(m)\le2+2\omega(m)\), rather than the independently checked \(6+4\omega(m)\) from Part III. For completeness, on \(E_m^+\) over \(K\) the endomorphism \(\lambda=1-\omega\) has rational kernel of order three. At primes outside \(6m\), étale division is unramified. Kummer theory embeds the quotient by \(\lambda\) in the group of cube classes with valuations outside those primes divisible by three. Its dimension is at most \(1+|\mathcal S|\) by the Eisenstein PID and the units modulo cubes, with \(\mathcal S\) the primes over \(6m\). The torsion subgroup contributes dimension one to the quotient since its \(\lambda\)-kernel has order three. The free \(\mathbb Z[\omega]\)-module therefore has rank at most \(|\mathcal S|\le2+2\omega(m)\). Conjugation of a relation among rational points identifies their rational rank with their CM rank after transport. The rational isogeny preserves rank over \(\mathbb Q\). This proves (4), with no torsion or preimage multiplier on the source. [Prior fixed-field estimate, identified by the Part III referee, §(c2)](../../reviews/programme-b/REVIEW-PART3.md) · [Refereed isogeny and packing argument](PART3.md)

The three readings of \(m\) determine a two-row strip in units of its gap scale \(n\). The difference of two of its lower cubes then fixes both the class \(m'\le Z^3\) of a perpendicular gap and its positive rational scale in these units. One source reading on the remaining row determines two more roots; a rectangle determines the ninth cube. A positive cube root and primitive normalization are unique. Thus the number of sorted boards for a specified class on a specified gap is at most \(N_m(t)^3\max_{m'\le Z^3}N_{m'}(t)\), uniformly \(Z^{o(1)}\) even if \(m\) varies. The subpower bound follows from Part III's factorial bound on \(\omega\), or directly by splitting \(u\le\sqrt t\) and \(u>\sqrt t\) in (4). The fourth power of the maximum in (3), with its stated factors, is another explicit uniform bound. [Four-reading injection and independent replay](../../reviews/programme-b/REVIEW-PART3.md)

**Effective summation (proved here).** To count some gap of class \(m<z^\alpha\) with exponent \(\sigma>\alpha\), set
\[
 k_0=\min\{k\in\mathbb N:\alpha(2^k-1)^2\ge64\},\quad
 J=\left\lceil\frac{2(6\alpha k_0+18)}{\sigma-\alpha}\right\rceil,\quad
 K_0=8+2^{J+2},\quad b=(\sigma-\alpha)/2.
\]
Let \(h_0\) be the least nonnegative integer with \(2b(2^{h_0}-1)^2\ge64K_0\). Then
\[
   \#\{\exists g:m_g<z^\alpha,\ z\le Z\}\le 2^{8+h_0 K_0} Z^\sigma .     \tag{5}
\]
Indeed \(\omega(m)\le2^{J-1}+u/(J\log2)\) by separating primes at \(2^J\). Bound the constant parts of the four ranks in (4) by \((1+8\sqrt t)^{K_0}\). The function \(u\log(1+8\sqrt{t/u})\) increases with \(u>0\). In the three primary variable factors put \(u=\alpha t\); in the last put \(u'=3t\), using \(\log_2(1+8/\sqrt3)<3\). The variable factors cost at most \(Z^{(6\alpha k_0+18)/J}\), and there are at most \(Z^\alpha\) primary classes. The log derivative of \((1+c\sqrt t)^K e^{-bt}\) is at most \(K/(2t)-b\), so its supremum is bounded by \((1+c\sqrt{K/(2b)})^K\). Use \(c=8,\ K=K_0\) to absorb the remaining factor. Six choices of gap and 36 orderings cost less than \(2^8\).

**Computed with exact certificate.** For the two requested small exponents, the following are absolute bounds for **all** \(Z\ge2\). The three integers in the third column give the \(C\) in (1) for the corresponding systems. Thus the table and (1) specify every integer coefficient bound. For convenience the [full decimal table](part4_constants.out) prints the nine-cell rank 1–8, gap rank 1–11 and mixed rank 1–20 rows without requiring Hermite or root computations. Each bound refers to coefficients modulo torsion; multiply by six for the division word. The absolute prefactor in each row is written in binary-power notation to avoid expanding an integer with exponentially many digits.

| Convention | \(\delta_c,\alpha\) | \(C_c,C_g,C_{\rm mix}\) | One packet \(B_1,B_2\) | \(J,h_0\) | Bound for \(\#(C)\) |
|---|---|---|---|---|---|
| Target exponent \(1/10\) | \(1/4096,1/20\) | \(1388544,180,1120\) | \(13,207\) | \(792,403\) | \(2^{9+403(8+2^{794})}Z^{1/10}\) |
| Target exponent \(1/100\) | \(1/65536,1/200\) | \(22216704,1800,11200\) | \(42,2078\) | \(7284,3650\) | \(2^{9+3650(8+2^{7286})}Z^{1/100}\) |
| Common cutoff \(1/10\) | \(1/10,1/10\) | \(3390,90,560\) | \(9,103\) | \(420,216\) | \(2^{9+216(8+2^{422})}Z^{9/20}\) |
| Common cutoff \(1/100\) | \(1/100,1/100\) | \(33900,900,5600\) | \(30,1039\) | \(3684,1850\) | \(2^{9+1850(8+2^{3686})}Z^{11/200}\) |

In the first two rows take \(\sigma=\eta\) in (5). The cell contribution from (C2) is at most \(2^{716}Z^{1/10}\) and \(2^{780}Z^{1/100}\), respectively. Indeed (C2) gives \(2\cdot6^4(1+49\sqrt t)^{64}Z^{(129+12j)/2^j}\) at \(\delta_c=2^{-j}\); absorb the polynomial as above. The cell four-point inverse already counts labelled boards. Adding (5) gives the displayed prefactor. The same computation supplies \(C_\eta\) at general \(\eta\) by using \(b_c=\eta_0-(129+12j)/2^j>0\), \(c=49,K=64\) for the cell polynomial and taking \(\sigma=\eta_0\) for (5). [Equations (C2),(C3)](../../general/theorem/INSTANCES.md) · [Referee of the cell prefactors](../../reviews/general-theorem/REVIEW-EXTENSIONS.md) · [Exact script](part4_constants.py)

**Proof for the literal cutoff rows.** Set \(\delta=\delta_c=\alpha\) and use (5) with \(\sigma=2\delta\). It remains to count boards outside (A) with a pure cell deficiency. Their actual \(h/\mu>339/\delta\); otherwise the cell lattice lemma supplies a word. Thus \(x=\log|d|<(72/339)\delta t+9.61\), by the cell height and Lang floor. For \(t\ge4000/\delta\) this gives \(x\le a t,\ a=43\delta/200\). Below this range the trivial labelled-root count \(Z^9\) is at most \(2^{54000/\delta}\).

The quadratic 3-descent underlying (C2) gives
\[
 R_d\le12+4\omega(|d|)+\log(h_1h_2)/\log3 .
\]
The two quadratic class numbers have discriminants of modulus \(\le12e^x\) (use class number 1 for a trivial field). By Minkowski and the bound \(\sum_{n\le H}\tau(n)\le H(1+\log H)\), each \(h_i\le4e^{x/2}(3+x/2)\). Use \(\log v\le\log100+v/100\) on \(v=3+x/2\), and \(\omega\le2^{255}+x/(256\log2)\). The coefficient of \(x\) is at most \(1.01/\log3+4/(256\log2)<1\), and the constant is at most \(K_1=2^{258}\). Thus \(R_d\le K_1+x\). For \(x\ge400\), \(\mu_{\rm ambient}\ge x/37,\ h\le2.001t\), so the packing base \(1+2\sqrt{h/\mu_{\rm ambient}}\le1+18\sqrt{t/x}\). For every \(x\) the base is \(\le1+49\sqrt t\). Put the first \(K_1\) powers and the small-\(x\) correction in this larger base. The four-cell inverse and monotonicity used above bound the large-\(t\) cell count by
\[
  2\cdot6^4(1+49\sqrt t)^{4(K_1+400)}
           Z^{a[1+4\log(1+18/\sqrt a)]}.
\]
The logarithm is \(<4.83,5.97\) in the two rows, respectively. Absorb the residual polynomial into \(Z^{p-a(1+4l)}\) with \((p,l)=(9/20,4.83),(11/200,5.97)\). The binary exponents per power of the polynomial are at most 139 and 140. The script compares the resulting prefactors, including the small-\(t\) bound, with (5). These two rows bound the *missed dependent boards*; the sharper cutoff \(a\) was deduced from missing the relation box. It cannot be imposed on all cell-small boards.


## 4. Boards with one dependent gap packet

**Proved here.** Uniformly for \(Z\ge2\), the number of primitive positive nine-distinct boards with at least one gap packet of marked rank at most two is \(O_\varepsilon(Z^{1+\varepsilon})\). The rank-one subfamily is \(O_\varepsilon(Z^{1/6+\varepsilon})\). With six distinct classes the first family is exactly the dependent eighteen-mark sector, so the first bound applies to its entire pure gap contribution to (A). With repeated classes a word between two full-rank packets in the same block can evade this criterion. The width-$\ge2$ rank-two branch uses $N_m^3\max_{m'}N_{m'}$ from (4); rank one uses one factor $\max_{m'}N_{m'}$ to complete the strip. Both counts are purely asymptotic. The primorial evaluation gives $(\max N_m)^4\simeq Z^{6.1},Z^{3.0}$ at $\log Z=10^3,10^6$, respectively. Only the unit-word divisor argument and (9)–(10) avoid packing. These estimates apply independently of cell rank and the index-ten open set. [Packing evaluation](../../reviews/programme-b/REVIEW-PART4.md)

**Rank two, words of width at least two.** Work in the torsion-free source \(F_m(\mathbb Q)\) with squared norm \(q=3\widehat h_F\). Let \(P_1,P_2,P_3\) generate a lattice of rank two and let \(\lambda\) generate its primitive integer kernel. Write \(N=\|\lambda\|_\infty\), \(h=\max q(P_i)<\ell+.136\). The two pivots \(A,B\) opposite a largest coefficient generate a sublattice of index \(N\): the quotient has presentation with the remaining generator and single relation \(N\) times that generator. Thus the covolume of the generated lattice is at most \(h/N\) by Hadamard. Planar Hermite gives a shortest nonzero \(G\) with \(q(G)\le 2h/(\sqrt3N)\). At \(N=2\) a nontrivial coset in the overlattice contains \(A/2,\ B/2\) or \((A+B)/2\) modulo the pivots. In the last case both half-sums \((A\pm B)/2\) belong to the lattice and the shorter has squared norm at most \(h/2\) by the parallelogram identity. Consequently \(q(G)\le h/2\) at every \(N\ge2\).

Let \(H(G)=\max(|r|,|s|)\) for its reduced projective ratio \([r:s]=[A(G):B(G)]\). The ratio estimate \(\log H(G)\le q(G)+(\log6)/3\) gives \(H(G)<2\sqrt Z\). The positive cubefree core of \(|s^3-r^3|\) determines \(m\), since \((s^3-r^3)/m\) is a signed cube; the unique signed scale recovers the source point. The origin is excluded. Thus at most \(O(Z)\) classes can occur, irrespective of how many shortest points give the same class. The uniform fixed-gap-class bound following (4) gives \(O_\varepsilon(Z^{1+\varepsilon})\) boards. In the tail \(N\ge N_0\ge3\), the same proof gives \(O_\varepsilon(Z^{4/(\sqrt3 N_0)+\varepsilon})\), since there are \(O(H^2)\) rational ratios of height at most \(H\). [Refereed ratio-height comparison](../../reviews/gap-index/REVIEW-PART3.md)

**Rank two, unit words.** At \(N=1\) every coefficient has absolute value one. A singleton cannot vanish, and the two-slot words with entries \(\pm1\) are excluded for two distinct positive reads. Negation on the affine Fermat curve is \((x,y)\mapsto(-y,-x)\); the signed relation is therefore three distinct collinear integral points \((X_i,Y_i)\) on \(Y^3-X^3=g\), with \(|X_i|,|Y_i|\le Z\), taken in the raw gap units. This is the chord law with origin an inflection point. Write their line direction as a primitive integer pair \((r,s)\). A vertical or horizontal line cannot have three distinct real intersections, and \(r=s\) makes the restriction quadratic. Center the three points at their centroid, so the quadratic coefficient of the cubic in the line parameter vanishes. Hence \(s^2\sum Y_i=r^2\sum X_i\), and
\[
  \sum X_i=k s^2,\quad \sum Y_i=k r^2,\qquad
 3X_i=k s^2+r\tau_i,\quad 3Y_i=k r^2+s\tau_i,\quad \sum\tau_i=0.
\]
The integrality of \(k,\tau_i\) follows from \(\gcd(r,s)=1\). If \(k=0\) the line goes through the origin and homogeneity gives at most one real intersection for \(g\ne0\). Expand \((k r^2+s\tau)^3-(k s^2+r\tau)^3-27g\): the cubic coefficient is \(s^3-r^3\), and its linear coefficient is \(-3rs k^2(s^3-r^3)\). Viète then gives
\[
                 \tau_1^2+\tau_1\tau_2+\tau_2^2=3rs k^2 .
\]
In particular \(rs>0\). For a positive integer \(v\) the Eisenstein norm on the left has at most \(6\tau(v)\) ordered representations by unique factorization. For \(H=\max(|r|,|s|)\) we have \(H\le\sqrt{3Z}\) and \(0<|k|\le3Z/H^2\). The norm on the right is \(O(Z^2)\). With \(O(H)\) directions of each height, the signed integral strips number \(\ll_\varepsilon \sum_{H\le\sqrt{3Z}} H(Z/H^2)Z^\varepsilon\ll_\varepsilon Z^{1+\varepsilon}\) (adjust \(\varepsilon\)). Undo any of finitely many sign choices and permutations. Since this strip is now fixed *in integer units*, one specified perpendicular nonzero cube difference \(\Delta\) is fixed. Each factor \(d=y-x\) of \(\Delta\) determines at most one positive solution of \(3x^2+3dx+d^2=\Delta/d\). This gives \(O_\varepsilon(Z^\varepsilon)\) completions, with the final cube fixed by a rectangle. The certificate reconstructs a signed secant of \(F_7\) and checks the integral centroid and norm identities. [Two-slot exclusion and referee](../../reviews/programme-b/REVIEW-PART3.md) · [Exact secant example](part4_constants.py)

**Rank one, refinements of the Stage 0 count.** Write the three source points as \([a]G,[b]G,[c]G\) with primitive signed indices, distinct nonzero absolute values, \(N=\max(|a|,|b|,|c|)\ge3\). Stage 0 proves that every coprime triple of distinct absolute indices occurs on an isolated strip, even on \(F_7\), and that
\[
  H(G)<2z^{1/N^2},\qquad N\le N_Z=
   \left\lfloor\sqrt{(3\log Z+\log3)/\log(4/3)}\right\rfloor .
 \tag{6}
\]
It also proves that of all packets with absolute pattern \((1,2,3)\) or \((1,2,4)\), at most one can occur per axis: in both patterns the two largest positive reads are a point and its double. A common endpoint row would have to be of the same type with the same ratio, and would determine the same gap. The earlier mid-investigation exponent \(2/9\) follows for one packet by counting the \(O(Z^{2/9})\) ratios in (6), the \(O(N_Z^3)\) words, and \(Z^{o(1)}\) possibilities for one perpendicular reading. For **four** rank-one packets the independent Stage 0 referee checked \(O(Z^{1/8}N_Z+Z^{2/25}N_Z^4)\). The hypothesis of six distinct classes is needed only for the inference from joint gap rank \(\le8\) to at least four rank-one packets. [Stage 0 rank-one theorem](../../stage0/gap-index/PART3.md) · [Independent referee](../../reviews/gap-index/REVIEW-PART3.md)

**Strip degree (proved here).** For fixed nonzero signed indices \(a,b,c\), the map taking the projective ratio of \(G\) to the six projective roots of the strip formed by those multiples is a morphism \(\mathbb P^1\to\mathbb P^5\) of pullback degree
\[
 D(a,b,c)=a^2+b^2+c^2-\gcd(a,b)^2-\gcd(a,c)^2-\gcd(b,c)^2+\gcd(a,b,c)^2 . \tag{7}
\]
Indeed on the smooth geometrically fixed Fermat curve \(F_1\) the two affine coordinates have simple poles at the same three points at infinity. Those points are the fixed group of the cubic automorphism \(\sigma:(A,B)\mapsto(\omega A,\omega B)\), which fixes the chosen origin. The ratio \([A:B]\) is its degree-three quotient. The poles for the coordinates of \([a]G\) are the \(3a^2\) points of \(\ker((1-\sigma)[a])\), all simple in characteristic zero. The intersection for two or three indices has the same description with their gcd by Bézout's integer identity. Clear the union of the pole divisors in the six coordinates. At each pole some coordinate has full simple pole, and away from the poles no affine pair has both coordinates zero. The resulting linear system has no base points. Its pullback degree is the cardinality of that union. All six coordinates transform by the same \(\omega\), so the projective map descends to the quotient. Dividing the degree by three proves (7). The descended map is defined over \(\mathbb Q\): for the generic ratio \([v:1]\) compute its multiples from the rational point \((v,1)\) on \(F_{1-v^3}\); common scaling disappears projectively. This also handles negative signs, which permute and negate affine coordinates. Heights under a fixed basepoint-free morphism satisfy
\[
   H(G)^{D(a,b,c)}\ll_{a,b,c} H([\,\text{six strip roots}\,])\le z .     \tag{8}
\]
For example, the lower height inequality follows from homogeneous Bézout identities for the defining forms on both affine patches (or functoriality of Weil height on \(\mathbb P^1\)). Its word-dependent constant will be used only for finitely many small words. [Exact rational-function degree check](strip_degrees.gp) · [Related two-point projective height construction](../../general/theorem/THEOREM.md)

**Counts (proved here).** For \(N=3\), (7) gives \(D(1,2,3)=12\). There are \(O(Z^{1/6})\) possible generator ratios by (8), and finitely many words. For \(N\ge4\), (6) gives \(O(Z^{1/8})\) ratios and \(O(N_Z^3)\) words. A ratio fixes \(m,G\); the word specifies the strip up to rational scaling. In both cases the fourth perpendicular reading can be counted in (4), uniformly \(Z^{o(1)}\). This gives \(O_\varepsilon(Z^{1/6+\varepsilon})\) boards with at least one rank-one gap.

If at least four packets have rank one, the common-row exclusion leaves a choice with \(N\ge5\) or absolute pattern \((1,3,4),(2,3,4)\). There is also a perpendicular rank-one packet. The degrees at \(N=4\) are respectively \(16,24,24\) for \((1,2,4),(1,3,4),(2,3,4)\). Thus the chosen \(N=4\) packet allows \(O(Z^{1/12})\) ratios and constantly many words. For \(N\ge5\) use \(O(Z^{2/25})\) ratios and \(O(N_Z^3)\) words. The missing perpendicular read lies in the cyclic saturation of a known nontorsion rational read, with only \(O(N_Z)\) possibilities by its source height floor. Four-reading reconstruction gives
\[
 O(Z^{1/12}N_Z+Z^{2/25}N_Z^4)
     =O\bigl(Z^{1/12}\sqrt{1+\log Z}\bigr).                              \tag{9}
\]
The two-term bound records the cost of the large indices at finite heights. Formula (9) holds with repeated classes under its four-packet hypothesis. In the six-distinct-class case ranks add, each packet has rank at least one, and joint rank \(\le8\) forces four rank-one packets. Neither (8) nor (9) proves finiteness of any moving-height family. The 227 eight-cube near-grids used in Part III are outside the hypotheses of these counts.


**Two perpendicular rank-one packets (proved here).** In fact the stronger bound
\[
  \#\{\text{at least one row and one column packet of rank one},\ z\le Z\}
       \ \le\ 82\,944\,N_Z^{10}
       \ =\ O\big((1+\log Z)^5\big)                                    \tag{10}
\]
holds. It includes every case of (9). For each fixed pair of primitive signed packet words it gives a finite, effectively enumerable set at *all* heights.

To see this, fix a row packet with indices \(a,b,c\). Denote the two coordinates of \([a]G\) on \(F_1\) by \(A_a,B_a\), and similarly for the other indices. Choose a perpendicular column gap, naming its participating indices \(a,b\) in increasing column order. Its two known source readings have projective ratios
\[
 f(t)=A_a/A_b,\qquad g(t)=B_a/B_b,\qquad t=A(G)/B(G).
\]
Common scaling and the common cubic automorphism cancel in these ratios, so they descend to rational functions on \(\mathbb P^1_t\), independent of the twist; as in (7), their rational formulas can be computed on \(F_{1-t^3}\). Negating \(G\) interchanges and negates the two affine coordinates of *each* multiple, giving \(g(t)=f(1/t)\). The two maps have the same degree \(d>0\). Indeed their first coordinate functions on the elliptic cover have pole divisors of degrees \(3a^2,3b^2\); since \(|a|\ne|b|\), they cannot be proportional. Clearing the union of those divisors gives \(3d\le3(a^2+b^2)\), even if the pair of resulting sections has base points.

Let \(R_i\) be multiplication by signed \(i\) descended through the generator-ratio quotient. This rational map of \(\mathbb P^1\) has degree \(i^2\) by the commuting diagram with the degree-three quotient of the elliptic curve. It is the same map for every twist, since both the input and the output are ratios. If the perpendicular indices are \(i,j,k\), with its two known reads \(P_i,P_j\) on the first strip, then \([j]P_i=[i]P_j\). Hence its generator parameter on the **first** packet must satisfy
\[
              R_j(f(t))=R_i(g(t)).
\]
The two sides have degrees \(j^2d\) and \(i^2d\). Their absolute indices are different, so this is a nonidentity, with at most \((i^2+j^2)d\le4N_Z^4\) projective solutions (pull back the diagonal, or cross multiply coprime homogeneous pairs). Coincidence at a pole only enlarges the candidate set. Each rational \(t\) determines the first class, the actual generator and the entire first strip up to common scaling. For the fourth read \(S\) solve \([i]S=[k]P_i\) on its now known rational cubefree model. Since \(i\ne0\) and its rational group is torsion-free, there is at most one solution. Reconstruct as in §3. There are nine choices of perpendicular gap labels, at most 36 axis orderings and at most \((2N_Z)^6\) ordered signed words. This proves (10). For specified words, one can factor the single cross-difference polynomial over \(\mathbb Q\), solve the division equation at its rational roots and test the remaining cube. Uniform finiteness as the words vary remains open. The [symbolic check](strip_degrees.gp) tests the two degrees, the inverse-parameter identity and examples of the nonidentity. Stage 0 Part IV has independently worked through this degree argument. Its written strengthening bounds the primitive perpendicular index pair for each fixed primary pair via the equal-degree height comparison; with a fixed primary triple, the genus-ten completion fibre and Faltings then give finiteness even with the whole perpendicular word varying. It also gives separate finite-height searches and a Bézout height-loss certificate for the four low words. These Part IV results await formal independent review. [Stage 0, Part IV](../../stage0/gap-index/PART4.md)

## 5. All seven classes small

**Proved here, with prior and refereed inputs as marked.** The simultaneous failure of the fourteen class/depth tests on the seven *individual* systems is exactly
\[
 \begin{split}
 &D=d s^6,\quad 0<|d|<z^{\delta_c},\quad F<\delta_c\ell,\\
 &g_{ab}=m_{ab}n_{ab}^3,\quad 1\le m_{ab}<z^\alpha,\quad
      U_{ab}<z^\alpha,\quad W_{ab}<z^{3\alpha}\qquad
       (ab=12,23,13\text{ on each axis}),\\
 &m_{12}n_{12}^3+m_{23}n_{23}^3=m_{13}n_{13}^3\qquad\text{on each axis}.       \tag{11}
 \end{split}
\]
Here \(d,m\) are reduced classes, \(s,n\) are positive integers in raw primitive units, and \(D\) is computed from the *same* board by the formula in §1. To specify that board arithmetically, let \(R=(0,g^r_{12},g^r_{13})\), \(C=(0,g^c_{12},g^c_{13})\). There must be a positive common offset \(w\) for which all nine \(w+R_i+C_j\) are pairwise distinct cubes \(c_{ij}^3\); impose their common root gcd one and compute \(D,F,U,W\) from these roots. Conversely these equations and inequalities reconstruct exactly the sorted boards under discussion. For seven-small boards lying in (C) impose also the rank and word exclusions of §1, including the applicable cell sector exclusions at deficient cell rank. In a repeated class a small common depth across all readings follows from small packet depths; the converse can fail. The two diagonal Fermat cubics alone impose no such compatibility. Even \(X^3+Y^3=9T^3\) has infinitely many primitive positive projective solutions, as shown by a nontorsion point in Part III.

For \(C_g=\operatorname{lcm}_j\gcd(x_j,y_j)\), the identity \(n\le2C_g U_g\) and the earlier Lean inequality \(z^4<g^3\) give \(C_g>z^{4/9-4\alpha/3}/2\) on all six gaps. On each of the four gaps incident with \(z\), \(g>z^2\) gives \(C_g>z^{2/3-4\alpha/3}/2\). These specify content forced on the individual pairs despite small common packet depths. [Part III, §§2–3](PART3.md) · [Referee and provenance of the earlier Lean theorem](../../reviews/programme-b/REVIEW-PART3.md)

**Moving cutoffs (proved here).** If \(|d|\le Y_c,\ m_g\le Y_g\) on every gap, one has the one-gap bound \(Y_gZ^{o(1)}\) in sorted order, with the explicit but purely asymptotic packing costs (3) and (4). A smaller finite-height estimate for the *intersection* is
\[
 \#\{\text{all six }m_g\le Y_g,\ z\le Z\}
 \ \le\ 216\sum_{\substack{3\le m\le Y_g\\m\ {\rm cubefree}}} N_m(t)^4 .
 \tag{12}
\]
Choose a packet maximizing (4) among the six classes on the actual board. Its three source readings specify the perpendicular class for the fourth reading, which on these boards has capacity \(\le N_m(t)\). This proves (12) with the six choices and 36 orderings. At fixed \(0<\alpha\le1,\ Y_g=Z^\alpha\), this gives the more precise endpoint
\[
 \#(11)\le 2^{8+h_0K_0} Z^\alpha+
     216 C_\alpha^8 Z^\alpha(1+\alpha\log Z)^{\lceil C_\alpha^8\rceil-1},
 \qquad C_\alpha=1+8\sqrt{2/\alpha}.                                    \tag{13}
\]
Use the constants of (5) with primary cutoff \(\alpha/2\) and target \(\sigma=\alpha\) for boards with any gap below \(Z^{\alpha/2}\) (equality can be included). On the rest, each \(N_m^4\le C_\alpha^{8+8\omega(m)}\). For any integer \(k\ge2\), \(k^{\omega(m)}\le\tau_k(m)\) and \(\sum_{m\le Y}\tau_k(m)\le Y(1+\log Y)^{k-1}\), by summing \(k-1\) of the factors harmonically. This proves (13). Thus (11) has exponent at most \(\alpha\) up to an explicit polylogarithmic factor. The enormous constants in (13) give an asymptotic improvement; (3) documents why an unrestricted all-board bound can be numerically stronger. If \(Y_g=Z^{o(1)}\), the count is \(Z^{o(1)}\). Small depths alone have yielded no further power saving.

**Fixed-class bounds, independently refereed conditional on the earlier attack’s coset exclusions (Prior).** Write \(R_d=\operatorname{rank}E_d(\mathbb Q)\), \(R_i=\operatorname{rank}F_{m_i}(\mathbb Q)\) for any two gaps on one axis. For every fixed tuple the following bounds may be minimized, including over the choice of pair:
\[
 2^{114\,3^{45}(1+3R_d)},\qquad
 2^{A(1+3R_1+3R_2)},\qquad A=74\,6^{125}.                              \tag{14}
\]
The first is (M2), an independently refereed numerical Rémond deduction using the same owner's earlier fixed-sextic coset exclusion and the four-cell inverse. For the second, the earlier Theorem 3.5 gives an absolute \(C^{1+R_1+R_2}\) using Gao–Ge–Kühne's uniform Mordell–Lang theorem and its own independently refereed all-slope coset exclusion. It includes equal-class pairs. The following supplies a numerical replacement using the very same geometric exclusion. [Prior two-gap and fixed-sextic theorems with referee qualifications](../../reviews/prior-cubes-vectors/DIGEST.md) · [Numerical (M2) and its review](../../reviews/general-theorem/REVIEW-EXTENSIONS.md) · [Gao–Ge–Kühne](https://arxiv.org/abs/2105.15085)

On \(F_{m_1}^3\times F_{m_2}^3\) the prior two-gap fourfold is defined on its affine nonzero chart by equality of the three ratios \(y(p'_i)/x(p_i)\). Its six points determine one labelled projective grid at most. Each pairwise equality is a section of degree one in the four plane cubic factors from the corresponding two rows, degree zero on the two other factors. Over \(\overline{\mathbb Q}\) identify each plane cubic with \(E:y^2=x^3+1\), taking its chosen flex to \(O\). Then its hyperplane bundle is \(3(O)\). Put \(M=\boxtimes_{i=1}^6\mathcal O_E(O)\) on \(E^6\). Multiplying by the two missing linear factors, chosen nonzero at the generic points in the chart, gives sections of \(3M\). On that chart the first equality cuts a divisor, and the independent third pair of coordinates makes the second a genuine cut there. Successive intersections, retaining only proper components meeting the chart, therefore give total degree
\[
       \deg_M W\le (3M)^2 M^4=9\cdot6!=6480,\qquad
       \deg_{16M}W\le16^4\cdot6480<2^{29}.
\]
This Bézout upper bound allows boundary components and possible multiplicities. At each cut, any divisor component supported on the boundary can be discarded *before* intersecting further; the numerical class and nef intersection give the same upper bound for the components retained. The polarized ambient is defined over \(\mathbb Q\). The product theta structure of (M1) gives \(h_\theta(E^6)\le6\cdot268<2^{11}\). The explicit Rémond formula (9c), with ambient dimension six, subvariety dimension four, yields a base \(2^{34}2^{11}2^{29}=2^{74}\) raised to \(6^{5(4+1)^2}\). The subgroup consists of three copies of each transported rational group, of rank \(3R_1+3R_2\). The admissible distinct positive tuples avoid all positive-dimensional geometric cosets contained in \(W\) by the prior exclusion. This gives (14), summing component degrees before taking their power if needed. No effective bound on the height of the points is part of (9c). [Rémond's formula and field of definition, (9c)](../../general/theorem/THEOREM.md#32-counting-a-class-at-every-base-height) · [Theta height specialization](../../general/theorem/INSTANCES.md#5-height-free-counts-for-a-prescribed-class)

In particular, at all heights, summing just the first bound of (14) over \(|d|\le Y_c\) gives \(2Y_c\,2^{114\,3^{45}(49+24\log Y_c)}\) using \(R_d\le16+8\log|d|\). Summing the second over the classes of a **specified** pair of gaps on one axis with \(m_1,m_2\le Y_g\) gives
\[
   2^{13A}Y_g^2(1+\log Y_g)^{2(k-1)},\qquad k=2^{6A},
   \quad\text{hence }O_\varepsilon(Y_g^{2+\varepsilon}).
 \tag{15}
\]
Use \(R_i\le2+2\omega(m_i)\) and the divisor sum from (13). A fixed ordered layout and choice of gaps suffice for a fixed tuple; one may multiply (14)–(15) by 36 to allow a separate relabelling of a sorted chamber. With a height cutoff the smaller of these all-height estimates, (12), (C2) and the all-board rectangle estimate applies. One never needs to multiply seven independent point counts.

**Open.** Fixed classes, or a fixed absolute menu of two gap classes on one axis, give finite cardinality. A moving cutoff supplies sparsity, with (13) for all seven small and (5) plus the cell contribution for (C). No terminal height, finiteness with growing classes, or lower bound for either family follows. The genus-one equations in isolation allow infinitely many scale triples, and height-free Mordell–Lang counts do not locate their points. A concrete next step is to factor the perpendicular equalities in (10), remove nonphysical roots on the finite charts, and seek an index-uniform obstruction to the remaining real positive solutions. This would address rank-one packets; it would still leave full-rank boards and the other deficient strata.

## Evidence and reproduction

**Refereed elsewhere.** The cell sector and lattice results are Parts I–II, (C2)–(C3) have the instances referee, and Part III and Stage 0 Parts I–III have the reviews linked above. **Prior** denotes the earlier attack's results, including the fixed-class geometric exclusions and its Lean bound on a gap. **Proved here** denotes written arguments for the joint trichotomy, the improved ratios and counts and the numerical specialization of the two-gap Mordell–Lang estimate. The Part IV referee checked these arguments and constants. Both fixed-class bounds (14) and their sums retain the corresponding Prior coset exclusion as a hypothesis. [Part IV review](../../reviews/programme-b/REVIEW-PART4.md) The exact scripts check the arithmetic and polynomial examples. They do not certify the geometry or the complete proofs in Lean. Published inputs and the preceding specialization literature are recorded at their points of use. [Literature audit](../../literature/novelty-audit/REPORT.md)

**Computed with certificate.** From this folder, run the following separately. The Python output can be compared byte-for-byte with [the saved constants](part4_constants.out). The GP checks use rational-function arithmetic in characteristic zero.

```sh
nice -n 19 python3 -B part4_constants.py
nice -n 19 gp -q strip_degrees.gp
```
