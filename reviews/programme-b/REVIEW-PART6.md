# Referee report: Programme B, Part VI (where the finite excess goes at marked cell rank two)

Reviewed, as committed in `7145be7`: [`barrier/programme-b/PART6.md`](../../barrier/programme-b/PART6.md) and `part6_local.py`. Adversarial review, as requested.

Background read:

- Parts I–V and their referee reports;
- `classical/gram-cone/PART4.md` and its referee report (the Cayley label dictionary);
- `classical/coupled-packets/PART3.md` §4 (the lattice family);
- `classical/rank2-classes/REPORT.md` §5;
- `general/theorem/INSTANCES.md` (C2), (C3);
- the Lean file `EffectiveHeights/CubeCellMarks.lean`.

The PART5 repairs from my last report are in the same commit. All three are applied: the Gram-cone label is now "refereed", "over \(\mathbb Q_5\)" is added to the obstruction, and the six-shape sentence carries an explicit Prior label. The optional generalization of the opposite exclusion to all rational grids of nonzero cubes was also adopted, citing the kernel-checked `mark_ne_neg`.

## Verdict

**I could not break (12a). No clear mathematical defect found in PART6.**

**(12a) is correct, and stronger than stated.** It holds for every additive \(2\times2\) rectangle and both signs of \(B\). Each step checks:

- **Positive twists.** The chord argument holds, including \(x(-S_0)=0\) and tangencies.
- **Negative twists.** The monotonicity argument holds: the identity \(d\log f=-6K\,x^{-1}\,dx/2y\), the endpoint displacement \(<1\), repetitions, \(O\), and the absence of real points with \(x=0\).
- **The deduction.** Equal sums together with equal Cayley products force a same-axis identification, which is impossible. A common sum \(O\) would make an off-axis pair opposite, also impossible.

The proof uses no rationality, no positivity and no Fermat. Every ingredient is a real statement:

- the label dictionary;
- the real pair lemma;
- \(y_A-y_B=8T(B-A)\ne0\) on an axis;
- \(y_a+y_b=-8c^3\ne0\) off axis.

So (12a) holds on **every real** additive grid with nonzero entries, \(D\ne0\), and distinct entries along each row and column. That calibrates its strength: it is a real-geometric nonvanishing statement, used to exclude lattice configurations. It bounds nothing by itself, and PART6 says so in §5.

**Numerical evidence (not proof).**

- The diagonal Cayley identity holds exactly in \(\mathbb Q(K)\) on 200 random rational grids.
- The pair lemma checks on six curves, three of each sign.
- (12a) holds on 300 random real grids, on 200 real grids carrying an exact axial opposite pair, and on all 227 archived near-grids.
- A degenerate grid with two equal rows violates (12a), as it must.
- Hill climbing drives the separation to zero only together with a same-axis collision: the ratio stays between \(3.5\cdot10^{-3}\) and \(2\cdot10^{-2}\).

**The other main claims also check:**

- **The lattice family** is excluded on twists whose torsion has order at most two. Twists with rational 3-torsion are left out, as PART6 states.
- **The equal-mark application** (12b)–(12d) is correct, confirmed \(5\)-adically.
- **The enumeration** (203 cuts, twelve shapes, the constants of (6)) is reproduced by a third method on both axes and all six transversals.
- **§4** is correct and its scope is stated correctly.
- **§6** is correct, with every Prior input marked.

**Wording repairs.** One wording repair is needed: the opening example "\(h/\mu<1\,388\,544\) outside \(2^{716}Z^{1/10}\) boards" is the refereed class test (C3) alone. The remaining points are optional.

| Claim | Verdict | Evidence after this review |
|---|---|---|
| (12a) rectangle diagonals have different sums, any twist, both signs | **Correct**; holds on all real grids with distinct row and column entries | Refereed here. Proof re-derived; exact identity checks plus numerical tests (below) |
| Real pair lemma (\(B>0\) chord, \(B<0\) monotone angle) | Correct, including all edge cases | Refereed; numerical on 6 curves |
| Equal diagonal Cayley products; transversal product 1 | Correct (refereed input) | Exact in \(\mathbb Q(K)\) on 200 rational grids |
| Lattice family excluded (torsion order \(\le2\)); 3-torsion assignment \(\tau_{ij}=ijT\) passes | Correct | Refereed; checked for \(N\le40\) |
| \(W\ne O\) on (10); (12b); \(M_{11}-kM_{22}=(1-k)M_{21}\) | Correct | Exact on 200 random rational instances |
| (12c) depths \(n,3n,\ge6n\) | Correct | Written proof re-derived; 5-adic check on Part V (b) for \(n=1..3\) (\(W\) depth exactly \(6n\) at \(n=1\)) |
| (12d) \(p^{2n}\mid a\) (or \(p^{3n}\mid b\)), \(\sum n\log p<\tfrac12\log(112Q)\) | Correct | Refereed; constant \(6\gamma_2\cdot16=110.85<112\) |
| Generic-fibre exclusion; Silverman specialization finiteness | Plausible | Checked in outline only |
| §1 types, formula (1), table of three \(k\) | Correct | Exact recomputation of the table, \(n=1,2\) |
| §2 (4)–(8), (6) constants, twelve shapes | Correct | Third independent enumeration (all \(\tau\), both axes) |
| Cross-check in `part6_local.py` independent under the rules | Yes | Two representations with no shared screening, compared on the full labelled output |
| §3 (9): \(Q<500\,000\), basis \(577\,350\) | Correct | Refereed; Prior floor \(0.074\); refereed matching lemma |
| §4 adelic obstruction and its scope | Correct; scope stated correctly | 11-adic order-four example re-checked for \(n=1,2\) |
| §6 (13) covering, (14), \(10^{37}\) | Correct; the opening example is just (C3) | All constants recomputed |
| Opening summary | No over-claim except the (C3) example, see (b1) | — |

## 1. (12a) and the pair-uniqueness lemma (priority 1)

**The \(B>0\) case.**

- \(S_0\ne O\) makes the chord through \(P,Q,-S_0\) nonvertical.
- For \(y=mx+b\), evaluating \(x^3+B-(mx+b)^2\) at \(x=(\mp K-b)/m\) gives \(\prod(y_i\pm K)=(b\pm K)^3\), with multiplicities. I re-derived it. For \(m=0\) it is immediate.
- If \(x(-S_0)\ne0\), then \(f(-S_0)\) is finite and nonzero. So \(((b+K)/(b-K))^3\) is fixed, real cube roots are unique, and \(b\mapsto(b+K)/(b-K)\) is injective.
- The slope then follows from \(x(-S_0)\ne0\).
- If \(-S_0=(0,-K)\), the residual quadratic \(X^2-m^2X+2mK\) gives the Cayley product \(m^3/(2K)\). I checked this: the denominator is \((mX_1-2K)(mX_2-2K)=4K^2\). Hence \(m\) is fixed, and \(m=0\) would force \(P=Q=(0,-K)\), which is excluded.
- \((0,K)\) follows by negation, since \(f(-P)=1/f(P)\).
- Tangencies, and \(-S_0\) equal to \(P\) or \(Q\), are covered by multiplicity.

**The \(B<0\) case.**

- \(E(\mathbb R)\) is connected, and the ordinate is a global coordinate because \(x=\sqrt[3]{y^2-B}\). So \(f\) is a degree-one homeomorphism onto the unit circle.
- \(d\log f=dy/(y+K)-dy/(y-K)=-2K\,dy/x^3=-6K\,x^{-1}\,dx/(2y)\). I re-derived this. Hence \(F'\propto1/x\), with \(F'(O)=0\).
- \(H'(t)=0\) forces \(1/x(u+t)=1/x(u-t)\), so the two points are equal (an endpoint) or opposite (\(S_0=O\)). Hence \(H\) is strictly monotone on \([0,\tfrac12]\).
- The displacement \(2(F(u+\tfrac12)-F(u))-1\in(-1,1)\), so \(e^{2\pi iH}\) is injective.
- Real points have \(x>0\), so no abscissa vanishes. Repetitions are the two endpoints.

**The deduction.**

- The label dictionary gives equal diagonal Cayley products. I verified exactly, in \(\mathbb Q(K)\) with \(K^2=16\Delta\), that \(\prod_{\rm diag}(y+K)(y'-K)\) agree for all 18 labelled rectangles, and that each transversal product is 1, on 200 random rational grids. The identity is rational in the \(M_{ij}\), so cubes are not needed.
- If \(S_0\ne O\), the unordered pairs coincide. Either identification equates two cells on one row or one column, which \(y_A-y_B=8T(B-A)\ne0\) excludes on a grid with distinct entries along that axis.
- If \(S_0=O\), the off-axis diagonal pair would be opposite, but \(y_a+y_b=-8c^3\ne0\).
- **Torsion.** The statement is about actual points, so torsion offsets enter only when it is applied to lattice coordinates. PART6 says this.

**Calibration.** PART6 also invokes the rational opposite exclusion, but only off-axis non-opposition is needed, and that is a real identity. Fermat, rationality and positivity are unused. (12a) holds for every real additive grid with nonzero entries, \(D\ne0\) and distinct entries along each row and column.

That makes it unconditional and uniform in the twist, but it is a nonvanishing statement about one word per rectangle. It excludes the codimension-one lattice configurations with an exact rectangle word, and nothing more. PART6 itself (§5, "why the exact exclusion does not yet bound either diameter") gives a planar configuration passing every rectangle test with unbounded \(q/\mu\).

**Numerical tests** (`part6_check.gp`, 80 digits):

- **Pair lemma.** On \(B=1,108,6400\), the products of the 399 sampled pairs with each of 20 fixed sums are pairwise distinct. On \(B=-2,-48,-176890\), the product angle is strictly monotone with total change \(<2\pi\).
- **(12a) on real grids.** On 300 random real positive grids with distinct values the smallest separation of diagonal sums is \(6.8\cdot10^{-8}\) period units. On 200 real grids with an exact opposite pair in a row, the case that only Fermat excludes over \(\mathbb Q\), it holds. On the 227 archived near-grids the minimum is \(8.3\cdot10^{-7}\).
- **Degenerate control.** A grid with two equal rows violates (12a) exactly.
- **Adversarial hill climbing.** Six runs minimize the separation over grids. It reaches \(10^{-10}\) only when a same-axis relative gap reaches \(10^{-7}\)–\(10^{-8}\), with a ratio in \([3.5\cdot10^{-3},2\cdot10^{-2}]\). No collapse occurs away from a collision.

## 2. The lattice family (priority 2)

- **The rectangle.** For \(v_{ij}=(1,N(3i+j+1)+[i=j=0])\), rows 1, 2 and columns 1, 2 satisfy \(5N+9N=6N+8N\). The three free differences between rows 1 and 2 are all \((0,3N)\). Checked for \(N\le40\).
- **Torsion-free twists.** The actual points satisfy the rectangle word, which (12a) excludes.
- **Torsion of order 2.** Pigeonhole on three offsets in a group of order \(\le2\) gives two equal actual differences, again excluded by (12a).
- **What is left out:** twists with a rational 3-torsion point (torsion of order 3 or 6). There, the assignment \(\tau_{ij}=ijT\) makes every rectangle offset \((i-k)(j-l)T\ne O\) (checked). PART6 says exactly this.
- **The named classes.** 68, 181 and 199 are torsion-free (refereed in the parity review), so the family is removed there.
- **What the family is.** It is the abstract configuration of Coupled Packets III §4, offered there as lattice data meeting the scalar estimates. It was never claimed to be a board, and the cited section of Rank-two Classes contains only the diameter test.

## 3. The equal-mark application (priority 3)

**\(W\ne O\).**

- The pairs \((Z_{01},Z_{10})\) and \((Z_{02},Z_{20})\) have Cayley products \(1/f(Z_{22})\) and \(1/f(Z_{11})\) by the transversal identity. These are equal on (10).
- Neither pair sums to \(O\), since both are off-axis.
- Pair uniqueness leaves \(Z_{01}=Z_{02}\), impossible in a row, or \(Z_{01}=Z_{20}\). The latter gives \(M_{02}M_{11}=M_{22}M_{10}\), i.e. \(M_{11}=kM_{22}\), and \(M_{11}-kM_{22}=(1-k)M_{21}\) (exact identity) forces \(k=1\), a repeated entry.
- No six-shape input is used. Checked exactly on 200 random rational instances of (10), together with \(Z_{11}=Z_{22}\) and \(k=(P_2-P_1)/(C_2-C_1)\).

**(12b).** \(y_{10}-y_{20}=-k(y_{01}-y_{02})\) on raw ordinates, verified exactly; scaling cancels.

**(12c).** Each step checks:

- \(s_2=cd'(k^2-1)+O(t)\) (verified symbolically) with \(v(s_2)=3n\) gives \(k\equiv\pm1\bmod u\), and \(k\equiv-1\) makes \(M_{12}\) divisible by \(p\).
- The four neighbour abscissa cubes agree mod \(u\) (I expanded them), so the abscissae agree mod \(u\) under the residue condition, which is automatic for \(p\equiv2\bmod3\).
- Row ordinates are \(\equiv4s_2/u\) and column ordinates \(\equiv-4s_2/u\).
- The ordinary differences have depth \(3n\), and their formal logs are \((Y-Y')/(3X'^2)\) modulo terms of valuation \(\ge3nj-v_p(j)\ge6n\).
- (12b) cancels the sum modulo \(u^2\).

The 5-adic computation on Part V's configuration (b) gives \(v(\Delta)=6n\), \(v(s_2)=3n\), depths \(n\), \(3n\), \(3n\), and \(W\) of finite depth \(\ge6n\) (exactly 6 at \(n=1\)), for \(n=1,2,3\).

**(12d).**

- At marked rank two the three nontorsion words satisfy one global relation.
- Their squared norms are \(\le h,4h,16h\) and the subgroup minimum is \(\ge\mu\). So Part I gives coefficients \(\le6\gamma_2\cdot16Q=110.85Q\), or \(6\sqrt{16Q}\) in rank one.
- The valuations \(n,3n,\ge6n\) of the three logs force \(v_p(a)\ge2n\), or \(v_p(b)\ge3n\) if \(a=0\).

Correct. **Scope:** (12c)–(12d) live on the equal-mark locus, which requires two perpendicular gap classes to coincide (Part V). With six distinct gap classes, \(P_{\rm eq}\) is empty.

**The generic-fibre exclusion** follows the same pattern \(r\)-adically, where integer scalars are units. **The specialization step** (Silverman's limit, positivity of the constant-curve height form, Northcott) is a written proof that I followed only in outline.

## 4. Sections 1–2: local types and the enumeration (priority 4)

**Formula (1).**

- \(v(b_{ij})=(\sigma-\epsilon-a_{ij}/2)^+\) and \(v(s)=\sigma-g_\tau\), by homogeneity of the primitive packet discriminant.
- The top-level screen holds: two mixed residues force \(h\equiv0\); a multiplicity mismatch gives a simple root; the \(11\) product test is the vanishing derivative.
- The three-\(k\) table (same fifteen valuations; \(v(\Delta)=2,6n,6n\); \((s_p,c_p)=(0,0),(n,0),(n,n)\)) was recomputed exactly for \(n=1,2\).

**(4)–(8).**

- In (4), \(d_{gz'}=v_p(abv)\) equals the largest minus the smallest of the three root-unit distances (ultrametric, with floors). This is the number of separating cuts.
- (5) follows from subadditivity of the maximum and superadditivity of the minimum. \(K\ge0\) holds because the arm counts on the chosen line are pairwise sums of its coefficient counts.
- The constants in (8) re-derive: \(11/2=1+3\cdot\frac32\), \(S/9\), \(S/243\) (via 27 global flex choices), and \(S/4\) for a named gap (via \(K\le2\)).

**Enumeration.** The cross-check in `part6_local.py` is independent in the sense of the rules:

- the certificate enumerates restricted-growth strings;
- the check enumerates all \(2^{15}\) graphs and keeps the transitive ones;
- each recomputes arms, coefficient counts and hits from the definitions in its own representation;
- the two agree on the full labelled output (203 keys) before shapes are formed.

As a third method, `part6_check.py` canonicalises all \(6^6\) colourings and uses all six transversals and both axes. It confirms 203 cuts, \(0\le K\le2\), \(\max K/D=1/4\), \(\max K/m=3/2\), and exactly the twelve listed shapes on both axes.

## 5. Section 4: the adelic construction (priority 5)

- **(10) is the general equal-mark board.** It is additive, with \(Z_{11}=Z_{22}\) (verified).
- **The 11-adic example.** \(\lambda\) comes from `polrootspadic` of the fourth division condition. The four corner neighbours have order exactly four modulo \(E_n\), the corner has depth \(n\), and \(v(\Delta)=6n\), for \(n=1,2\) (checked).
- **The axial lift (12)** is checked by the author's replay to precision \(11^{4n+4}\). I did not re-implement it.
- **The assembly.** Lang–Weil and Hensel at almost all primes, small disks at the rest, and the real positive example are standard. The result is a point of the restricted adelic product with the same exact word at every place.
- **Scope.** It is stated correctly: "They are sums of the local expressions (1), with no asserted global rational twist, class height, or nine-mark rank", and the construction "does not impose the seven simultaneous rational relations". The opening summary repeats this limitation.

## 6. Section 6 (priority 6)

**Covering.** I recomputed every constant:

- \(S\le602\mu+2.832+108\log(4(\gamma_2Q)^2)+12\log(\gamma_2Q)+18\log(112Q)\). The 18 counts 18 labelled equal pairs at \(\tfrac12\log(112Q)\) each, doubled.
- At \(Q=500\,000\) the three logs are \(27.92<29\), \(13.27<14\), \(17.84<18\). The right-hand side is \(496\,474<500\,000\) with slope \(<1\).
- Part II (5) with \(A=1800\) gives \(495\,098\).
- The class test gives \(339/\delta\).
- So the complement of (13) in \(S>T\) has \(Q<C_\delta\).

**Prior inputs**, all marked:

- the scalene-packet rank theorem behind \(B_{\rm ord}\le6\log(\gamma_2Q)\);
- the floor \(0.074\) in the class test, in (9), and inside Part II (5) and the real-sector bound;
- qualitative rank-two finiteness, for the ineffective \(O(1)\).

**Count (14).** It is (C2) for **all** small-class boards (refereed), with \(2^{716}Z^{1/10}\) at \(\delta=1/4096\) reproduced earlier. PART6 says this, and says the count is not improved for (3) or (8) alone.

**Lower bound \(10^{37}\).** With \(j\le8\) vectors, a new vector is excluded by at most \((j+1)\binom{j+1}2+j\le332<400\) choices. \((499^2-400)^7=5.9\cdot10^{37}\), and \(Q\le2\cdot499^2<500\,000\) with \(\mu=1\). This is correct as a lower bound on abstract candidates passing the radius and pair-sum screens. Pair-sum distinctness implies (12a) and is stronger.

## 7. The opening summary (priority 7)

It claims nothing beyond what is proved, with one misleading example. The "Open" paragraph states: "outside at most \(2^{716}Z^{1/10}\) sorted primitive boards … the rank-two ratio tests there give \(h/\mu<1\,388\,544\)". The number is \(339\cdot4096\). It is the refereed class test (C3) at \(\delta=1/4096\), valid at every rank \(\le8\) outside the small-class set. None of the new tests is involved, and the counted set is the whole small-class sector. See (b1).

The phrase "Exactly twelve congruence patterns can carry positive layer weight" refers to cut shapes with positive upper weight \(K\). Realizability of positive \(s_p\) in each shape is a separate question, decided case by case in §1.

## 8. Findings

**(a) Clear defects.** None.

**(b) Wording repairs.**

1. **Opening "Open" paragraph.** Replace the example by what §6 actually adds. For example: "outside the residual \(\mathcal R_\delta\), the certificates give \(h/\mu<\max(500\,000,339/\delta)\) in \(S>T\). The small-class sector containing \(\mathcal R_\delta\) is counted by (C2), \(2^{716}Z^{1/10}\) at \(\delta=1/4096\). The bound \(1\,388\,544=339/\delta\) outside that sector is the refereed (C3)."

**(c) Weak concerns.**

1. **(12a) is a real-geometric nonvanishing statement, one word per rectangle.** It excludes exact rectangle words (so the lattice family on twists with torsion of order \(\le2\)), but bounds no coefficient, diameter or ratio. It is not a step that by itself approaches "no rank-two board": every rank-two configuration with no exact rectangle word passes it. §5's own planar example passes every rectangle test with unbounded \(q/\mu\). The text is honest about this; the README should be too.
2. **(12c)–(12d) need an equal-mark pair**, i.e. two coinciding perpendicular gap classes. They are vacuous when the six gap classes are distinct.
3. **The generic-fibre and Silverman specialization step** was followed in outline only.

**(d) Optional remarks.**

1. State (12a) in its natural generality: any real additive grid with nonzero entries, \(D\ne0\), and distinct entries along each row and column. Drop the appeal to the rational opposite exclusion; the off-axis ordinate sum suffices.
2. "Exactly twelve congruence patterns": say "cut shapes with positive weight bound".

## Statements safe to put in the README

Paste-ready status-table row:

> | II | Programme B, sixth report: marked cell rank two, exact exclusions. (i) For every additive 2×2 rectangle of cells, the two diagonal pairs have different elliptic group sums, `Z_ij + Z_kl ≠ Z_il + Z_kj`, uniformly in the twist and for both signs of the twist; the proof is real-geometric (the diagonals have equal Cayley products, and on the real elliptic curve a nonzero sum together with the Cayley product determines the unordered pair), so it holds on every real additive grid with nonzero entries, `D ≠ 0` and distinct entries along rows and columns. It excludes exact rectangle words only (for example the proposed lattice family of Coupled Packets III on twists whose torsion has order ≤ 2, including the classes 68, 181, 199); it bounds no coefficient or ratio. (ii) On boards with an equal-mark pair (two coinciding perpendicular gap classes), a nonzero four-cell word has depths `n, 3n, ≥ 6n` at singleton primes, so at marked rank two `p^{2n}` divides a fixed relation coefficient and these primes carry less than `½ log(112 h/μ)`. (iii) Certificates: a residue test at good primes where 12 kills all reductions gives `h/μ < 500,000`; outside an exactly described residual in the small-class sector, `h/μ < max(500,000, 339/δ)` in `S > T` (the small-class sector itself is counted by (C2), `2^716 Z^{1/10}` at `δ = 1/4096`). (iv) Local obstruction: adelic grids with nine distinct values carry the same exact two-cell word at every place while the excess at one place is unbounded and all common depths stay bounded; this does not impose the seven rational relations of rank two | **Refereed** (no defect; one wording repair). Inputs: Gram-cone IV Cayley dictionary, Parts I–V (refereed); Prior: floor `0.074`, scalene-packet rank theorem (in `B_ord` only); Lang–Weil, Silverman (published) | no hypothesis on any anomalous index | [`barrier/programme-b/PART6.md`](barrier/programme-b/PART6.md), [`reviews/programme-b/REVIEW-PART6.md`](reviews/programme-b/REVIEW-PART6.md) |

Safe statements with their evidence levels:

- **Refereed, no Prior input:** (12a), \(Z_{ij}+Z_{kl}\ne Z_{il}+Z_{kj}\), for every rectangle of a real additive grid with nonzero entries, \(D\ne0\) and distinct entries along each row and column. In particular it holds on every rational board of nine distinct cubes, for both twist signs. Numerically confirmed on 727 grids; adversarial search finds no failure away from same-axis collisions.
- **Refereed:** the lattice family \(v_{ij}=(1,N(3i+j+1)+[i=j=0])\) is not the mark configuration of any board on a twist whose rational torsion has order at most two. Twists with 3-torsion are not covered.
- **Refereed:** on the equal-mark locus (10), \(W=D_r+D_c\ne O\). At singleton primes \(Z_{00},D_r,W\) have formal depths \(n,3n,\ge6n\), so at marked rank two \(\sum n\log p<\tfrac12\log(112\,h/\mu)\) over these primes.
- **Refereed; Prior floor \(0.074\):** if good primes at which 12 kills all reductions carry half of \(S\), then \(h/\mu<500\,000\) at marked rank two, with a relation basis of sup-norm \(\le577\,350\).
- **Refereed; Prior floor and Prior scalene-packet rank theorem:** in \(S>T\) at marked rank two, \(h/\mu<\max(500\,000,339/\delta)\) outside the residual \(\mathcal R_\delta\) of (13). \(\mathcal R_\delta\) lies in the small-class sector counted by (C2).
- **Refereed, combinatorial; enumeration cross-checked three ways:** among the 203 congruence cuts on six labels, \(K\le D/4\) and \(K\le\frac32m\); exactly twelve cut shapes have positive weight bound and miss all complete packets on a prescribed axis.
- **Refereed, local only:** the adelic one-word construction of §4.
- **Written, outline-checked:** the generic-fibre independence of \(Z_{00},D_r,W\) on the specified curve, and finiteness of its rank-two specializations of bounded degree (Silverman, Northcott).

## What I did not check

- The axial lift (12) beyond replaying the author's script; I did not re-implement it.
- The Silverman specialization argument and the generic-fibre positivity in detail.
- The realizability claims of §1 (digit test sufficiency) in general; only the specific table was recomputed.
- The exact inverse for a fixed twist (§5, "at most four ordered boards") and identity (12f), beyond reading them.
- The Lean theorem `mark_ne_neg` was not rebuilt; it is in the library under CI. (12a) does not need it.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`. The GP script fixes its random seed, so its output is deterministic.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 python3 -B barrier/programme-b/part6_local.py                                    # author's replay, under 1 s
nice -n 19 gp -fq reviews/programme-b/part6_check.gp < /dev/null > "$scratch/gp.out"        # about 75 s, 13 MB
diff "$scratch/gp.out" reviews/programme-b/part6_check_gp.out && echo identical
nice -n 19 python3 -B reviews/programme-b/part6_check.py > "$scratch/py.out"                # under 1 s, 12 MB
diff "$scratch/py.out" reviews/programme-b/part6_check_py.out && echo identical
rm -rf "$scratch"
~~~
