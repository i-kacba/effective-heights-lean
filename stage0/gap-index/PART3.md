# Rank-one packets on the gap twists

**Proved here, with exact finite checks.** Isolated positive rank-one gap packets admit every primitive triple of distinct absolute indices. They have unbounded indices and infinitely many projectively distinct shapes even on the single twist of class 7. A finite list or an absolute packet-height bound of the kind available for scalene Heron packets is therefore impossible. On a full grid at most one rank-one packet of maximal primitive index three occurs on each axis. The number of primitive positive grids of height at most \(Z\) with six distinct gap classes and joint gap rank at most eight is

\[
  O\bigl(Z^{1/8}\sqrt{1+\log Z}\bigr).
\]

The count uses a rank-one packet on the other axis to reconstruct the missing row. It does not impose a Habegger-open or cell-rank condition. Existence of a full grid with four rank-one gap packets remains open. The new proofs await independent review. The Part 2 corrections were made in place. [Part 2 referee](../../reviews/gap-index/REVIEW-PART2.md) · [Certificate](verify_rank_one.py)

## 1. Models, heights and exact index bounds

**Prior and published.** For \(g>0\), write \(g=mn^3\), with \(m\) a positive cubefree integer after primitive integral board normalization. Each positive read \((x,y)\), \(y^3-x^3=g\), gives \((x/n,y/n)\) on \(F_m:b^3-a^3=m w^3\) with origin \([1:1:0]\). Sign, permutations of the three reads and common rational scaling are interpreted on this normalized group. Fermat at exponent three excludes class 1. Class 2 has only \(O\) and the affine point \((-1,1)\), so it has no positive read. The same class-2 result excludes three distinct nonzero rational cubes in arithmetic progression. Thus distinct positive reads sharing a gap have six distinct endpoints: coincidence between a lower and an upper endpoint would give a progression. [Fujita–Nara, Remark 1.9](https://doi.org/10.4064/aa168-1-1)

The coordinate change

\[
 X=12m/(b-a),\qquad Y=36m(b+a)/(b-a)
\]

gives an origin-preserving isomorphism \(F_m\simeq E^-_m:Y^2=X^3-432m^2\) on the affine chart \(w=1\). There is also a rational degree-three isogeny \(\phi:F_m\to E^+_m:Y^2=X^3+16m^2\). In Fermat coordinates it is the map in Part 1 followed by subtracting the flex value of \(O\). In the origin convention \(\widehat h_{E^\pm}=\frac12\lim_j4^{-j}h(X([2^j]P))\), the respective comparisons are

\[
\widehat h_{E^-}(P)=\widehat h_F(P),\qquad
\widehat h_{E^+}(\phi P)=3\widehat h_F(P).
\]

Translations by rational flexes preserve the canonical height and relations modulo torsion. [Part 1 and referee](REPORT.md#5-arithmetic-ranks-and-repeated-characters) · [Referee report](../../reviews/gap-index/REVIEW.md)

**Prior ratio-height estimate, re-derived here.** Put \(H(P)=\max(|A|,|B|)\) for primitive integral ratio \([A:B]=[a:b]\). Set \(q(P)=3\widehat h_F(P)\). The ratio under doubling is represented by

\[
\bigl[B(B^3-2A^3):A(A^3-2B^3)\bigr].
\]

The formula comes from the tangent law or the preceding Weierstrass change of variables, and holds with homogeneous coordinates also at \(O\). The gcd divides 3: a common prime divides neither \(A\) nor \(B\) and both cubic binomials then force it to be 3. If 3 divides both, cubes of units are \(\pm1\bmod9\) and their signs must be opposite, so the binomials have valuation one. The maximum absolute value before reduction lies between \(H(P)^4/2\) and \(3H(P)^4\). To see the lower bound assume \(|A|\le|B|\) and set \(u=A/B\). If \(|1-2u^3|<1/2\), then \(u>1/2\) and \(|u(u^3-2)|>1/2\). The duplication limit of \(4^{-j}\log H([2^j]P)\) is \(q(P)\): the ratio is a Möbius transform of \(Y\), and the fixed Weierstrass equation gives \(h(Y)=\tfrac32 h(X)+O_m(1)\) away from \(O\). Telescoping gives

\[
 \log H(P)-\tfrac13\log6\ \le\ q(P)\ \le\ \log H(P)+\tfrac13\log3.       \tag{1}
\]

The same owner's earlier cube attack established this estimate and sharper duplication constants. Inequality (1) is sufficient here. [Prior context](../../reviews/prior-cubes/REVIEW.md)

**Proved here from (1).** For \(m\ge3\), a nonidentity \(P\) has \(H(P)\ge2\) and \(m\mid |B^3-A^3|\le2H(P)^3\). In fact \((B^3-A^3)/m\) is a rational cube whose denominator divides \(m\), so the cube root is integral. This gives the explicit Lang-type and absolute floors

\[
 q(P)\ge \ell(m):=\tfrac13\max\{\log(4/3),\log(m/12)\},\qquad
 \widehat h_F(P)=\widehat h_{E^-}(P)\ge \ell(m)/3.                        \tag{2}
\]

In particular \(F_m(\mathbb Q)\) is torsion-free. On the image of \(\phi\), \(\widehat h_{E^+}(\phi P)=q(P)\ge\ell(m)\). For **any** nontorsion rational \(S\in E^+_m\), the dual isogeny \(\psi\) gives \(q(\psi S)=9\widehat h_{E^+}(S)\), so

\[
 \widehat h_{E^+}(S)\ge \tfrac19\ell(m)
 =\tfrac1{27}\max\{\log(4/3),\log(m/12)\}.
\]

Programme B gives the stronger ambient estimate \(\widehat h_{E^+}(S)>\max(.074,(\log m)/9-.496)\) for every nontorsion \(S\), using Voutier–Yabuta Theorem 1.2 and a prior absolute floor. The rank-one estimates here use (2) on the Fermat curve itself. [Voutier–Yabuta, Theorem 1.2 and Table 1](https://arxiv.org/abs/1305.6560v4) · [Programme B, equations (1)–(3)](../../barrier/programme-b/PART3.md#1-heights-of-the-three-readings-of-one-gap)

Let a rank-one packet have primitive signed word \((k_1,k_2,k_3)\), meaning that its points are \([k_j]G\) with \(\gcd(k_1,k_2,k_3)=1\), where \(G\) generates the actual marked subgroup. Write \(N=\max|k_j|\). The three absolute indices are different because the positive arc is disjoint from its negative. On a primitive integral board let \(z\) be the largest root. At each mark \(H(P_j)\le z\), and \(H(P_j)^2<g\) because \(y^3-x^3>y^2\) for integers \(0<x<y\). Thus

\[
N^2\ell(m)\le N^2q(G)=\max_j q(P_j)
\le\min\{\log z,\tfrac12\log g\}+\tfrac13\log3.                         \tag{3}
\]

Conversely, an upper bound on the height of the generator itself yields much more than a word bound. Combine (1) with \(N\ge3\) to get

\[
 H(G)\le6^{1/3}3^{1/(3N^2)} z^{1/N^2}<2z^{1/N^2},\qquad
 m\le 2 H(G)^3<16z^{3/N^2}.                                             \tag{4}
\]

The numerical strictness in (4) follows from \(6^9\cdot3<2^{27}\). One can replace \(z\) there by \(\sqrt{g}\). The rank-one floor does not bound \(N\) independent of \(g\), since the common cube scale \(n\) can grow while \(m\) stays fixed. [Integer check](verify_rank_one.py)

## 2. Which primitive words occur

**Proved here.** On the connected compact real group \(F_m(\mathbb R)\), choose the circle coordinate \(\theta\in\mathbb R/\mathbb Z\) with orientation for which positive reads occupy \(0<\theta<1/3\). Indeed the positive branch is the open arc between \(O\) and the flex \([0:m^{1/3}:1]\), with no other real flex. The three real flexes are the three equally spaced order-three points. Along that arc both affine endpoints decrease strictly with \(\theta\). This follows because \(a/b\) decreases from 1 to 0 and \(b^3=m/(1-(a/b)^3)\).

For an ordered primitive signed word with distinct absolute indices the exact existence criterion on any \(F_m\) of positive rational rank is

\[
 \bigcap_{j=1}^3\{\theta:0<\{k_j\theta\}<1/3\}\ne\varnothing.            \tag{5}
\]

Necessity follows from the actual primitive generator. For sufficiency, any rational nontorsion point has irrational circle coordinate and its integer multiples are dense on the real circle. Select a multiple \(G\) in the nonempty intersection, and use the gcd-one condition to see that \(G\) generates the three marked points. Every open interval contains infinitely many such multiples, hence yields infinitely many normalized readings. The test is exact rational interval arithmetic: split the circle at \(j/k_i\) and \((j+1/3)/k_i\) and test one rational midpoint in each open component. In particular every coprime positive absolute triple occurs, since the all-positive word permits \(0<\theta<1/(3N)\). Class 7 already suffices for all of them, using \((1,2)\) as the nontorsion point from (2).

Even the geometric width requirement of a largest gap does not bound the words. Put the normalized lower endpoint cubes of three readings in an arbitrarily short interval by choosing the readings among multiples of \((1,2)\) lying in a sufficiently short subarc. Keep one of the chosen multiples equal to a fixed nonzero indexed point and use arbitrarily large indices for the third. The gcd of the three indices is then bounded by the fixed nonzero index, so the primitive indices are unbounded. Both width divided by gap and projective shape are invariant under common scaling. The same owner's earlier cube attack gave a width control on class 7 with word \((1,-3,5)\), denominator list \((1,38,40049)\), and width strictly less than the gap. The certificate reproduces it. [Exact chord replay](verify_rank_one.py)

**Proved here.** Every word admitted by (5) occurs on infinitely many cubefree classes, also if one imposes any extra strict inequalities satisfied on a nonempty subarc, such as the width inequality for the displayed word. The map \(a/b:F_m(\mathbb R)\to\mathbb P^1(\mathbb R)\) is a homeomorphism because the real cube root gives exactly one lift of each ratio, and the real isomorphism scaling by \(m^{1/3}\) preserves the ratio and the arc. Work in a finite nonempty real interval of ratios inside the desired arc. Given a prime \(p>3\) not dividing earlier classes, choose positive \(B\equiv1\pmod{p^2}\) large and \(A\equiv1+p\pmod{p^2}\) with \(A/B\) in the interval. Then \(v_p(B^3-A^3)=1\), which survives removal of the common gcd of \(A,B\). The positive cubefree core \(m\) contains \(p\), and taking the rational cube scale of \(B^3-A^3\) gives \(G\in F_m(\mathbb Q)\) with the desired ratio. This gives different classes and, for a fixed class, common scaling back to the same core leaves the normalized readings unchanged. Thus a finite classification up to scaling and the usual finite reordering and sign symmetries cannot hold.

## 3. Restrictions from a full grid

**Proved here with exact interval certificate.** If the maximal primitive index is three, the only signed word up to overall sign and order is \((1,2,3)\), with \(0<\theta(G)<1/9\). The order of root sizes at both ends of the packet is consequently \(G,[2]G,[3]G\), largest first. More generally, suppose that on each of two parallel packets, the largest and second-largest reads are a positive point and its double. If \(v=(a/b)^3\) for the largest read, the two ratios of the second largest root to the largest one in the two rows are

\[
 L(v)=\frac{2v-1}{v^{1/3}(1+v)},\qquad
 U(v)=\frac{v^{1/3}(2-v)}{1+v},\qquad 1/2<v<1.
\]

Here the lower row has ratio \(L\) and the upper row \(U\). The doubling formulas give these directly. On this interval \(L\) increases strictly to \(1/2\) and \(U\) decreases strictly to \(1/2\): their logarithmic derivative signs are those of \(-2v^2+8v+1\) and \(-v^2-8v+2\). In a shared row the ratios must agree, so the rows must be of the same type and the two values of \(v\) must agree. The common largest root then fixes the other endpoint of its read and the common gap. Two distinct pairs of rows on the same axis with the same shared row type and same gap would have the same other row. This is impossible for a board with distinct entries. In particular at most one maximal-index-three packet occurs per axis. The same obstruction applies to the word \((1,2,4)\) since it too places \(G,[2]G\) at the top. [Exact signed-word calculation](verify_rank_one.py)

**Prior, plus exact combinatorics.** If the perpendicular outer spread is at most the packet gap, then a signed unit three-term relation and a pair related by a positive or negative double are both excluded. The same owner's earlier attack proved the reflected secant width bound. For the double, on an affine read \(0<a<b\), the double has upper endpoint \(a(2b^3-a^3)/(a^3+b^3)>0\). If its lower endpoint is positive then \(2a^3>b^3\), so its upper endpoint is less than \(a\). The lower-cube spread of the pair is therefore greater than \(g\). The negative double of the original read cannot be positive. Every three distinct absolute indices at most four have either a doubled pair or a signed sum relation. Therefore \(N\ge5\) for a width-limited packet, including a largest gap. The absolute words at \(N=5\) that survive these two exclusions are \((1,3,5)\) and \((3,4,5)\). The latter is a necessary candidate only. At most one reflected unit secant occurs per axis by the earlier ordered-secant result. [Finite word check](verify_rank_one.py)

**Published and prior.** The Everest–Ingram–Stevens theorem applies on the *cubefree Fermat* model to the primitive projective denominators \(W_k\) of multiples of the actual generator. Every \(W_k\) with \(k>1\) has a primitive prime, and the denominator is unchanged by negation. For the three distinct indices of a rank-one packet, at least two exceed one. Thus the packet denominator lcm has at least two distinct prime factors. In particular two positive distinct reads both integral on the cubefree model exclude rank one. The result gives no independence among the primitive primes of different twists. The earlier cube attack already obtained this packet denominator obstruction. [Everest–Ingram–Stevens, Theorem 1.1 and Definition 1.2](https://arxiv.org/abs/math/0703553)

## 4. Counting the low-gap-rank sector

**Refereed elsewhere.** For six distinct positive cubic classes, the joint Eisenstein rank is the sum of the six rational marked packet ranks. Each rank is at least one by (2). Joint rank at most eight therefore requires at least four rank-one packets. This is a necessary arithmetic condition, independent of whether the normalized tuple is on the index-ten open. [Part 1 referee](../../reviews/gap-index/REVIEW.md) · [Part 2 referee](../../reviews/gap-index/REVIEW-PART2.md)

**Proved here.** In any set of four rank-one packets, at least two have \(N\ge4\) by §3. Choose one of those and any perpendicular rank-one packet, which exists because each axis has only three labels. In particular at least two of the gap classes obey \(m<16z^{3/16}\) by (4). If the chosen packet is a largest gap, its stronger index floor gives \(m<16z^{3/25}\). These class bounds concern primitive grid height, so they hold in the moving-scale range as well.

Count labeled primitive boards up to root height \(Z\ge2\). Fix an ordered pair of perpendicular rank-one gap labels, and first reconstruct the full two rows of the first packet, transposing if necessary. Its generator is determined by its reduced rational ratio \([A:B]\) up to the canonical choice of the positive cubefree model. In detail the ratio determines \(m\) as the positive cube core of \(|B^3-A^3|\), and \((a,b)=(A/w,B/w)\) where the signed \(w\) is the unique rational cube root of \((B^3-A^3)/m\). The omitted ratio \([1:0]\) would force class 1. Then its signed word specifies the two rows in units of their common integral gap scale, and hence up to one common rational scaling.

For the chosen perpendicular gap, two of its reads are now known, including their common gap and its cubefree class since these are measured in the same units. The unknown third read belongs to the saturation of either known read in \(F_{m'}(\mathbb Q)\). This is a cyclic subgroup by Mordell–Weil and the torsion exclusion. Its generator has \(q\ge\log(4/3)/3\) by (2). The bound on a marked point in (3) means the last read has at most \(2N_Z\) possibilities, where

\[
 N_Z=\left\lfloor\sqrt{(3\log Z+\log3)/\log(4/3)}\right\rfloor.
\]

The two missing roots at the columns of the perpendicular gap follow from that read. The last cube is determined by an additive rectangle. If it has an admissible positive rational root, the primitive board is unique. This is the four-reading reconstruction from Programme B with the fourth reading restricted to a fixed rank-one saturation. It needs no ambient rank estimate, and one can enumerate candidates without finding the saturation generator by solving \([u]R=[v]P\) for bounded nonzero integers \(|u|,|v|\le N_Z\) and one known read \(P\). Torsion-freeness makes each division equation have at most one rational solution.

For \(N=4\), (4) bounds the generator ratios by \(H<2 Z^{1/16}\), hence there are \(O(Z^{1/8})\) possibilities and only constantly many words. For \(N\ge5\), there are \(O(Z^{2/25})\) ratios and at most \((2N_Z)^3\) words. There are at most 18 choices of the ordered perpendicular labels. Combining with the last-read bound gives

\[
 O(Z^{1/8}N_Z+Z^{2/25}N_Z^4)=O\bigl(Z^{1/8}\sqrt{1+\log Z}\bigr).
\]

The same proof counts the larger sector with at least four rank-one positive gap packets, whether or not their classes repeat. The distinct-class condition is needed only for the implication from joint gap rank at most eight.

**Proved here with exact finite class list, using a prior fixed-class theorem.** When \(N^2\ge\log z\), (4) gives \(H(G)<2e<6\). The possible classes from \(H(G)\le5\) are \(7,9,19,26,28,35,37,61,63,65,91,98,117,124,126,133\). This is a necessary list obtained by finite primitive ratio enumeration. If two rank-one packets on the same axis pass the index test, the earlier two-fixed-gap-class theorem gives a height-independent finite count for this subfamily, summed over the indicated finite list. The earlier result counts positive projective grids for prescribed classes, with no numerical cutoff provided. [Exact class enumeration](verify_rank_one.py) · [Refereed fixed-pair theorem](../../reviews/prior-cubes-vectors/DIGEST.md)

## 5. Remaining obstruction and Programme B

**Open.** The four-rank-one sector has neither been shown empty nor populated by a positive full grid. Isolated packets cover all absolute words and occur on infinitely many distinct twists even with small relative width, so a uniform finite word sieve based on the single-packet heights cannot settle this. The additional condition is the projective matching of shared endpoint rows and columns. For fixed words, one can express the cubed endpoint ratios of all three reads as rational functions of the generator ratio: the normalization \((a,b)=(t,1)\) and twist \(1-t^3\) suffices, and multiplication commutes with scaling. Two parallel packets force equality of their shared projective endpoint triples. Perpendicular packets impose the remaining additive and cube conditions. Section 3 solves one family of these matching equations, and §4 counts the rest without solving them. These constraints extend the same owner's earlier rectangle formulation of the problem. A concrete next sieve is to intersect the endpoint-ratio curves for the finitely many signed words through an index cutoff and test their rational completions. A proof for all boards would still need control of the unbounded-index families or a separate compatibility obstruction.

**Relation to Programme B.** Its \(O(1+\omega(m))\) bound is an upper bound for the full Mordell–Weil rank, via 3-isogeny descent over the fixed Eisenstein field. The packet rank here is the rank of the three specified rational reads and can be one on a higher-rank twist. Conversely even an ambient rank-one twist can carry positive reads with unbounded primitive indices. The descent bound is useful for lattice packing when only a class is prescribed, including repeated-class blocks. The last-read count in §4 instead uses the known rational reading to identify the relevant one-dimensional saturation. Both analyses keep the open-set and gap-rank hypotheses of the classical height theorem separate from their counting estimates. No cell-rank hypothesis enters that theorem for the eighteen marks, and no grid is known to satisfy it. [Programme B, §§4–5](../../barrier/programme-b/PART3.md#4-how-many-primitive-boards-can-escape) · [Part 2 referee](../../reviews/gap-index/REVIEW-PART2.md)

## Reproduction

```sh
nice -n 19 python3 -B verify_rank_one.py
```

The script checks exact signed intervals, the width-limited low-index combinatorics, the full class-7 chord example, the numerical step in (4), and the fixed menu of cubefree classes. The group-theoretic, height and reconstruction arguments are written proofs. No new Lean certification is claimed.
