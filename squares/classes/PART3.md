# Centre bounds by squarefree step class

**Deduction from refereed results and the exact computations in this report.** A magic square of nine distinct integer squares has a step with squarefree part at least \(1254\), and if neither squarefree part exceeds \(20000\), its centre root satisfies \(e>10^{30038}\). Here \(e^2\) is the centre entry, and the two steps are the positive common differences \(D,S\) of the additive array \(e^2+iS+jD\), \(-1\le i,j\le1\). The assertion applies to nonprimitive boards as well. [Two-axis theorem and height cap](../THEOREM.md) · [Referee](../../reviews/squares-theorem/REVIEW.md) · [Class-floor certificate and review](../../reviews/squares-classes/REVIEW-PART2.md#2-the-rank-certificate) · [Centre exponents](rank3-centre-20000.csv)

## 1. Rank census through 20000

**Exact computation with certificate and independent checks.** The 12160 squarefree positive integers through 20000 give 5227 classes of rank zero, 6055 of rank one, 840 of rank two and 33 of rank three with certified exact ranks. The five intervals \([0,2]\) are \(n=7747,9809,12603,12937,16147\). All upper bounds are unconditional. Every rank-three class is listed in the centre table below and has a saturated free basis. These are precisely the classes of rank at least three in this range. Every basis is usable in the same search. [Rank census](census-20000.csv) · [Saturated rank-three bases](ranks-20000.jsonl)

**Certificate.** For \(n>5000\), PARI supplies the lower and upper rank bounds by 2-descent, including the Cassels correction. The cubic splits over \(\mathbf Q\), so the descent has no class-group certification dependency. The verifier independently enumerates the binary words satisfying the Monsky equations and checks the nullity against the PARI bound before the correction. Tunnell's necessary equality settles every remaining descent interval with lower endpoint zero, except the five above. Four Tunnell counts in \(5001\le n\le5200\) are cross-checked by summing directly over all signed solutions. Each of the 15 intervals \([1,3]\) with no Cassels correction is settled as rank one by a positive interval for \(L'(E_n,1)\) and Gross–Zagier–Kolyvagin, using the Arb method in Part II §2. The rank floor \(1254\) uses the already reviewed certificate below that class. [PARI driver](census_20000.gp) · [Independent Monsky and Tunnell checks](census_20000.py) · [Part II derivative proof](PART2.md#2-rank-certificate-through-5000) · [Derivative intervals](derivatives-20000.jsonl)

**Independent high-rank cutoff.** Of the 569 rows where a Cassels correction lowers a Monsky bound of at least three below three, an independent eclib second descent proves rank at most two on 465. This includes the four cases \(1513,2329,3026,4633\) flagged by the Part II referee. The other 104 have root number \(-1\) and independently certified \(L'(E_n,1)>0\), so have rank one. This independently checks every Cassels correction involved in the rank-three cutoff. Some exact lower-rank counts still use PARI's Cassels computation. [Independent cutoff replay](check_rank3_census.py) · [Local second-descent results](rank3-independent.out) · [Additional derivative intervals](cassels-derivatives-20000.jsonl) · [Part II referee finding](../../reviews/squares-classes/REVIEW-PART2.md#2-the-rank-certificate)

**Saturation.** The 33 rank-three rows have Monsky nullity three. The verifier checks the curve equation for each generator and shows directly that no nonzero binary combination of the three generators belongs to \(2E_n(\mathbf Q)+E_n[2]\). For each combination it adds the four rational 2-torsion translations and tests the three squareclasses \(x-n,x,x+n\). The torsion has exponent two because every nonidentity double has positive canonical height. This proves independence and 2-saturation. The squared index bound \(2U_1U_2U_3/\mu^3\) from Part II is less than \(31^2\) for all 33 bases. In addition to PARI's saturation below 31, the independent replay tests every odd prime \(\ell\) whose square is at most that bound. At each good prime \(p\equiv-1\pmod{4\ell}\), the trace is zero by pairing \(x\) with \(-x\) in the point count. Multiplication by \((p+1)/\ell\) after reduction kills \(\ell E_n(\mathbf F_p)\) and the 2-torsion. The replay expresses the three images in a cyclic subgroup of order \(\ell\) and gives three linearly independent rows modulo \(\ell\) as witnesses. [Index bound and torsion](PART2.md#2-rank-certificate-through-5000) · [Independent 2-saturation](census_20000.py) · [Independent odd-prime replay](check_rank3_census.py) · [Witnesses](rank3-independent.out)

## 2. Axis search

**Reduction from the refereed board correspondence.** Divide all roots by their common gcd. This preserves the squarefree parts of the steps, carries the marks by a rational isomorphism, and can only reduce the centre root. For a primitive board with \(D=nk^2\), the \(D\)-axis marks on \(E_n\) have abscissae \((e^2-S)/k^2,e^2/k^2,(e^2+S)/k^2\). In the saturated basis \(G_1,G_2,G_3\), each is a nonzero double \(2(aG_1+bG_2+cG_3)\) because torsion has exponent two. Its abscissa depends only on the pair of labels \(\pm(a,b,c)\). The half-radius \(R\) means \(\max(|a|,|b|,|c|)\le R\), or marked coordinate radius \(2R\). All nonzero doubles have \(x-n,x,x+n\) rational squares and \(x>n\). Thus an exact nonconstant progression of three abscissae supplies all nine squares, including the square midpoint. A repeated cell would give four distinct rational squares in arithmetic progression, as in Part I. The search makes no independence assumption on the three marks. [Refereed setup and primitive congruences](../THEOREM.md#1-board-marks-and-centre) · [Board equivalence and distinctness](REPORT.md#3-exact-board-test)

**Proved here, local digits.** All primitive board roots are prime to six and \(24\mid D,S\). At \(p=2,3\) this gives equal denominator depth \(r=v_p(k)\) for the three marked abscissae on \(E_n\). If \(0<r<4\), match the midpoint equation on the residues of \(p^{2r}x\) modulo \(2^{\min(5,4r+2v_2(n))}\) at two and \(3^3\) at three. The program treats all depths at least four as one state and uses no digits at depth zero or in that state. All rational doubles are formal at two: an integral \(x\) would give three integral 2-adic squares in progression of difference \(n\), forcing \(4\mid n\) modulo four. At three, an integral double forces \(3\mid n\) modulo three. In that case all integral doubles reduce to smooth points of the cusp. Indeed \(3\mid x\) would give \(v_3(x)\ge2\) from the square condition and \(v_3(x\pm n)=1\), which contradicts the other two square conditions. The smooth cusp group has order three, with the additive parameter \(-x/y\) modulo three. Multiplication by three sends it into the formal group.

**Proved here, computing the digits from the label.** For \(t=-x/y\) the identity \(x-n^2/x=t^{-2}\) gives the invariant differential \(dt/(1+4n^2t^4)^{1/2}\). Its integral is the formal logarithm. At depth \(r>0\), both \(t^2x\) and \(\log_E(t)/t\) are \(1\bmod p^{4r+2v_p(n)}\). For the logarithm, the term of degree \(4j+1\) has coefficient \((-1)^j\binom{2j}{j}n^{2j}/(4j+1)\), and the possible denominator at three does not diminish the claimed precision. Hence the digit is the inverse square of \(\log_E(t)/p^r\) in the stated modulus. Add the three logarithm residues of the basis doubles with weights \(a,b,c\). At a smooth cusp use the sum of the three reduction parameters first. A vanishing sum puts the point in the formal group and permits division by three of the logarithm of its triple, computed with one extra digit. These digit tests apply to either marked rank. [Refereed local group facts](../THEOREM.md#local-group-facts) · [Digit and exact board driver](axis_search.py)

**Proved here, completeness of the join.** Enumerate one sign representative per label, giving \(((2R+1)^3-1)/2\) labels per class. Prefix trees traverse the two endpoint states and look up every permitted middle state. At a good prime \(p\equiv3\pmod8\), either all abscissae are integral or all have poles. A single term of least valuation cannot cancel. If just two terms have least valuation, their unit-square residues would have ratio \(-1\) or \(2\), both nonsquares. The join uses seven such primes after the two local digit states. It then tests the cleared midpoint equation at \(1000000007\) and \(1000000009\), including the allowable partial-pole states. Endpoints are unordered. Two different labels modulo sign have distinct rational abscissae because the basis is independent. A surviving tuple is reconstructed over \(\mathbf Q\) and checked by the exact progression equation. Any exact hit is checked for all nine squares and distinctness, primitive scaling, roots prime to six, divisibility of both steps by 24, the centre floor and the centre-dependent step bound. [Prefix join](axis_join.cpp) · [Exact confirmation](axis_search.py)

**Exact computation with certificate and independent direct check.** The half-radius-two control constructs all 2046 rational points independently of the join and checks each reduction vector. It scans every triple, tries the three choices of midpoint, and compares whole survivor sets after a shortened modular prefix. It also checks the exact progression equation on every triple without modular screening. The control retains 1178 tuples after that prefix, 46 after the first final prime and one after the second. Its exact count is zero. Every production run used for the centre bounds finished with zero exact progressions. The largest completed half-radius is 160 at \(n=1254\), with 16538080 sign representatives. The other six original classes reach half-radius 128 and the 26 added classes reach half-radii from 80 through 112. [Direct control](axis-direct.out) · [Production replay](#replay)

## 3. From boxes to centre bounds

**Proved here from the refereed height cap.** Let \(G\) be the canonical height Gram matrix of the three basis points in the normalisation \(\widehat h\sim\tfrac12 h(x)\). For any label \(v=(a,b,c)\), Cauchy–Schwarz in the \(G\) inner product gives \(v_i^2\le(v^\top Gv)(G^{-1})_{ii}\). With principal cofactors \(C_{ii}\), this yields
\[
  \widehat h(2\textstyle\sum_i v_iG_i)
  \ge 4\lVert v\rVert_\infty^2\frac{\det G}{\max_i C_{ii}}.
\]
A board with a step of this class has a mark outside the excluded box, so \(\lVert v\rVert_\infty\ge R+1\). The refereed strict bound \(\widehat h(P)<\log e+\tfrac12\log 2\) applies on the primitive board and is invariant under the twist isomorphism. The exact height replay computes rational intervals for the three diagonal heights and the three pairwise sums by seven normalized duplications. Polarization encloses the off-diagonal entries. The determinant formula and principal minors give a rational lower bound \(\lambda_L\) for the quotient, and outward logarithm bounds give
\[
  X_n=\left\lfloor\frac{4(R+1)^2\lambda_L-(\log2)_U/2}{(\log10)_U}\right\rfloor,
  \qquad e>10^{X_n}.
\]
[Refereed cap and duplication bound](../THEOREM.md#canonical-heights-and-the-gram-estimates) · [Height interval construction](PART2.md#3-rigorous-centre-bounds-in-the-53-rank-two-classes) · [Rank-three centre replay](rank3_centre.py)

**Exact computation with certificate.** The bound in each row applies to any magic square of nine distinct squares with a step of squarefree part \(n\), regardless of whether that axis spans rank two or three. The table gives the completed half-radii and the exponents. The certificate gives the full rational intervals. [Centre-bound certificate](rank3-centre-20000.csv)

| Squarefree class | Half-radius | Marked radius | Exponent \(X_n\) |
|---:|---:|---:|---:|
| 1254 | 160 | 320 | 52111 |
| 2605 | 128 | 256 | 86013 |
| 2774 | 128 | 256 | 63425 |
| 3502 | 128 | 256 | 66582 |
| 4199 | 128 | 256 | 62333 |
| 4669 | 128 | 256 | 61366 |
| 4895 | 128 | 256 | 55002 |
| 6286 | 88 | 176 | 35165 |
| 6671 | 80 | 160 | 32891 |
| 7230 | 96 | 192 | 31705 |
| 7766 | 88 | 176 | 34934 |
| 8005 | 80 | 160 | 34062 |
| 9015 | 80 | 160 | 34026 |
| 9430 | 112 | 224 | 31632 |
| 9654 | 80 | 160 | 32569 |
| 10199 | 96 | 192 | 30717 |
| 10549 | 88 | 176 | 32320 |
| 11005 | 80 | 160 | 31925 |
| 11029 | 80 | 160 | 31100 |
| 12166 | 100 | 200 | 30542 |
| 12270 | 80 | 160 | 30635 |
| 12534 | 80 | 160 | 37155 |
| 12935 | 80 | 160 | 31942 |
| 13317 | 80 | 160 | 37190 |
| 14965 | 80 | 160 | 30119 |
| 15655 | 80 | 160 | 30038 |
| 16151 | 80 | 160 | 33880 |
| 16206 | 96 | 192 | 32737 |
| 16887 | 80 | 160 | 44153 |
| 17958 | 96 | 192 | 34867 |
| 18221 | 80 | 160 | 31910 |
| 19046 | 96 | 192 | 34219 |
| 19726 | 80 | 160 | 37207 |

**Refereed rank-two input.** For a step in one of the 53 rank-two classes through 1000, \(e>10^{357282}\). This uses the half-radius-512 exclusion in Part I and the exact coordinate height bound in Part II, both independently replayed. The earlier eigenvalue estimate in the Part I review gave \(e>10^{272898}\). [Rank-two certificate](centre-bounds.csv) · [Part II referee](../../reviews/squares-classes/REVIEW-PART2.md#3-size-consequences)

**Small-step consequence.** Choose an axis whose three marks are independent by the refereed two-axis theorem. Its ambient rank is at least three, and its step class is at least 1254 by the refereed Part II floor. If both classes are at most 20000, this axis is one of the 33 on the list. The weakest bound is \(X_n=30038\) at \(n=15655\). If both classes are at most 5000, the original seven give \(e>10^{52111}\). The one-axis rank floor also shows that both ambient ranks are at least two. The uniform exponent uses the two-axis theorem, the refereed one-axis height cap and primitive board facts, and the exact census, lattice search and height certificates in this report. The one-axis rank floor and the rank-two search give the separate rank-two-class conclusions. The new certificates are ready for independent review. [Two-axis theorem](../THEOREM.md) · [One-axis floor referee](../../reviews/squares-sector23/REVIEW-PART2.md) · [Rank-three bounds](rank3-centre-20000.csv)

**Open.** The computations leave marks outside the recorded boxes and rank-three classes above 20000 unresolved.

## Replay

**Reproduction.** Run the commands from the repository root with PARI/GP 2.17.4, Python 3.10 or later, python-flint, eclib's `mwrank`, and a C++17 compiler. The certificate uses the Part II census through 5000 with its published replay.

```bash
scratch="$(mktemp -d)"
for first in 5001 8751 12501 16251; do
  SQUARE_CENSUS_FIRST=$first SQUARE_CENSUS_LAST=$((first+3749)) \
    nice -n 19 gp -fq -s 64M < squares/classes/census_20000.gp > "$scratch/pari-$first.out"
done
mapfile -t gaps < <(nice -n 19 python3 -B squares/classes/census_20000.py "$scratch"/pari-*.out --gaps | tr " " "\n")
nice -n 19 python3 -B squares/classes/rank_derivatives.py --n "${gaps[@]}" > "$scratch/derivatives.jsonl"
cmp "$scratch/derivatives.jsonl" squares/classes/derivatives-20000.jsonl
nice -n 19 python3 -B squares/classes/census_20000.py "$scratch"/pari-*.out \
  --derivatives "$scratch/derivatives.jsonl" --table "$scratch/census.csv" --bases "$scratch/bases.jsonl"
cmp "$scratch/census.csv" squares/classes/census-20000.csv
cmp "$scratch/bases.jsonl" squares/classes/ranks-20000.jsonl
```

```bash
mapfile -t gaps < <(nice -n 19 python3 -B squares/classes/check_rank3_census.py --unresolved | tr " " "\n")
nice -n 19 python3 -B squares/classes/rank_derivatives.py --n "${gaps[@]}" > "$scratch/cassels-derivatives.jsonl"
cmp "$scratch/cassels-derivatives.jsonl" squares/classes/cassels-derivatives-20000.jsonl
nice -n 19 python3 -B squares/classes/check_rank3_census.py --derivatives "$scratch/cassels-derivatives.jsonl" > "$scratch/independent.out"
cmp "$scratch/independent.out" squares/classes/rank3-independent.out
```

```bash
nice -n 19 c++ -std=c++17 -O3 -Wall -Wextra squares/classes/axis_join.cpp -o "$scratch/axis"
nice -n 19 python3 -B squares/classes/axis_search.py "$scratch/axis" 2 --direct --prefix 4 > "$scratch/direct.out"
cmp "$scratch/direct.out" squares/classes/axis-direct.out
for cert in squares/classes/axis-original-*.out squares/classes/axis-1254-*.out squares/classes/axis-extended-*.out; do
  read -r _ radius _ < "$cert"
  mapfile -t cases < <(awk '$1 == "class" {print $2}' "$cert")
  nice -n 19 python3 -B squares/classes/axis_search.py "$scratch/axis" "$radius" --only "${cases[@]}" > "$scratch/box.out"
  cmp "$scratch/box.out" "$cert" || exit 1
done
nice -n 19 python3 -B squares/classes/rank3_centre.py \
  squares/classes/axis-original-*.out squares/classes/axis-1254-*.out squares/classes/axis-extended-*.out > "$scratch/rank3-centre.csv"
cmp "$scratch/rank3-centre.csv" squares/classes/rank3-centre-20000.csv
```
