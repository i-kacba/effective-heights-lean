# Referee report: Programme B, Part IX, and re-audit of the obstruction page

Reviewed as committed in `6446569`: [`barrier/programme-b/PART9.md`](../../barrier/programme-b/PART9.md), with `part9_local.py` and `part9_sectors.py`. These files are unchanged on main since that commit.

The obstruction page is audited **as it stands now** (`13efe19`), as requested, since the author is rewriting it as the statement at the pause.

Both author scripts replay with exit 0 (6 s and under 1 s). My own scripts, `part9_check.gp` (17 checks) and `part9_check.py` (4 checks), pass.

## Verdict

**No clear mathematical defect.** I could not break any of the four claims of Part IX.

**My corrections to Part VIII and to the page are all applied** (`6446569` and `7f8cdba`):

- **Part VIII:** the Prior floor (0.354 Prior, or 0.677 with thresholds 148 and 509), the provenance of the rows, "a word compatible with (1)", the sentence about 2, and the README caveat for 10:1. The same constant is corrected in Part VII §5.
- **The page:** the frontiers, the referee labels, the class-68 label and threshold, the 13:7 note and the 10:1 caveats, "at 29 or 401", Gram model IV, the mass-sector wording, and a new "obstruction family" section.

| # | Claim | Verdict | Evidence after this review |
|---|---|---|---|
| 1 | The eight class-68 words, and the two extra ones, have exact grids of nine distinct cubes over \(\mathbb Q_3\) and \(\mathbb Q_2\) in the required cosets, with the zero-row marks different in \(E_2/E_3\) | **Correct** | Refereed. Two certificates rebuilt with my own code from the lemma: \((10,1)\) at 3 and \((10,1)\) at 2 with \(R'\). A third rebuilt: the \(5{:}1\) counterpart at 3. All 26 replayed by the author's script |
| 1′ | How exactness is certified | Construction plus a one-variable contraction | See §1 |
| 2 | Simultaneous approximation for \(10:1\) at \(2,3,401,\infty\) and both sieve primes | **Correct**, worded as approximation everywhere | Refereed. Step \(G=144A\), its depths, the new second-sieve rows, the coprimality recomputed |
| 3 | Uniform in the twist: \(a\equiv b\pmod{2^{3e}}\) at 2, \(\pmod{3^{3e-1}}\) at 3; \(5:1\) grids with unrestricted rows | **Correct** | Refereed. Integration step and the dyadic evenness re-derived. Depth formula and ratio congruences confirmed exactly on two genuine grids |
| 4 | \(h/\mu\ge9\) (torsion-free), \(\ge6\) (marked torsion), conditional on the census | **Correct as a conditional theorem.** The planar lemma (5) is unconditional and sharp | Lemma refereed, exact independent enumeration. The board statement is conditional (§4) |

## 1. The local certificates (claim 1)

**How exactness is certified.** The grids are exact solutions over \(\mathbb Q_p\), not only to finite precision. There are two ingredients.

- **The six packet equations hold identically by construction.**
  - Set \(P_i=P_{R_0}(C_i)\), the point with Cayley reading \(f(R_0)f(C_i)\).
  - Set \(Q_j=-P_{P_i}(C_k)\), with reading \(1/(f(R_0)f(C_i)f(C_k))\), symmetric in \(i,k\).
  - So every transversal product is 1, for **every** choice of \(C_0,C_1,C_2\).
  - Formula (2) puts the point on the curve: I checked \(Y^2-B=x_R^3(1-Bu^2)/(1+y_Ru)^2\). Its cube root is unique over \(\mathbb Q_2\) and \(\mathbb Q_3\), which contain no nontrivial cube roots of unity.
  - My run confirms this: all six traces are \(p\)-adic zeros at the root *and at an arbitrary* \(C_0\).
- **The word holds at the unique fixed point of a one-variable contraction.**
  - Equation (3) has the unknown \(\ell(C_0)\).
  - Its "Jacobian" is \(b-aJ'_{R_0}\), where \(J'\) has valuation \(\ge2(e-1)>0\). So it is \(\equiv b\), a unit.
  - This is Hensel in one variable with Jacobian \(b\).

The finite-precision computation only *locates* the fixed point (\(3^{110}\), \(2^{260}\) in the author's run). That precision is enough to separate the nine cell disks. It also certifies the cube classes and the sixth-power class of the discriminant.

**My two rebuilt certificates** (`part9_check.gp`, section A). Independently of the author's digit-by-digit scheme, I solved the word by a secant iteration on the group law, starting from two arbitrary points of \(E_e\).

| Place, word, base | Root \(z(C_0)\bmod p^9\) | Word residual | Traces | Cosets and depths | Reconstructed grid |
|---|---|---|---|---|---|
| 3, \((10,1)\), \(R\), \(e=2\) | **6201** (table: 6201) | zero to precision 300 | all six zero (precision \(\ge239\)) | \(C\subset E_2\), \(P-R\), \(Q+R\in E_2\); \(z(C_0)\) depth 2, \(z(C_1)\) depth 3 | nine distinct cubes, sixth-power class right, forward marks equal the grid up to the global sign |
| 2, \((10,1)\), \(R'=R+72A\), \(e=5\) | **320** (table: 320) | zero to precision 600 | all six zero (precision \(\ge439\)) | rows in \(E_5\)-cosets; \(z(C_0)\) depth 6 | as above |
| 3, \(5{:}1\), \(R_0=T_2+C_*\) on \(B=17\) | **11592** (author: 11592) | zero | zero | \([4]R_0\in E_2\) | as above |

I reconstructed the grid from the readings with my own implementation of the inverse Cayley chart. It factors the readings as \(a_i/b_j\), takes nodes \(ts/(ts-1)\), and normalizes the differences. At 3 the readings lie in \(\mathbb Q_3(\sqrt{17})\), and the output lies in \(\mathbb Q_3\).

The decisive check is forward. From the reconstructed cube values, the four-arm and ordinate formulas, scaled by the sixth root of \(16D/17\), return the constructed marks exactly. The global sign is the choice of isomorphism.

The other 23 certificates are replayed only by the author's script; that list includes the two extra words \((14,5)\), \((14,-13)\) and the remaining twist classes.

## 2. Simultaneous approximation for \(10:1\) (claim 2)

I recomputed:

- **Depths of \(G=[144]A\).** Depth 5 at 2, so it generates \(E_5\), and depth 2 at 3. Also \(67G=24[402]A\) has depth one at 401.
- **First sieve prime.** \(144A\) still has the odd order \(h_1\).
- **Second sieve prime.** The group is cyclic and \(\operatorname{ord}(144A)=h_2/2\). The new rows \(X,Y,Z\) are on the curve, nonflex, with packet trace zero. \(X+Y\) has order 3, and \(X\), \(Y+R'\), \(Z-R'\) are killed by \(h_2/2\).
- **Coprimality.** \(h_1\), \(h_2/2\) and \(67\cdot401\) are pairwise coprime and prime to 6.

**Why the change was needed.** \(R'\) gives \(e=5\) at 2: \(9R'\) has depth six, whereas \(9R\) has depth four. Meanwhile the odd-order step \(144A\) only generates \(E_5\) at 2. The even order of \(72A\) at the second sieve prime would block CRT with 2-adic digits, which is why the step and the second-prime rows were replaced. The construction is then the Part VII and VIII argument with one more place.

**Wording.** Every sentence about it is worded as approximation:
- the summary: "approximated only to the requested precision. No rational board or mass share is claimed";
- §1 closing: "A positive lower bound on the global mass … does not follow";
- §2: "They satisfy the packet equations at the analytic places only to the requested precision. No rational board or global mass share is claimed";
- the README row and the page say the same.

## 3. The uniform congruence (claim 3)

**The integration step** checks:

- **Expansion.** Translating \(-P\) by a formal point gives \(x(-P+S)=x_P-2y_Pz+O(z^2)\) with integral coefficients, since \(dx=2y\,\omega\). The chord denominator \(v-x_Pz^2\) is a unit.
- **The integrand.** With \(t=z/x_P\), the integrand \((x_P/x(-P+S))(\omega/dz)\) is \(1+2y_Pt+\cdots\). Here \(\omega/dz=1+O(z^6)\) has no linear term.
- **Integration.** Integrating gives \((z/x_P)(1+y_Pt+\sum_{j\ge2}c_jt^j/(j+1))\).
  - At \(p=2\) the linear coefficient is even, so it integrates to the integral \(y_Pt\). No digit is lost, as claimed.
  - The terms with \(j\ge2\) lose at most \(v_p(j+1)\le(j-1)d\).
- **Logarithm.** \(\ell(S)/z(S)=1+O(z^6)\) has odd denominators at 2.
- **Exponentiation.** It converges since \(v_p(6K)+d>1/(p-1)\).
- **Complementary pole.** \(\log f(C)=2K/y(C)(1+o(1))\) gives \(d_i=3n-v_p(3)\).

**The six-packet deduction.**
- Each outer sum has depth \(m_{ij}=u_i+3\,\mathrm{depth}(C_k)-v_p(3)\).
- Then \(P_i-P_j=S_{ik}-S_{jk}\in E_{D+\min u}\).
- So the \(u_i\) agree and \(x(P_i)/x(P_j)\equiv1\pmod{p^D}\), with \(D=3e-v_p(3)\).
- Hence \(a\equiv b\pmod{p^D}\).

**Exact confirmation on genuine grids.** I tested this on the two grids of §1, taking the complementary zero row as \(C\).

- **At 3** (\(u=0\); \(C\)-depths 2, 3, 4):
  - the six depths are \((11,8,11,5,8,5)\), exactly \(3\,\mathrm{depth}(C_k)-1\);
  - \(x(P_i)/x(P_j)-1\) and \(z(S_{ij})/z(S_{ji})-1\) have valuations \((5,5,8)\ge D=5\).
- **At 2** (\(u=7\); \(C\)-depths 6, 7, 8):
  - the depths are \((31,28,31,25,28,25)=7+3\,\mathrm{depth}(C_k)\);
  - both ratios have valuations \((19,19,22)\ge D=18\).

So the theorem holds there with the predicted exponents, including nonunit abscissae at 2.

**The counterpart.** The 3-adic twists with a point of order two fall into four sextic classes, \(\pm1\) and \(\pm27\). This uses unit cubes \(\pm(1+9\mathbb Z_3)\) and \(1+9\mathbb Z_3\) as the sixth powers of units. \(T_2\) exists on \(B=17\), and my independent \(5{:}1\) certificate matches.

The statement "with unrestricted rows" is the correct qualifier: on class 68 the row classification forbids this placement. The 13:7 grid on \(B=17\) has \([6]R_0\) of depth three, which is incompatible with a nonzero class-68 row. This locates the class-specific step, as the report says.

## 4. The sector statement (claim 4)

**Lemma (5)** is correct and sharp. After reduction the form is \(m^2+2tmn+cn^2\) with \(0\le t\le\frac12\) and \(c\ge1\).
- Setting \(c=1\) lowers lengths, keeps the minimum and keeps the determinants.
- With norm \(<12\), the coordinates satisfy \(|m|,|n|\le3\).
- For fixed vectors, the larger of two affine functions of \(t\) is minimized at an endpoint or at their crossing.

My exact enumeration (`part9_check.py`, written separately) gives minima exactly **9** for \(|\det|\ge9\) and **6** for \(|\det|\ge6\). The 9 is attained at \(t=0\) by \((3,0),(0,3)\), and also at \(t=\frac12\) by \((-3,0),(-3,3)\). The 6 is attained at \(t=\frac14\) by \((1,2),(2,-2)\).

The lemma is unconditional geometry of numbers. The comparison with \(9\sqrt3/2\) and \(3\sqrt3\) from Hermite is right.

**Which determinant bounds the board statement uses.**

- **Free.** \(\Delta\le8\). This needs the census through 8 (Coupled Packets V–VI, **unrefereed**) and the refereed exclusions over \(\mathbb Q_5\) (the 37 labels at 7) and \(\mathbb Q_{11}\) (the 10 at 8).
- **Marked torsion.** \(\Delta\le5\). This needs the \(C_2\) census with the refereed \(\mathbb Q_{11}\) exclusion of its 56 labels, and the \(C_3\) census with its flex-translation exclusion of the last two leaves (**unrefereed**). Only \(C_2\) and \(C_3\) occur at rank two.
- **What the census imports.** The earlier attack's scalene rank-one and six-shape results (Prior), the no-opposites theorem (Lean), Olson's classification and PARI rank bounds.

The heights are those of the free parts, since torsion offsets do not change canonical heights. So (5) applies with \(Q=h/\mu\), the lattice generated by the free parts, and \(\Delta\) measured in it.

**The sentence I would sign:**

> Conditional on the bounded census of Coupled Packets V–VI (unrefereed; it imports the earlier attack's scalene rank-one and six-shape results) and on the flex-translation exclusion of its last two \(C_3,\Delta=5\) leaves (unrefereed), together with the refereed exclusions over \(\mathbb Q_5\) and \(\mathbb Q_{11}\) of its late labels: a positive semi-magic square of nine distinct rational cubes of marked rank two has \(h/\mu\ge9\) if its marks generate a torsion-free group, and \(h/\mu\ge6\) in every case. The cutoffs are the best that \(h/\mu\) and planar lattice geometry alone give.

**The rest of §4.**
- The overlap remark (\(10:1\) forces \(h/\mu\ge25\) when \(U\) is nontorsion) is correct.
- The board-parameter check (6) and the nonvacuity example are replayed by the author's script only.

## 5. The obstruction page, re-audited (current file)

**The "obstruction family" section** now gives, for the \(10:1\) model, the reason each mechanism fails:

- diameters, determinant and residues coexist on the approximants;
- the exact word forces no signed-pair coincidence;
- no equal marks, no four coincident unit reductions and no whole pole packet at 401;
- zero gap and cell-line depths;
- \([12]\) misses the order 67;
- the residual tests need a physical board;
- the 3-adic \(E_2/E_3\) condition is met on exact grids.

It also says what the family does not cover: other twists, mass spread over several pairs, and the refined \(23\), \(32\), \(22+11\) types.

**Labels still to update:**

1. **"Part IX, written, awaiting referee. The bounded census implies exclusion for \(h/\mu<9\) …"** Make this "Part IX, refereed, conditional on the unrefereed census and its Prior inputs".
2. **"Proved in IX, pending referee."** In the family paragraph this should now be "Refereed (Part IX)".
3. **New sections citing Part X and the Part VIII drafts of the two models** ("Sector theorem at the pause", "Local progress"). They are labelled written or unrefereed, which is right. I did not review them.

**Verdict on the page (quotable):**

> The page is now a **precise obstruction in a restricted sense**, embedded in a status page. For class 68, conditional on the earlier attack's modulo-72 rows, and for boards whose singleton mass sits on one ordinary pair of a \(22\) collision (mass \(\ge h/120\), \(h\ge148\)), it names an explicit finite family: the eight rectangle words. All eight are locally soluble at 2 and 3. For the \(10:1\) member it gives an exact local model at 401 and the real place, rational approximants that satisfy the word at four places and two sieve primes, and the exact reason each known mechanism fails on that model. What keeps it from being the precise obstruction for the uniform target: it covers one twist class and one mass distribution; the other seven words have no deep-pole model and no mechanism account; the refined \(23,32,22+11\) types and mass spread over several pairs are outside it; and no method is known to decide the rational points of a single word locus. The determinant census and the \(h/\mu\ge9\) sector beside it are status, not obstruction.

## 6. Findings

**(a) Clear defects.** None.

**(b) Wording repairs (page only).**

1. Replace "**Part IX, written, awaiting referee.** The bounded census implies exclusion …" with "**Part IX, refereed, conditional on the unrefereed census and its Prior inputs.** The bounded census implies exclusion …".
2. In "The obstruction family", replace "**Proved in IX, pending referee.**" with "**Refereed (Part IX).**".

**(c) Weak concerns.**

1. The census remains the load-bearing unrefereed input of the \(h/\mu\ge9\) statement. Any README wording must keep the condition next to the number.
2. Of the 26 local certificates, I rebuilt three. The rest rely on the author's script, which is exact. Its separation margins (27 at 3, at most 85 at 2) are far below its precision.

**(d) Optional.** State in §1 that the six packet equations hold *identically* for every choice of \(C_0,C_1,C_2\), and that exactness of the word is the one-variable Hensel step with Jacobian \(b\). That is the whole certification, and saying it removes any impression that the grids are only finite-precision objects.

## What I did not check

- 23 of the 26 local certificates, including \((14,5)\), \((14,-13)\) and the other three twist classes: author replay only.
- The board-parameter check (6), the Voutier–Yabuta comparison and the three-entry nonvacuity board: author replay only.
- Part X, Coupled Packets VIII and Model VIII, cited on the current page: not reviewed.
- The census itself.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`, and a Python with cypari2 as `$PYTHON` for the author's scripts:

~~~sh
scratch="$(mktemp -d)"
nice -n 19 "$PYTHON" -B barrier/programme-b/part9_local.py                             # about 6 s
nice -n 19 "$PYTHON" -B barrier/programme-b/part9_sectors.py                           # under 1 s
nice -n 19 gp -fq reviews/programme-b/part9_check.gp < /dev/null > "$scratch/gp.out"   # seconds
diff "$scratch/gp.out" reviews/programme-b/part9_check_gp.out && echo identical
nice -n 19 python3 -B reviews/programme-b/part9_check.py > "$scratch/py.out"           # under 1 s
diff "$scratch/py.out" reviews/programme-b/part9_check_py.out && echo identical
rm -rf "$scratch"
~~~

## Statements safe to put in the README

Paste-ready row (replaces the unrefereed ninth-report row):

> | II | Programme B, ninth report: the eight words at 3 and the sharp determinant sectors. (i) None of the eight class-68 words is excluded by the six packet equations at 3 or at 2: each has an exact grid of nine distinct cubes over `Q_3` and over `Q_2` in the required row cosets (at 3 with the two zero-row marks different in `E_2/E_3`); the packet equations hold identically by construction and the word by a one-variable contraction. For `10 : 1` a single rational rank-two tuple can approximate the local grids at 2, 3, 401 and the real place to any finite precision, satisfy the word and the row residues, and pass both sieve primes; its packet equations hold only to that precision, and no rational board or mass share is claimed. (ii) Uniform in the twist: for a formal complementary row of minimum depth `e` and integral opposite rows under the stated depth hypotheses, a primitive diagonal word forces `a ≡ b (mod 2^(3e))` at 2 or `(mod 3^(3e−1))` at 3; with unrestricted rows every 3-adic twist having a point of order two has an exact `5 : 1` grid, so the class-68 row classification is the class-specific step. (iii) In any rank-two lattice, largest-to-least squared length `< 9` (resp. `< 6`) forces every pair determinant `≤ 8` (resp. `≤ 5`), sharply. Hence, conditional on the bounded census (unrefereed, importing the earlier attack's results), a positive semi-magic square of nine distinct rational cubes of marked rank two has `h/μ ≥ 9` for torsion-free marks and `h/μ ≥ 6` with marked torsion | **Refereed** (no defect). (i)–(ii) and the lattice lemma unconditional, with the class-68 statements conditional on the earlier attack's modulo-72 rows (Prior); the height sector conditional on the unrefereed census of Coupled Packets V–VI and its Prior inputs, with the refereed exclusions over `Q_5` and `Q_11` | no hypothesis on any anomalous index | [`barrier/programme-b/PART9.md`](barrier/programme-b/PART9.md), [`reviews/programme-b/REVIEW-PART9.md`](reviews/programme-b/REVIEW-PART9.md), [`obstruction page`](barrier/programme-b/OBSTRUCTION.md) |

Safe statements, with their levels:

- **Refereed, local, conditional on the Prior rows for the cosets.** The eight class-68 words, and the two extra ones of the lower-height menu, have exact grids of nine distinct cubes over \(\mathbb Q_3\) and \(\mathbb Q_2\). So no argument at 2 or 3 from the six packet equations alone can exclude them.
- **Refereed.** \(10:1\) admits rational rank-two tuples approximating exact local grids at \(2,3,401,\infty\) simultaneously, with the word, the row residues and both sieve primes exact. They are not boards.
- **Refereed, every twist.** \(a\equiv b\pmod{2^{3e}}\) at 2 and \(\pmod{3^{3e-1}}\) at 3 for a word through a formal complementary row, under the stated depth hypotheses. Exact \(5:1\) grids exist on every 3-adic twist with a point of order two when the rows may vary.
- **Refereed, unconditional.** The planar lemma: \(Q<9\Rightarrow\Delta\le8\) and \(Q<6\Rightarrow\Delta\le5\), both sharp.
- **Conditional on the unrefereed census and its Prior inputs.** \(h/\mu\ge9\) for torsion-free marks and \(\ge6\) with marked torsion, at marked rank two.
