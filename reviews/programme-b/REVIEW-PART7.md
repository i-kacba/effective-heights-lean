# Referee report: Programme B, Part VII, and the obstruction page for cubes at rank two

Reviewed, as committed in `ca2cf59`:

- [`barrier/programme-b/PART7.md`](../../barrier/programme-b/PART7.md);
- [`barrier/programme-b/OBSTRUCTION.md`](../../barrier/programme-b/OBSTRUCTION.md);
- `part7_checks.py` and `part7_eliminants.py`.

Neither document has changed on main since. Adversarial review, as requested.

**Status of the external sources the page cites:**

- **Unrefereed:** Coupled Packets IV and V (the census, the alternating-cycle construction and the 41-leaf ledger).
- **Refereed after `ca2cf59`, no defect:** Gram model II and III (`classical/rank2-uniform/PART2.md`, `PART3.md`), in `9f3e663`. See [`REVIEW-PART2`](../rank2-uniform/REVIEW-PART2.md) and [`REVIEW-PART3`](../rank2-uniform/REVIEW-PART3.md).
- **Refereed earlier:** Rank-two Classes and Programme B I–VI.

## Verdict

**No clear mathematical defect in Part VII.** I could not break any of the four claims. Every proof step I was asked to check holds. Every exact computation is reproduced by my own code, written from the definitions:

- my eliminant polynomials are identical to the author's;
- the local tests of claim (i) pass on 17 \(p\)-adic boards;
- the class-68 branch is confirmed at 29 and at the real place.

**What needs repair is wording, almost all of it on the obstruction page and in the README row:**

- **The README row understates claim (i).** The bound (4) on the paid singleton mass is uniform over all boards at marked rank two, not only "for a fixed lattice".
- **The README row misstates the exponent.** It is \(p^{2u}\), with \(u\) the crossing excess, not \(p^{2n}\) in general.
- **The obstruction page gives several mechanism rows a single "Proved here" label.** Some of their content is refereed elsewhere. One part rests on an unrefereed construction, and one sentence is a sketch.
- **The opening of the obstruction page presents the class-68 word as "the first separated local case".** It should present the \(22\) collision as a *type*, with the class-68 branch as a local model of it. That wording is true whether or not a later 3-adic exclusion of the ratio \(7:13\) holds.
- **Part VII itself never asserts a rational board with this word** (§4 below).

| Claim | Verdict | Evidence after this review |
|---|---|---|
| (i) Fermat projection (3): \(p^{2u}\mid N(d_1^3+d_2^3+d_3^3)\), nonzero; parallel case | **Correct** | Refereed. Proof re-derived. Local tests on 17 \(p\)-adic boards, \(p\in\{5,11,17,19,31\}\) |
| (i) Nonvanishing of the norm (Fermat over \(\mathbb Q(\omega)\)) | Correct; classical | Published theorem (Euler, Gauss). Part VII's own proof via ranks and the reduction at 7 also checks |
| (i) Global credit (4): \(\sum b_p\log p\le162\log M(Q)\) | **Correct, and uniform** (no fixed lattice needed) | Refereed |
| (i) \(b_p=s_p\) for a single divisible cell and for three separated pairs | Correct | Refereed. Part VI (1) checked by hand; 13 single-cell and 4 separated boards |
| (i) Small-prime loss \(\le3\log210\) | Plausible, generous | Checked in outline only |
| (i) Augmented ratio test: \(Q<\max(10^7,339/\delta)\) off \(\mathcal R'_\delta\subseteq\mathcal R_\delta\) | Correct | Refereed; constants recomputed. Prior inputs as in Part VI |
| §1: triples, fibre (1), real nonuniqueness, tripling, (2) of degree 48 | Correct | Refereed. Identities checked symbolically; (2) recomputed independently |
| (ii) Class-68 branch (6)–(9) | **Correct** | Refereed. Exact symbolic check, 29-adic solution for \(n=1,2\), real solution at three radii, matrix (9) recomputed |
| (ii) Approximation by rational rank-two tuples with (8) exact | **Correct as stated** (approximants, not boards) | Refereed. Congruence inputs (generator, formal units 16, 19, annihilators, index 6) recomputed |
| (ii) "Each fixed kernel eventually fails" | **Proved** | Refereed. The nontorsion input is verified for all four outside central marks |
| (iii) Eliminants: degree 195 \((1,1,3,62,128)\), 264 \((78,186)\), 190 \((62,128)\); (2) degree 48 | **Correct** | Exact computation, recomputed by an independent derivation from the label arrays. Polynomials identical to the author's (hash match) |
| (iii) Caps \((4,4,1;1,9,4;1,1,100)\) on the first array | Correct | Recomputed with my own Eisenstein code |
| (iv) Chart (12)–(13) | Correct, as a criterion | Refereed. Algebra checked on actual rational pairs |
| (iv) Pinned family (14): collision tests | Correct for \(N=1,3,1000\) (exact) | "Passes the cited finite tests" rests on **unrefereed** Coupled Packets IV §5 |
| (iv) Unpaid shapes \(22,23,32,22+11\) | Correct | Refereed: Part VI table plus (3)–(4) |
| (iv) Separated-branch scope; ratio list \(\max(a^2,b^2)<2/\eta\) | Correct | Refereed. The height floor used is cited, not re-derived |
| Obstruction page | Content accurate; **labels and opening need repair** | Corrections listed at the end |

## 1. Claim (i): the Fermat projection and the global credit (priority 1)

**The derivation.** The proof is correct, step by step:

- **Logarithm expansions.** On \(y^2=x^3+1\) the formal expansions hold with integral coefficients, also at 2 and 3: \(w=z^3+w^3\), \(1/y=-z^3(1+O(z^6))\), \(x=z^{-2}v\) with \(v^2=v^3+z^6\). I recomputed the formal logarithm of \(y^2=x^3+c\): it is \(z+\tfrac37cz^7+\tfrac{15}{13}c^2z^{13}+\dots\), with only exponents \(\equiv1\bmod6\). So \(v(l-z)\ge7n-v_p(7)\ge3n\) at the stated depths.
- **The trace equation.** On a product-one packet \(e_2(y)+B=0\), i.e. \(\sum1/y_i+1/(y_1y_2y_3)=0\) after normalisation. This gives \(\sum z_i^3=O(p^{9n})\), hence \(v(\sum l_i^3)\ge5n\).
- **Cramer's rule.** For \(W,P_1,P_i\) in \(R^2\), \(\det(P_1,P_i)\,W-d_iP_1+d_1P_i=0\). Applying the logarithm gives \(d_1l_i-d_il_1=-\det(P_1,P_i)\,l_W\), of valuation at least \(n+2u\). The logarithm kills every torsion tag, and \([\zeta]\) acts on it by the embedding fixed by the action \(x\mapsto\zeta x\).
- **Cubing.** The cross terms have valuation \(\ge2n+n+2u\). With \(v(l_1^3)=3n\) exactly, this gives \(v(\sum d_i^3)\ge2u\) at the chosen prime of \(\mathbb Z[\omega]\). The conjugate is integral, so the norm keeps the exponent; at an inert prime the exponent doubles.
- **The parallel case.** \(a\,l_i=\det(P_i,J)\,l_W\) with \(a=\det(W,J)=\lambda\det(P_i,J)\ne0\). This also covers the case where every \(d_i\) vanishes.
- **\(W\) is not torsion.** Its depth \(n+2u\) exceeds \(v(p)/(p-1)\) under the stated thresholds.
- **The size bound.** \(|d_i|\le2\gamma Q\) by the refereed minor bound, so \(I\le9(2\gamma Q)^6\); in the parallel case \(N(a)\le4\gamma^2Q^2\).

**Nonvanishing.** The equation \(X^3+Y^3+Z^3=0\) has only trivial solutions over \(\mathbb Q(\omega)\). This is classical (Euler, Gauss; e.g. Hardy and Wright, ch. XIII). Part VII also gives its own proof, which is correct:

- the traces of \(P\) and \([\omega]P\) are rational, hence torsion;
- so \([\sqrt{-3}]P\) is torsion;
- reduction at a prime above 7 bounds the torsion by \(\#E(\mathbb F_7)=9\).

The author's script checks the nine points over \(\mathbb F_7\). Coupled Packets V §2 gives a third, independent check.

**"Fixed lattice" and uniformity.** Bound (4) is **uniform**. For every board at marked rank two, each of the at most \(6\cdot54\) pairs \((L,W)\) gives one integer \(I\le M(Q)\). Assigning each prime to a maximizing pair gives \(\sum_pb_p\log p\le162\log M(Q)\). No fixed lattice is needed for the \(O(\log(h/\mu))\) statement. A *fixed* relation kernel gives more: the integers \(I\) are then fixed, so the paid depth is bounded by a constant independent of the twist. This is what Part VII's sentence "a fixed rank-seven kernel bounds the total depth" says.

The README row's "for a fixed lattice the accumulated singleton mass is \(O(\log(h/\mu))\)" mixes the two statements and understates the result. See (b1).

**\(b_p=s_p\).** I checked by hand that Part VI (1) gives \(s_p=\min(\sigma,\tfrac12\max a)-g_\tau\), as follows.

- **Single divisible cell.** \(g_\tau=0\) for every transversal, and \(s_p=\min(n,U/2)\). This equals the crossing excess \(u=n-k\), with \(k=(n-U/2)^+\).
- **Three separated pairs on the diagonal.** \(s_p\le\min(n,\tfrac12\max(U_i+U_j))\), which is the \(u\) of the swapped packet with the largest \(U_i+U_j\).

The list of remaining unpaid top-level shapes, \(22,23,32,22+11\), follows from Part VI's refereed table.

**Local tests (my code, `part7_check.gp`, section E).** I built genuine local cube boards with \(v_p(\Delta)=6n\) exactly and computed the following directly:

- the marks, from \(x^3=64\prod\text{arms}\) and \(y=4(\text{row}+\text{column}-s_1M)\);
- their pole depths;
- their \(p\)-adic logarithms, by multiplying into the formal group;
- the preferred sums \(W\), by the group law over all phases available in \(\mathbb Q_p\).

The boards: 13 with a single divisible cell (\(p=5,11,17,19,31\); \(n\le3\); \(k=0,1,2\)) and 4 with three separated pairs. In every case:

- the corner and its opposite block have depth \(n\), and the neighbours have depth \(k\);
- \(v(\sum l_i^3)\ge5n\); it is in fact exactly \(9n\) in all 17 cases;
- the best preferred sum has depth \(\ge n+2u\), often with equality;
- \(s_p\) from Part VI (1) equals \(u\);
- \(\log W=\log Z_a+\zeta\log Z_b\) to working precision, which confirms the CM-embedding convention;
- in a model rank-two lattice (logs written as \(a+b\theta\bmod p^N\)), \(v_p(N(\sum d_i^3))\ge2u\), or \(\ge4u\) at inert primes.

What this tests numerically is the local input. The divisibility itself then follows by algebra.

## 2. Claim (ii): the class-68 branch (priority 2)

**Exact checks** (section A of my script, symbolic in \(t,b\)).

*The board.*
- All nine marks satisfy \(y^2=x^3+16\Delta\) identically.
- The block entries are \(t(1,10;b,b+9)\). The outside entries are \(t+1,\,bt+1,\,4,\,4+9t,\,5\).
- \(s_1=5+(b+10)t\), \(s_2=Ht+bt^2\), \(s_3=4bt^2\), and \(\Delta/t^2\to D_0=H^2-80b\).
- \(D_0(b_0)=41579489/18769\) is positive and a 29-adic unit.
- \(10b_0/(b_0+9)=(13/7)^3\).

*The central (\(t\to0\)) marks.*
- Only \(Z_{22}\) is a pole; the eight other normalized marks have finite nonzero limits.
- The ordinary pairs \((00,11)\) and \((01,10)\) are exact opposites at \(t=0\). The pairs \((02,12)\) and \((20,21)\) are opposite only modulo 29, with ordinate sums \(8(-10-b_0)\) and \(32(-10-b_0)\), as the text says.
- After negating row 2, the four outside ordinates are \(4(H-10s)\) at \(s=1,b_0,0,-9\), pairwise distinct.

*Reduction mod 29.*
- \(16D_0=1088\lambda^6\) has exactly the solutions \(\lambda=\pm25\) mod 29.
- \(E_{68}(\mathbb F_{29})\) is cyclic of order 30, generated by \((25,3)\).
- With \(\lambda=25\), the discrete logs give exactly matrix (9). The other sign gives its negative, which changes nothing.
- The eight nonpole residues are distinct, of exponent 15. The rows are \(2,4,0\bmod6\).
- \(\bar A=5\), \(\bar B_1=24\), so \(G\) is a generator, and \(R=4A+5B_1\) has \((4,5)\equiv(1,2)\bmod3\).

*Global inputs.*
- \(30A\) and \(30B_1\) have formal parameters \(29\cdot16\) and \(29\cdot19\) modulo \(29^2\).
- The two sieve primes are prime, \(N_k=\#E_{68}(\mathbb F_{\ell_k})\), and \(N_k\) kills both generators.
- \(\gcd(N_1N_2,145)=1\) and \(\gcd(72N,30)=6\).

**The branch itself** (section B). At 29, for \(n=1,2\) and \(r=2\cdot29^n\), a secant iteration in \(b\) on \(7l_{S_1}-13l_{S_2}\) converges, with \(v(b-b_0)=6n\). The group-law word \(7S_1-13S_2\) is then zero to the working precision \(29^{80}\). Depths are \(n\) for \(Z_{22}\) and \(3n\) for \(S_1,S_2\); the eight other marks have unit coordinates. Congruence (5), \(7x(Z_{00})\equiv13x(Z_{01})\bmod29^{3n}\), holds. The nine entries are distinct, with valuations \(3n\) on the block and 0 elsewhere.

At the real place, for \(r=0.2,0.1,0.05\), the analogous solution exists with \(b(t)-b_0\approx167t^2\). The entries are positive and distinct, and \(7S_1-13S_2\) has \(|x|>10^{145}\) at 60 digits.

**What the approximation statement asserts, and what it does not.**

*Rational objects:*
- nine points of \(E_{68}(\mathbb Q)\), in \(\Lambda=\langle A,B_1\rangle\);
- generated rank exactly two;
- the word (8), \(7(Z_{00}+Z_{11})=13(Z_{01}+Z_{10})\), holds exactly;
- prescribed residues mod \(72\Lambda\) and at the two sieve primes.

*Local objects:*
- one 29-adic board at one depth \(n\) and one real board, on the branches (6)–(8);
- the rational points lie within a prescribed 29-adic precision and real tolerance of these local marks.

*Not asserted:* that the nine rational points form a board. They satisfy the six packet (trace) equations only to the prescribed precision, at those two places, and nowhere is a rational cube grid produced. Six of the seven relations vary with the precision.

The proof is correct:
- \(E(\mathbb Q_{29})\cong\mathbb Z/30\times\mathbb Z_{29}\) is procyclic, generated by \(G\).
- \(72N\mathbb ZG\) is dense in its index-6 subgroup.
- The row targets match \(R,-R,0\) modulo 6.
- Multiples of a nontorsion point are dense on the connected real circle, also within any congruence class.
- The substitution \(Z_{11}=13U-Z_{00}\), \(Z_{10}=7U-Z_{01}\) preserves residues and the exact word.

**"Each fixed kernel eventually fails" is proved.**
- If the corner and \(S_2\) have dependent coefficient vectors, the valuation of their log ratio would be fixed, but it equals \(2n\).
- Otherwise a fixed multiple \(\delta e\) of every mark is an integer combination of two points tending to \(O\). So the eight central marks would be torsion.
- My script checks that all four outside central marks are nontorsion: PARI `ellorder` of \((x^3,x^3y)\) on \(y^2=x^3+16D_0x^6\), and \(y^2/B\notin\{0,-3,9\}\). The text needs only one.
- The argument needs agreement better than \(3n\) and depth \(n\to\infty\). It says nothing for bounded \(n\), and nothing about varying kernels. The text says both.

## 3. Claim (iii): the eliminants (priority 3)

I derived all four equations from the label arrays with my own affine group law (section D). First I checked two identities against the generic group law:
- the tripling ordinate formula;
- the Cayley duplication formula.

Then I checked that each array has the stated packets:
- array 1: \((R,J,R)\) with \(J=R+3V\), and middle column \((6V,J,-(R+V))\);
- array 2: last row \((-V,-(A+2V),-5V)\), and middle column \((6V,A+5V,-(A+2V))\);
- array 3: last column \((J,R,R)\) with \(V=R-J\) and \(A=3V-R\);
- the two determinant-ten survivors contain packets \((R,R,-5V)\) and \((R,4V,2V)\), with \(V=(0,1)\) and \((-2,-2)\) (`part7_check.py`).

| Equation | Degree | Irreducible factors | Rational roots | Hash vs author |
|---|---:|---|---|---|
| Array 1, \(y(3(R+V))=y(2R+J)\) on (10) | 195 | \(1,1,3,62,128\) | \(1,\ 1/2\) | identical |
| Array 2, identity (11) on \(A+2V,3V,-(A+5V)\) | 264 | \(78,186\) | none (no root of degree \(\le2\)) | identical |
| Array 3, trace of \((A,6V,2V-A)\) | 190 | \(62,128\) | none | identical |
| (2), \(f(5V)f(4V)^2f(2V)^2=1\) | 48, leading coefficient 269 | irreducible; coprime to \(t^{25}-t\) mod 5 | none | — |

"Identical" means the monic polynomials agree: their values at 2 modulo \(2^{61}-1\) coincide.

The two roots of array 1 are degenerate:
- at \(z=1\), \(J=R\);
- at \(z=1/2\), on \(y^2=x^3+8\), \(J-R=(-2,0)\) has order 2.

Identity (11) is re-derived from \((y-b)^3=m^3(y^2-B)\). The three arrays pass the signed-pair and rectangle predicates, so they really need the eliminants.

The singleton caps \((4,4,1;1,9,4;1,1,100)\) of array 1 are recomputed with my own Eisenstein arithmetic. They exclude every integral-depth singleton at \(p\ge5\) on that array, since 5 is inert and \(5^4\nmid100\).

My signed-pair predicate tests membership in the \(\mathbb Q\)-span of the packet relations. The author shows these quotients are torsion-free, so this equals \(\mathbb Z\)-membership. It reproduces the short-word table: \((6,6,6,0)\), \((1,1,1,0)\), \((5,3,3,0)\), \((3,3,3,0)\). The inputs are the author's transcription of the unrefereed Coupled Packets IV output; only the predicates are re-implemented.

## 4. Claim (iv), the obstruction page, and what Part VII asserts about rational boards (priority 4)

**The chart (12)–(13).** It is correct. For actual rational pairs on \(y^2=x^3+1088\) and \(y^2=x^3+4672\) (generators and their sum and double), \(k=y_V^2/x_V^3\) and the scaling \(\lambda=y_V/x_V^2\) give \(V=(k,k^2)\), \(A=(uk,vk^2)\) on \(y^2=x^3+k^3(k-1)\). It is a necessary test plus a reconstruction criterion. Its success on large arrays is open, as stated.

**The pinned family (14).** For \(N=1,3,1000\), with primes \(5,11,17\), \(k=2\), \(L=101\), exact tests confirm:
- the residues \(v_i\equiv(\varepsilon_i,0)\bmod M\) (pins exempt) and the real-log numerators modulo \(L\);
- no signed-pair label collision;
- no packet word with coefficients \(\le4\);
- no sum or difference of two slots parallel to a third;
- no repeats or opposites;
- the largest vector exceeds nine times the next;
- the generated determinant grows (\(10^{49}\) to \(10^{55}\)).

The statement that it "passes the cited finite tests" is inherited from the alternating-cycle proof of Coupled Packets IV §5, which is **unrefereed**.

**Part VII never asserts a rational board with the word \(7:13\).** I read every occurrence:
- The summary says relations "approximate both places … to every prescribed finite precision".
- §3 says "the approximating rational marks satisfy the trace equations to the requested precision there. An exact rational cube grid would have to satisfy those equations as identities".
- §4 says "with seven global relations at finite precision".
- §5 says "There is no known least datum passing all arithmetic tests", and "the local example has no assigned global \(S,T\), class height or residual-set membership".

One sentence of §5 says that \(13\equiv7\bmod3\) "passes the ordinary Cayley descent congruence". This is literally true, but it would be incomplete if a finer 3-adic condition (mod 9) is later proved; it asserts no board.

**Obstruction page, row by row** (labels at `ca2cf59`):

| Row | Content | Label as committed | Correct label |
|---|---|---|---|
| Opening "Open" | Accurate | Open; census "awaiting referee" | Right. Add that three of the 41 leaves are independently excluded (now refereed) |
| Opening "Proved here" | Accurate, but "first separated local case" is ambiguous and ties the page to the 7:13 word | Proved here | Refereed; reword (correction 2) |
| Diameters, determinant, residues | Approximant statements right; the box emptiness and Gram witness come from elsewhere | Proved here | Split: proved here (approximants); refereed elsewhere (boxes, with Prior row residues; Gram witness, now refereed and stronger) |
| Finite sieve | Accurate | Proved here | Proved here *relative to the unrefereed* Coupled Packets IV §5 |
| Opposites, (12a), signed pairs | Accurate | Proved here | Right for the approximants. The inputs are Lean (opposites) and refereed ((12a)) |
| \(n,3n,6n\), rectangle depth, Fermat norm | Accurate: none of their premises occurs on the branch | Refereed inputs / proved here | Refereed (Part VI; Gram model II, refereed after `ca2cf59`; Part VII) |
| Gap, order, ratio | Accurate except "a multiplier 30 can pay this prime", which is a sketch with no constants; "membership is unverified for any physical board" is odd | Proved here | Proved here, with the multiplier-30 sentence downgraded to a remark |
| Closing "Open" | Accurate | Open | Right |

## 5. Findings

**(a) Clear defects.** None.

**(b) Wording repairs.**

1. **README row of Part VII, item (i).** It says "a crossing packet gives a preferred sum `W` of depth at least `3n` … `p^(2n)` divides the norm … so for a fixed lattice the accumulated singleton mass is `O(log(h/μ))`". Depth \(3n\) and \(p^{2n}\) hold only when the neighbours are not poles (\(k=0\)). In general the depth is \(n+2u\) and the divisibility \(p^{2u}\), with \(u=s_p\) in the paid patterns. The bound is uniform, not per lattice. The replacement is in the paste-ready row below.
2. **Obstruction page.** The exact wording is listed at the end of this report.

**(c) Weak concerns.**

1. **The small-prime loss** \(\le3\log210\) at \(2,3,5,7\) is argued in one sentence. I checked it in outline only. It is generous: by my reading, the losses at 5 and 7 are zero.
2. **"A multiplier 30 can pay this prime with its own height cost".** Part VI (9) with 30 in place of 12 would apply, but its constants are not computed. The sentence should say so.
3. **The \(22\) type keeps the uniform problem open.** (3) needs a whole pole transversal, and the \(22\) block never has one. The ratio-list bound (\(\max(a^2,b^2)<2/\eta\)) controls only the share \(\eta\) of height carried by one ordinary pair. Both points are stated in Part VII.

**(d) Optional remarks.**

1. On every local board I built, \(v(\sum l_i^3)=9n\), not just \(\ge5n\). In fact \(\sum z_i^3=O(p^{9n})\) and \(l^3-z^3=O(z^9/7)\), so (3) holds for \(u\le3n-\tfrac12\mathbf 1_{p=7}\). This does not matter for the patterns used, where \(u\le n\).
2. Rational Fermat at exponent 3, and its \(\mathbb Q(\omega)\) form, are classical published results. In this project "Prior" means an input from the earlier attack, so "published (Euler; Gauss)" would be the better label.
3. Side observation from building the test boards: at \(p=7\) and \(p=13\) no residue pattern of a single divisible cell on a cube board exists, by a direct count over residues. The cube residues there are too few.

## What I did not check

- The census and the 41-leaf ledger of Coupled Packets V, and the alternating-cycle proof of Coupled Packets IV §5. These are unrefereed and outside this review.
- The independent flex-depth exclusion at \(\Delta=10\) (Coupled Packets IV).
- The (12c) orientation data of array 1 (\(Z_{20}=(-1,1)\), \(D_r=(1,0)\), \(W=(3,5)\)). I checked only that \(-5Z_{20}-8D_r+W=O\) is primitive.
- The Gram witness of Gram model II beyond reading its (now refereed) report.
- The rational height floor behind \(3m_0\le4h/\max(a^2,b^2)+.354\). I checked only the deduction from it.
- "Infinitely many inert primes allow the same local cube branches". This is plausible by Chebotarev; not checked.
- The small-prime loss \(3\log210\) beyond an outline.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`. My Python script needs only the standard library. The author's scripts need a Python with SymPy and cypari2, as `$PYTHON`.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 "$PYTHON" -B barrier/programme-b/part7_checks.py                               # author, about 2 s
nice -n 19 "$PYTHON" -B barrier/programme-b/part7_eliminants.py                           # author, about 2 s
nice -n 19 gp -fq reviews/programme-b/part7_check.gp < /dev/null > "$scratch/gp.out"      # about 2 s, 13 MB
diff "$scratch/gp.out" reviews/programme-b/part7_check_gp.out && echo identical
nice -n 19 python3 -B reviews/programme-b/part7_check.py > "$scratch/py.out"              # under 1 s, 13 MB
diff "$scratch/py.out" reviews/programme-b/part7_check_py.out && echo identical
rm -rf "$scratch"
~~~

The GP script fixes its random seed. The hash comparison with the author's polynomials can be repeated by evaluating the monic polynomials returned by `sympy_numerators()` in `part7_eliminants.py` at 2, modulo \(2^{61}-1\).

## Statements safe to put in the README

Paste-ready status-table row (replaces the unrefereed Part VII row):

> | II | Programme B, seventh report: the seven relations of rank two, and the first uncovered collision type. (i) At marked rank two, a whole transversal of poles of equal depth `n` and a preferred sum `W` of depth `≥ n + 2u` (`0 < u ≤ n`) on a crossing transversal give, with `d_i = det(W, P_i)` in the rank-two lattice over the Eisenstein integers, that `p^(2u)` divides `N(d_1³ + d_2³ + d_3³)` (non-zero: Fermat for exponent 3 over `Q(ω)`; a single minor norm in the parallel case). Hence, uniformly, primes with a single divisible cell or three separated row–column pairs carry singleton mass at most `162 log(9(2γ h/μ)^6) + 3 log 210` in total (`γ = 2/√3`; bounded for a fixed relation kernel), and the ratio test of the sixth report improves to `h/μ < max(10^7, 339/δ)` in `S > T` off a smaller residual. The mixed-block types still unpaid are `22, 23, 32, 22+11`. (ii) Three full-word determinant-six arrays (including the last provisional leaf) and the two determinant-ten survivors are excluded by exact one-variable eliminants (degrees 195, 264, 190 and 48), recomputed independently by the referee; with the unrefereed census of Coupled Packets V this closes all 41 torsion-free leaves at `Δ = 6`. (iii) For each fixed labelled lattice, all six packet equations on one explicit surface in two rational parameters (a necessary test; success on large arrays open). (iv) A local model of the `22` type in class 68: real and 29-adic branches of distinct cubes whose only pole at 29 has arbitrarily large depth, with the exact local word `7(Z_00 + Z_11) = 13(Z_01 + Z_10)`; rational rank-two nine-tuples on `y² = x³ + 1088` satisfy this word exactly and approximate both local boards to any finite precision, but satisfy the packet equations only to that precision (they are not boards), and every fixed relation kernel fails along the branch. No rational board is asserted. Uniform exclusion of rank two remains open; first unfinished determinants 7 (torsion-free), 4 (marked `C_2`), 3 (marked `C_3`) | **Refereed** (no defect; README and obstruction-page wording repaired). Inputs: Parts I–VI and the Gram-cone crossing lemma (refereed); Fermat for exponent 3 over `Q(ω)` (classical); Prior: floor `0.074` and scalene-packet rank theorem (ratio test only), one-repeat bound (§1 only); unrefereed: Coupled Packets IV §5 (family (14)) and the Coupled Packets V census | no hypothesis on any anomalous index | [`barrier/programme-b/PART7.md`](barrier/programme-b/PART7.md), [`reviews/programme-b/REVIEW-PART7.md`](reviews/programme-b/REVIEW-PART7.md), [`obstruction page`](barrier/programme-b/OBSTRUCTION.md) |

Safe statements with their evidence levels:

- **Fermat projection, refereed.** At marked rank two, take a whole transversal of poles of depth \(n\), and a preferred sum of depth \(\ge n+2u\) with \(0<u\le n\). Then \(p^{2u}\) divides the nonzero integer \(N(d_1^3+d_2^3+d_3^3)\), or a minor norm in the parallel case, and this integer is at most \(9(2\gamma h/\mu)^6\). The only external input is Fermat at exponent 3 over \(\mathbb Q(\omega)\), which is classical.
- **Singleton mass, refereed; uniform in the twist.** Primes whose pattern is a single divisible cell or three separated row–column pairs carry singleton mass at most \(162\log(9(2\gamma h/\mu)^6)+3\log210\) in total. The small-prime term was checked in outline.
- **Ratio test, refereed; Prior inputs as in Part VI.** In \(S>T\), \(h/\mu<\max(10^7,339/\delta)\) outside \(\mathcal R'_\delta\subseteq\mathcal R_\delta\). The Prior inputs are the floor \(0.074\) and the scalene-packet rank theorem.
- **Unpaid types, refereed.** The only top-level mixed-block types still able to carry unpaid singleton mass, beyond a bounded small-prime loss, are \(22,23,32,22+11\).
- **Eliminants, exact computation, independently recomputed.** The three named determinant-six arrays and the two determinant-ten survivors admit no rational rank-two board. Each exclusion uses only the stated packets and lattice relations.
- **Class-68 local model, refereed; exact and numerical checks.** In class 68, real and 29-adic branches of distinct cubes have a single pole at 29 of unbounded depth, with \(7(Z_{00}+Z_{11})=13(Z_{01}+Z_{10})\) exactly. Rational rank-two nine-tuples with this word approximate both local boards to any finite precision, and every fixed kernel fails along the branch. These tuples are not boards.
- **Chart, refereed (criterion).** Every fixed labelled lattice reduces to six explicit equations in two rational parameters, followed by reconstruction.

## Corrections for the obstruction page (exact wording)

1. **First paragraph.** Replace the paragraph with:

   > **Open.** No labelled array is known to pass all arithmetic tests, but the bounded census is incomplete: with the Prior packet inputs, the first unfinished full-word slices are \(\Delta=7\) for torsion-free marks (\(\Delta=14\) with word bound two), \(4\) for marked \(C_2\), and \(3\) for marked \(C_3\). At \(\Delta=6\) all 41 torsion-free late leaves are excluded by the census of Coupled Packets V, a written external computation awaiting referee; three of them, including the last provisional one, are excluded independently by exact eliminants of degrees 195, 264 and 190 (Part VII §4, refereed).

2. **Second paragraph.** Replace it with a version that does not depend on the fate of the word \(7:13\):

   > **Refereed (Part VII).** Uniformly at marked rank two, primes with a single divisible cell or three separated row–column pairs carry singleton mass \(O(\log(h/\mu))\): a whole pole transversal and a deep preferred sum make \(p^{2u}\) divide a nonzero Eisenstein norm (Fermat for exponent 3 over \(\mathbb Q(\omega)\)). The first collision *type* left unpaid by every current mechanism is a single mixed block of two row and two column labels (a \(22\) block); the types \(23\), \(32\), \(22+11\) also remain. A local model of the \(22\) type: in class 68 take additive cube values \(P_i-C_j\) with \(P=(t,bt,4)\), \(C=(0,-9t,-1)\), \(t=r^3\), \(b(0)=2197/137\). On a real branch and a 29-adic branch the nine entries are distinct cubes (positive on the real branch), the only pole at 29 is \(Z_{22}\), of arbitrarily large depth \(n\), and the local marks satisfy \(7(Z_{00}+Z_{11})=13(Z_{01}+Z_{10})\) exactly. For every finite precision there are nine rational points of rank two on \(y^2=x^3+1088\) within that precision of both local boards that satisfy this word exactly; their other six relations vary with the precision, and they satisfy the packet equations only to that precision, so they are not boards. Every fixed relation kernel fails along the branch. This is a local model of the \(22\) type, not a claimed rational survivor: nothing here asserts or excludes a rational board with this word.

3. **Row "Diameters, determinant and named residues".** Replace the label and text with:

   > **Proved here** (approximants); **refereed elsewhere** (boxes, Gram witness). The approximating nine-tuples (not boards) can have both \(q/h\to1\), generated \(\Delta\to\infty\), class-68 rows \(R,-R,0\bmod72\), and passing residues at both published sieve primes. The radius-1,728 boxes contain no board (Rank-two Classes, refereed, conditional on the Prior row residues). The stronger free Gram model has a separate witness; its referee shows that every local singleton allocation fails the joint determinant test, so in the leading model it is excluded as a Gram matrix (using the Prior floor \(0.074\)).

4. **Row "Finite inert-prime and real-log sieve".** Replace the label "Proved here" with:

   > **Proved here, relying on the unrefereed alternating-cycle construction of Coupled Packets IV §5.**

5. **Row "Opposites, (12a), signed pairs, triples and multiples".** Replace the label "Proved here" with:

   > **Proved here** (inputs: no opposites, Lean-verified; (12a), refereed).

6. **Row "\(n,3n,6n\), cross-axis rectangle depth, Fermat norm".** Replace the label "Refereed inputs / proved here" with:

   > **Refereed** (Part VI; Gram model II; Part VII).

7. **Row "Gap, order and ratio tests".** Replace "A multiplier 30 can pay this prime with its own height cost." with:

   > A residue test with multiplier 30 at 29, in place of 12 in Part VI (9), would apply; its constants are not computed.

   Replace "Membership is unverified for any physical board." with:

   > No physical board is known, and the local model has no global \(S\), \(T\), class height or residual-set membership.

8. **Optional, against understatement.** Add one line before the table:

   > **Refereed, uniform in the twist.** No two cell marks are opposite (Lean); the two diagonals of every additive rectangle have different sums (Part VI); on an equal-mark pair \(p^{2n}\) divides a fixed relation coefficient (Part VI); single divisible cells and three separated pairs carry \(O(\log(h/\mu))\) singleton mass (Part VII). None of these bounds \(h/\mu\) by itself.
