# Referee report: Programme B, Part VIII (a third-place obstruction to the class-68 word)

Reviewed as committed in `a35aab3`: [`barrier/programme-b/PART8.md`](../../barrier/programme-b/PART8.md) with `part8_checks.py`, `part8_delta7.py`, `part8_fibres.py` and `part8_ratio10.py`. Nothing in `barrier/programme-b/` has changed on main since.

Read alongside:

- the Rank-two Classes report and its referee (basis, Prior rows);
- the Gram model II and IV referees (the height floor);
- Coupled Packets VI and the published ledger `part6_delta7.txt`;
- my Part VI and VII reports.

All four author scripts replay with exit 0, in 5 s, 1 s, 1 s and 106 s, peak memory 84, 30, 80 and 132 MB.

## Verdict

**No clear mathematical defect.** I could not break any of the four claims. The 3-adic argument for (1) is correct line by line.

- **(1) is correct.** The congruence \(a\equiv b\pmod 9\) holds, and so does the modulus \(3^{3e-1}\ge243\) at a zero complementary row. So no class-68 board satisfies \(7S_1=13S_2\). This rests on the earlier attack's modulo-72 rows.
- **One quantitative claim depends on an unlabelled Prior constant.** The reduction from ten to **eight** ratios at \(h\ge120\) uses the rational floor \(0.354\). That floor is Prior: it is the earlier Gram report's floor, as the Gram model II, III and IV referees each recorded. With the refereed Prior-free floor \(0.677\), the list is ten for \(120\le h<148\) and eight from \(h\ge148\).
- **The 10:1 local model checks.** I solved its 401-adic branch for \(n=1,2\) and its real branch at three radii, and recomputed every congruence input. It is worded as a local model in Part VIII, but less clearly in the README row and on the obstruction page.
- **Eliminants.** I reproduced two of the fourteen Cayley eliminants (rows 20 and 336) with my own code: the same degrees, and gcd \(c\,(Y^2-1)^3\).

| Claim | Verdict | Evidence after this review |
|---|---|---|
| A1. \(bS_1=aS_2\) on a class-68 board forces \(a\equiv b\pmod9\); \(3^{3e-1}\ge243\) at a zero complementary row; no class-68 board has \(7S_1=13S_2\) | **Correct** | Refereed. Written proof checked line by line. Identity (2) tested on 221 exact and 3-adic pairs, 61 of them at the cusp. Conditional on the Prior modulo-72 rows |
| A1. \(v_3(a-b)=2\) forces the two zero-row marks to differ in \(E_2/E_3\) | **Correct** | Refereed |
| A1. "No further parity restriction at 2" | A statement about the method, not a theorem | \(v_2(x(R))=5\), \(v_2(y(R))=0\) confirmed for \(R=16A+8B\); the analogue of (2) needs a unit abscissa |
| A2. Ten ratios in the sector; eight after the sharpened floor | Ten: **correct**. Eight: **correct only with the Prior floor 0.354**; with the Prior-free 0.677, eight for \(h\ge148\) | Exact arithmetic |
| A3. 10:1 model: real and 401-adic grids, one pole of unbounded depth, central marks in the order-67 image, rational approximants with the word, rows and sieve tests | **Correct** | Refereed. Branch solved at 401 (\(n=1,2\)) and over \(\mathbb R\). Log matrix, \([402]A\), both sieve primes recomputed |
| A3. Worded as a local model only | In Part VIII, **yes**. README and obstruction page **incomplete** | See correction 3 |
| A4. Fourteen eliminants, gcd \((Y^2-1)^3\) | **Reproduced for rows 20 and 336** | Exact computation, independent code |
| §4 lattice-only class-68 exclusion of all 37 labels | Correct | Index frequencies and 32/37 ratio failures recomputed independently |
| §1 small places, §1 literal pencil, §3 Fermat boundary | Correct | Checked by hand; author replay |
| §2 word-variety components, genus counts; §3 curve (5); §5 other types | Plausible | Read, not checked in detail |

## 1. The 3-adic argument (priority A1)

**The model and the inputs.**
- \(E:y^2=x^3+17\) is the class-68 curve \(y^2=x^3+1088\) after \((x,y)\mapsto(x/4,y/8)\). In particular \(A=(-2,3)\), \(B=(4,9)\) are the refereed basis \((-8,24)\), \((16,72)\), with \(E(\mathbb Q)=\mathbb ZA\oplus\mathbb ZB\) and trivial torsion (Rank-two Classes, refereed).
- \(E\) has additive reduction at 3, but its formal group is integral. Points with \(v_3(z)\ge1\) are formal and the logarithm is isometric there, since \(1>1/2\).
- My script recomputes the depths of \(6A,6B,6(A-B)\) at 3: they are \(1,2,1\). So \(18\Lambda\subset E_2\).
- No point over \(\mathbb Z_3\) has \(3\mid x\), since 17 is a nonsquare mod 3.

**Which statements of the modulo-72 classification are used.** Two statements:

- **(R1)** After transposition and permutation, each additive row of a positive distinct class-68 board has one common residue in \(\Lambda/72\Lambda\).
- **(R2)** That residue list:
  - with a zero axis, \(0,R,-R\) with \(R=iA+jB\) and \((i,j)\equiv(1,2)\pmod3\);
  - otherwise \(-2B,-2A,-A-B\), up to sign.

(R2) is used in three places:
- the orders of the nonzero common residues: \(9\mid\operatorname{ord}(R)\), and \((-2,-2),(-1,-3),(-3,-1)\) have orders \(36,72,72\) (recomputed);
- the fact that the zero row lies in \(72\Lambda\subset E_2\);
- \(R\equiv A-B\pmod{3\Lambda}\), which makes the outer-row marks non-formal with unit abscissa.

Nothing else from the earlier attack is used.

**What the classification rests on.** The Rank-two Classes referee states that the rows are **Prior**: refereed in the earlier attack, as finite certificates assuming its certified descent inputs. That report imports them accurately, in the same bases, but "not re-refereed here". So the signed statement should read: *conditional on the earlier attack's modulo-72 row classification for class 68 (Prior, refereed there)*. Part VIII's "refereed Prior rows" blurs this.

**The nonzero-residue cases.** Both diagonals have the residue \(\rho_i+\rho_k\), so \(\operatorname{ord}(s)\mid a-b\). This gives \(9\mid a-b\) in every placement except a zero complementary row.

**The zero complementary row.** Each step checks:

1. **Identity (2).** \(-H/(3z(S))\equiv1/x\pmod{3^m}\) for an integral \(P\) with unit \(x\) and \(S\in E_m\). The expansion \(y_Q=-y+3x^2z-6xyz^2+O(z^3)\) follows from the invariant vector field \((2y,3x^2)\) at \(-P\). I tested (2) on 221 pairs:
   - exact rational \(P\equiv\pm R\pmod{72\Lambda}\) against \(S\in72\Lambda\);
   - random 3-adic \(P\), 61 of them reducing to the cusp \((1,0)\);
   - depths \(1\le m\le4\).

   The error always has valuation \(\ge m\), sometimes exactly \(m\), so the modulus is sharp.
2. **The packet trace.** The trace of \((P_i,Q_j,C_k)\) gives \(H(P_i,S_{ij})=-1/y(C_k)\), of valuation \(3e_k\). With (2) and a unit \(x\), \(v_3(z(S_{ij}))=3e_k-1\).
3. **Equal abscissae.** \(P_i-P_j=S_{ik}-S_{jk}\in E_{3e-1}\), hence \(x(P_i)\equiv x(P_j)\pmod{3^{3e-1}}\).
4. **Equal depths.** Both diagonals pass through the same \(C_k\). They share \(H\) and have equal depth, so \(z(S_1)/z(S_2)\equiv1\pmod{3^{3e-1}}\).
5. **Bézout.** \(U\) with \(S_1=aU\), \(S_2=bU\) is exact in the torsion-free \(\Lambda\) and formal. Equal depths make \(a,b\) units, and \(z([a]U)=az(U)+O(z^2)\). So \(a\equiv b\pmod{3^{3e-1}}\), with \(e\ge2\).

**The nonzero complementary row.**
- \([d]S_2=[b](S_1-S_2)\in E_e\), while \([6]S_2\) has depth one.
- So \([d]S_2\) has depth exactly \(v_3(d)\), and \(2\le e\le v_3(d)\).
- For \(v_3(d)=2\), the zero-row difference has depth exactly 2, because the outer-row correction has depth \(\ge3e-1\ge5\). Correct.

The 13:7 exclusion follows from either case: \(13-7=6\) is not \(\equiv0\pmod9\).

**At 2.** I confirm \(v_2(x(R))=5\), \(v_2(y(R))=0\) for \(R=16A+8B\). The analogue of (2) needs a unit abscissa, which fails on the permitted nonzero row. "No further parity restriction" therefore means only that *this argument* gives nothing at 2. It is not a 2-adic theorem, and it should be phrased that way.

## 2. The ratio list (priority A2)

- **The 143 ratios.** \(\max(a^2,b^2)<240\) (Part VII with \(\eta=1/120\)) gives \(|a|,|b|\le15\). With the normalization \(1\le a\le15\), \(0<|b|\le a\), \(\gcd=1\), \(a\ne b\), there are 143 ratios (recomputed).
- **The ten.** Exactly ten have \(9\mid a-b\). All ten need a nonzero complementary row of a zero-axis board: the zero-corner case needs \(243\mid a-b\), and no zero axis needs \(36\mid a-b\). **Correct, at every \(h\ge120\) in the sector, with either floor.**
- **From ten to eight.** The sharpening uses \(3m_0\le4h/\max(a^2,b^2)+c\) with \(c=0.354\). This constant is the earlier Gram report's rational floor. It is Prior, as the Gram model II referee (§3), the Gram model III referee and the Gram model IV referee (point 2) each recorded. The source that Part VIII links, Gram model II, now states the same inequality with the Prior-free **0.677**.

| Floor \(c\) | Bound at \(h=120\) | (14,5), (14,−13) excluded for | (13,4), (13,−5) excluded for |
|---|---|---|---|
| 0.354 (Prior) | 181.4 < 196 | \(h\ge120\) | \(h\ge267\) |
| 0.677 (Prior-free, refereed) | 206.6 > 196 | \(h\ge148\) | \(h\ge509\) |

So "eight" is correct with the Prior constant, or for \(h\ge148\) without it. The same applies, retroactively, to the Part VII sentence "\(3m_0\le4h/169+.354\)". My Part VII report should have marked that constant Prior, and I correct it here.

**Is the sector hypothesis stated wherever the list is quoted?**
- Part VIII §3: yes.
- The obstruction page, third paragraph: yes.
- The README row: yes.
- The attack log: yes ("in the mass sector").
- The obstruction page's closing "On the eight class-68 loci" relies on the earlier sentence. Acceptable.

None of them names the Prior floor.

## 3. The 10:1 local model (priority A3)

**My own computation (`part8_check.gp`, section D).**

*Symbolic checks.*
- All nine marks satisfy \(y^2=x^3+16\Delta\) identically.
- The inside values are \(t(1,1125;b,b+1124)\), and the limiting cube ratio is \(1125b/(b+1124)=1000\) at \(b_0=8992\).
- Its derivative in \(b\) is nonzero over \(\mathbb R\) and is a unit at 401.
- \(D_0=38681345476>0\), and \(16D_0\equiv17\lambda^6\pmod{401}\) exactly for \(\lambda=\pm2\).
- Only \(Z_{22}\) is a pole, and the two matched pairs are exact opposites at \(t=0\).

*Reduction mod 401.*
- \(\#E(\mathbb F_{401})=402\). \(G=[72]A=(78,97)\) has order 67, and \([72]B\) and \(R\) reduce into \(\langle G\rangle\).
- The central marks reduce into \(\langle G\rangle\). With \(\lambda=-2\) their logs are exactly the published matrix \(\begin{pmatrix}48&53&5\\14&19&42\\30&66&0\end{pmatrix}\). The other scaling, \(\lambda=2\), gives its negative modulo 67.
- \([402]A\) has depth one at 401, and \(67\cdot72=12\cdot402\).

*The analytic branches.*
- At 401, for \(n=1,2\), a secant solve gives \(v(b-b_0)=6n\). The word \(S_1-10S_2\) then vanishes to the working precision \(401^{60}\). Depths are \(n\) for \(Z_{22}\) and \(3n\) for both sums; the other eight marks have unit coordinates, and the nine entries are distinct.
- At the real place, for \(r=0.02,0.01,0.005\), a root \(b(t)\) exists, with \(b(t)-b_0\approx4\cdot10^9t^2\). There the entries are positive and distinct, and \(S_1-10S_2\) has \(|x|>10^{150}\).
- At \(r\ge0.2\) the inside entries are no longer small (about \(10^4t\)), so "small \(r\)" here means \(r\lesssim0.02\).

*The sieve primes.* Both are prime, and \(h_j=\operatorname{ord}([72]A)\) match. The groups have order \(9h_1\) with \(\gcd(h_1,9)=1\), and \(24h_2\), cyclic, generated by \(A\). So \(\ker[h_j]=\langle[72]A\rangle\) in both.

The published ordinates satisfy the packet trace. With suitable abscissae, the rows lie in the cosets \(0,-R,R\) of \(\langle[72]A\rangle\), with \(X+Y\) of order 3. Finally \(\gcd(h_1,h_2)=1\) and \(\gcd(h_1h_2,67\cdot401)=1\).

**The approximation argument.** It is the Part VII argument with 401 in place of 29, and it is correct.
- \(U=S_2\) is taken in \(-R+72\Lambda\), and \(Z_{11}=10U-Z_{00}\), \(Z_{10}=U-Z_{01}\).
- These keep the row residues, because \(9R\in72\Lambda\).
- At the sieve primes they reduce to \(Y\), because \(9(X+Y)=O\).

**Wording.**
- **Part VIII is explicit:** "Neither exact global packets nor a mass share \(h/120\) follows", and "Existence of a rational board with this word is open".
- **The heading "a surviving word in the actual class-68 lattice"** could be read as a surviving candidate. "a word compatible with (1)" is safer.
- **The README row** lists 10:1 as "the most concrete" of the eight ratios *in the mass sector*. That reads as if the model carried mass \(\ge h/120\), and it omits that the packet equations hold only to finite precision.
- **The obstruction page** omits the same two points for 10:1, although it states them for the 13:7 model.

## 4. The determinant-seven eliminants (priority A4)

My code (`part8_check.gp`, section E):

1. It reads rows 20 and 336 from the published ledger and finds the repeated packet \((R,R,J)\) and the direction \(V=J/\gcd(J)\).
2. It writes every label's reading as a monomial in \(z=f(R)\), with \(z^2=1/f(mV)\), and in the direction readings. For this it solves for each label's coordinates on the incidence torus and fixes the ambiguity \(2[R]+[J]\) to get integral exponents.
3. It builds the multiples of \(V\) on \(y^2=x^3+k^2\), \(k=Y^2-1\), with its own group law.
4. It applies identity (11) to the two zero-sum triples named in Part VIII and takes norms from the quadratic algebra.

| Row | Repeated packet | Triples | Norm degrees | gcd |
|---|---|---|---|---|
| 20 | \(R=(1,-1)\), \(J=(7,0)\), \(V=(1,0)\) | \((-7,0),(0,1),(7,-1)\); \((-7,1),(3,-1),(4,0)\) | 962, 590 | \(c\,(Y-1)^3(Y+1)^3\) |
| 336 | \(R=(-1,1)\), \(J=(0,4)\), \(V=(0,1)\) | \((-1,0),(0,1),(1,-1)\); \((-1,3),(0,4),(1,-7)\) | 240, 292 | \(c\,(Y-1)^3(Y+1)^3\) |

Both match the author's degrees and gcd. The specialization argument also checks:
- an odd reading changes sign on the other sheet;
- a pole there would need \(w=-1\), i.e. a 2-torsion point.

**The lattice-only class-68 test of §4** (`part8_check.py`) is also independent:
- **Row indices.** The within-axis indices of the 37 labels have exactly the frequencies \((1,6):5\), \((6,1):10\), \((1,4):14\), \((4,1):5\), \((1,1):3\).
- **No order-9 residue.** On both axes no quotient has exponent divisible by 9, so all 37 fail the class-68 rows.
- **The ratio screen** reproduces 32 failures, with 173, 174, 271, 274, 371 passing.

The argument is sound. The row residues lie in the image of \(\mathbb Z^2/D_R\), and some residue has 3-primary order 9.

## 5. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. **Unlabelled Prior constant.** The "eight ratios at \(h\ge120\)" depends on the Prior floor 0.354. Either label it Prior wherever eight is quoted, or use the refereed 0.677 and say "eight for \(h\ge148\); ten for \(120\le h<148\)". The secondary threshold 267 becomes 509.
2. **Provenance of the rows.** Replace "refereed Prior modulo-72 rows" by "the earlier attack's modulo-72 rows (Prior, refereed there; imported accurately but not re-refereed here)".

**(c) Wording repairs.**

3. **10:1 as a local model.** In the README row and on the obstruction page, add: "the approximants satisfy the packet equations only to the requested precision; no rational board and no mass share is claimed". In Part VIII §3, replace "a surviving word" by "a word compatible with (1)".
4. **At 2.** Replace "the argument gives no further parity restriction" by "this argument does not extend to 2: the permitted nonzero row is not formal, and \(x(R)\) is not a 2-adic unit".

**(d) Optional remarks.**

1. The model at 3 is \(y^2=x^3+17\), with bad additive reduction. Saying in one line that the Weierstrass formal group is integral regardless of reduction would pre-empt a reader's question.
2. In the real branch of 10:1, "small \(r\)" means roughly \(r\le0.02\).

## What I did not check

- §2: the components of the word variety, the genus-five fibre and the degree-\(3^5\) cover. Read only.
- §3: the genus four of curve (5), and the local division at infinitely many primes (Chebotarev). Read only.
- §4: the twelve other eliminants (the author's replay passes), and the fibre-emptiness certificates for rows 174 and 447 (replayed, not re-implemented).
- §5: the 89- and 107-adic examples (refereed elsewhere in Gram model IV).
- The census completeness of Coupled Packets VI. It is unrefereed and outside this review.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`; `$PYTHON` is a Python with cypari2, SymPy and python-flint for the author's scripts.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 "$PYTHON" -B barrier/programme-b/part8_checks.py                             # about 5 s
nice -n 19 "$PYTHON" -B barrier/programme-b/part8_ratio10.py                            # about 1 s
nice -n 19 "$PYTHON" -B barrier/programme-b/part8_fibres.py                             # about 1 s
nice -n 19 "$PYTHON" -B barrier/programme-b/part8_delta7.py                             # about 2 min, 130 MB
nice -n 19 gp -fq reviews/programme-b/part8_check.gp < /dev/null > "$scratch/gp.out"    # about 20 s, 30 MB
diff "$scratch/gp.out" reviews/programme-b/part8_check_gp.out && echo identical
nice -n 19 python3 -B reviews/programme-b/part8_check.py > "$scratch/py.out"            # under 1 s
diff "$scratch/py.out" reviews/programme-b/part8_check_py.out && echo identical
rm -rf "$scratch"
~~~

`part8_ratio10.py` imports `part7_checks` from its own directory, which Python finds automatically.

## Corrections for the author

1. **Prior floor (§3 of PART8, the obstruction page, the README).** Either label \(0.354\) as Prior, or switch to the refereed \(0.677\). With 0.677: "the height floor leaves eight for \(h\ge148\) (ten for \(120\le h<148\)); for \(h\ge509\) also \((13,4)\), \((13,-5)\) drop". Apply the same to Part VII §5: write \(3m_0\le4h/169+0.677\), or mark \(0.354\) Prior.
2. **Signed statement, first line of PART8.** Replace "conditional on the refereed Prior modulo-72 rows" with "conditional on the earlier attack's modulo-72 row classification for class 68 (Prior, refereed there; imported, not re-refereed here)".
3. **§3, "a surviving word in the actual class-68 lattice".** Replace with "a word compatible with (1) in the actual class-68 lattice (a local model)".
4. **§3, "The argument gives no further parity restriction".** Replace with "This argument does not extend to 2: the permitted nonzero row is not formal, and \(x(R)\) is not a 2-adic unit".
5. **README row, item (ii).** After "both published sieve-prime tests", add: "these approximants satisfy the packet equations only to the requested precision; no rational board and no mass share is claimed".

## Statements safe to put in the README

Paste-ready row (replaces the unrefereed Part VIII row):

> | II | Programme B, eighth report: a third-place obstruction to the class-68 word. (i) On a positive rational board of nine distinct cubes in class 68, a primitive relation `b·S_1 = a·S_2` between the two diagonal sums of an additive rectangle forces `a ≡ b (mod 9)`; when the complementary corner lies on the zero row of a zero-axis board the modulus is `3^(3e−1) ≥ 243` (this uses all six packet identities at 3). Hence **no class-68 board satisfies `7·S_1 = 13·S_2`**, at any height: the word of the refereed local model of the `22` type is excluded globally, while its real and 29-adic branches remain valid local points. (ii) In the sector where one ordinary pair carries mass at least `h/120`, ten ratios satisfy (i), all with a nonzero complementary row of a zero-axis board; eight remain for `h ≥ 148` (for `h ≥ 120` with the earlier attack's floor `0.354`); for the eight with `v_3(a − b) = 2` the two zero-row marks must differ in `E_2/E_3` at 3. One of them, `10 : 1`, has a local model: positive real and 401-adic grids with one pole of unbounded depth, approximated to any finite precision by rational rank-two tuples that satisfy the word, the row residues and both sieve-prime tests exactly but the packet equations only to that precision (no rational board and no mass share is claimed). (iii) All 37 torsion-free determinant-seven labels fail the class-68 rows by a lattice-only index test; fourteen are excluded on every twist by quadratic-norm Cayley eliminants (gcd `(Y² − 1)³`). Uniform exclusion of rank two across twists remains open | **Refereed** (no defect; Prior floor labelled, wording repaired). Conditional on the earlier attack's modulo-72 row classification for class 68 (Prior, refereed there; imported, not re-refereed here). Inputs: Parts VI–VII, rank-two Classes basis (refereed) | no hypothesis on any anomalous index | [`barrier/programme-b/PART8.md`](barrier/programme-b/PART8.md), [`reviews/programme-b/REVIEW-PART8.md`](reviews/programme-b/REVIEW-PART8.md), [`obstruction page`](barrier/programme-b/OBSTRUCTION.md) |

Safe statements with their evidence levels:

- **Class-68 rectangle congruence; refereed, conditional on the Prior rows.** On a positive class-68 board of nine distinct cubes, \(bS_1=aS_2\) with \(\gcd(a,b)=1\) forces \(9\mid a-b\). At a zero complementary row it forces \(3^{3e-1}\mid a-b\), with \(e\ge2\) the least depth of the zero-row marks at 3. Therefore \(7S_1=13S_2\) occurs on no class-68 board.
- **Ratio menu; refereed.** In the sector \(m_0\ge h/120\), \(h\ge120\), ten ratios remain. The list of eight holds for \(h\ge148\), or for \(h\ge120\) with the Prior floor \(0.354\). All need a nonzero complementary row of a zero-axis board. For \(v_3(a-b)=2\), the zero-row marks must differ in \(E_2/E_3\).
- **The 10:1 local model; refereed, local only.** It exists at the real place and at 401, with rational rank-two approximants satisfying the word, the rows and both sieve tests. They are not boards.
- **Determinant-seven labels; exact computation, recomputed for 2 of 14 and for the lattice test.** The 37 labels fail the class-68 rows. Fourteen fail quadratic-norm Cayley eliminants on every twist.
