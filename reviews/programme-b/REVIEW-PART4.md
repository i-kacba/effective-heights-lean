# Referee report: Programme B, Part IV (twenty-seven marks on a primitive cube grid)

Reviewed, as committed in `a62975d` (SHA-256 prefixes): [`barrier/programme-b/PART4.md`](../../barrier/programme-b/PART4.md) `f5fcf27b4788`, `part4_constants.py` `af6753a17277` with its `.out`, `strip_degrees.gp` `a9b5c6360832`, and the repaired `PART3.md` `6659c410578f`.

Background read:

- `general/theorem/INSTANCES.md` §§1–2 and §5, and `THEOREM.md` (9c), with the reports `REVIEW-INSTANCES.md` and `REVIEW-EXTENSIONS.md`;
- `stage0/gap-index/PART3.md` and its referee report;
- the untracked, unrefereed `stage0/gap-index/PART4.md` in progress;
- the Part I–III referee reports in this folder.

## Verdict

**No clear mathematical defect found.** Each part checks:

- **The trichotomy (§§1–3)** is correct, and so are the character decomposition and the reduction of a cell–gap character collision to the two rational models \(d=m^2\) and \(d=-27m^2\). Every locus in the union is proper. Every box and absolute constant reproduces independently.
- **§4.** The one-packet counts, the strip-degree formula, and the two-perpendicular-packets bound \(82\,944N_Z^{10}\) via Lattès maps are correct. I verified the degree formula with an independent chord–tangent implementation on the Fermat cubic: 57 signed words, including cases with \(\gcd>1\).
- **§5.** The seven-small counts are correct. The height-free bound for fixed classes has two parts: (M2) is refereed, and the new two-gap Rémond constant is correct, conditional on the earlier attack's coset exclusion.
- **Part III repairs.** All four are made.

One wording repair is needed (b1). The \(O_\varepsilon(Z^{1+\varepsilon})\) and \(O_\varepsilon(Z^{1/6+\varepsilon})\) bounds of §4 also rest on the fixed-class packing envelope, so they are as purely asymptotic as the trichotomy. Neither PART4 nor the README says so. The packing-free results are (9), (10) and the unit-word branch.

| Claim | Verdict | Evidence after this review |
|---|---|---|
| Part III repairs (asymptotic count with envelope; what is open; labels; thresholds 7.1325, 7.577) | Made | Read against `REVIEW-PART3.md` |
| §1 characters: cells one sextic character, gaps the characters of \(m^2\); direct sum for distinct characters | Correct | Refereed; Stage 0 character calculation (refereed) |
| §2 collision \(d/m^2\in K^{\times6}\Rightarrow d\equiv m^2\) or \(-27m^2\) (mod \(\mathbb Q^{\times6}\)); two rational models \(E^+_m\), \(E^-_m\) | Correct | Refereed (\(\bar\beta/\beta\in\mu_6\), adjusted by \(\mu_3\) to \(\pm1\)) |
| §2 constants: gap class \(9/\alpha\), mixed \(56/\alpha\) (and \(51/\alpha\) on \(E^+\)), mixed depth \(12/\alpha\), \(q\ge(1+u)/11\) | Correct | Refereed; maxima \(8.867\), \(55.64\), \(50.25\), \(11.02\); smallest margin \(0.008\) |
| §1–2 union \(\mathcal A\), properness, disjointness of (A) and (B), cover (2) of (C) | Correct | Refereed; generic independence of the 27 sections from Stage 0 (refereed) |
| §3 (4) \(N_m(t)\), source rank \(R(m)\le2+2\omega(m)\) | Correct | Refereed (\(1-\omega\) descent over \(\mathbb Q(\omega)\), torsion contributes one dimension) |
| §3 (5) effective summation; boxes and constants for \(\eta=1/10,1/100\) and the literal cutoff rows | Correct | Exact independent recomputation: all 12 box rows, \(k_0,J,h_0\) in all four rows, \(2^{716}\), \(2^{780}\), the literal-row exponents |
| Inherits the asymptotic packing estimate, and says so | Yes for the trichotomy; **not stated for §4(a)**, see (b1) | — |
| §4(a) rank two, width \(\ge2\): \(q(G)\le h/2\), \(H(G)<2\sqrt Z\), \(O_\varepsilon(Z^{1+\varepsilon})\); tail \(Z^{4/(\sqrt3N_0)+\varepsilon}\) | Correct; asymptotic through (4) | Refereed |
| §4(a) unit words: collinear signed points, centroid, Vieta \(\tau_1^2+\tau_1\tau_2+\tau_2^2=3rsk^2\), \(O_\varepsilon(Z^{1+\varepsilon})\) | Correct | Refereed; identities re-derived; class-7 secant recomputed |
| §4 strip degree (7) and \(D=12,16,24,24\); rank one \(O_\varepsilon(Z^{1/6+\varepsilon})\) | Correct; the count is asymptotic through (4) | Refereed; independent symbolic check |
| §4 (9) four rank-one packets \(O(Z^{1/12}N_Z+Z^{2/25}N_Z^4)\) | Correct, packing-free | Refereed |
| §4 (10) one row and one column rank-one packet: \(\le82\,944N_Z^{10}\); finite and enumerable for fixed words | Correct, packing-free | Refereed; degrees, twist independence and nonidentity checked in 288 cases |
| §5 (11)–(13) seven-small counts | Correct; the log power is \(\approx3.3\cdot10^{12}\) at \(\alpha=1/10\) | Refereed |
| §5 (14) first bound (M2) | Correct | Refereed earlier (`REVIEW-EXTENSIONS`), conditional on the Prior fixed-sextic coset exclusion |
| §5 (14) second bound \(2^{74\cdot6^{125}(1+3R_1+3R_2)}\), and (15) | Correct | Refereed here: degree \(6480\), theta height, Rémond (9c). Conditional on the Prior two-gap coset exclusion (Theorem 3.5's Proposition 3.4) |
| Consistency with Stage 0 Parts III and IV | Consistent | Same \(N_Z\), same degree formula, same \(82\,944N_Z^{10}\); no conflict with the reported search to \(10^{80}\) |

## 1. Part III repairs (question 1)

All four are made (`git diff a42bd32 a62975d -- barrier/programme-b/PART3.md`):

- **The intro.** It now says the count is purely asymptotic, quotes the envelope (\(e\approx5.2\) at \(\log Z=10^6\)), and says the rectangle bound is stronger there. It also says no finiteness or terminal height follows in moving classes, and that finiteness needs a fixed cutoff and the earlier Theorem 3.5.
- **§4.** It evaluates the envelope again, with the heuristic scale marked as heuristic.
- **Labels.** "Prior" was replaced by "Refereed in this attack" / "Stage 0, refereed in this attack" for the gap-index inputs. The Lean inequality is named (`WholeSquarePrimitiveFiniteness.fourth_lt_cube`, earlier attack).
- **Thresholds.** The crossover sentences now say that row (a) dominates from \(u=4.63\) (resp. \(5.99\)), and that \(7.1325\) and \(7.5771\) are where the linear bounds reach the floors.

## 2. Sections 1–3: the trichotomy (question 2)

**Characters.**

- After untwisting, the nine cells lie in the eigenspace of the sextic character of \(d\), the twist of \(y^2=x^3+16\) by \(d\). The readings of a gap of class \(m\) lie in that of \(m^2\), the twist \(E^+_m\).
- Distinct characters give independent \(K\)-eigenspaces.
- \(\mathbb Q^\times/\mathbb Q^{\times3}\to K^\times/K^{\times3}\) is injective by the norm, so \(\chi_m\ne\chi_m^{-1}\).
- Two gap classes cannot both collide with \(d\): equal sixth-power classes of \(m^2,m'^2\) force \(m=m'\). So a collision involves exactly one merged gap block.

**The collision.** Suppose \(d/m^2=\beta^6\) with \(\beta\in K^\times\).

- \(\beta^6\in\mathbb Q\) gives \(\bar\beta/\beta\in\mu_6\).
- Multiplying \(\beta\) by a sixth root of unity changes this quotient by \(\mu_3\), so it can be made \(\pm1\). Hence \(\beta\in\mathbb Q\) or \(\beta\in\mathbb Q\sqrt{-3}\), i.e. \(d\equiv m^2\) or \(-27m^2\) modulo \(\mathbb Q^{\times6}\).
- The models are then \(E_d=E^+_m\) or \(E_d\cong E^-_m:y^2=x^3-432m^2\), the Fermat source model.

**When mixed words are needed.** They are needed exactly when the cell and gap lists are each independent but jointly dependent. That forces a collision, and then every nonzero basis word of the merged block has support on both kinds.

On a common rational model, conjugation splits a \(\mathbb Z[\omega]\)-relation into integral ones modulo torsion. So the real integral Hermite constants apply, as stated.

**Mixed constants.**

- **On \(E^+_m\).** The floor is \(\max(0.2965,u/9-0.496)\) (Part III certificate) and the numerator \(2\ell+0.635\). The maximum of \((2u+0.635)/\text{floor}\) is \(50.25<51\).
- **On \(E^-_m\).** The cells are points of \(E^-_m(\mathbb Q)\cong F_m(\mathbb Q)\). So the Stage 0 floor \(\hat h_F\ge\max(\log\frac43,\log\frac m{12})/9\) and the Part III floor \(0.1489\) both apply to every point, with maximum \(55.64<56\).
- **Mixed depth test.** \(2+(0.708+0.635)/0.1489=11.02<12\).
- **Improved gap class test.** The Stage 0 image floor \((u-\log12)/3\) gives \(8.867<9\), at the corner \(u_*=\log12+3(0.4467)\).

**The union, properness, and (C) \(\subset\) (2).**

- **Rows and ranks.**
  - The cell row is (C3) of INSTANCES, refereed.
  - The gap row is a merged block of at most 12 marks; by Fermat at exponent 3, three gaps on one axis cannot share a class. Its rank is at most 11.
  - The mixed row has at most 21 marks, with rank at most 20.
  - For \(k>8\), \(\Gamma_k=k^k\) is Minkowski's \(\gamma_k\le k\).
- **(C) lies in (2).** Outside \(\mathcal A\), a deficient cell system has \(|d|<z^{\delta_c}\), since otherwise the \(339/\delta_c\) test supplies a cell word. A deficient gap block has \(m<z^\alpha\), by the \(9/\alpha\) test. A collision block with both lists independent has \(m<z^\alpha\), by the \(56/\alpha\) test. The depth tests have smaller constants (\(21,2.1,12\)), so a board outside the boxes fails them as well.
- **Properness.** The 27 sections are generically independent over \(K\). This is the refereed Stage 0 result: the 27-mark index computation, and a joint Kummer cover with Albanese \(E^{50}\) and disjoint character sets. Isogenies, flex translations and the CM units introduced by the choice of radicals preserve generic independence. So every \([6]\)-word is generically nonzero on every sheet, and its locus and finite image are proper.
- **Disjointness of (A) and (B).** It is immediate.

**Boxes and constants, recomputed independently** (`part4_check_constants.py`):

- **Cell class rule.** It gives \(j=12\), so \(\delta_c=1/4096\), for \(\eta=1/10\); and \(j=16\) for \(1/100\). The (C2) exponents \(0.0631\) and \(0.0046\) are below \((129+12j)/2^j\).
- **Coefficient boxes.** \(C_c\), \(C_g\), \(C_{\rm mix}\) and the one-packet boxes \(13/207\), \(42/2078\), \(9/103\), \(30/1039\) all agree. So do all twelve rows of box values in `part4_constants.out`, from my own exact integer square roots.
- **Summation (5).** \(k_0,J,h_0\) are \((6,792,403)\), \((7,7284,3650)\), \((5,420,216)\), \((7,3684,1850)\) in the four rows.
- **Cell prefactors.** \(2^{716}\) and \(2^{780}\), by INSTANCES' formula.
- **Literal rows.**
  - \(\log(1+18/\sqrt a)=4.8183<4.83\) and \(5.9641<5.97\).
  - The residual exponents are \(0.0131>0\) and \(0.0015>0\).
  - The rank slope is \(0.942<1\).
- **Replay.** `part4_constants.py` replays byte-identically.
- **The derivation of (5).**
  - Separating primes at \(2^J\) gives \(\omega\le2^{J-1}+u/(J\log2)\).
  - \(u\log(1+8\sqrt{t/u})\) increases in \(u\).
  - The three primary factors contribute \(Z^{6\alpha k_0/J}\) and the perpendicular factor \(Z^{18/J}\), using \(\log_2(1+8/\sqrt3)<3\).
  - The supremum bound \((1+c\sqrt{K/(2b)})^K\) is correct.

**Inputs.**

- **Refereed:** (C2)/(C3) of INSTANCES; (M2) with its stated Prior input; Part III; Stage 0 Parts I–III; the Part I–II lattice and cell results.
- **Prior:** the floor \(0.074\), used by the cell tests.
- **New here:** the mixed-block construction and constants, the joint trichotomy, the effective summation (5) and the literal-row argument. All are refereed by this report.

**Asymptotic nature.** PART4 says plainly, in the intro and after (3), that the one-small-gap packing estimate is purely asymptotic and numerically weaker than the all-board count at the evaluated heights. The absolute constants make this concrete. At \(\eta=1/10\) the prefactor is \(2^{9+403(8+2^{794})}\approx2^{2^{802.7}}\), so the bound for (C) beats even the trivial labelled count \(Z^9\) only for \(\log Z\gtrsim10^{241}\). These constants settle effectivity, not any finite range.

## 3. Section 4 (question 3)

**(a) One dependent packet.**

- **Width \(N\ge2\).**
  - The pivots opposite the largest coefficient generate a sublattice of index \(N\), so the covolume is at most \(h/N\) and \(q(G)\le2h/(\sqrt3N)\).
  - At \(N=2\), the half-sum argument gives \(q(G)\le h/2\).
  - The refereed Stage 0 ratio estimate then gives \(\log H(G)\le(\ell+0.136)/2+\frac13\log6\), i.e. \(H(G)<1.945\sqrt z\).
  - The ratio determines \(m\) and \(G\). There are \(O(Z)\) classes, each with \(N_m^3\max N_{m'}\) boards.
  - Correct. The last factor is the packing envelope (4), see (b1).
- **Unit words.**
  - Negation on the flex-origin model is \((A,B)\mapsto(-B,-A)\); I checked it by the line through the origin.
  - The relation is collinearity in raw integer units. Scaling by \(n\) is a projective linear map fixing the origin.
  - Vertical, horizontal and slope-one lines are excluded. \(\gcd(r,s)=1\) makes \(k\) and \(\tau_i\) integral, and \(k=0\) is excluded.
  - Vieta gives \(\tau_1^2+\tau_1\tau_2+\tau_2^2=3rsk^2\). The linear coefficient is \(-3rsk^2(s^3-r^3)\), which I expanded by hand, so \(rs>0\).
  - \(|\sum X_i|\le3Z\) gives \(H\le\sqrt{3Z}\) and \(|k|\le3Z/H^2\).
  - The count \(\sum_HH\cdot(Z/H^2)\cdot Z^\varepsilon\) is \(O_\varepsilon(Z^{1+\varepsilon})\).
  - Completions are divisors of a fixed cube difference.
  - Correct, and this branch uses only divisor bounds. The class-7 secant \(P+[2]P+[-3]P=O\) is collinear in my recomputation.
- **Strip degree (7).**
  - The poles of the coordinates of \([a]G\) are \(\ker((1-\sigma)[a])\), of order \(3a^2\). The intersections are the kernels for the gcds (Bézout), so inclusion–exclusion gives the union.
  - There are no base points, because \(A=B=0\) is impossible on the curve.
  - Descent through the degree-3 ratio quotient divides by 3.
  - The brief's version with "\(+1\)" is the primitive case \(\gcd(a,b,c)=1\).
  - My script computes the multiples by the chord–tangent law on \(B^3-A^3=1-t^3\) itself, without PARI's Weierstrass model. The degrees agree with (7) on all 57 signed primitive words with maximal index \(\le6\): \(D(1,2,3)=12\), \(D(1,2,4)=16\), \(D(1,3,4)=D(2,3,4)=24\), \(D(2,4,5)=40\), \(D(3,4,6)=48\).
  - With \(H(G)^D\ll H(\text{strip})\le z\) and finitely many low words, this gives the rank-one \(O(Z^{1/6})\) ratios. The rank-one count needs one perpendicular reading through (4), so it is asymptotic as well.
- **(9).**
  - At most one packet of type \((1,2,3)\) or \((1,2,4)\) occurs per axis. This is the refereed Stage 0 shared-row argument; it covers both types because both have \(G,[2]G\) on top.
  - So four rank-one packets contain one with \(D=24\) or \(N\ge5\), plus a perpendicular rank-one packet.
  - The last read lies in a cyclic saturation: \(O(N_Z)\) choices, no packing.
  - \(2/25<1/12\). Correct.

**(b) One row and one column packet of rank one, bound (10).**

- **Degrees differ in every case.** The column packet's two known reads have \(|i|\ne|j|\): equal absolute indices would make the reads equal or opposite, and the two-slot words \((1,\pm1)\) are excluded (Part III §5, refereed). Likewise \(|a|\ne|b|\) on the row packet, so \(f=A_a/A_b\) is nonconstant. Its degree is \(d\le a^2+b^2\), and \(g(t)=f(1/t)\).
- **Composition.** The two sides \(R_j\circ f\) and \(R_i\circ g\) have degrees \(j^2d\ne i^2d\), so they are not identical. There are at most \((i^2+j^2)d\le4N_Z^4\) solutions.
  - Checked in 288 cases: \(1\le|a|,|b|\le4\); \(1\le|i|,|j|\le3\); both sign patterns.
- **The maps are twist-independent.**
  - All twists \(F_m\) are isomorphic over \(\bar{\mathbb Q}\) by scaling \((A,B)\mapsto(\kappa A,\kappa B)\), which preserves the flex origin, the group law and ratios.
  - \([s]\) commutes with \(\sigma\), so \(R_s\) is a fixed rational function over \(\mathbb Q\) of degree \(s^2\). Checked for \(s\le6\).
  - Concretely, \(R_s(2/3)\) agrees with PARI's group law on the twists of class \(19/27\) and \(19\), for \(s=2,\dots,5\).
  - Negation gives \(R_{-s}=1/R_s\).
- **The word count.** It is \(9\) gap-label pairs \(\times\ 36\) orderings \(\times\ (2N_Z)^6\) signed words \(\times\ 4N_Z^4\) roots, which is \(82\,944N_Z^{10}\). Both packets' indices are \(\le N_Z\) by the refereed Stage 0 bound (3).
- **Uniqueness of the last read.** "The last read is unique by torsion-free division" is justified:
  - \(F_{m'}(\mathbb Q)\) is torsion-free for every cubefree \(m'\ge3\). This is Stage 0 (2), refereed; directly, 2-torsion needs \(m=2\) and 3-torsion needs \(m=1\).
  - So \([i]S=[k]P'_1\) with \(i\ne0\) has at most one rational solution. Physical gaps have \(m'\ge3\).
  - The rest is the refereed four-reading reconstruction.

**(c) Fixed words.** For a fixed pair of signed words the cross-difference polynomial is fixed, independent of \(Z\). Its rational roots are computable by factoring over \(\mathbb Q\). Each root gives at most one board through unique division and the rectangle. So the candidates form a finite set computable at all heights, as claimed. As PART4 says, nothing bounds the words uniformly.

## 4. Section 5 (question 4)

- **(12).** Take the board's class that maximizes \(N_m\); the perpendicular class is among the board's own six. Correct.
- **(13).** Boards with a gap \(<Z^{\alpha/2}\) are counted by (5). On the rest, \(N_m^4\le C_\alpha^{8+8\omega(m)}\) and \(\sum_{m\le Y}\tau_k(m)\le Y(1+\log Y)^{k-1}\). So the count is \(2^{8+h_0K_0}Z^\alpha+216C_\alpha^8Z^\alpha(1+\alpha\log Z)^{\lceil C_\alpha^8\rceil-1}\). It is correct and explicit, but both parts are astronomically large: \(C_\alpha^8\approx3.3\cdot10^{12}\) at \(\alpha=1/10\), and \(2.9\cdot10^{16}\) at \(1/100\).
- **Height-free bound for fixed classes, first form.** \(2^{114\cdot3^{45}(1+3R_d)}\) is (M2) of INSTANCES. `REVIEW-EXTENSIONS.md` refereed it as a correct deduction conditional on the earlier attack's fixed-sextic coset exclusion (Prior).
- **Second form, new here.** It is Rémond's explicit bound (9c) (THEOREM.md, refereed) applied to the earlier two-gap fourfold \(W\subset E^6\). I checked each input:
  - \(W\) lies in two divisors of class \(3M\). Each comes from a ratio equality, bilinear in four plane-cubic factors, multiplied by the two missing linear forms; the second cut is proper because it involves the third pair.
  - Hence \(\deg_MW\le(3M)^2M^4=9\cdot6!=6480\) and \(\deg_{16M}W<2^{29}\).
  - \(h_\theta(E^6)\le6\cdot268<2^{11}\) by (M1), refereed.
  - The base is \(2^{34+11+29}=2^{74}\), with exponent \(6^{5(4+1)^2}=6^{125}\) and rank \(3R_1+3R_2\).
  - Admissibility (no positive-dimensional coset through a physical tuple) is the earlier Theorem 3.5's Proposition 3.4 (**Prior**).
  - (15) follows from \(R_i\le2+2\omega(m_i)\) and the divisor sum.

  Level: refereed here, conditional on that Prior coset exclusion. The constant is enormous but explicit.

## 5. Consistency with Stage 0 (question 5)

- **Stage 0 Part III (refereed).** PART4 uses its ratio estimate (1), floor (2), index bound (3), (4) \(H(G)<2z^{1/N^2}\), \(N_Z\), and the shared-row exclusion exactly as stated there. The improvement from Stage 0's \(Z^{1/8}\) to \(Z^{1/12}\) in (9) comes from \(D=24\) for the admissible \(N=4\) words, and is consistent.
- **Stage 0 Part IV (in progress, unrefereed, not reviewed here).**
  - It reports the same degree formula and the same \(82\,944N_Z^{10}\) bound, and it says it confirms both arguments. Its \(N_Z=\max\{n:4^{n^2}\le3^{n^2+1}Z^3\}\) equals Part III's floor formula for \(Z=10^1,\dots,10^{299}\) (checked).
  - Its reported exact search has no survivor up to \(10^{80}\) for at least four rank-one packets, and none up to \(10^{27}\) for one perpendicular pair. That is compatible with PART4, which proves only upper bounds and claims no search result. At \(Z=10^{80}\), \(N_Z=43\) and (10) gives \(\le1.8\cdot10^{21}\).
  - Stage 0 Part IV also states, consistently with (b1) below, that Programme B's \(O_\varepsilon(Z^{1+\varepsilon})\) rank-two branch uses the packing envelope.

## 6. Findings

**(a) Clear defects.** None.

**(b) Wording repairs.**

1. **§4 intro, PART4 intro, README row.** \(O_\varepsilon(Z^{1+\varepsilon})\) for one dependent packet in its width \(\ge2\) branch, and \(O_\varepsilon(Z^{1/6+\varepsilon})\) at rank one, both use the fixed-class packing envelope (4). The width branch uses \(N_m^3\max N_{m'}\); the rank-one count uses one factor \(\max N_{m'}\). Each factor is only "\(Z^{o(1)}\)" asymptotically. Exact evaluation of (4) over primorials gives \((\max N)^4=Z^{17.9},\ Z^{9.2},\ Z^{6.1},\ Z^{3.0}\) at \(\log Z=10,10^2,10^3,10^6\). So these two counts are as purely asymptotic as the trichotomy, and at every evaluated height weaker than the all-board \(O(Z^{4/3+\varepsilon})\).
   - The packing-free results are the unit-word branch (divisor bounds only), (9) and (10).
   - PART4 states the caveat only for the trichotomy; it should state it here too. Stage 0 Part IV already says so.
2. **README row, fixed classes.** "For fixed classes an explicit bound independent of the height" should name its level. It is (M2), refereed, plus the new two-gap Rémond constant, refereed here. Both are conditional on the earlier attack's coset exclusions (Prior).

**(c) Weak concerns.**

1. **Numerical content.** The absolute constants of §3 and (13) are effective but astronomically large. The \(\eta=1/10\) prefactor is \(2^{2^{802.7}}\), beating the trivial count only for \(\log Z\gtrsim10^{241}\); the log power in (13) is \(\sim3.3\cdot10^{12}\). PART4 says "enormous prefactors limit their numerical use"; the figures above make that concrete. The numerically meaningful results of Part IV are (9) and (10): for example \(82\,944N_Z^{10}\le1.8\cdot10^{21}\) at \(Z=10^{80}\).
2. **Generic independence of the 27 sections.** It is cited as "Stage 0 differential-character calculation". The refereed Stage 0 material gives it through the 27-mark index computation and the \(E^{50}\) Albanese of the joint cover. A sentence naming that exact statement would help readers.
3. **The cell tests** still use the Prior floor \(0.074\), as PART4 says.

**(d) Optional remarks.**

1. The width-two case is tight for a pure minimum argument: Stage 0 Part IV's example \((1,0),(1,1),(1,-1)\) has word \((2,-1,-1)\), \(h=2\), \(\mu=1\).
2. In (10) one could add that the bound is independent of the classes and of the cell rank. Stage 0 Part IV states this.

## Paste-ready README row

> | II | Programme B, fourth report: twenty-seven marks on one grid (nine cell marks and eighteen gap marks). For every `η > 0` an explicit finite union of proper relation loci (cell words, gap words within equal cube classes, and mixed cell–gap words, needed exactly when the cell class collides with a gap class, i.e. `d ≡ m²` or `−27m²` modulo sixth powers, on the rational models `y² = x³ + 16m²` and `y² = x³ − 432m²`) leaves `O_η(Z^η)` primitive positive grids of nine distinct cubes of joint rank `< 27`; when all 27 marks are independent only the general `O(Z^{4/3+ε})` remains. Boxes and absolute constants for `η = 1/10, 1/100` reproduce exactly; the constants are effective but astronomically large (`2^{2^{802.7}}` at `η = 1/10`), and the gap part inherits the purely asymptotic packing estimate. Single gap packets: dependent packets give `O_ε(Z^{1+ε})` boards and rank-one packets `O_ε(Z^{1/6+ε})` (strip degree `D = a²+b²+c² − Σ gcd² + 1`, `D(1,2,3) = 12`); both also rest on the asymptotic packing envelope. Without any packing: one row packet and one column packet of rank one allow at most `82,944·N_Z^10 = O((1 + log Z)^5)` boards (`N_Z = ⌊√((3 log Z + log 3)/log(4/3))⌋`, e.g. `≤ 1.8·10^21` up to `Z = 10^80`), via an equation between rational functions of different degrees `R_j(f(t)) = R_i(g(t))`; for each fixed pair of words the candidates are finite and computable at all heights; this covers four rank-one packets, hence every grid with six distinct gap classes and joint gap rank ≤ 8. All seven classes `≤ Z^α`: `O(Z^α)` times an explicit but enormous power of `log Z`. Fixed classes: explicit height-free bounds `2^{114·3^45(1+3R_d)}` and `2^{74·6^125(1+3R_1+3R_2)}`, conditional on the earlier attack's coset exclusions. No height bound or finiteness for growing classes | **Refereed** (no defect; one wording repair: the single-packet counts are asymptotic through the packing envelope). Inputs: INSTANCES (C2), (C3), (M2) (refereed); Part III and Stage 0 Parts I–III (refereed); Rémond (9c) (refereed); `0.074` and the coset exclusions (Prior) | no hypothesis on any anomalous index | [`barrier/programme-b/PART4.md`](barrier/programme-b/PART4.md), [`reviews/programme-b/REVIEW-PART4.md`](reviews/programme-b/REVIEW-PART4.md) |

## What I did not check

- **Stage 0 Part IV:** neither the exact search to \(10^{80}\) nor its proofs. It is untracked and in progress; I only checked consistency of statements.
- **The earlier attack's coset exclusions:** the fixed-sextic one behind (M2), and Theorem 3.5's Proposition 3.4 behind the second bound in (14). Both Prior.
- **Rémond's formula (9c) at the primary source:** taken as refereed in `REVIEW-EXTENSIONS.md` / THEOREM review.
- **The generic independence of the 27 sections:** taken from the refereed Stage 0 reports, not re-derived.
- **The literal-cutoff rows:** I checked the inequalities and exponents but did not re-derive the quadratic 3-descent rank bound behind them. That bound is from the refereed (C2) argument, with Minkowski class-number estimates.
- **Lean:** none claimed in PART4.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`:

~~~sh
cd barrier/programme-b && nice -n 19 python3 -B part4_constants.py | cmp - part4_constants.out && cd ../..   # identical
cd barrier/programme-b && nice -n 19 gp -q strip_degrees.gp < /dev/null && cd ../..
nice -n 19 gp -fq reviews/programme-b/part4_check_strip.gp < /dev/null     # under 1 s; part4_check_strip.out
nice -n 19 python3 -B reviews/programme-b/part4_check_constants.py         # about 1 s; part4_check_constants.out
~~~

`part4_check_strip.gp` covers:

- the chord–tangent law on the Fermat cubic, independent of the author's Weierstrass route;
- the strip degrees for 57 signed words;
- \(\deg R_s=s^2\), negation and twist-independence;
- the perpendicular nonidentity in 288 cases;
- the class-7 secant.

`part4_check_constants.py` covers:

- the §2 constants;
- the cutoff rule;
- all box rows;
- (5) in four rows;
- the cell prefactors and literal rows;
- \(N_Z\) and the bound (10);
- the packing-envelope table of (b1);
- the arithmetic of (13)–(15).
