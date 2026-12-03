# Referee report: Programme B, bounded relations for rational cell marks

Reviewed: [`barrier/programme-b/REPORT.md`](../../barrier/programme-b/REPORT.md) with `LatticeLemma.lean`, `check.py`, `grid_samples.csv` (SHA-256 prefixes `f9273ab54011`, `1892f548adf5`, `8f88f4294f80`, `cfe2a6ae0e95`), and the author's source notes. Background read: `docs/prior-work-cubes.md`, `classical/gram-spec/SPEC.md`, `literature/adjacent/REPORT.md`, `general/gram-formula/REPORT.md` §3, `barrier/programme-a/REPORT.md`, the earlier attack's Gram referee report (local height decomposition) and its pair-map surface exclusion with its referee report.

## Verdict

**No clear defects found.** I checked Sections 1 to 4 line by line and they are correct as stated. The numbers in Section 5 reproduce exactly, both from the checked-in table and from the original archive. The logic of Section 6 is right, and it uses the earlier result within its scope. The report's own description of that scope is accurate: Section 6 does **not** prove finiteness. Two small gaps can be fixed with one sentence each (see (b) below). None of them changes a statement.

| Claim | Verdict | Level after this review |
|---|---|---|
| 1. Lattice lemma, integral-basis strengthening, torsion factor 6 | Correct | Refereed. Independent-word version: Lean modulo Hermite's inequality |
| 2. Voutier–Yabuta assembly \(\mu>L/36-0.265\); upper bound \(h\le\log H+0.635\) | Correct; the source was checked | Refereed. Inputs: Voutier–Yabuta (published) and the local \(\Xi\) bounds (Prior, refereed there) |
| 3. Common-pole floor at all primes incl. 2, 3; sector theorem \(h/\mu<97\); exceptional sectors | Correct | Refereed. Inputs: as in 2, plus the uniform floor 0.074 (Prior, refereed there) |
| 4. \(B_4,B_5,B_6=18\,818,\ 262\,104,\ 4\,215\,456\); lattice counts | Correct | Refereed (exact arithmetic) |
| 5. `check.py`, range \([1.000917,1.383947]\), cyclic value 9 | Reproduced | Numerical |
| 6. Marked rank \(\le4\) in the favourable sector lies on finitely many curves and points | Logic correct; conditional on a Prior geometric result; **not** finiteness | Written, conditional on Prior |

## 1. Lattice lemma (claim 1)

**Proof.** Each step checks:

- Maximal minors in an integral basis of \(\Lambda\) are integers equal to the volume ratios.
- Hadamard gives \(\mathrm{vol}(v_I)\le h^{r/2}\). Hermite, \(\mu\le\gamma_r\,\mathrm{covol}^{2/r}\) with \(\mu\) a squared length, gives \(\mathrm{covol}\ge(\mu/\gamma_r)^{r/2}\).
- With a maximal pivot, Cramer gives \(|C_{ij}|\le1\) and \(\Delta C_{ij}\in\mathbb Z\).
- The words \((-\Delta Ce_j,\Delta e_j)\) are independent. They span \(R\otimes\mathbb Q\), and \(R\) is saturated.
- The counterexample with marks \(2,1,1\) is correct: \(\Delta=2\), and \((0,1,-1)\notin\langle(-1,2,0),(-1,0,2)\rangle\).

**Basis.** The projection \(R\to\mathbb Z^k\) is injective, because \(A\) is nonsingular. Its image is \(L=\{z:Cz\in\mathbb Z^r\}\). The map \(z\mapsto Vz\bmod A\mathbb Z^r\) is onto \(\Lambda/A\mathbb Z^r\), because the columns generate \(\Lambda\), and its kernel is \(L\). So \([\mathbb Z^k:L]=\Delta\).

For the column HNF, \(a_j+\sum_{i<j}(a_i-1)=1+\sum_{i\le j}(a_i-1)\le\prod a_i\), since \((x-1)(y-1)\ge0\). The lift \((-Cz,z)\) has sup-norm at most \(\|z\|_1\), since \(|C_{ij}|\le1\). In 400 random tests (`verify.gp` §E: ranks 1–5, up to 10 columns, some with correlated columns), every lifted HNF basis was an integral basis of `matkerint` with sup-norm \(\le\Delta\). There were 0 failures.

**Which lattice \(\mu\) is the minimum of.** It is the minimum of the *generated* lattice \(\Lambda=\Gamma/\Gamma_{\rm tors}\), where \(\Gamma=\langle P_1,\dots,P_9\rangle\). It is not the minimum of the saturation or of \(E_d(\mathbb Q)/\mathrm{tors}\). Hermite is applied to the same \(\Lambda\), so the usage is consistent:

- Voutier–Yabuta and 0.074 hold on all of \(E_d(\mathbb Q)\), so they also hold on \(\Lambda\).
- The common-pole floor holds on \(\Gamma\) only, as the report says.

**Torsion.** \(R\to\Gamma_{\rm tors}\), \(w\mapsto\sum w_iP_i\), is onto, with kernel \(R_0\), so \([R:R_0]=|\Gamma_{\rm tors}|\). For the projection of \(R_0\) the index is \(\Delta|\Gamma_{\rm tors}|\), which gives the exact-basis bound. The divisibility \(|E_d(\mathbb Q)_{\rm tors}|\mid6\) holds, both by the Dirichlet argument given and by the classical list. The Eisenstein paragraph (covolume \((\sqrt3/2)^rD_0^2\), coordinate bound \(2|z|/\sqrt3\), splitting by conjugation) is correct.

**Lean.** I ran `nice -n 19 lake env lean -j1 barrier/programme-b/LatticeLemma.lean`. It exited 0 in about 4 s with no warnings. The file contains no `sorry`, `admit`, `axiom` or `native_decide`. All three theorems depend only on `propext`, `Classical.choice`, `Quot.sound`. The theorems state:

- `smallRelations`. Assumed:
  - a real basis `b` of an \(r\)-dimensional inner-product space;
  - integer matrices `A` (with \(\det A\ne0\), the first minor, *not* assumed maximal) and `V`;
  - `hmin`: every nonzero integral combination has length \(\ge\) `shortest`;
  - `hermite`: \(\forall u\), if \(u\) bounds all nonzero lattice lengths below then \((u/g)^r\le|\mathrm{vol}(b)|\). This is Hermite's inequality for *this* lattice with \(g=\sqrt{\gamma_r}\), assumed and not proved;
  - column lengths \(\le\) `radius`.

  Proved: \(k\) \(\mathbb Z\)-independent integer words annihilating the columns, with entries \(\le\mathrm{radius}^r/(\mathrm{shortest}/g)^r=(\gamma_rh/\mu)^{r/2}\). Both kinds of entry are bounded by Hadamard over covolume, so maximality is not needed for this weaker statement.

  Not in Lean: the values of \(\gamma_r\), the maximal pivot, the HNF basis, torsion, and every height interpretation.
- `recombineLang`. Pure real arithmetic from the disjunction of the four rounded Voutier–Yabuta rows, which is assumed.
- `favourableRatio`. Pure real arithmetic from five assumed real inequalities (floor, Lang, pole, height decomposition, sector).

The report's description ("Lean-verified modulo the stated Hermite inequality in coordinates"; "scalar height transfer modulo its displayed inputs") is accurate.

## 2. Height inputs (claim 2)

**Voutier–Yabuta at the source (arXiv 1305.6560v4).**

- *Statement.* Theorem 1.2 assumes \(b\in\mathbb Z\) sixth-power-free and \(P\in E_b(\mathbb Q)\) nontorsion on \(y^2=x^3+b\). The four cases are by Tamagawa indices at \(p>3\). The constants in the report's table match the theorem exactly:

  | Case | \(b<0\) | \(b>0\) |
  |---|---|---|
  | (a), slope \(1/6\) | \(\log2+\tfrac12\log3\) | \(\tfrac23\log2+\tfrac34\log3+0.006\) |
  | (b), slope \(1/24\) | \(\tfrac14\log2+\tfrac5{48}\log3\) | \(\tfrac16\log2+\tfrac16\log3+0.002\) |
  | (c), slope \(1/18\) | \(\tfrac29\log2+\tfrac14\log3+0.004\) | \(\tfrac13\log2+\tfrac16\log3+0.004\) |
  | (d), slope \(1/36\) | \(0.2247\) | \(0.2262\) |

- *Normalisation.* §2 defines \(\hat h=\frac12\lim4^{-n}h(x(2^nP))\) and states that it is half of PARI's `ellheight`. This agrees with the report. Numerically, \(G=(24,144)\) on \(y^2=x^3+6912\) gives `ellheight/2` \(=0.0750534\).
- *Exhaustiveness.* At \(p\ge5\) the Kodaira types of a Mordell curve are II, IV, I\(_0^*\), IV\(^*\), II\(^*\), with \(c_p\in\{1,3\},\{1,2,4\},\{1,3\}\) respectively. So \(c_p\mid12\), no single prime has \(6\mid c_p\), and (a)–(d) exhaust the possibilities.
- *Model reduction.* \(v_2(16d)=4+v_2(d)\in[4,9]\). Dividing by \(2^6\) when \(v_2(d)\ge2\) gives a sixth-power-free \(b=16d/k^6\) with \(k\in\{1,2\}\), the same sign, and \(\log|b|\ge L-\log4\).
- *Recomputed constants.* \(1.5231, 0.3584, 0.5097, 0.26471\), which round outward to \(1.524, 0.360, 0.511, 0.265\).
- *Crossovers.* Rows (a), (b), (c) dominate row (d) for \(L\ge9.065,\ 6.84,\ 8.856\) respectively. For \(L\le9.54\), that is \(|d|\lesssim1.39\cdot10^4\), the bound is vacuous and only the 0.074 floor (and the pole floor) act. The statement \(\mu>L/36-0.265\) for every \(d\) is correct.
- *Quartic remark* (arXiv 1104.4645v4, Theorem 1.2). Slope \(1/16\), the six added multiples of \(\log2\) and the residue classes match the source.

**Upper bound.** \(-3H^6\le D\le5H^6\): use Cauchy–Schwarz for the lower bound, and separate convexity with vertex values \(-3,5\) for the upper. The prior local bounds give \(\Xi_2\le\frac13\log2\), \(\Xi_3\le0\), \(\Xi_\infty\le\frac13\log\frac32\), so \(\hat h-h(t)/6\le\frac13\log3\). With \(h(t)\le\log(5H^6)\) for the unreduced fraction \(4b^3c^3/D\), this gives \(c=\frac16\log5+\frac13\log3=0.634444\). The derivation does not use the defective scalar identity; I checked its \((2,3,4)\) example: \(D=-23\), missing term \(\frac12\log\frac43\).

**Numerics** (`verify.gp`, output `verify.out`).

- *Upper bound.* 600 random signed and positive primitive packets (coefficients up to \(10^6\)) give \(\max(\hat h-\log H)=0.302\). 25,500 packets near the extremal vertex \(D\approx5H^6\) and near the sextic give \(0.351\). Both are below \(c=0.6344\).
- *Lower bounds.* Full Mordell–Weil lattices from `ellrank` plus `ellsaturation` (to 200), with minima by `qfminim`: 356 curves with \(|d|\le300\), and 794 targeted classes with additive primes \(\ge5\) that populate all four rows. Results:
  - The minimum margin over the exact row bound is \(0.130, 0.185, 0.192, 0.095\) for rows (a)–(d).
  - The margin over \(L/36-0.265\) is at least \(0.211\).
  - The smallest \(\mu\) found is \(0.0768\), and \(d=432\) gives \(0.07505\). Both exceed 0.074.

  These lattices are saturated only at primes up to 200, so the check can only miss violations. None was found.

## 3. Favourable sector (claim 3)

**Common-pole floor.** On the integral model \(y^2=x^3+16d\), \(\{v_p(x)\le-2j\}\cup\{O\}\) is the subgroup \(E_j(\mathbb Q_p)\) for every \(p\) and every \(j\ge1\). The formal group law has coefficients in \(\mathbb Z[a_i]\), and minimality is not needed. This includes \(p=2,3\) and the nonminimal case \(v_2(16d)\ge6\). So every \(Q\ne O\) in \(\Gamma\) has \(e_p(Q)\ge(v_p(g)+v_p(16d)/6)\log p\).

I rederived the remaining budget from the definitions:

- First term: \(\frac16\log^+|t|+\frac14\Psi_\infty(t)=\frac1{24}\log\max(64|t+1|^3,|t||t-8|^3)-\frac14\log2\ge\frac18\log\frac78\) for all complex \(t\). The tail is at least \(-B_+/12\). With \(\Xi_3\ge-\frac14\log3\) and \(\Xi_2\ge0\), this gives \(-0.353078>-0.354\) for \(d>0\).
- For \(d<0\), real points have \(t\le-1\), and \(-\frac13\log2+\frac16\log r+\frac18\log(1+8/r)\) is increasing on \(r\ge1\). This gives exactly \(-\frac13\log2\) after the 3-adic term.

Hence \(\mu\ge K_*-0.354\ge F-0.354\). Numerically (`verify.gp` §B3, 18,552 marks and words): \(\min(\hat h-\text{finite depths})=-0.2747\) for \(d>0\) (bound \(-0.354\)) and \(-0.2220\) for \(d<0\) (bound \(-0.2310\)). The negative-sign constant is therefore nearly sharp.

At 2 and 3, §C2 builds packets with common poles of depth 1 to 3 at 2 (with \(v_2(16d)\in\{6,7,8,9\}\), including nonminimal models) and of depth 1 to 2 at 3. In all of them, all 342 words with coefficients in \([-3,3]^3\) stay in the predicted formal subgroup, and \(\mu\) exceeds \(K_*-0.354\).

**Sector algebra.** The identity \(\log H=L/6+\log s+\rho\) holds. The partition (favourable, (i), (ii)) is disjoint and exhaustive. With \(L/6<6\mu+1.59\), \(F\le\mu+0.354\), \(T\le6\mu+1.59\) and \(\mu\ge0.074\):

\[h/\mu\le19+(4.77+0.354+0.634444)/0.074=96.8168<97.\]

With 0.635 in place of \(c\) the bound is \(96.824\), which is what the Lean file uses. The \(t\)-scaled version \(7+12t+(1.944+c+3.18t)/0.074\) is also correct. The constant is dominated by the uniform floor: \(77.8\) of the \(96.8\) is \(5.76/0.074\).

**Scale formula.** For \(p\mid s\) at least two coefficients are units, since one unit would make \(D\) a unit. So \(\max_{\rm packet}v_p(b_i)=v_p(s)-\mathbf 1_{p=2}\), and the displayed formula for \(S\) follows. I verified the \(p=5\) example exactly for \(b=6\,291\,751\): the congruence holds, \(v_5(D)=12\), \(v_5(s)=2\), and the depths are \(1,1,2\). It correctly shows that the amendment's description of regime (i) ("primes where not all nine cells are poles") was too narrow. The report's corrected description is right.

**Exceptional sectors.**

- *Construction.* The Latin array of the values \((bc)^3,(ac)^3,(ab)^3\) is a positive semi-magic square, and each of its transversal packets is \((a,b,c)\) up to order.
- *Examples.* Recomputed:
  - \((1,1,25)\): \(d=15621,\ s=5,\ F=0,\ S=\log5\), and \(T=L/6=1.6093952<\log5\) (a margin of \(4\cdot10^{-5}\)). Sector (i).
  - \((10464,10464,1)\): \(d=-293314247,\ s=5,\ F=\log5,\ S=0,\ \rho=4.3968>T=3.2495\). Sector (ii).
- *The \((1,1,q^2)\) family.* The argument (\(\gcd(q,q^6-4)=1\), \(s'<q\)) is correct, and I checked it for odd \(q=3,\dots,61\).

The claim that both sectors occur for positive rational squares with repeated entries is therefore **true**, but see concern (c1).

## 4. Coefficient bounds and counts (claim 4)

The exact values used are \(\gamma_r^r=4/3,2,4,8,64/3,64,256\) for \(r=2..8\) (Korkine–Zolotarev and Blichfeldt; \(\gamma_4=\sqrt2\), \(\gamma_5=8^{1/5}\), \(\gamma_6=(64/3)^{1/6}\)). Since \(h/\mu<97\) strictly, \(\Delta\le\lfloor(97\gamma_r)^{r/2}\rfloor=B_r\). In exact integer arithmetic:

| Rank | \(B_r\) |
|---:|---:|
| 2 | 112 |
| 3 | 1,351 |
| 4 | 18,818 \((=2\cdot97^2)\) |
| 5 | 262,104 |
| 6 | 4,215,456 |
| 7 | 71,910,292 |
| 8 | 1,416,468,496 |

The counts also check:

- The pivot-chart ceilings have 98, 122 and 134 digits.
- The refined bound \(4\binom9r3^{r(9-r)}B_r^9\) is below \(10^{51},10^{62},10^{71}\). Its sublattice count \(\le B^r\prod_{j\le r}\zeta(j)\) is correct, and \(\prod_{j=2}^8\zeta(j)=2.2857<4\).
- \(N_4,N_5,N_6=45\,545,\ 482\,619,\ 4\,666\,829\), and \(N_r^{9-r}>10^{23},10^{22},10^{20}\).

The lower comparison is a valid abstract count: identity pivot, minimum 1, distinct graphs.

## 5. Numerical replay (claim 5)

- *Replay.* `nice -n 19 python3 barrier/programme-b/check.py` exits 0 and reproduces every printed figure:
  - \(h/\mu\in[1.0009173,1.3839470]\), median 1.1529;
  - \(U/M\in[6.9766,10.9194]\);
  - all 399 records in the favourable sector;
  - cyclic packet ratio \(9.000000000000002\), with \(2G,3G\) verified by `ellmul`;
  - eight conic additions verified by `elladd`.
- *Regeneration from the archive.* Rebuilding the table from the earlier attack's original archive (`--forms/--grams`, written to a scratch file) gives a table identical to `grid_samples.csv`: 0 mismatches over all columns.
- *Independent recomputation* (`verify_grid.py`, which uses only the two packet triples per row). My own marks and scale, `ellheight/2` at 80 digits and `qfminim` reproduce \(h,\mu,h/\mu\) with maximum deviation \(3.6\cdot10^{-15}\). Range \([1.000917,1.383947]\).
- *Exact value.* \(h/\mu=9\) is exact, because \(\Gamma=\langle G\rangle\) modulo torsion.

## 6. Consequence for Programme A (claim 6)

**Logic.** The relation scheme of a saturated \(R\) of rank \(k=9-r\) lies in torsion translates of \(B_R\), an abelian subvariety of dimension \(r\). Take a component of dimension \(\ge2\) through a physical point. Any such component contains an irreducible surface through that point, inside a translate of \(B_R\). For \(r\le4\), \(B_R\) lies in an abelian fourfold.

The earlier attack's pair-map theorem says: no irreducible surface in \(V\) inside a translate of an abelian fourfold contains a physical point. Its successive-packet argument covers minimal translates of dimension 2 or 3. So every such component has dimension \(\le1\). This is within the theorem's scope: it allows arbitrary translates, any abelian fourfold, and every physical point, of which rational ones are a special case.

Two things are used without being stated:

- **Quasi-finiteness.** The transfer from the original root chart (via the sextic cover) to \(V\) needs the map to be quasi-finite near physical points, so that a surface upstairs stays a surface in \(V\). This holds: the ordinate differences recover the cubes up to scale, hence the roots up to \(\mu_3\) per cell. The report delegates it to Programme A's cover identification, which is unrefereed.
- **Prior status.** The theorem itself is Prior. It was refereed in the earlier attack, but its referee took the fourfold-geometry input (dominance, rank-three hyperplanes, moving centre) from an earlier written proof without re-reviewing it.

**What is proved,** conditional on that Prior result: in the favourable sector, every physical rational square of marked rank \(\le4\) lies in the union of the components of dimension \(\le1\) through the physical region of finitely many finite-type relation schemes. These are explicit in principle: up to about \(10^{51}\) lattices at rank 4, none of them computed.

**What is not proved:**

- **Finiteness.** A curve of geometric genus 0 or 1 on the original model can carry infinitely many rational points. Faltings needs genus \(\ge2\) *after descent* to the original root variety. Genus on the sextic cover does not transfer, as Programme A's torsion quartic shows.
- **Any height bound** or explicit list.
- **Anything in sectors (i) and (ii).**
- **Dimension \(\le1\) at marked ranks 5 and 6.** Translates there have dimension 5 or 6, and the prior exclusion does not apply.

The report states all of these limits itself ("Conditional curve theorem", "Genus on a finite cover does not imply the same genus after descent"). For marked rank \(\le3\) the content overlaps the classical range \(n-s_0=3\). The new part is rank 4, and rank 3 in a stronger, ratio-based form.

## Findings by category

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. *§6.* State explicitly that the root-chart-to-\(V\) map is quasi-finite on the physical chart, citing the recovery of the cubes from the ordinate differences (earlier attack, with kernel-checked algebra). At present this rests only on Programme A's unrefereed cover identification.
2. *§6 and the README.* Label the rank-\(\le4\) consequence as "written, conditional on the earlier attack's surface exclusion (Prior)". Note that one of that exclusion's five inputs was not re-reviewed even there.

**(c) Weak concerns.**

1. The exceptional-sector witnesses are degenerate: \(a=b\), only two distinct entries, marked rank \(\le2\). They show nonemptiness among positive rational semi-magic squares with repeated entries, nothing more. It is unknown whether any grid with distinct entries, or of marked rank \(\ge4\), lies in either exceptional sector, and also whether the favourable sector contains every potential square.
2. The 399 records test five-mark sublattices of rank-5 eight-cube grids. On a complete square, \(F\) can only decrease and \(H\) can only grow, so "favourable for five marks" does not predict sector membership for nine marks. The report already says this. It is illustration, not evidence about the barrier ranks.
3. The constant 97 depends essentially on the uniform floor 0.074, which is Prior and is not re-proved here. Without it, the bound fails when \(L\le9.54\) and \(F\le0.354\). My numerical checks agree with it: the prior inequality \(h(W)\le6\hat h+\log18\) holds on 18,552 points with maximum \(1.648<2.890\), and no \(\mu\) below 0.07505 was found.

**(d) Optional remarks.**

1. *§4.* The "smaller" refined count is not smaller at \(r=8\) (88 against 86 digits).
2. Using the sign-specific floor \(K_*-\frac13\log2\) for \(d<0\) slightly lowers 97. The pointwise bound \(U/M\) in (1) is the better practical tool: it is at most 10.92 on all 399 records.
3. `LatticeLemma.lean` is standalone and not imported by the library root. Add it if it should be built in CI.

## Statements safe to use

1. **Lattice lemma** (Refereed; independent-word form Lean modulo Hermite). For \(v_1..v_n\) in a Euclidean lattice with \(\Lambda=\sum\mathbb Zv_i\) of rank \(r\ge1\), \(h=\max\|v_i\|^2\), \(\mu=\min_{\Lambda\setminus0}\|v\|^2\): the saturated relation lattice \(R\) has an integral basis of sup-norm \(\le\Delta\le\lfloor(\gamma_rh/\mu)^{r/2}\rfloor\). For points of an abelian group with \(\Lambda=\Gamma/\Gamma_{\rm tors}\), the exact relations have a basis of sup-norm \(\le\Delta|\Gamma_{\rm tors}|\). On \(E_d(\mathbb Q)\), \(|\Gamma_{\rm tors}|\mid6\).
2. **Floors** (Refereed). Inputs: Voutier–Yabuta, published; 0.074 and the local \(\Xi\) bounds, Prior and refereed there.
   - Every nontorsion \(P\in E_d(\mathbb Q)\) has \(\hat h(P)>\max(0.074,\ \log|d|/36-0.265)\).
   - Every \(Q\ne O\) in the group generated by the nine marks has \(\hat h(Q)\ge K_*-0.354\) for \(d>0\), and \(\ge K_*-\frac13\log2\) for \(d<0\), where \(K_*=\sum_{p\mid g}(v_p(g)+v_p(16d)/6)\log p\ge F\). This holds at all primes, including 2 and 3.
3. **Upper bound** (Refereed; Prior \(\Xi\) bounds). Every mark of a primitive packet \(L\) has \(\hat h\le\log H_L+\frac16\log5+\frac13\log3<\log H_L+0.635\).
4. **Sector theorem** (Refereed; arithmetic in Lean). For every rational grid with \(D\ne0\), \(h/\mu\le U/M\). In the favourable sector (\(S\le T\), \(\rho\le T\), \(T=\max(1,L/6,F)\)), \(h/\mu<96.82<97\).
5. **Coefficients** (Refereed). In the favourable sector, the saturated relation lattice has a basis of sup-norm \(\le18\,818,\ 262\,104,\ 4\,215\,456\) at marked rank 4, 5, 6. The bound is six times larger for exact relations.
6. **Curves** (Written, conditional on the Prior surface exclusion and the quasi-finiteness in (b1)). In the favourable sector, physical rational squares of marked rank \(\le4\) lie on finitely many curves and points of explicit finite-type schemes. **This is not finiteness.**

## Replay

From the repository root, with PARI/GP 2.17 as `gp`:

~~~sh
nice -n 19 lake env lean -j1 barrier/programme-b/LatticeLemma.lean
nice -n 19 python3 barrier/programme-b/check.py
nice -n 19 gp -fq reviews/programme-b/verify.gp < /dev/null      # about 30 s; output in verify.out
nice -n 19 python3 reviews/programme-b/verify_grid.py            # about 1 s; output in verify_grid.out
~~~

The regeneration from the archive needs the earlier attack's `grid_pairs.gp` and `grid_pairs.out`. Pass them as `--forms/--grams` with `--table` pointing to a scratch file.
