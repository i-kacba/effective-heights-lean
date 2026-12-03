# Referee report: Programme B, Part V (finite excess at marked cell rank two)

Reviewed, as committed in `afba521`: [`barrier/programme-b/PART5.md`](../../barrier/programme-b/PART5.md) and `part5_depths.py`. In passing I checked the PART4 repairs in the same commit.

Background read:

- Parts I–IV and their referee reports;
- the refereed same-axis formula (`reviews/sameaxis/REVIEW.md` §1);
- the coupled-packets dictionary and its Part II review;
- `reviews/gram-cone/REVIEW-PART4.md`;
- the squares Part III statement quoted in §3.

## Verdict

**No clear mathematical defect found.**

1. **The global exclusion (claim 1) is correct.** No two cell marks of a rational board are exact opposites. I verified it in three ways:
   - I re-derived the ordinate identity from the definitions. It agrees with the refereed formula \(L=r_0s_0-AB\pm G\), and it holds exactly on 300 random rational grids, together with \(y_A-y_B=8T(B-A)\) and the off-axis sum \(-8c^3\).
   - The Fermat step is sound.
   - A direct search over signed integer cubes up to 150 finds no configuration with \(rs=AB\).

   The proof uses less than the statement assumes: only nonzero rational cube entries and \(D\ne0\). Positivity is not needed, and distinctness is used only for the same-axis equal-abscissa step.
2. **The corollaries are correct.** Equal marks force coinciding perpendicular gap classes; six distinct classes give nine distinct abscissae; rank-two boards have \(Q\ge4\) when the marked group is torsion-free. The last rests on Prior shape inputs and a refereed torsion count.
3. **The conditional ratio bounds (claim 2) are correct**, and every constant reproduces: \(800\), \(923\), \(18\,000\), \(20\,784\), \(62\), \(100\). So is the unconditional bound (7).
4. **The obstruction (claim 3) is correct and correctly scoped.** Both \(\mathbb Q_5\) configurations check \(5\)-adically for \(n=1,2,3\), and the conic family checks for \(m=0,\dots,3\), including rank two by a Gram determinant. On the family itself \(h/\mu\approx1.21\), so it obstructs the depth mechanism, not the ratio bound; PART5 says as much.
5. **The replay passes.**

Three wording repairs are listed in §7.

| Claim | Verdict | Evidence after this review |
|---|---|---|
| Global exclusion: no exact opposite cell marks, any rank | Correct; holds under weaker hypotheses | Refereed; identities checked from the definitions on random rational grids; direct signed search up to 150 |
| Equal marks ⇒ \(M_{10}M_{01}=M_{20}M_{02}\), equal gap classes, same normalized Fermat read | Correct | Refereed; forced constructions on 200 random grids give equal marks |
| Six distinct gap classes ⇒ nine distinct abscissae; no exact two-slot unit word | Correct | Refereed |
| Rank two: at least 8 distinct marks; \(Q\ge4\) torsion-free, \(Q\ge2\) with torsion, \(Q\ge3\) with six distinct classes | Correct | Refereed, conditional on the Prior six-shape theorem and the refereed torsion-orbit bound (coupled packets Part II, with repair); \(y^2=x^3-48\) has rank 1 (`ellrank`); planar label counts \(6,4,3\) confirmed |
| §2 valuation test (2) ⇒ \(h/\mu<800\); basis \(\le923\) | Correct | Refereed; constants \(792.6\) and \(714.7\) |
| §2 order test (3) ⇒ \(h/\mu<18\,000\); reduction test mod \(p\) | Correct | Refereed, conditional on the Prior scalene-packet input; \(16\,463\) and \(17\,279\) at \(18\,000\) |
| §3 (6) from Gram-cone IV | Correct deduction | Inputs now refereed (`reviews/gram-cone/REVIEW-PART4.md`), with two Prior inputs for \(q\ge1/2\) |
| §4 (7) four Fermat readings bound \(\log z\), \(S\), \(h\) at any rank | Correct | Refereed; the seven-root reconstruction replays on archive record 1 |
| §3 local obstruction (a), (b) over \(\mathbb Q_5\) | Correct | Exact and 5-adic checks for \(n=1,2,3\): depths, exact word, \(\operatorname{depth}(2Z_{01})=3n\) in (a), \(\operatorname{depth}(Z_{01}-Z_{02})=3n\) in (b), unit reads on all gaps |
| §5 conic family: exact rank two, \(S>T\), \(S\to\infty\), \(F=0\) on every transversal, three values | Correct | Refereed; example and \(m=0..3\) checked: \(s\) formula, \(7^4\Vert c\), torsion, relation, Gram determinant \(>0\) |
| "Prior and open" | Accurate; one label to make explicit | — |
| Replay `part5_depths.py` | Passes | Deterministic assertions; 12 MB, under 1 s |

## 1. The global exclusion (claim 1)

**Ordinate formula.**

- **Same row.** The refereed same-axis formula gives \(L=r_0s_0-AB+G\) and \(L'=r_0s_0-AB-G\), with \(G=T(B-A)\) and \(y=4L\). So \(y_A+y_B=8(rs'-AB)\) and \(y_A-y_B=8T(B-A)\).
- **Off axis.** Two cells off a common axis share exactly one transversal, and on its raw packet \(y_a+y_b=-8c^3\) (coupled-packets dictionary, refereed).
- **Independent check.** I recomputed every mark from the definitions, \(x^3=64\cdot\)(four arm values) and \(y=4\)(row-arm product \(+\) column-arm product \(-\,s_1M\)), on 300 random rational additive grids. The entries need not be cubes, since all ordinate identities are rational in the \(M\). Every identity holds exactly: \(y^2=x^3+16\Delta\), both same-axis formulas (rows and, transposed, columns), and \(y_{ij}+y_{kl}=-8M_{il}M_{kj}\) off axis.

**Which marks can share an abscissa.**

- **On an axis.** Equal abscissae with \(y_A-y_B=8T(B-A)\ne0\) force \(y_A=-y_B\). This needs \(A\ne B\) and \(T\ne0\), i.e. distinct entries.
- **Off axis.** Equal abscissae force \(y_a=\pm y_b\), and \(y_a+y_b=-8c^3\ne0\) leaves only equality.

**Fermat step.** Suppose \(rs'=AB\). Then \((B+s')/(A+r)=B/r\), so \(r=B(A+r)/(B+s')\) is a quotient of nonzero rational cubes, hence a rational cube. Then \(A+r=A+\rho^3\) is a sum of two nonzero cubes and itself a nonzero cube. Fermat for exponent three over \(\mathbb Q\) excludes this, with any signs. The argument is sound.

**Distinctness and positivity.** \(rs'=AB\ne0\) already makes the shifts nonzero, so "the shifts are nonzero by distinctness" is unnecessary. Positivity is not used either: the cube root of a negative rational is rational, and Fermat covers all signs.

The exclusion of exact opposites therefore holds for every rational additive grid of nonzero cubes with \(D\ne0\), repeated values included. Distinctness enters only the same-axis equal-abscissa step and the corollaries.

**Direct search.** In `part5_check.py` I searched for signed integer roots \(|\alpha|,|\beta|,|\gamma|,|\delta|\le150\) with \(A=\alpha^3\), \(B=\beta^3\), \(A+r=\gamma^3\), \(B+s'=\delta^3\) and \(rs'=AB\). It compares 27,429 ratios \(r/A\) against 90,000 pairs, and finds nothing.

As a positive control, I built random rational grids with \(rs'=AB\) forced. They do give exact opposites, so the formula's criterion is sharp.

**Scope "exact".** The statement concerns actual points: \(Z_a\ne-Z_b\). Opposites modulo nonzero torsion are not excluded, and PART5 says the exclusion "applies to the actual points after their offsets are added". Correct.

**Equal marks.**

- Cancelling the shared arms \(M_{12}M_{21}\) in \(x_{11}^3=x_{22}^3\) gives \(M_{10}M_{01}=M_{20}M_{02}\).
- With \(Q_0=0\), \(P_0=t\) this is \(\kappa=P_1/(t-Q_2)=P_2/(t-Q_1)\), a rational cube.
- Hence \(P_2-P_1=\kappa(Q_2-Q_1)\), and the row read in column 0 equals \(\kappa\) times the reordered column read in row 0.
- Conversely, matching reads give the identity and so equal abscissae. Off axis these force equal points, since opposites are excluded.

Checked on 200 random grids with \(P=(t,k(t-Q_2),k(t-Q_1))\): \(Z_{11}=Z_{22}\) exactly. The corollaries follow: six distinct gap classes give nine distinct abscissae and no exact two-slot unit word.

**Rank two, \(Q\ge4\).**

- At least five packets are scalene (Prior six-shape theorem, kernel-checked in the earlier attack).
- An all-equal packet has class \(-3\), and \(y^2=x^3-48\) has rank 1 (`ellrank` \([1,1]\)), so it is impossible at rank two.
- Equal marks lie in a nonscalene packet, so at most one coincidence. Hence at least 8 distinct marks, no two opposite, i.e. at least 8 unoriented labels in a torsion-free lattice.
- In a planar lattice of minimum 1 there are at most 6, 4, 3 unoriented vectors of squared length \(<4\), \(<3\), \(<2\). The written count holds, and a grid over reduced bases confirms the maxima.
- Hence \(Q\ge4\) when torsion-free. With torsion, the bounds \(Q\ge2\) and (for six distinct classes) \(Q\ge3\) additionally use the refereed positive-abscissa torsion-orbit bound of coupled packets Part II, which I did not re-check.

## 2. The conditional ratio bounds (claim 2)

**Valuation test (2).** The hypothesis is: at primes \(p\ge5\) where exactly one cell value is divisible, with \(v_p(\Delta)=6n>0\) and \(e=v_p(t)\ge6n\), the credit \(A=\sum\max(l_2,l_3)\log p\) is at least \(S/2\). The proof checks:

- **\(p\nmid d\).** \(v_p(d)\equiv0\bmod6\) with \(d\) sixth-power-free.
- **Depths.** On the scaled model the corner and its \(2\times2\) block are poles of depth \(n\), since their arms are units. The four neighbours have abscissa valuation \(e/3-2n\ge0\). Every transversal meets a pole, so \(S_p=n\log p\).
- **Ordinate formula.** \(y=4(2s_1uv-s_2(u+v)+2s_3)/(u-v)\) follows from \(H(u)+H(v)-s_1(u-v)^2\) with \(H(X)=s_1X^2-s_2X+s_3\). I re-derived it from \(h(T)=\prod(T-Q_j)-\prod(T-P_i)\).
- **Neighbour ordinates.** Their scaled valuations are \(\ge\min(e,w)-3n\).
- **Doubling credit.** If \(l_2>0\), the curve equation forces a unit abscissa. A positive-valuation abscissa would make \(y\) a unit, so \(e=6n\) in that case, which the text states as "the abscissa is then a unit". Doubling then gives depth \(v_p(y)\ge l_2\).
- **Tripling credit.** If \(l_3>0\), tripling gives depth \(e/3-2n\) by Part II's formula. Poles keep depth \(n\) under \([2]\) and \([3]\).
- **Conclusion.** \(A\le K_2+K_3\le13\mu+0.708\) by Part II (6), so \(S\le26\mu+1.416\).

Constants:

- non-extreme case: \(Q<330+34.235/0.074=792.6\);
- \(\log H<20\): \(Q<279\);
- extreme real case at \(r=2\) (\(c_2=5\gamma_2=5.774<6\)): right-hand side \(714.7\) at \(800\), slope \(<1\);
- basis: \(\lfloor2\cdot800/\sqrt3\rfloor=923\).

All correct. The rank-two hypothesis enters only through \(c_2\) in the extreme branch.

**Checkable?** Yes, from integers: \(v_p\) of \(\Delta\), \(t\) and \(s_2\). The excess \(S\) needs the factorization of \(\Delta\) (for \(d\) and \(s\)) and the nine semidenominators (for \(F\)).

**Order test (3).** The hypothesis is that, over scalene transversals \(U\) and good primes with positive common depth \(j\) on \(U\), \(\sum_U\log\operatorname{lcm}_pe_{p,U}\ge S/2\), where \(e_{p,U}\) is the exponent of the image of the nine \([6]Z_i\) in \(E_d(\mathbb Q_p)/E_j\). The proof checks:

- \(U\) spans rank two (Prior cyclic-packet theorem), so \(\langle U\rangle\) has index \(I_U\le\gamma_2Q\) by Hadamard over Hermite.
- \([6]\) kills torsion and preserves the index. \(6\langle U\rangle\subset E_j\), so every \(e_{p,U}\) divides \(I_U\), and so does their lcm.
- Hence \(B\le6\log(\gamma_2Q)\), \(S\le12\log(\gamma_2Q)\), and \(Q<70+(20.075+120\log(\gamma_2Q))/0.074\), which is \(16\,463\) at \(18\,000\).
- The basis bound is \(20\,784\).

**Reduction test.** At primes where a scalene transversal has \(j\ge n_p\) and \(6\) kills all nine reductions, \(S_p\le k_p\log p+\log(p\)-part of \(e_{p,U})\). The formal logarithm gives order \(p^{n_p-k_p}\). Hence \(S\le72\mu+0.708+12\log(\gamma_2Q)\) and \(Q<17\,279\) at \(18\,000\).

At \(p=5\) with the five-pole support the test is automatic. Every good Mordell curve has \(\#E(\mathbb F_5)=6\), checked for all \(c\), and the corner transversals have depth \(n\).

**Checkable?** The order test is a finite computation modulo \(p^j\). Both forms assume marked rank exactly two. On a given board that is certified by seven independent exact relations. They also assume the Prior scalene input.

**Bound (7).**

- The \(v_j\) are integers because \(m\) is cubefree; also \(v_j<b_j\).
- The primitive strip has maximum \(\le\prod b_j\).
- Gluing the fourth read stays \(\le\prod_{j\le4}b_j\). A common divisor of the seven roots would divide the other two through the rectangle equations, so the seven are in primitive units.
- The missing roots carry the factor \(2^{1/3}\).
- \(\log b<q+0.354\) (Part III (1), refereed); \(H\le z^2\) and \(|D|\le3H^6\), re-checked for \(H<40\).

Correct at any rank and unconditional. The example \(\sum q_R\le4\mu\Rightarrow Q<61.1\) is correct, and (6) gives \((\sqrt{87}+2/3)^2=99.88<100\).

## 3. The obstruction (claim 3)

**Local configurations over \(\mathbb Q_5\)** (`part5_check.gp`, exact arithmetic plus \(5\)-adic points from \(\sqrt[3]{x^3}\) and PARI's group law over \(\mathbb Q_5\)). For \(n=1,2,3\), in both (a) and (b):

- the nine values are distinct and positive;
- only \(M_{00}\) is divisible by 5, with \(v_5=6n\), and \(v_5(\Delta)=6n\);
- the depths are \(n\) on the corner and its block, and \(0\) on its four neighbours;
- every one of the six gaps has a read with two unit endpoints, so the optimized gap depths vanish.

Specific to each configuration:

- **(a).** \(Z_{01}+Z_{02}=O\) exactly (\(x^3\) equal, \(y\) opposite). \(2Z_{01}\) has depth \(3n\), and \(w=v_5(s_2)=6n\ge4n\), which is the full doubling credit.
- **(b).** \(Z_{11}=Z_{22}\) exactly. \(Z_{01}-Z_{02}\) has depth \(3n\), and \(w=3n\), so both credits in (1) vanish.

The CM differences have depth 0 because \(\omega X\not\equiv X'\) for unit \(X\) and \(\omega\notin\mathbb F_5\). With the refereed coefficient \(-\tfrac23\) on the ordinary difference in \(2\langle Z,Z'\rangle\), the local pairing is \(-n\log5\) in both. Since every common depth is zero, no bound "pairing \(\le\) constant \(\times\) opposite common depth \(+\) constant" holds placewise.

**Global family.**

- **Example \(u=9\), \(v=4\).** \((a,b,c)=(117,52,133)\), \(D=-176890\cdot12^6\), \(Z_a+Z_b=Z_c\), semidenominators \(3,2,1\), so \(F=0\). \(S=\log12=2.485>T=2.014\). Torsion is trivial, and the Gram determinant is \(3.71>0\), so the rank is exactly two.
- **Family, \(m=0..3\)** (\(W\) is sixth-power-free for all four). All of the following hold:
  - \(s=jk\prod p^{\lfloor v_p(c)/3\rfloor}\ge7jk\), with \(7^4\Vert c\);
  - \(F=0\), \(S>T\), \(|d|<(7jk)^6\), \(v_7(d)=2\);
  - trivial torsion, the relation, a positive Gram determinant (211, 424, 468, 495), three distinct coefficients.
- **The written parts.** The coprimality argument, the Hensel sieve (positive proportion of sixth-power-free \(W\), simple roots since the derivative condition gives \(15/16\ne0\)) and the inequality \(21^2\cdot96<7^{12}\) are correct.
- **Measured ratio (numerical).** \(h/\mu=1.2096,\ 1.2068,\ 1.2064,\ 1.2063\) for \(m=0..3\). The family has \(S\to\infty\) with bounded ratio, so it is no counterexample to a ratio bound, and PART5 does not claim one.

**Scope.** The conclusion is stated as a placewise statement about the method: "no corresponding placewise bound", "A global nine-distinct theorem could still use the remaining places". That is the right scope.

- The local examples use configurations that rationality restricts. (a)'s exact opposite pair is impossible over \(\mathbb Q\) by claim 1, and (b)'s equal pair over \(\mathbb Q\) forces a gap-class coincidence.
- The global family has only three distinct values, and PART5 says distinctness is what it cannot supply. The "Distinctness" paragraph: the repeated axis has zero gaps, so (7) is unavailable.

So distinctness and global rationality are correctly identified as the unused resources. The intro sentence on (a) should say "over \(\mathbb Q_5\)" next to the word \(Z_{01}+Z_{02}=O\); see (b2).

## 4. "Prior and open" (claim 4)

The earlier attack's results used, and their labels:

- the cyclic-packet (rank-one) theorem: scalene marks are nontorsion and rank \(\ge2\);
- the six-shape theorem: at least five scalene transversals, kernel-checked there;
- qualitative finiteness at rank two.

All three are labelled Prior. The six-shape sentence in the "Prior and open" paragraph relies on the paragraph heading. §3 labels it explicitly ("Prior six-shape theorem").

The open items are stated correctly: an explicit ratio bound on the whole sector, existence of a board, and a global depth implication.

## 5. PART4 repairs (in passing)

Both are made:

- §4 now says the width \(\ge2\) branch and the rank-one count use the packing envelope.
- The fixed-class bounds are labelled "conditional on the earlier attack's coset exclusions (Prior)".

The README row for Part IV carries the referee wording.

## 6. Replay

`nice -n 19 python3 -B barrier/programme-b/part5_depths.py` exits 0 (peak 12 MB, under 1 s).

- **Could it fail?** It is deterministic and assertion-based, so any broken identity raises `AssertionError`. It needs Python ≥ 3.8 (modular inverse via `pow`).
- **Scope.** It checks \(n=1,2,5,8\); arbitrary \(n\), the sieve and the rank deductions are written proofs, as PART5 says.
- **Cross-check rule.** It contains no enumeration whose completeness carries a proof, so the cross-check rule does not apply.
- **My replay** (`part5_check.gp` + `part5_check.py`) is written from the definitions and shares no code with it.

## 7. Findings

**(a) Clear defects.** None.

**(b) Wording repairs.**

1. **§3, "Uses the Gram-cone IV centroid and small-difference claims (unrefereed at assignment)".** These claims are now refereed: correct, with \(q\ge1/2\) conditional on two Prior inputs. Update the heading.
2. **Intro, "Obstruction".** Add "over \(\mathbb Q_5\)" to "two opposite marks in one row satisfy \(Z_{01}+Z_{02}=O\)". Mention that this configuration is impossible over \(\mathbb Q\) by the global exclusion, which is the point.
3. **"Prior and open".** Label the six-shape sentence explicitly: "(Prior, kernel-checked in the earlier attack)".

**(c) Weak concerns.**

1. **The conditional tests (2), (3) and the reduction test are hypotheses on a board.** Nothing shows that physical boards satisfy them, and no such board is known. Their value is as checkable certificates for any candidate.
2. **The rank-two small-ratio exclusions depend on Prior inputs** (six-shape, cyclic-packet) and on the refereed-with-repair torsion-orbit bound, which I did not re-check.

**(d) Optional remarks.**

1. The global exclusion can be stated for every rational additive grid of nonzero cubes with \(D\ne0\), with no positivity or distinctness.
2. Recording \(h/\mu\approx1.21\) on the conic family would make plain that it obstructs the depth mechanism and not the ratio.

## Paste-ready README row

> | II | Programme B, fifth report: the exceptional sector `S > T` at marked cell rank two. (i) **No two cell marks are exact opposites** on any rational additive grid of nonzero cubes with `D ≠ 0` (opposites in a row force `rs = AB`, hence a sum of two cubes equal to a cube; off-axis pairs have `y_a + y_b = −8c³`); equal marks force two perpendicular gap classes to coincide, so six distinct gap classes give nine distinct cell abscissae and no exact two-slot unit word; at rank two `h/μ ≥ 4` for a torsion-free marked group. (ii) Checkable certificates: if the primes of an explicit valuation test carry half of `S`, then `h/μ < 800` and the rank-seven relation lattice has a basis of sup-norm ≤ 923; an order test in `E(Q_p)/E_j` gives `h/μ < 18,000`; unconditionally, four Fermat readings on either axis bound `log z`, `S` and `h`. An explicit ratio bound on the whole sector remains open. (iii) The opposite-axis depth step that closed the squares case has no placewise analogue: over `Q_5` one divisible cell gives a row pair with pairing `−n·log 5` while every row, column and gap packet has common depth zero (the pair is exactly opposite over `Q_5`, which (i) excludes over `Q`); over `Q` an infinite family of exact marked rank two has `S > T`, `S → ∞` and zero common denominator depth (three distinct values; `h/μ ≈ 1.21` on it) | **Refereed** (no defect; three wording repairs). Inputs: Parts I–III (refereed); Prior: cyclic-packet theorem, six-shape theorem, `0.074`; refereed with repair: the coupled-packets torsion-orbit bound | no hypothesis on any anomalous index | [`barrier/programme-b/PART5.md`](barrier/programme-b/PART5.md), [`reviews/programme-b/REVIEW-PART5.md`](reviews/programme-b/REVIEW-PART5.md) |

## Statements safe to put in the README

- **Refereed:** on every rational additive \(3\times3\) grid of nonzero cubes with \(D\ne0\), no two cell marks are exact opposites. Proof: the ordinate identity and Fermat for exponent three. Checked from the definitions on random grids, plus a direct signed search to 150.
- **Refereed:** on a rational board with distinct entries, two cell marks have equal abscissae only off both axes, and then the two perpendicular gaps between their rows and columns have the same cube class, with the same normalized Fermat read. Six distinct gap classes give nine distinct cell abscissae.
- **Refereed, conditional on Prior shape inputs:** at marked rank two a positive rational board of nine distinct cubes with torsion-free marked group has \(h/\mu\ge4\). With torsion \(h/\mu\ge2\), and \(\ge3\) with six distinct gap classes; these also use the refereed-with-repair torsion-orbit bound.
- **Refereed:**
  - on boards satisfying the valuation test (2), \(h/\mu<800\) and the relation lattice has a basis of sup-norm \(\le923\);
  - at marked rank two, under the order test (3), \(h/\mu<18\,000\); this also uses the Prior scalene input;
  - the four-reading bound (7) holds at any rank.
- **Refereed, local:** the placewise opposite-axis depth inequality fails for cube cells, by explicit \(\mathbb Q_5\) configurations with pairing \(-n\log5\) and zero common depths.
- **Refereed:** an infinite family over \(\mathbb Q\) of three-valued boards of exact marked rank two has \(S>T\), \(S\to\infty\) and zero common denominator depth on every transversal.
- **Numerical:** on that family \(h/\mu\approx1.21\).

## What I did not check

- **The torsion-orbit bound** of coupled packets Part II, which gives at most two inverse classes with positive abscissa per free label.
- **The earlier attack's** six-shape and cyclic-packet theorems, and its rank-two finiteness (Prior).
- **The squares Part III statement (4)**, beyond reading its refereed form.
- **The local pairing coefficient \(-\tfrac23\)** of the refereed same-axis decomposition; I used it as refereed and checked the depths it multiplies.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`:

~~~sh
nice -n 19 python3 -B barrier/programme-b/part5_depths.py                 # author's replay
nice -n 19 gp -fq reviews/programme-b/part5_check.gp < /dev/null          # about 10 s; part5_check_gp.out
nice -n 19 python3 -B reviews/programme-b/part5_check.py                  # about 3 s; part5_check_py.out
~~~
