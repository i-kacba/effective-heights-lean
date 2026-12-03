# Lattice search on congruent-number curves

**Proved here, from refereed estimates.** Both axial triples have marked rank at least two in every magic square of nine distinct integer squares. In particular every step class of Mordell–Weil rank zero or one is excluded at every height. This uses the one-axis Gram inequalities and the elementary centre floor, independently of the rank-one working paper. [Inputs and proof of the inequalities](../THEOREM.md#2-proof) · [Referee](../../reviews/squares-22/REVIEW-PART3.md#11-the-inputs-re-derived)

**Exact computation with certificate and cross-check.** For squarefree `n ≤ 1000`, the respective counts of ranks zero, one and two are 247, 308 and 53. Every positive-rank row has a saturated basis. The certified search finds no board in any of the 53 rank-two classes when all three half-labels have sup-norm at most 512, equivalent to radius 1024 for the marked free coordinates. [Basis table](table.jsonl) · [Search certificate](search-512.out)

## 1. Rank zero and one at all heights

**Refereed elsewhere.** Use the primitive board, \(m=e^2\), \(e\ge65\), \(L=\log e\) and steps \(D,S>0\). On the \(D\)-axis the marks are nonzero rational doubles with distinct abscissae. Their heights \(h_i\) and their pairings satisfy
\[
h_i<L+\tfrac12\log 2,\qquad \sum_i h_i>2L+K_D,\qquad
|\langle P_i,P_j\rangle|
\le K_S/2+\tfrac14\log(6m/S)-\tfrac16\log2 .
\]
Here \(K_D\ge0\), \(K_S\le\frac12\log S\), and the height on a nonzero double is positive. The bounds apply to a single axis, regardless of the rank on the other axis. [Theorem §§1–2](../THEOREM.md) · [Referee on the trace and pairing bounds](../../reviews/squares-22/REVIEW-PART3.md)

**Proved here.** Rank zero is impossible by positivity. Every \(h_i<4L/3\), since \(e\ge65>2^{3/2}\). The pairing cap is at most \(L/2+(\log6)/4-(\log2)/6<2L/3\), since \(e\ge65>6^{3/2}/2\). If \(x\ge y\ge z\) are the ordered heights, then \(2L/3<x<4L/3\) and \(y>(2L-x)/2\). The concave function \(x(2L-x)/2\) has value \(4L^2/9\) at both ends of \([2L/3,4L/3]\). In rank one the absolute pairing of the two largest marks is \(\sqrt{xy}>2L/3\), contradicting the cap. Interchanging \(D,S\) covers the other axis. The same product estimate in the sector report uses the sharper pairing cap \(7L/12\) to give a quantitative minor bound \(5L^2/48\). The rank-one contradiction here uses the cap \(2L/3\). [Sector 23 Part 2 §1](../sector23/PART2.md#1-a-two-by-two-minor-on-each-axis)

## 2. Rank and saturated bases through 1000

**Exact computation with certificate and cross-check.** The table covers the 608 squarefree integers in the range. PARI 2.17.4 supplies the algebraic bounds via 2-descent and the Cassels pairing. The cubic \(x(x-n)(x+n)\) splits over \(\mathbf Q\), so its étale algebra is \(\mathbf Q^3\) and the component class groups are trivial. The replay compares the bounds with the separately audited PARI and Monsky census, including the Cassels deduction. For each of the 16 intervals \([0,2]\), Tunnell's necessary equality fails. For odd \(n\), the counts are of \(2u^2+v^2+cw^2=n\) for \(c=8,32\). For even \(n\), count \(4u^2+v^2+cw^2=n/2\). Equality would require the first count to be twice the second. The program compares its sign-weighted count against a literal scan of all signed triples on \(n\le120\) and on all 16 cases used to close an interval. This uses the necessary direction of Tunnell's theorem. [PARI `ellrank`](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank) · [Tunnell](https://doi.org/10.1007/BF01389327) · [Prior census](../../exotic/parity/square-census.jsonl) · [Independent referee replay](../../reviews/parity/REVIEW.md) · [Certificate checker](check_table.py)

**Proved here.** The rational torsion is \(\{O,(-n,0),(0,0),(n,0)\}\). The last three points are rational two-torsion. Every rational double different from \(O\) has positive canonical height by the normalized duplication estimate, so the double of any torsion point is \(O\). [Duplication comparison](../THEOREM.md#4-the-theorem)

**Exact computation with certificate and cross-check.** PARI gives independent points of the exact rank and saturates at every prime below 31. To prove full saturation, put \(\widehat h\sim h(x)/2\). For \(x/n=[a:b]\), duplication sends this pair to
\[
\big[(a^2+b^2)^2:4ab(a^2-b^2)\big].
\]
For \(H=\max(|a|,|b|)\) the new maximum before cancellation is at most \(4H^4\). Three exact duplications followed by the geometric height tail give \(\widehat h(P)\le 4^{-3}(h(x([8]P)/n)/2+\log(4)/6)\). The replay uses the bit length to bound \(h\) and \(\log2<7/10\). Write \(U_i\) for these rational upper bounds. The Voutier–Yabuta lower bound on the height of every nontorsion rational point gives \(\mu\ge \log n/8+(5/16)\log2\), and the replay rounds down using \(\log2>2/3\). In rank one the squared free-lattice index is at most \(U_1/\mu\). In rank two it is at most \(4U_1U_2/(3\mu^2)\) by the planar Hermite bound and the determinant bound for the basis Gram matrix. The largest squared-index bounds are \(217987/1840<119\) in rank one and \(4016221/43200<93\) in rank two, both below \(31^2\). The index is therefore one. The table records the squared-index bound, the descent data, the generators and any Tunnell counts. [PARI `ellsaturation`](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellsaturation) · [Height floor and normalization](../REPORT.md#4-rank-and-programme-b) · [Voutier–Yabuta](https://doi.org/10.1142/S1793042113500176) · [PARI driver](bases.gp) · [Basis table](table.jsonl)

**Third-party unverified.** The 361 positive-rank classes agree with OEIS A006991 through 1000. The comparison with Cremona's `allcurves` shards through conductor 19,999 agrees on all 19 matching classes, including rank-two class 34. The replay treats both lists as comparisons only. [OEIS A006991](https://oeis.org/A006991) · [Cremona's tables](https://github.com/JohnCremona/ecdata/tree/master/allcurves)

## 3. Exact board test

**Proved here.** If \(D=nk^2\), the isomorphism to \(E_n\) scales \(x\) by \(k^{-2}\) and \(y\) by \(k^{-3}\). A rank-two basis \(A,B\) gives each mark as \(2(aA+bB)\) because torsion has exponent two. Use the representative \(a>0\) or \(a=0,b>0\), since the two opposite points have the same abscissa. Distinct representatives have distinct rational abscissae. Thus `R` is the maximum absolute **half** coordinate and \(2R\) is the corresponding maximum marked free coordinate.

**Proved here.** For a finite nontorsion half \(P=(u,v)\), the abscissa \(x=x(2P)\) satisfies
\[
 x=\left(\frac{u^2+n^2}{2v}\right)^2,\qquad
 x\pm n=\left(\frac{u^2\pm 2nu-n^2}{2v}\right)^2 .
\]
In particular \(x>n\), since equality requires \(u/n\) to be an irrational root of \(t^2-2t-1=0\). Three such distinct abscissae in arithmetic progression \(m-s,m,m+s\) supply all nine positive rational squares \(m+is+jn\), \(i,j\in\{-1,0,1\}\). If two cells coincide, then \(s/n\in\{1/2,1,2\}\) and the entries include four distinct rational squares in arithmetic progression, impossible by Fermat's four-squares theorem. The nine entries can therefore be placed in the magic layout of Theorem §1. A common denominator of their rational roots scales them to integer squares and changes \(n\) to a step in the same squarefree class. Conversely the board supplies exactly such an abscissa progression. [Magic layout](../THEOREM.md#1-board-marks-and-centre) · [Fermat's four-squares theorem](https://doi.org/10.4171/RMI/754)

## 4. Search certificate and survivors

**Proved here.** For \(x_i=[A_i:B_i]\), the necessary congruence for a progression with midpoint \(j\) and endpoints \(i,k\) at each good odd prime is
\[
 A_iB_jB_k-2B_iA_jB_k+B_iB_jA_k=0 .
\]
For affine endpoints and midpoint this is a join on \((x_i+x_k)/2\). Every label in the bucket is retained. A residue at infinity is represented by \(B=0\). Exactly one infinity fails the test, and two or three infinities pass. The join covers the exceptional cases explicitly and discards repeated labels. Primality is checked by trial division and good reduction by \(p\nmid 2n\). Exact rational group arithmetic and the abscissa equality check each survivor. [Join](join.cpp) · [Exact confirmation and direct replay](search.py)

**Proved here.** If \(p\equiv3\pmod8\), the three abscissae of an exact progression of rational squares have equal \(p\)-adic valuation. Divide all three by an even power of \(p\) to make the minimum valuation zero. A single unit cannot cancel in the progression equation. If there are two units, the quotient of their square residue classes would be \(-1\), \(2\) or \(1/2\), each a nonsquare at such a prime. In particular all three have poles or all three are finite. The wide join groups labels by four secondary small-prime residues. It skips a pair of bins when this pole test fails or, for two finite endpoints, when no enumerated label has the midpoint residue. Once a pair passes, the primary join and the tests on individual midpoint labels use every modulus. [Implementation](join.cpp)

**Exact computation with certificate and cross-check.** At \(R=3\), the direct implementation computes all points over \(\mathbf Q\) by independent scalar multiplication, loops over all triples and all three choices of midpoint, then tests the cleared numerator. It matches the C++ candidate sets on all 53 classes at \(p=1009\) (673 candidates) and on classes 34, 41 and 65 at \(p=7\) (10,380 candidates). The latter exercise includes 12, 10 and 10 pole labels respectively in 24 labels per class. The check compares exact progression sets too. For the pole restriction and endpoint grouping the radius-four replay uses 59 and 67, retaining 1,132 candidate triples, and runs an additional four-bin-prime control on every class. [Small-box certificate](checks.out)

**Exact computation with certificate and cross-check.** The three-prime run uses \(p=1048573,\ q=1000000007,\ r=1000000009\). At \(R=128\), there are 33,024 labels per class. These stages retain 910,184,160 triples, two triples (one each in classes 410 and 546), and zero triples. With the recorded label signs, the primitive linear relations for the two modular survivors are \((5140,-1113,-2010)\) and \((6879,7332,-7666)\). Both tuples fail the third modulus. No rational progression triple survives, so this search supplies no relation word of an actual board. [Radius-128 certificate](checks.out)

**Exact computation with certificate and cross-check.** At \(R=512\), each class contributes 525,312 nonzero double abscissae. The endpoint bins cover 7,312,732,558,848 possible unordered endpoint pairs before the bin restrictions, across all 53 classes. After the bin restrictions, the join at 1048573 gives 6,728,763,945 candidate triples. The tests at 59, 67, 83 and 107 reduce this to 1,302,917,351, 151,770,145, 26,031,793 and 2,653,567. The prime 1000000007 eliminates all remaining tuples. The certificate records all 53 classes once in basis-table order after merging the sub-batches. Thus there is no qualifying board up to half-coordinate radius 512 in any of these classes. [Radius-512 certificate](search-512.out)

**Proved here.** The near-board search takes two complete rows at distinct abscissae \(x,y\) and tests the missing row centre at \((x+y)/2\), \(2x-y\) and \(2y-x\). These cover a missing middle row and either missing outer row. At each prime where both centres are finite, every actual rational square in the third row must reduce to a square, including zero. The test intersects the three-bit sets of possible square positions over the primes. It then checks all cell distinctness and the surviving squares over \(\mathbf Q\). [Near-board search and unscreened replay](near.py)

**Exact computation with certificate and cross-check.** At \(R=16\), the near-board search tests 23,483,664 choices of two complete rows and missing-row position across the 53 classes. Fifty-seven choices pass the modular square tests. Exact reconstruction finds no distinct-cell configuration with eight or nine squares. The independent unscreened \(R=2\) check covers all classes and 10,494 choices. It also recovers Bremner's seven-square configuration in class 154. Its two complete rows have half-labels \((0,1)\) and \((1,0)\), and \(k=30\) rescales their roots to \((23,373,527)\) and \((205,425,565)\). The third row is \(289^2,222121,360721\). The test allows a negative nonsquare entry and applies the radius to the two complete rows. [Bremner control](../sector23/REPORT.md) · [Near-board certificate](checks.out)

## 5. Residual rank-two cases

**Refereed elsewhere.** A board with a rank-two axis has opposite marked rank three and opposite common depth \(>0.23\log e\). The dependency of its three rank-two marks has a primitive coefficient of absolute value at least five. The sector count \(O_\eta(H^\eta)\) gives sparsity as the root-height bound \(H\) grows. [One-axis depth and relation analysis](../effective/PART3.md) · [Sector report and referee](../sector23/REPORT.md) · [Sector referee](../../reviews/squares-sector23/REVIEW.md)

**Open.** For the 53 rank-two classes in the table, the exact residual test is a triple of distinct nonzero lattice labels with rational abscissa second difference zero and with at least one half-label of sup-norm greater than 512. A uniform height bound on the three marks for each fixed class would cap the box. The known upper bounds on mark heights and relation coefficients grow with \(\log e\). Rank-two classes above 1000 and marked rank two in higher-rank groups lie outside the bounded search. [Height and coefficient inequalities](../THEOREM.md#5-one-rank-two-axis-and-one-rank-three-axis)

**Proved here.** A fixed finite set of modular join conditions cannot by itself cap the residual coordinates. For each chosen good prime, the reduction map on the free group has finite image. Multiples of a common integer annihilating the finitely many images give arbitrarily large distinct labels reducing to \(O\) at every selected prime. All the homogeneous progression congruences then hold. This leaves the exact rational equality or a bound using places that vary with the labels as the next restriction.

## Replay

**Exact computation with certificate and cross-check.** Run from the repository root with PARI/GP 2.17.4, Python 3.10 or later and a C++17 compiler.

```bash
scratch="$(mktemp -d)"
nice -n 19 gp -fq -s 64M < squares/classes/bases.gp > "$scratch/pari.jsonl"
nice -n 19 python3 -B squares/classes/check_table.py "$scratch/pari.jsonl" > "$scratch/table.jsonl"
cmp "$scratch/table.jsonl" squares/classes/table.jsonl
nice -n 19 c++ -std=c++17 -O3 -Wall -Wextra squares/classes/join.cpp -o "$scratch/join"
```

Run the small controls and the near-board search.

```bash
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 3 1009 --direct
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 3 7 --direct --only 34 41 65
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 4 59 67 --direct
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 4 1009 59 67 83 107 --direct
nice -n 19 python3 -B squares/classes/near.py 2 --direct
nice -n 19 python3 -B squares/classes/near.py 16
```

Run the large boxes.

```bash
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 128 1048573 1000000007 1000000009
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 512 1048573 59 67 83 107 1000000007 1000000009 > "$scratch/search-512.out"
cmp "$scratch/search-512.out" squares/classes/search-512.out
```

**Third-party unverified.** To repeat the list comparisons, download the OEIS A006991 b-file and Cremona's two cited shards. Pass them as input files to the checker.

```bash
curl -fsSL https://oeis.org/A006991/b006991.txt -o "$scratch/congruent.txt"
curl -fsSL https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999 -o "$scratch/cremona1.txt"
curl -fsSL https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.10000-19999 -o "$scratch/cremona2.txt"
nice -n 19 python3 -B squares/classes/check_table.py "$scratch/pari.jsonl" --oeis "$scratch/congruent.txt" --cremona "$scratch/cremona1.txt" "$scratch/cremona2.txt" > "$scratch/compare.jsonl"
cmp "$scratch/compare.jsonl" squares/classes/table.jsonl
```
