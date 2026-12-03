# Referee report: Programme B, Part III (six gap twists on one cube grid)

Reviewed, as committed in `a42bd32` (SHA-256 prefixes): [`barrier/programme-b/PART3.md`](../../barrier/programme-b/PART3.md) `d32734a533fd`, `gap_floor.py` `dff67138876f`, `gap_sectors.py` `9b37f58a6296`, `gap_samples.csv` `34480927b251`. Background read:

- Parts I–II and their referee reports in this folder;
- `classical/gram-spec/SPEC.md`;
- `reviews/gap-index/REVIEW.md` and `REVIEW-PART2.md`;
- `reviews/prior-cubes/REVIEW.md` and `reviews/prior-cubes-vectors/DIGEST.md`;
- the earlier attack's uniformity report (Theorem 3.5), its referee report, and the Lean statement `WholeSquarePrimitiveFiniteness.fourth_lt_cube`.

The repairs requested in the Part II report are all present in the same commit.

## Verdict

**No clear mathematical defect found.**

- **Height floor.** The two height floors are proved for every class \(m\) by a finite exact certificate. I replayed it, and I recomputed both minima independently from my own enumeration and my own curves. The same values come out: \(0.29670520\) at \(m=20\), and \(0.14904596\) on the Fermat source at \(m=7\). The next values are \(0.40735\) and \(0.25318\).
- **Section 2.** The seven tests, the constants \(18/\delta\) and \(2.1/\delta\), and the block decomposition of the relation lattice are correct.
- **Section 4.** The count (6) is correct: the 3-isogeny descent, the packing envelope and the four-reading reconstruction all check. It is **purely asymptotic**, as the brief suspected. The packing factor \((3\mathcal N(Z))^4\) equals \(Z^{e(Z)}\) with \(e=10.5\) at \(\log Z=10^3\) and \(e=5.2\) at \(\log Z=10^6\). Heuristically \(e<1\) only for \(\log Z\gtrsim5\cdot10^{30}\). See (c1).
- **Replays.** `gap_sectors.py` replays to a byte-identical table.

Three wording repairs are needed, one of them in the README row (b1). None changes a mathematical statement.

| Claim | Verdict | Evidence after this review |
|---|---|---|
| §1 three readings, \(b^3-a^3=mv^3\), coprimality, map to \(E_m\), isogeny of degree 3 | Correct | Refereed; identities checked by hand and on 20,599 readings |
| §1 factor 3 between \(E_m\) and the Fermat model \(Y^2=X^3-432m^2\) | Correct | PARI on 20,599 readings (\(b\le260\)), agreement to \(10^{-35}\) |
| §1 interval (1) \(\log b-0.354<\hat h<\log b+0.136\) | Correct | Refereed (exact local formula); smallest margins \(0.079\) and \(0.092\) on the same readings |
| §1 floors \(0.2965\), \(0.1489\), \(0.4467\); proof for all \(m\) | Correct; a complete proof | Exact certificate replayed; independent PARI recomputation of all 94 + 57 candidates |
| §1 slopes (2), \(M(u)\) | Correct; one sentence confusingly worded (b3) | Refereed; Voutier–Yabuta constants recomputed (\(0.4952\), \(1.5231\), \(0.6928\), \(2.0228\)) |
| §1 depth bound (3) via \(U\) and \(W\) | Correct | Refereed; tested on 27 same-class collections, smallest margin \(0.00044\) (class 7) |
| §2 tests: \(h/\mu<18/\delta\) (class), \(<2.1/\delta\) (depth), cell \(339/\delta\), \(21/\delta\) | Correct | Refereed; maxima \(17.274\), \(2.097\), \(338.42\), \(20.15\) |
| §2 bounded bases: lattice lemma, Hermite constants, equal-character blocks, block sizes | Correct | Refereed; \(B_k(18)=4,20,108,648,3888,26936,197944\); ceiling \(4{,}282{,}117{,}168{,}786\) exact |
| §3 \(C_g\mid n\), \(n\le2C_gU_g\), (5), alternative test (\(22.074\), \(14.818\)) | Correct | Refereed; uses \(z^4<g^3\) (Prior, kernel-checked in the earlier attack). Checked on the 227 archived packets |
| §3 Fermat-equation example | Correct | PARI: \(x(2P)=252\), \(x(4P)=87948/1369\), nontorsion |
| §4 rank bound \(R(m)\le6+4\omega(m)\) | Correct | Refereed; consistent with `ellrank` for all 126 cubefree \(m\le150\) |
| §4 packing envelope, \(\log\mathcal N(Z)=O(\log Z/\log\log Z)\) | Correct; constants implicit and huge, see (c1) | Refereed; exact envelope values tabulated below |
| §4 four-reading reconstruction, (6) | Correct; at most one board per 4-tuple | Refereed; exact replay on all 227 near-grids (recovers the missing value) |
| §4 fixed-pair count \(N_{\rm pair}(Y)\) and finiteness for fixed \(Y\) | Correct as a deduction | Conditional on the earlier Theorem 3.5 (**Prior**: refereed in the earlier attack, not re-checked here) |
| §4 main statement: outside \(O_\varepsilon(Z^{\delta+\varepsilon})\) boards every block has \(h/\mu<18/\delta\) | Correct | Refereed; self-contained apart from the shared local height bounds and Voutier–Yabuta |
| §5 word loci, exclusion of \((1,\pm1)\), rank comparisons, limit example | Correct; two labels to fix (b2) | Refereed; \(E_2\) rank 0 checked with `ellrank` |
| §6 census | Reproduced | `gap_sectors.py` replay byte-identical |

## 1. Section 1

**Readings and map.**

- \(k\mid n\): \(k^3\mid mn^3\) with \(m\) cubefree.
- \(a,b,v\) are pairwise coprime and \(\gcd(m,ab)=1\): a prime dividing \(m\) and \(a\) would divide \(b^3\).
- \(P=(-4mav/b^2,\,4m(2a^3-b^3)/b^3)\) satisfies \(Y^2-X^3=16m^2\), using \(mv^3=b^3-a^3\).
- \((s,t)\mapsto(-4st,4(s^3-t^3))\) has degree \(6/2=3\), because \(st\) has double poles at the three points at infinity.
- The infinity flex \((1:1:0)\) of \(F_m\) is \((s,t)=(1,0)\) and maps to \((0,4)\), i.e. to \(T\).
- The stated isomorphism of \(F_m\) with \(Y^2=X^3-432m^2\) is correct: \(Y^2-X^3=-432m^2(B-A)^3/(B-A)^3\).
- The PARI checks confirm \(\hat h_{E_m}(P)=3\hat h_{F}(Q)\) on 20,599 readings. One example: the reading \((1,2)\) of class 7 has \(\hat h_F=0.1490460\) and image height \(0.4471379\). Both use \(\hat h\sim h(x)/2\) on both curves (half of PARI's `ellheight`), which is consistent with the gap-index Part 2 referee's normalisation warning.

**Interval (1).**

- \(t=-4a^3(b^3-a^3)/b^6\in[-1,0)\), with reduced denominator \(b^6/\gcd(4,b^6)\).
- At 2, \(v_2(t)<0\) when \(b\) is even. When \(b\) is odd, \(v_2(t)=2+3v_2(a)+v_2(b^3-a^3)\ge3\). So \(\Xi_2\) is exactly \(\mathbf 1_{2\mid b}\frac13\log2\) and restores the subtracted term.
- With \(e_\infty=0\), \(\hat h=\log b+(e_\infty+\Xi_\infty+\Xi_3)\in(\log b-0.353078,\ \log b+0.135155]\).

Correct.

**Floors: is the certificate a proof for all \(m\)? Yes.** The reduction from infinitely many classes to a finite check has four steps:

1. **Height depends on \(t\) alone.** \(\hat h=\frac16h(t)+\Xi_2(t)+\Xi_3(t)+\Xi_\infty(t)\) on **every** rational point of **any** \(Y^2=X^3+B\), with \(\Xi_p=0\) for \(p\ge5\) (Part II referee, §1). Hence \(\hat h\) depends on \(t\) only, not on \(m\).
2. **Pointwise bounds.** They are \(\Xi_2\in[0,\frac13\log2]\), \(\Xi_3\in[-\frac14\log3,0]\) and \(\Xi_\infty\in[-B_+/3,\frac13\log\frac32]\). They give \(-0.522<\hat h-\frac16\log H(t)<0.36621\). So \(\hat h\le0.30\) forces \(\log H(t)<4.932<\log139\), and the candidates \(t=a/b\) with \(|a|,b\le139\) are finitely many.
3. **Necessary conditions on \(t\).** On \(Y^2=X^3+16m^2\), \(1+t=(Y/4m)^2\). On \(Y^2=X^3-432m^2\), \(-3(1+t)=(Y/12m)^2\). These conditions are necessary, so the candidate list is a superset; \(m\) is then fixed by \(16m^2t\in\mathbb Q^{\times3}\).
4. **Six exact doublings.** \(\hat h(2^6P)=4^6\hat h(P)\) together with step 2 gives a rigorous interval. The \(\log2\) bounds come from a convergent series with a geometric tail bound.

Torsion values of \(t\) are excluded; a torsion candidate would have made the assertion fail. The replay gives exactly 94 and 57 candidates. The surviving values are \(\{-16/25,5/4,80\}\) (10,520 bits) and \(\{-28\}\) (5,287 bits), against 14,441 and 8,978 bits for all others.

- **Positive model.** The interval for the survivor is \([0.29654,0.29682]\), so the minimum lies above 0.2965 and below 0.30. All other candidates are above \(0.4071\).
- **Negative model.** The interval for \(t=-28\) is \([0.14895,0.14922]\), so the minimum lies above 0.1489 and below 0.15. All other candidates are above \(0.2531\).

My independent recomputation (`part3_checks.gp`) realises each candidate on its own curve:

- \((ab,ab\,s)\) on \(Y^2=X^3+a^2b^4\);
- \((-3ab,3ab\,s)\) on \(Y^2=X^3-27a^2b^4\).

`ellheight` then confirms the minimizers and the order of the next values. The floor \(0.4467\) for words in image readings is correct: every nontorsion word equals \(\psi(R)\) plus torsion, with \(R\in F_m(\mathbb Q)\) nontorsion and \(\psi\) the degree-3 isogeny. The minimum \(\mu-\text{bound}\) over my class-7 collections is \(0.44714-0.4467\).

**Slopes (2).**

- \(B_0=16m^2/2^{6[2\mid m]}\) and \(B_1=-432m^2/e^6\) are sixth-power-free.
- For \(p>3\), the valuations \(\{0,2,4\}\) give types IV and IV\*, so \(c_p\mid3\) and only rows (a) and (c) occur.
- Constants: \(0.4952<0.496\), \(1.5231<1.524\), \(0.6928<0.693\), \(2.0228<2.023\); and \(3\times0.693\le2.080\).

The conclusions are correct. Two sentences locate the crossover confusingly; see (b3).

**Depth bound (3).**

- The flex translates have abscissae \(-4mav/b^2\), \(4mvb/a^2\), \(4ab/v^2\) (exact PARI check).
- Their semidenominators are \(d_2(b),d_2(a),d_2(v)\), by coprimality.
- Words in chosen translates differ from the original words by torsion.
- The formal-group bound holds on the integral model at every prime, including 2 and 3.
- **The \(W\)-term.** The image under the isogeny with kernel \(\langle T\rangle\) has abscissa \(4(b^6-a^3b^3+a^6)/(abv)^2\). The numerator is a unit at the primes of \(abv\) (check 3 and 2 as well), so \(\hat h(\hat\psi Q)=3\hat h(Q)\ge\log W-0.354\).

Correct, and tested on 27 same-class collections.

## 2. Section 2

**Tests.**

- **Class test.** \((u+0.136)/M(u)\) is maximal at the corner \(u=7.5801\), with value \(17.274<18\). Beyond it, it decreases.
- **Depth test.** \(1+(0.354+0.136)/0.4467=2.097<2.1\).
- **Cell tests.** \(h\le2\ell+0.635\) holds since \(H\le z^2\). The maxima are \(338.42<339\) and \(20.15<21\).
- **The disjunction (4).** It is the plain negation of the fourteen inequalities (two per system). As the text says, it is a certificate, not an implication about large ratios.

**Bounded bases.**

- **Lattice lemma and torsion.** The lattice lemma is Part I's (refereed), giving bound \(B_k(C)=\lfloor(\gamma_kC)^{k/2}\rfloor\) for relations modulo torsion; exact relations need a factor 6. The torsion of \(E_m(\mathbb Q)\) divides 6.
- **Hermite constants.** \(\gamma_k^k=1,\tfrac43,2,4,8,\tfrac{64}3,64,256\) for \(k\le8\) (classical). For larger \(k\), \(\gamma_k\le k\) by Minkowski's theorem applied to a cube.
- **Equal-character block.** This is the set of readings of all gaps whose cubefree class \(m\) is the same element of \(\mathbb Q^\times/\mathbb Q^{\times3}\), all on the same \(E_m(\mathbb Q)\).
  - When two gaps share a class, their six readings form one block. Relations between the two packets are part of that block's lattice.
  - Classes \(m\) and \(m^2\) (cubefree part) are **different** blocks.
- **Block decomposition.** Normalized to \(E:Y^2=X^3+16\), a reading of class \(m\) lies in the \(\chi_m\)-eigenspace of \(E(\bar{\mathbb Q})\otimes\mathbb Q\) for the \(\mathbb Q(\omega)\)-linear action of \(G_{\mathbb Q(\omega)}\): \(\sigma R=[\chi_m(\sigma)]R\). The cube-class map \(\mathbb Q^\times/\mathbb Q^{\times3}\to K^\times/K^{\times3}\) is injective (take norms), and \(\chi_{m^2}=\chi_m^{-1}\ne\chi_m\). So distinct blocks lie in independent eigenspaces, and the relation lattice of the eighteen marks is the direct sum of the block lattices. I checked this argument; PART3 states it in one line.
- **Block sizes.** By Fermat at exponent 3, two packets on one axis can share a class, but not all three. So a merged block has at most 6 marks on an axis and at most 12 overall. A deficient block has rank \(k\le\min(5,r-1)\) on an axis and \(k\le\min(11,r-1)\) overall, because another class on the same axis contributes rank \(\ge1\).
- **Numerical examples.** All correct; in the table, \(r\) means the gap rank.

## 3. Sections 3–4: the count

**Rank bound \(R(m)\le6+4\omega(m)\).** Each step holds:

- **Exact sequence.** For the 3-isogeny \(\varphi:E_m\to E'_m\) (kernel \(\langle T\rangle\cong\mathbb Z/3\)) and its dual (kernel \(\cong\mu_3\)), \(\dim E/3E\le\dim E'/\varphi E+\dim E/\hat\varphi E'\).
- **Injectivity.** The Kummer maps into \(H^1(\mathbb Q,\ker)\) are injective. Restriction to \(K=\mathbb Q(\omega)\) is injective because the groups are 3-torsion and \([K:\mathbb Q]=2\).
- **Over \(K\).** Both kernels are \(\mu_3\), so \(H^1=K^\times/K^{\times3}\). The image is unramified outside \(S\), the primes over \(6m\); the reduction there is good and 3 is invertible.
- **No class-group term.** \(\dim K(S,3)=\dim O_{K,S}^\times/3+\dim\mathrm{Cl}_S(K)[3]=(|S|+1)+0\), since the class number is one and the units contribute \(\mu_6/\mu_6^3\cong\mathbb Z/3\).
- **Size of \(S\).** \(|S|\le2+2\omega(m)\): 2 is inert and 3 is ramified.
- **Comparison.** The earlier attack's \(\operatorname{rk}F_m(\mathbb Q)\le2\omega(m)+2\) is sharper. PART3's cruder bound suffices.

**Packing and the explicit \(o(1)\).**

- The ball count \(6(1+2\sqrt{(t+0.136)/M_+})^{R}\) is correct.
- \(M_+(u)\ge(1+u)/28\) for all \(u\).
- \(w!\le m\) gives \(\omega(m)=O(u/\log u)\).
- The two-range estimate gives \(\log\mathcal N(Z)=O(\log Z/\log\log Z)\).

For fixed \(\omega\) the envelope term is largest at the primorial, so \(\mathcal N(Z)\) can be evaluated exactly. Write \((3\mathcal N(Z))^4=Z^{e(Z)}\), so that \(N_{\rm one}\le YZ^{e(Z)}\):

| \(\log Z\) | 10 | \(10^2\) | \(10^3\) | \(10^4\) | \(10^5\) | \(10^6\) | \(3\cdot10^6\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| worst \(\omega\) | 12 | 66 | 438 | 3,269 | 26,072 | 216,942 | 602,637 |
| \(e(Z)\) | 35.1 | 16.3 | 10.5 | 7.83 | 6.24 | 5.19 | 4.81 |

With \(\omega\approx3t/\log3t\) and \(M_+\approx t/3\), the exponent behaves like \(e(Z)\approx72/\log(3\log Z)\). So \(e<1\) needs \(\log Z\gtrsim5\cdot10^{30}\). Until \(e(Z)<\frac43-\delta\), the bound (6) is weaker than the refereed rectangle count \(O_\varepsilon(Z^{4/3+\varepsilon})\) for all boards. The statement \(\ll_\varepsilon YZ^\varepsilon\) is correct, but it has content only in this extreme range. See (c1).

**Reconstruction ("finite fibres: bounded by what?").** The fibre is not merely finite: a 4-tuple determines **at most one** board.

- **The tuple.** It is three ordered readings of the specified row gap on \(F_m\), plus one reading of one column gap on \(F_{m'}\).
- **What is determined.** \(m'\) and \(v'=n'/n\) are fixed by the first three readings. The two rows (in units of \(n\)), the first two roots of the third row, and the last cube value then follow. The unique real cube root and primitive normalisation finish the board.
- **The count.** Readings of height \(<\ell+0.136\) on the image number at most \(\mathcal N(Z)\) per class, uniformly for \(m\le Z^3\), with at most 3 preimages on \(F_m\) each. Hence \(N_{\rm one}\le\lfloor Y\rfloor(3\mathcal N(Z))^4\).
- **Exact replay.** On all 227 archived near-grids, orienting so that the hole is the reconstructed cell, the procedure recovers the third row and the missing cube **value** exactly.

**Main statement.** Remove the boards with some \(m_g<z^\delta\). There are \(\le6N_{\rm one}(Z,Z^\delta)=O_\varepsilon(Z^{\delta+\varepsilon})\) of them. On the rest every merged block passes its class test, so \(h/\mu<18/\delta\) and the block bases are bounded by \(B_k(18/\delta)\). This is correct and self-contained. Its inputs are:

- the local height bounds (Prior, pointwise forms refereed in the Part II report);
- Voutier–Yabuta (published);
- the refereed lattice lemma.

It uses neither Theorem 3.5 nor any index-10 statement. The intrinsic-subfamily count with multiples, \(c_\delta Z+O(Z^{\delta+\varepsilon})\), is correct by partial summation.

**Theorem 3.5 (question 6).** It is the earlier attack's uniformity theorem. For any number field and any \(k_1,k_2\), including equal classes, it allows at most \(C^{1+\operatorname{rk}F_{k_1}+\operatorname{rk}F_{k_2}}\) projective grids with nine distinct nonzero cells, no two opposite. Over \(\mathbb Q\) the bound is \(C'^{1+\omega(k_1)+\omega(k_2)}\).

- **Level in this attack:** **Prior**. It was proved with Gao–Ge–Kühne and refereed in the earlier attack: that referee filled the slope-separation gap of Lemma 3.3 and concluded "Theorem 3.5 holds". It has not been re-checked by this attack. \(C\) has no numerical value.
- **PART3's use.** The summation \(\sum_{m_1,m_2\le Y}C^{1+\omega(m_1)+\omega(m_2)}\ll Y^2(1+\log Y)^{2(k-1)}\), via \(C^{\omega(m)}\le\tau_k(m)\), is correct. So are its two consequences: \(N_{\rm pair}(Y)\) and finiteness for each fixed absolute \(Y\). Both carry the Prior label, as PART3 says.

## 4. Section 5 and comparison with the gap-index Part 2 review

- **Word loci.** (7) is proper because the eighteen generic sections are independent (refereed Stage 0). On its smooth open it is a divisor, as the pullback of a point by a nonconstant map to \(E\). A single packet is dominant onto \(F^3\), so one relation can leave three board parameters. Both statements are correct and modest.
- **Exclusion of \((1,\pm1)\).**
  - For \(m\ne2\), rational torsion is \(\langle T\rangle\).
  - The readings have negative \(X\), while the translates have positive \(X\).
  - Opposite readings would give \(r_i+r_j=1\) for rational cubes, which Fermat excludes.
  - For \(m=2\) there are no positive readings: the rank is 0 (`ellrank`), as is classical for \(x^3+y^3=2z^3\).

  Correct.
- **Rank comparisons.** These are correct; \(r_g\le8\) with six distinct classes forces at least four rank-one packets.
- **What the text says about relations, heights and the open set.**
  - **A bounded basis forces no relation.** This is stated in the intro ("A full-rank block supplies zero relations"), in the §2 table ("rank 3 gives the empty basis"), and in §5 ("converting that certificate into a nonzero relation would still require deficiency").
  - **No index-10 hypothesis.** This is stated ("without an anomalous-locus hypothesis"; "The basis theorem above uses neither open").
  - **No height bound.** PART3 never claims one, but it also never says so in one sentence, and the README row reads as if it existed outside the seven-small case; see (b1).
- **Against the gap-index Part 2 referee's list of what not to rely on.** PART3 complies on all five points:
  1. It does not use the uncomputable prescription.
  2. It derives its own floors (\(0.2965\), \(0.1489\), \(0.4467\)), takes no Gram constants from gap-index §4, and states that \(0.074\) is unnecessary. The local \(\Xi\)-bounds it does use are functions of \(t\) valid on every Mordell curve, so they transfer.
  3. It uses no arithmetic Siu.
  4. It keeps the factor 3 consistent.
  5. It asserts no implication from cell rank to gap rank.
- **Limit example.** Multiples of the class-7 reading on the connected real curve give two rows with ratio \(\ge k^2\). Correct, provided the three chosen multiples have gcd 1, which "the group contains \(Q\)" assumes. It is consistent with `stage0/gap-index/PART3.md`.

## 5. Section 6

`gap_sectors.py` replays to a table byte-identical with `gap_samples.csv` (1,589 rows), in about 5 s. All counts in the §6 table reproduce:

- 227/0/227/0 for the cells;
- 413/0/443/0 for the complete gap packets;
- 874/0/903/6 for the partial ones;
- per board, 2, 17, 35, 173 boards with 3–6 favourable gaps at \(\delta=1\), and 4, 8, 215 boards with 4–6 at \(\delta=1/2\);
- the maximum \(U,W\) of 57 and 111;
- six distinct classes on every board.

The script independently asserts (1), (2), the factor 3, both flex translates and the dual abscissa on 2,055 distinct readings.

## 6. Findings

**(a) Clear defects.** None.

**(b) Wording repairs.**

1. **README row "Programme B, third report", and the PART3 intro.** The row ends "Open: finiteness or an explicit height bound when all seven classes … are simultaneously small with a threshold growing with the height". That suggests finiteness or a height bound is known otherwise. It is not: Part III bounds **relation coefficients** off a counted exceptional set, and bounds no height and proves no finiteness anywhere. The only finiteness statement is for a fixed absolute class cutoff, and it rests on the Prior Theorem 3.5. Add one sentence to the PART3 intro and rephrase the README "Open" clause (text below).
2. **§1 and §5 labels.** "Prior, independently refereed" is attached to the gap-index Stage 0 results, namely the readings map, the torsion calculation and the rank rule. These are this attack's own results, refereed here (`reviews/gap-index/`). In this project's vocabulary they are **Refereed**, not **Prior**. The genuinely Prior inputs are:
   - the local \(\Xi\) bounds (refereed in the earlier attack, pointwise forms rechecked in the Part II report);
   - \(z^4<g^3\) (kernel-checked only in the earlier attack, `WholeSquarePrimitiveFiniteness.fourth_lt_cube`; hypotheses: a sorted, positive, distinct integral additive grid);
   - Theorem 3.5.

   Name the Lean theorem in §3.
3. **§1, slope paragraphs.** The conclusions are correct, but the stated crossovers do not say what they are thresholds for.
   - Row (a) dominates row (c) from \(u\ge4.63\) on the positive model and from \(u\ge5.99\) on the negative one.
   - The thresholds \(7.1325=9(0.2965+0.496)\) and \(7.577=9(0.1489+0.693)\) are where the \(u/9\) bound exceeds the uniform floor.

   Say so.

**(c) Weak concerns.**

1. **(6) is asymptotic in an extreme sense.** The packing envelope gives \(N_{\rm one}\le YZ^{e(Z)}\) with \(e(Z)\approx72/\log(3\log Z)\). That is 10.5 at \(\log Z=10^3\) and still 5.2 at \(\log Z=10^6\). So "\(O_\varepsilon(Z^{\delta+\varepsilon})\) exceptional boards" beats the refereed all-board count \(O(Z^{4/3+\varepsilon})\) only for \(\log\log Z\) of order 50 or more. It also carries no numerical constant. The statement is correct; the README should call it asymptotic. A sharper uniform rank or packing estimate would be needed for any numerical use.
2. The fixed-cutoff finiteness and \(N_{\rm pair}\) depend on Theorem 3.5, whose constant \(C\) is ineffective in value.
3. The limit example tacitly needs \(\gcd(1,j,k)=1\) for the ratio claim \(\ge k^2\). This is automatic since one reading is \(Q\) itself; one clause would make it explicit.

**(d) Optional remarks.**

1. §4 could cite the earlier sharper bound \(\operatorname{rk}F_m(\mathbb Q)\le2\omega(m)+2\). It is proved over \(\mathbb Q(\omega)\) with class number one and refereed there. It would replace \(6+4\omega\) and somewhat reduce \(e(Z)\).
2. §2: write "gap rank \(r_g\le8\)" instead of "\(r\le8\)" in the numerical example.

## Statements safe to put in the README

Replacement for the row "Programme B, third report" (text of the Statement and Level columns):

> Programme B, third report: six gap twists on one grid. Each of the six gaps carries three rational points (readings) on a twisted Fermat cubic `x³ − y³ = g`, `g = m n³`, `m` cube-free; a 3-isogeny maps them to `Y² = X³ + 16m²`. Height floors independent of the cell floor `0.074`, proved for every class by an exact certificate: every rational non-torsion point on `Y² = X³ + 16m²` has `ĥ > 0.2965` (minimum `0.29670520`, at `m = 20`); on the source Fermat curves `ĥ > 0.1489` (minimum `0.14904596`, the reading `(1, 2)` of class 7), hence `μ > 0.4467` for every group of readings. For `0 < δ ≤ 1`: if every gap class satisfies `m ≥ z^δ`, every block of gap marks of equal cube class has `h/μ < 18/δ`, so the saturated relation lattice of the eighteen gap marks (modulo torsion) has an integral basis with coefficients `≤ ⌊(γ_k·18/δ)^{k/2}⌋`, at every rank and with no hypothesis on any anomalous locus. Primitive boards with largest root `≤ Z` and some gap class `< z^δ` number `O_ε(Z^{δ+ε})` (3-isogeny descent over `Q(ω)` with no class-group term, lattice packing, reconstruction of the board from four readings). This count is purely asymptotic: the implied factor is `Z^{e(Z)}` with `e(Z) ≈ 72/log(3 log Z)`, still `5.2` at `log Z = 10⁶`. A block of full rank supplies no relation; bounded coefficients do not force a relation. **No height bound and no finiteness is proved for any board**, except finiteness for each fixed absolute cutoff on two gap classes of one axis, which rests on the earlier attack's uniformity theorem (Prior) | **Refereed** (no defect; three wording repairs). Inputs: Voutier–Yabuta (published); local height bounds (Prior, pointwise forms refereed here); `z⁴ < g³` (Prior, Lean there; used only in §3); uniformity Theorem 3.5 (Prior; used only for fixed cutoffs)

## What I did not check

- **Theorem 3.5 itself**, and its Gao–Ge–Kühne input: only its statement, scope and referee verdict, read in the earlier attack's files.
- **The earlier Lean proof of \(z^4<g^3\)**: I read the statement and its hypotheses only, and did not rebuild it.
- **The generic independence of the eighteen sections** (Stage 0, refereed in `reviews/gap-index/`): taken as refereed.
- **The 2-isogeny descent sketch for \(m=2\)**: not followed line by line. The conclusion (rank 0) was checked with `ellrank`.
- **The \(O(\cdot)\) constant in \(\log\mathcal N(Z)=O(\log Z/\log\log Z)\)**: not derived in closed form. The envelope was evaluated exactly up to \(\log Z=3\cdot10^6\); the asymptote \(72/\log(3\log Z)\) is a heuristic from the prime number theorem.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp` (or set `GP`):

~~~sh
nice -n 19 python3 -B barrier/programme-b/gap_floor.py                              # under 1 s
t=$(mktemp); nice -n 19 python3 -B barrier/programme-b/gap_sectors.py --table "$t"  # about 5 s
cmp "$t" barrier/programme-b/gap_samples.csv && rm "$t"                             # identical
nice -n 19 gp -fq reviews/programme-b/part3_checks.gp < /dev/null                   # about 10 s; part3_checks.out
nice -n 19 python3 -B reviews/programme-b/part3_constants.py                        # about 2 s; part3_constants.out
~~~

`part3_checks.gp` covers:

- the independent recomputation of both floors over all candidates;
- the factor 3, flex translates, (1) and (2) on 20,599 readings;
- bound (3) on 27 same-class collections;
- the rank bound against `ellrank` for cubefree \(m\le150\);
- \(E_2\) of rank 0;
- the §3 and §5 examples.

`part3_constants.py` covers:

- all constants of §§1–3;
- the exact Hermite–basis bounds;
- the packing envelope table;
- the exact reconstruction replay on the 227 near-grids, with \(C_g\mid n\) and \(n\le2C_gU_g\).
