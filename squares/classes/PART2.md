# Step classes and centre bounds for magic squares of squares

## 1. The step-class corollary

**Deduction from the refereed two-axis theorem and the independently checked one-axis rank floor.** Let an integer magic square have nine distinct squared entries. Write its entries in additive coordinates \(m+iS+jD\), with \(i,j\in\{-1,0,1\}\), \(m=e^2\) the centre entry, and \(D,S>0\) after reversing additive axes. The steps are the positive common differences in these two directions. In the ordinary magic layout they are the absolute deviations of the two top corners from \(m\), after choosing the layout in Theorem §1. If \(D=n_Dk_D^2\) and \(S=n_Sk_S^2\) with \(n_D,n_S\) squarefree, then
\[
 \operatorname{rk}E_{n_D}(\mathbf Q)\ge2,\qquad
 \operatorname{rk}E_{n_S}(\mathbf Q)\ge2,\qquad
 \max\bigl(\operatorname{rk}E_{n_D}(\mathbf Q),
            \operatorname{rk}E_{n_S}(\mathbf Q)\bigr)\ge3 ,
 \quad E_n:y^2=x^3-n^2x.
\]
The curve of a marked-rank-three axis has class at least 1254, and the other step has class at least 34. This permits \(n_D=n_S\), in which case that common class is at least 1254.

**Proof and levels.** The two marked subgroups have rank at least two by [Part I §1](REPORT.md#1-rank-zero-and-one-at-all-heights), whose deduction from the refereed one-axis Gram inequalities is checked in §1 of the class-search referee's draft. The [refereed two-axis theorem](../THEOREM.md) gives marked rank three on at least one axis. Each marked subgroup lies in the corresponding ambient Mordell–Weil group. The isomorphism \(E_D\to E_{n_D}\) is \((x,y)\mapsto(x/k_D^2,y/k_D^3)\), and likewise on the other axis. Dividing the roots by their common gcd \(g\) divides both steps and the centre entry by \(g^2\), so the squarefree parts are invariant. The two numerical class floors follow from the unconditional rank certificate below. The bound 1254 for the rank-three axis uses only the refereed two-axis theorem and that certificate. [Two-axis theorem referee](../../reviews/squares-theorem/REVIEW.md) · [Class-search referee draft](../../reviews/squares-classes/REVIEW.md#1-claim-i) · [One-axis height referee](../../reviews/squares-22/REVIEW-PART3.md) · [Rank certificate](ranks-5000.jsonl)

**Exact computation with certificate and independent check.** The [step-class list](step-classes-5000.csv) gives all 248 squarefree classes through 5000 satisfying the rank-at-least-two requirement. The rank-three-axis candidates in that range are exactly \(1254,2605,2774,3502,4199,4669,4895\). These are eligibility statements from Mordell–Weil rank. Existence of a board realizing any class remains open.

**Elementary size consequence under the same inputs.** On the primitive board, \(24\) divides each step by Theorem §1. A step of squarefree class \(n\) then has magnitude at least \(n k(n)^2\), where \(k(n)=(4\text{ if }n\text{ is odd, else }2)(3\text{ if }3\nmid n\text{, else }1)\). The smallest magnitude allowed by the rank-at-least-two condition is \(552=138\cdot2^2\), by the list through 138 and \(nk(n)^2\ge4n\). On the rank-three axis the least allowed magnitude is \(5016=1254\cdot2^2\). Thus the primitive centre satisfies \(e^2>D+S\ge5568\), giving \(e\ge75\). The centre-floor argument in Theorem §1 requires two distinct split primes in \(e\) or a fourth power of one. After 65 the least possible centre root meeting that requirement is 85. Consequently \(e\ge85\) and the largest root is at least 114, since the largest entry is at least \(85^2+5568=12793\). The original centre root and largest entry are multiples by \(g\) and \(g^2\) of the corresponding primitive root and value. The floor \(e\ge85\) is a necessary bound. At \(e=85\) the four possible positive offsets are \(2184,5544,6000,6936\). The two smallest already sum to more than the largest, so they cannot include the required offsets \(D,S,D+S\). The dedicated centre searches in the literature give stronger size bounds. [Centre-floor proof](../THEOREM.md#the-centre-floor-and-step-bound) · [Search literature audit](../../literature/novelty-squares/ADDENDUM.md)

**Literature check.** Bremner I, pp. 290–291, credits Robertson for the doubled-point correspondence and gives the rank-three class-1254 example on ordinary points. Heard's working paper of November 5, 2026, Theorem 1.1 and Corollary 1.2, proves that both step classes have Mordell–Weil rank at least two and gives 34 as the smallest class of rank two. Cilleruelo–Granville (2006, §8) had asserted this ambient rank condition, citing an integral-points theorem whose hypotheses do not cover the rational doubles here. The audited accounts of Bremner I and II and Buell supply the dictionary and centre searches, respectively. The rank-three half and the floor 1254 are, as far as the referee could find, new here. Robertson's original full text remains unverified, so the attribution to Robertson follows Bremner. Wiman's ranks \(r(34)=2\) and \(r(1254)=3\) are reported by Dujella, Janfada and Salami. The independent census below certifies minimality and the full finite list. [Part II referee](../../reviews/squares-classes/REVIEW-PART2.md#5-literature-and-credit) · [Heard](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Cilleruelo–Granville](https://arxiv.org/abs/math/0608109) · [Literature audit](../../literature/novelty-squares/REPORT.md) · [Bremner I](https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8837.pdf) · [Robertson](https://doi.org/10.1080/0025570X.1996.11996457) · [Buell](http://www.multimagie.com/Buell.pdf) · [Wiman](https://doi.org/10.1007/BF02392226) · [Dujella–Janfada–Salami](https://cs.uwaterloo.ca/journals/JIS/VOL12/Janfada/janfada3.html)

## 2. Rank certificate through 5000

**Exact computation with certificate and independent checks.** Among the 3042 squarefree integers through 5000, the respective rank counts are 1275, 1519, 241 and 7 for ranks zero through three. PARI gives the descent lower and upper bounds. The kernel algebra is split over \(\mathbf Q\), so class-group certification is trivial. The replay compares the upper bound plus the Cassels correction against the Monsky nullity. The independent Python implementation explicitly forms quadratic residue sets and tests all binary words against the Monsky equations, avoiding PARI's matrix rank. It checks the full range. The rank-zero cases with an uncertain descent upper bound fail Tunnell's necessary equality. At \(n\le1254\), the replay also compares every such count against the literal scan of three signed integers. The ranks through 1000 agree with the Part I certificate. Of 424 rows decided by the PARI Cassels–Tate computation alone in this replay, the referee independently closed 331 by Tunnell and 89 by central derivatives. The four remaining upper bounds, at \(1513,2329,3026,4633\), have since been checked by eclib's local second descent in Part III. Neither class floor needs those four bounds. [Cassels dependence in the Part II review](../../reviews/squares-classes/REVIEW-PART2.md#2-the-rank-certificate) · [Part III second descent](PART3.md#1-rank-census-through-20000) [Rank driver](higher_ranks.gp) · [Independent checks](higher_ranks.py) · [Rank data](ranks-5000.jsonl) · [Tunnell](https://doi.org/10.1007/BF01389327)

**Exact computation with certificate, using published theorems.** The sole other descent interval is \([1,3]\) at \(n=3805\), with \(N=463296800\) and root number \(-1\). Modularity and the weight-two functional equation give
\[
 L'(E,1)=2\sum_{j\ge1}\frac{a_j}{j} E_1(\alpha j),
 \qquad \alpha=2\pi/\sqrt N,\qquad E_1(x)=\int_x^\infty e^{-t}\,dt/t .
\]
This follows by splitting the Mellin integral at \(1\) in the rescaled variable, differentiating there and integrating each exponential against \(\log u\). From \(|a_j|\le2j\) and \(E_1(x)\le e^{-x}/x\), the tail after \(M\) terms has absolute value at most \(4e^{-\alpha(M+1)}/[\alpha(M+1)(1-e^{-\alpha})]\). Arb encloses the 43050-term sum plus this tail, yielding \(17.289813796\le L'(E,1)\le17.297414744\). Direct point counts and the Euler-factor recurrence verify the first 256 coefficients from PARI. Gross–Zagier–Kolyvagin gives algebraic rank one from analytic rank one. The same derivative replay independently certifies rank one on the 13 classes below 1254 whose Monsky nullity is at least three. This checks every Cassels correction used for the minimality of 1254. For the floor 34, the referee directly counted \(A=16\), \(B=4\) at the sole ambiguous class \(n=17\), so Tunnell's necessary equality fails. Both floors follow unconditionally. The full rank table uses 2-descent, Tunnell or Gross–Zagier–Kolyvagin, and PARI's Cassels–Tate computation for the rows it decides. [Exponential-integral method and its earlier replay](../../exotic/parity/PART5.md) · [Gross–Zagier](https://doi.org/10.1007/BF01388809) · [Kolyvagin, *Euler systems*](https://doi.org/10.1007/978-0-8176-4575-5_11) · [Derivative driver](rank_derivatives.py) · [Interval certificate](rank-one-derivatives.jsonl)

**Exact computation with certificate.** At rank three, PARI gives three independent points and saturates at all primes below 31. The height caps \(U_i\) and the rational lower estimate \(\mu\) for the lattice minimum are the ones used in Part I. The squared index of the generated free lattice is bounded by \(2U_1U_2U_3/\mu^3\), from Hadamard's inequality and \(\gamma_3^3=2\). All seven bounds are below \(31^2\), so the displayed bases have index one. [Rank certificate](ranks-5000.jsonl) · [Height and saturation proof](REPORT.md#2-rank-and-saturated-bases-through-1000)

## 3. Rigorous centre bounds in the 53 rank-two classes

**Proved here from a refereed inequality and the Part I search certificate.** In the saturated basis \(A,B\), put \(G_{ij}=\langle A_i,A_j\rangle\) with \(\widehat h\sim h(x)/2\). Completing the square in the other coordinate gives
\[
 \widehat h(2(aA+bB))\ \ge\
 4\max\!\left(a^2\frac{\det G}{G_{22}},
              b^2\frac{\det G}{G_{11}}\right).
\]
Part I's exact search with independent small-box checks forces \(\max(|a|,|b|)\ge513\) on at least one mark of any board in such a class. Set \(\lambda=\det G/\max(G_{11},G_{22})\). The refereed one-axis cap \(\widehat h(P)<\log e+\tfrac12\log2\) for the primitive centre gives
\[
 \log e > 4\cdot513^2\lambda-\tfrac12\log2 .
\]
The same lower bound holds for the unscaled centre root. The class-search referee's draft derives the same height-to-coordinate implication using the least eigenvalue. The entrywise bound above follows the sup-norm of the search box. [Radius-512 certificate](search-512.out) · [Refereed Gram cap](../THEOREM.md#canonical-heights-and-the-gram-estimates) · [Referee](../../reviews/squares-22/REVIEW-PART3.md) · [Initial centre bound in the referee draft](../../reviews/squares-classes/REVIEW.md#4-what-the-box-implies-for-the-centre-e)

**Exact computation with certificate.** The replay encloses \(\widehat h(A),\widehat h(B),\widehat h(A+B)\) using seven exact normalized duplications. At the resulting nonzero double the error between canonical height and half the naive height of \(x/n\) is in \([0,(\log2)/3]\). Divide this interval by \(4^7\). The naive logarithm is enclosed by bit-length scaling, the first 60 mantissa bits plus one unit for the upper endpoint, and the rational series \(2\sum z^{2j+1}/(2j+1)\), \(z=(x-1)/(x+1)\), with a geometric remainder. Polarization yields the signed off-diagonal interval. If \(A_L,B_L\) are the two diagonal lower bounds, \(A_U,B_U\) their upper bounds and \(C_*\) the largest absolute off-diagonal endpoint, use
\[
 \lambda_L=\frac{A_LB_L-C_*^2}{\max(A_U,B_U)},\qquad
 X_n=\left\lfloor
     \frac{4\cdot513^2\lambda_L-(\log2)_U/2}{(\log10)_U}
     \right\rfloor .
\]
Every resulting row certifies \(e>10^{X_n}\). The certificate includes the exact rational Gram intervals, \(\lambda_L\), and the integer exponent. The smallest \(X_n\) is \(357282\) at \(n=210\), and the largest is \(2872428\) at \(n=761\). In particular a board with \(e\le10^{357282}\) must have both step classes above 1000. [Duplication estimate](../THEOREM.md#canonical-heights-and-the-gram-estimates) · [Working certificate](centre-bounds.csv) · [Replay](centre_bounds.py)

## 4. Search in higher-rank ambient groups

**Proved here.** On any of the seven saturated rank-three lattices write the marked double as \(2(aA+bB+cC)\). Every nonzero double has \(x,x-n,x+n\) rational squares with \(x>n\). Thus any nonconstant \(x\)-progression of three doubles yields the nine-square array, and the middle \(x\) is already a square. The Fermat argument in Part I establishes distinctness of the nine cells. The search uses the sign representative whose first nonzero coordinate is positive. It uses no dependency filter, so it covers marked rank two and marked rank three within its box. [Board equivalence and pole sieve](REPORT.md#3-exact-board-test)

**Exact computation with certificate and independent cross-check.** At half-coordinate radius 2 there are 62 sign representatives per class. The independent replay constructs every rational point separately and scans every triple, with all three midpoint choices, by its homogenized progression polynomial. At primes 31 and 59 it agrees on the whole candidate set. The first prime admits 20607 candidates in aggregate and the second 2561. The direct computation and the join find zero exact progressions. A second control at 59 and 67 exercises the simultaneous-pole restriction in the primary join and in a secondary endpoint bin, retaining 298 tuples over the two moduli. [Cross-check replay](search.py) · [Small controls](part2-checks.out)

**Exact computation with certificate and independent cross-check.** The largest completed uniform half-coordinate box is \([-80,80]^3\), equivalent to marked coordinate radius 160. It covers 2,086,640 sign representatives per class. The primary join at 4194301, after the endpoint bin restrictions, gives 10,610,773,129 candidates across the seven classes. The tests at 59, 67, 83 and 107 leave 1,400,612,636, 163,094,778, 15,452,968 and 1,191,217 tuples. The prime 1000000007 eliminates all remaining tuples. The radius-64 run also gives zero exact progressions. Thus every ambient class of rank at least three through 5000 is excluded for boards with all three marks in its specified box, regardless of their marked rank. [Radius-80 certificate](search-rank3-80.out) · [Radius-64 certificate and direct controls](part2-checks.out)

**Exact computation with certificate and independent cross-check.** A pair of complete rows gives three possible positions for the missing row, as in Part I. At radius 2, the census tests 39711 choices, of which 28191 give positive distinct-cell arrays with exactly six squares. There is no configuration with seven, eight or nine squares in this positive census. The independent direct check reconstructs the literal array from the two row indices and checks all nine cells. The eight-square screen, allowing a negative nonsquare entry, was also compared with its unscreened direct version at radius 2. At radius 6 it covers 12647313 choices and one modular survivor in class 2774, which fails the exact test. This excludes eight-square configurations whose two full rows are in that box. [Near-board certificate](part2-checks.out) · [Independent checks](higher_near.py)

**Exact six-square example.** In class \(1254\), the half-labels \((0,0,1)\) and \((1,0,0)\), followed by rescaling the roots by 12, give the additive array
\[
 \begin{pmatrix}
 7^2&425^2&601^2\\
 357^2&555^2&699^2\\
 254849&435425&616001
 \end{pmatrix}.
\]
The two common differences are 180576 and 127400. The three entries in the last row are nonsquares, and all nine entries are positive and distinct. This is an exact six-square configuration in the additive layout. [Example replay](part2-checks.out)

**Open.** The finite searches leave labels outside the specified boxes, and classes above 5000. In particular marked rank two in an ambient group of rank three or more remains an open sector at unbounded height.

## Replay

**Exact computation with certificate and independent checks.** From the repository root with PARI/GP 2.17.4, Python 3.10 or later, python-flint for the derivative check, and a C++17 compiler:

```bash
scratch="$(mktemp -d)"
nice -n 19 gp -fq -s 64M < squares/classes/higher_ranks.gp > "$scratch/pari.out"
nice -n 19 python3 -B squares/classes/rank_derivatives.py > "$scratch/derivatives.jsonl"
cmp "$scratch/derivatives.jsonl" squares/classes/rank-one-derivatives.jsonl
nice -n 19 python3 -B squares/classes/higher_ranks.py "$scratch/pari.out" --derivative "$scratch/derivatives.jsonl" > "$scratch/ranks.jsonl"
cmp "$scratch/ranks.jsonl" squares/classes/ranks-5000.jsonl
nice -n 19 python3 -B squares/classes/higher_ranks.py "$scratch/pari.out" --steps > "$scratch/steps.csv"
cmp "$scratch/steps.csv" squares/classes/step-classes-5000.csv
nice -n 19 python3 -B squares/classes/centre_bounds.py > "$scratch/centre.csv"
cmp "$scratch/centre.csv" squares/classes/centre-bounds.csv
```

```bash
nice -n 19 c++ -std=c++17 -O3 -Wall -Wextra squares/classes/join.cpp -o "$scratch/join"
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 2 31 59 --rank 3 --table squares/classes/ranks-5000.jsonl --direct
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 2 59 67 --rank 3 --table squares/classes/ranks-5000.jsonl --direct
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 64 4194301 59 67 83 107 1000000007 1000000009 --rank 3 --table squares/classes/ranks-5000.jsonl
nice -n 19 python3 -B squares/classes/search.py "$scratch/join" 80 4194301 59 67 83 107 1000000007 1000000009 --rank 3 --table squares/classes/ranks-5000.jsonl > "$scratch/search-80.out"
cmp "$scratch/search-80.out" squares/classes/search-rank3-80.out
nice -n 19 python3 -B squares/classes/higher_near.py 2 --minimum 6 --direct
nice -n 19 python3 -B squares/classes/higher_near.py 2 --direct
nice -n 19 python3 -B squares/classes/higher_near.py 6
```
