# Exact search for four rank-one gap packets

**Computed with a completeness proof.** There is no positive primitive additive cube grid with nine distinct roots, largest root at most \(10^{80}\), and at least four rank-one gap packets. The enumeration allows repeated cubic classes. At \(10^{27}\) it excludes even a single perpendicular pair of rank-one packets. For six distinct classes the joint-rank-at-most-eight sector is therefore empty up to \(10^{80}\), including on the Habegger open at index ten. Existence above the bound remains open. The new results are written proofs and exact computations awaiting independent review. [Search transcript at \(10^{80}\)](rank_one_80.out) · [Perpendicular search](rank_one_perpendicular_27.out)

**Proved here, confirming two arguments communicated by Programme B.** The degree calculation gives an explicit integer filter for the finite search and improves the Part 3 count for four rank-one packets to \(O(Z^{1/12}\sqrt{1+\log Z})\). The Lattès-map argument improves the count further to \(O((1+\log Z)^5)\) and only requires two perpendicular rank-one packets. Neither count uses an ambient Mordell–Weil packing factor. A height comparison makes the perpendicular-pair index range effective for a fixed first pair of indices. [Part 3](PART3.md) · [Exact degree and height certificates](strip_height_bounds.gp)

## 1. Completeness of the finite search

**Refereed inputs.** In Part 3, a rank-one packet has primitive signed word \((i,j,k)\) and a generator \(G\) on its cubefree Fermat twist. Write \(N=\max(|i|,|j|,|k|)\). Its reduced ratio \([A:B]\) determines its rational scaling class, as well as the actual generator on the cubefree model. Up to replacing \(G\) by \(-G\), its primitive ratio can be read with \(B>0\), \(-B<A<B\), \(A\ne0\). Negation inverts the ratio. The ratios \(0,\infty,\pm1\) would give classes 1 or 2 or the identity, and no positive packet occurs in classes 1 or 2. Hence \(H(G)=B\). The extra class scaling can be omitted during computation: the rational point \((A,B)\) on the raw twist of gap \(B^3-A^3\) represents exactly the same shape. [Part 3, equations (1)–(4)](PART3.md#1-models-heights-and-exact-index-bounds) · [Part 3 referee](../../reviews/gap-index/REVIEW-PART3.md)

**Proved here.** Put \(N_Z=\max\{n\ge0:4^{n^2}\le3^{n^2+1}Z^3\}\). The absolute floor in (2) of Part 3 gives \(N\le N_Z\) since \(q([N]G)\le\log Z+\log(3)/3\). Also for each \(j=0,1,2\),

\[
  H([2^j]G)^{3N^2}\le 6^{N^2}(3Z^3)^{4^j}.                      \tag{1}
\]

This follows by multiplying the elementary lower height comparison for \([2^j]G\) by \(4^{-j}N^2\). Evaluate all three conditions with exact integers using integer roots. This includes the familiar single-ratio estimate \(H(G)<2Z^{1/N^2}\). The search uses the exact stronger roots in (1). No ambient Mordell–Weil group generators or floating-point height tolerances are used.

1. Enumerate the ratio and multiply by \(1,\ldots,N\) for each index allowed by (1). Each absolute index gives at most one positive read up to negation. Choose three distinct admissible absolute indices of gcd one. This gives the two complete rows in common units. Clear denominators and divide by the content of all six roots. Reject any repeated root or size above \(Z\). The height of the resulting primitive strip is at most that of any board containing it.
2. A board with four rank-one packets has some rank-one packet of maximal index at least four by the shared-row result of Part 3. It has at least one rank-one packet on the other axis. Transpose the board if needed and use that first packet as the first two rows. Sorting the strip by lower reads fixes the column order. The missing row can subsequently appear anywhere among the three sorted rows. Thus no other placement data are needed. For the separate test with minimum three, the same search applies to any perpendicular pair of rank-one packets.
3. Each of the three possible perpendicular gaps is now known exactly, with two rational reads \(P,Q\) on its negative-coefficient short Weierstrass model. If the perpendicular packet has rank one, the pair has a relation \([a]P=[b]Q\) with \(1\le a\le N_Z\), \(0<|b|\le N_Z\), \(a\ne|b|\), and \(\gcd(a,b)=1\). Indeed both reads are indexed in one cyclic subgroup and absolute indices of distinct positive reads differ. The exact height sieve uses \(a^2q(P)=b^2q(Q)\). If the bit length of \(H([4]P)\) is \(s\), then \(48q(P)/\log2\) lies between \(\max(0,3s-6)\) and \(3s+2\) by the duplication estimate. Intersect the interval bounds for the two scaled heights, then sieve the surviving relations by good-prime reduction and check equality in rational arithmetic. If all the designated primes divide the gap the test keeps the full list surviving the height sieve.
4. If a pair survives, its common generator need not already generate the saturation. Write the two indices as a common positive multiplier times their known coprime primitive indices, with sign chosen to make the index of \(P\) positive. Enumerate the multiplier and the third primitive index with all absolute indices at most \(N_Z\), and with the triple gcd equal to one. To obtain the third read \(R\), solve \([u]R=[v]P\) for those choices. The script can use PARI's exact rational roots of the multiplication-by-\(u\) abscissa equation, then checks the ordinate and the full group law. Two entries in the missing row follow from \(R\), the last cube from one additive rectangle. Take its exact rational cube root, check positivity and all nine distinct roots, and renormalize. If a board appears, check the ranks of all six packets by the same relation bounds. In the completed runs the third step already returned zero exact perpendicular relations.

The plane computation uses primitive coordinates \((A,B,W)\). Doubling uses \((B(2A^3-B^3),A(2B^3-A^3),W(A^3+B^3))\). For addition, if the two affine points have chord direction \((u,v)\), write the chord as the first point plus \(t(u,v)\). The cubic has roots 0 and 1 and leading coefficient \(v^3-u^3\). Vieta gives the third root, then negate that read. A vanishing leading coefficient gives the infinity flex for a chord through two distinct points. This is equivalent to the negative-coefficient Weierstrass group law. The self-test replays the projective formulas against independent Weierstrass operations, and verifies that a genuine signed perpendicular-style relation survives the modular filters. [Rank-one search and self-test](enumerate_rank_one.py)

## 2. Projective degree of a strip and exact height loss

**Proved here.** On \(F_1:a^3+b_0^3=b^3\), take the flex \([1:0:1]\) as origin. The affine functions \(a/b_0,b/b_0\) have simple poles exactly at the three points in \(F[\lambda]\) for \(\lambda=1-\omega\). They have no common zero. Under multiplication by a nonzero index \(n\) the pole set becomes \(F[\lambda n]\). Multiplication is étale in characteristic zero so the poles remain simple. The six coordinate sections of the strip have no base point in the line bundle of the union of the three pole sets: at a point in the union a pole has exact order one, and elsewhere each affine pair has at least one nonzero entry. Therefore the degree of the pulled-back hyperplane class is the cardinality of that union. The generator ratio \(a/b\) realizes the cyclic degree-three quotient. Its deck map multiplies both affine coordinates by the same cube root of unity and commutes with multiplication on \(F\), so the projective strip map descends to the ratio line. Inclusion–exclusion and the kernel sizes now give the degree on that line for a primitive word:

\[
 D=i^2+j^2+k^2-\gcd(i,j)^2-\gcd(i,k)^2-\gcd(j,k)^2+1.          \tag{2}
\]

Changing the sign of a read interchanges its two coordinates and negates both. It changes neither the degree nor the strip height.

**Computed with certificate.** The following bounds use \(H\) for the primitive projective maximum norm of the six roots. Over the ratio line homogenize the six integer polynomials to degree \(D\) after clearing denominators and common factors. A polynomial Bézout identity in each of the charts \(A/B\) and \(B/A\) bounds the gcd of their evaluations at coprime \(A,B\) by the lcm of the two Bézout denominators. In the chart \(|A|\le B\) the sum of the coefficient norms of the first chart's Bézout polynomials bounds the inverse archimedean norm on \([-1,1]\). Multiplying these two bounds yields \(H(\mathrm{strip})\ge B^D/C\). The program computes and checks both identities over \(\mathbb Q\). [Exact GP certificate](strip_height_bounds.gp)

| Absolute primitive word | \(D\) | Height loss \(C\) |
| --- | ---: | ---: |
| \((1,2,3)\) | 12 | 522 |
| \((1,2,4)\) | 16 | 96,843 |
| \((1,3,4)\) | 24 | 75,059,638 |
| \((2,3,4)\) | 24 | 115,456,965 |

Both positive words of types \((1,2,3)\) and \((1,2,4)\) have their largest two positive reads at \(G,[2]G\) up to a common sign of the generator, by the interval test in Part 3. That shared-row proof applies to the union of these types, so at most one packet of either type can occur on each axis. A board with four rank-one packets consequently has a primary packet with a low word of degree 24 or a word with \(N\ge5\). In the optional degree sieve the simple ratio bound is replaced for the two low words by \(B\le\lfloor (CZ)^{1/24}\rfloor\), and words with \(N\ge5\) retain (1) beginning at 5. This keeps at least one primary packet for every board in the target sector. With `--minimum 3 --degree-sieve` all four low words are retained, so the stronger perpendicular-pair statement remains valid.

## 3. Numerical scope

**Computed with certificate.** Two-row candidates below are counted after primitive reduction and size filtering. The three tests per row pair are the three possible perpendicular gaps. Successful exact relations and completed boards were both zero in these runs.

| Root-height bound | Primary selection | Ratios enumerated | Primitive two-row candidates | Perpendicular tests |
| --- | --- | ---: | ---: | ---: |
| \(10^{27}\) | Any rank-one word | 2,177,302 | 672 | 2,016 |
| \(10^{48}\) | Maximal index at least four, Weierstrass arithmetic | 2,102,322 | 11,915 | 35,745 |
| \(10^{56}\) | Maximal index at least four, plane-cubic arithmetic | 21,018,334 | 100,619 | 301,857 |
| \(10^{80}\) | Degree sieve, then ordinary bounds for maximal index at least five | 13,256,582 | 1,279,519 | 3,838,557 |

The transcript entries use every denominator in their height box. The search can emit the individual primitive strips with `--emit-strips` and also prints a digest of their ordered list. Passing the preliminary modular sieve alone is never reported as a complete candidate. At \(10^{80}\) the degree sieve caps the first ratio denominator at 4,669, compared with about 186,000 from the single-reading bound at index four. The complete run took 15 minutes on one niced process. The \(10^{90}\) box has a ratio cap of about 12,200 and nearly seven times as many ratios, before evaluating the additional readings. The shared compute slot was busy and the local load repeatedly reached the configured limit. No run above \(10^{80}\) was completed. [Degree-sieve transcript](rank_one_80.out)

## 4. Counting and repeated cubic classes

**Proved here.** The number of possible primary strips of bounded height is \(O(Z^{1/12})\) for the selection used with four rank-one packets: the low words give this exponent by the degree-24 bound and the higher words contribute \(O(Z^{2/25}(1+\log Z)^{3/2})\) by (1). The latter is smaller asymptotically. For each primary strip, one known perpendicular read determines the rank-one saturated line. Its uniform height floor leaves \(O(\sqrt{1+\log Z})\) possible reads in the remaining row, proving the claimed board count. This uses the rank-one saturation on that twist only. No count for higher-rank groups enters.

For a single rank-one packet with no requirement on the perpendicular rank, its strip count is \(O(Z^{1/6})\) by (2). The arbitrary last read does use Programme B's prior, independently refereed envelope. Put \(t=\log Z\), \(M_+(u)=\max(.2965,u/9-.496)\), and

\[
 \mathcal N(Z)=\max_{m\le Z^3}\ 6\left(1+2\sqrt{(t+.136)/M_+(\log m)}\right)^{6+4\omega(m)}.
\]

The multiplier for one last reading is at most \(3\mathcal N(Z)\), allowing isogeny fibres. Thus the single-packet **board** count is \(O_\varepsilon(Z^{1/6+\varepsilon})\), with a multiplier of at most the first root of the four-reading packing factor \( (3\mathcal N(Z))^4=Z^{e(Z)}\). In the referee's envelope \(e(Z)\) is about 10.5 at \(\log Z=10^3\) and 5.2 at \(\log Z=10^6\), with heuristic asymptote \(72/\log(3\log Z)\). This is an asymptotic estimate and is separate from the exact enumeration. [Programme B Part 3 referee](../../reviews/programme-b/REVIEW-PART3.md)

**Refereed rank rule, further deductions here.** Merge all readings of one oriented cube class before taking rank. With \(d\) distinct classes and total rank at most eight, at least \(2d-8\) classes must have merged rank one, since every class contributes at least one. With six classes this gives the four packets studied here. When \(d=5\), at least two packets are rank one, but they can share one axis. If they lie on both axes then the perpendicular search tests that configuration, and the argument in §5 gives \(O((1+\log Z)^5)\) boards. If both lie on one axis, at least one avoids the two small words by the shared-row lemma. The asymptotic count in that branch is \(O_\varepsilon(Z^{1/12+\varepsilon})\) with the arbitrary-last-read packing multiplier, which then also bounds the whole five-class rank-eight sector. At four or fewer classes, rank arithmetic alone need not force any individual packet of rank one. The enumeration excludes four rank-one packets regardless of repeated classes, while the other low-rank possibilities with repeated classes remain open. [Part 1 referee, merged rank](../../reviews/gap-index/REVIEW.md)

## 5. Fixed-word finiteness through perpendicular reads

**Programme B argument, checked here.** Fix a primitive signed primary word, two slots in it with distinct absolute indices \(a,b\), and the ratio \(t\) of its generator. Let \((A_n(t),B_n(t))=[n](t,1)\) on the raw twist of gap \(1-t^3\). The perpendicular ratios in the two known rows are \(f(t)=A_a(t)/A_b(t)\) and \(g(t)=B_a(t)/B_b(t)\). They satisfy \(g(t)=f(1/t)\): replacing the generator by its negative and scaling by \(-1/t\) gives \((1/t,1)\), with both coordinates of every read changing by the same scaling and interchange. The two rational functions have equal positive degree \(d\le a^2+b^2\). Over the degree-three ratio cover, the affine coordinate functions have distinct pole divisors for \(|a|\ne|b|\), so the ratio is nonconstant. The divisor of its poles is bounded by the poles of the numerator and zeros of the denominator, of degrees \(3a^2\) and \(3b^2\).

Multiplication by any nonzero signed integer \(n\) descends to a rational map \(R_n\) on the ratio line, as it commutes with the order-three quotient action. The degree identity for composition with that quotient gives \(\deg R_n=n^2\). These rational maps over \(\mathbb Q\) are universal, since one can compute them on the raw variable twist with generator \((t,1)\). If the two known perpendicular reads have indices \(u,v\) in a rank-one packet, they must satisfy

\[
                 R_v(f(t))=R_u(g(t)).                            \tag{3}
\]

Their absolute indices differ. Both sides are morphisms of degrees \(v^2d,u^2d\), so cross-multiplication gives a nonzero homogeneous binary form of degree at most \((u^2+v^2)d\le4N_Z^4\). It has at most that many rational roots. On a given rational twist the ratio recovers a rational point uniquely, by the real cube-root formula, so (3) is also sufficient for the indicated equality of the two multiples when the reconstructed reads are admissible. For a fixed signed third perpendicular index \(w\), the remaining read is the unique rational solution, if any, of \([u]R=[w]P\) with \(P\) the first known read. The torsion-free source makes the division unique. Test it and the last cube as in §1. There are at most \((2N_Z)^6\) signed word pairs, nine choices of gap labels and 36 orderings. Thus the number of boards with any two perpendicular rank-one packets is at most \(82\,944\,N_Z^{10}=O((1+\log Z)^5)\). The power-log bound is independent of the ordinary open, of class mergers and of the cell rank. Its dependence on \(Z\) comes only from the six indices, with no established uniform bound on those indices. Factoring these explicit equations and dividing points provides a complete finite algorithm for each pair of words at all heights. It does not give a single finite global list. [Programme B Part 4, §4](../../barrier/programme-b/PART4.md#4-boards-with-one-dependent-gap-packet)

**Computed with certificate.** The exact GP routine takes the two signed words with the first two primary slots naming the perpendicular pair. To cover all slot choices, permute the first word accordingly. It factors the cross-difference over \(\mathbb Q\), rejects bad or nonpositive reads, and performs the last rational division and cube test. The tests on the word pairs \(((1,2,3),(1,2,3))\) and \(((1,-3,5),(1,2,3))\) return no boards. The division control recovers \((84,756)\) as the rational half of \((28,28)\) on the negative Weierstrass model of class 7. These computations are examples of the all-height algorithm for fixed words. The bounded-height runs use the independent ratio-and-prime enumeration from §1. [Exact fixed-word routine](fixed_word_candidates.gp)

**Proved here.** For a fixed primary pair \(a,b\), even the range of the two primitive perpendicular indices is effective independently of the height. Choose computable positive constants \(C_-,C_+\) with

\[
 d h(t)-\log C_-\le h(f(t))\le d h(t)+\log C_+ .
\]

For example, use the same two-chart polynomial Bézout method as in §2 for the lower bound and the sum of absolute coefficients for the upper bound. Since \(h(t)=h(1/t)\) and \(g=f\circ(1/t)\), the difference of the two ratio heights is at most \(\log(C_-C_+)\) in absolute value. Part 3 equation (1) gives

\[
 |q(P)-q(Q)|\le C_{a,b}:=\log(C_-C_+)+\tfrac13\log18.
\]

If they generate a cyclic subgroup with generator \(S\), then \(|q(P)-q(Q)|=|u^2-v^2|q(S)\). Their positive distinct reads give \(\max(|u|,|v|)=M\ge2\) and \(|u^2-v^2|\ge2M-1\). Consequently

\[
 M\le\frac12\left(1+\frac{3C_{a,b}}{\log(4/3)}\right).
\]

One can round this bound upwards with rational logarithm bounds. Apply (3) over this explicit range to enumerate every projective rational rectangle of the fixed first-axis index pair with a rank-one perpendicular pair, without prescribing the second word or a grid height. This strengthens the qualitative transverse-curve proof below. If only the first whole word is fixed, the third index on the second axis can still vary. The count from (3) fixes it when used as a finite algorithm for the full board.

**Proved here, using the refereed Fermat height floor.** A positive rational rectangle cannot have a doubled pair of reads on one axis and dependent reads on the other. Indeed take the positive read and its positive double in the first primary coordinate, write \(t=A/B\) with \(A,B>0\) coprime, and note \(2^{-1/3}<t<1\). In the perpendicular rows the larger-to-smaller root ratios have homogeneous readings

\[
 [A(A^3+B^3):B(2A^3-B^3)],\qquad [B(A^3+B^3):A(2B^3-A^3)].
\]

The first coordinate is larger in both, because a positive double has both its endpoints below the original lower endpoint. The two gcds are equal: no prime dividing \(AB\) divides either gcd, and for units the only possible common prime is 3 with exponent one, occurring exactly when \(3\mid A^3+B^3\). Their ratio heights therefore differ by \(\log(B/A)<\log2/3\). The difference of their \(q\) heights is less than \(\log36/3<4/3\). For a rank-one pair of positive distinct reads it would be at least \(3q(S)>3\cdot .4467>4/3\). Here \(q(S)>.4467\) is the refereed source bound, three times the Fermat origin height. This excludes every positive doubling rectangle with perpendicular dependence at all heights. [Programme B height-floor referee](../../reviews/programme-b/REVIEW-PART3.md)

**Independent geometric proof, with Habegger and Faltings as literature inputs.** The same fixed-pair finiteness follows from transversality. Together with Faltings it gives finiteness when just the primary full word is fixed and all three perpendicular indices may vary.

Over \(\mathbb C\), normalize the first twist to \(F_1:b^3-a^3=1\). On this elliptic curve with variable \(G\) let \((a_i,b_i)=[i]G\) and \((a_j,b_j)=[j]G\). Pass to a component of the cube-root cover \(\gamma^3=a_j^3-a_i^3=b_j^3-b_i^3\), and map to the two normalized Fermat points \([a_i:\gamma:a_j]\), \([b_i:\gamma:b_j]\). Their invariant differentials are

\[
 \frac{a_j\,da_i-a_i\,da_j}{\gamma^2},\qquad
 \frac{b_j\,db_i-b_i\,db_j}{\gamma^2}.
\]

It suffices to show these forms are independent over the constants, since a curve in a proper translate in the square of a CM elliptic curve would give a constant-coefficient linear relation. Their ratio can be tested on \(F_1\), before the cube-root pullback. Reorder so \(|j|>|i|\), and put \(d=|j|/\gcd(i,j)\). For \(d\ge3\), choose \(T\in F_1[j]\) with \([i]T\) of exact order \(d\), using the image of multiplication by \(i\) on \(F_1[j]\). If \(d=3\), choose \([i]T\) to be an affine flex with \(a=0\). At \(T\), the \(j\)-th pair has simple poles with equal leading coefficients, since \([j]T=O\). If \([i]T\) has both affine coordinates nonzero, the ratio of the two forms (second over first) tends to \(b_i(T)/a_i(T)\). At \(-T\) it tends to its inverse, by \((a,b)\mapsto(-b,-a)\). For \(d>3\) these two values differ: ratio \(1\) is impossible on the affine twist and ratio \(-1\) gives a point of order two by the Weierstrass ordinate formula. For \(d=3\), the chosen flex has \(a_i\) vanishing simply and \(b_i\) nonzero. The first numerator form has a simple pole, the second a double pole. At \(-T\) the roles reverse. In either case the ratio is nonconstant.

For \(d=2\) the two indices have ratio \(\pm2\). Replace the variable by \([i]G\), a surjective map, and use the raw model of gap \(1-t^3\) with first read \((t,1)\). The common scaling does not change the ratio of numerator forms. Write \(f=(2t^3-1)/(1+t^3)\) and \(h=t(2-t^3)/(1+t^3)\) for the double's endpoints. For \(+2\) the differential ratio is \(-h'/(f-tf')\); its values at 0 and 1 are 2 and \(-1\). For \(-2\) the ratio is \(f'/(-h+th')\), which has a pole at 0 and value \(-1\) at 1. Thus the image curve in the fixed Fermat square is transverse in every case.

Habegger at index one bounds the height of its rank-at-most-one points on the whole curve: the only positive-dimensional subvariety of the irreducible image curve is the curve itself, which is transverse. On the rational ratio chart, use the raw gap \(1-t^3\). The two normalized perpendicular coordinates of a rational ratio are defined over an extension of degree at most three obtained by extracting their common gap radical. In terms of the construction over \(F_1\), the first normalization radical cancels with the perpendicular one. Northcott therefore gives finitely many image points, each with a finite inverse image on the smooth compact cover since the map of curves is nonconstant. With a fixed full three-index word this gives finitely many first strips. For any one of them the possible missing row is a cover of a shift line by three cube roots of distinct linear forms. It has degree 27 with inertia three at the three zeros and infinity, and genus ten by Riemann–Hurwitz. Faltings gives the asserted finiteness of completions. Neither theorem supplies the global search cutoff claimed above. [Habegger](https://doi.org/10.1007/s00222-008-0170-6) · [Prior fixed-strip fibre](PART3.md#5-remaining-obstruction-and-programme-b)

## 6. Rank-two packets

**Comparison and limit.** Programme B §4 obtains \(O_\varepsilon(Z^{1+\varepsilon})\) for one dependent packet. For a rank-two word of width at least two it uses an index-\(N\) pivot sublattice and a short vector of height at most half the maximal marked height. For unit words it counts signed integral strips by an Eisenstein norm equation in the centroid parameters and counts completions by divisors of a fixed cube difference in integer units. The first argument uses the fixed-class packing envelope, and the second uses a divisor bound. Programme B also obtains the stronger tail exponent \(4/(\sqrt3N_0)+\varepsilon\) when the rank-two relation has width \(N\ge N_0\ge3\). The strip degree (2) applies to triples on one generator. Even abstractly the factor two in the smallest non-unit case is sharp for a pure minimum-height argument: \((1,0),(1,1),(1,-1)\) have the word \((2,-1,-1)\), maximal squared length 2 and lattice minimum 1.

If there is a second rank-two packet perpendicular to the first, and its two known reads are independent, its last read lies in their fixed rank-two saturation. Packing in that rank-two lattice gives \(O(1+\log Z)\) possibilities by the uniform height floor, improving the remainder factor for that subfamily. The new methods do not improve the general exponent for one rank-two packet. With repeated classes, full-rank packets in the same character block may have common directions, so a dependent 18-tuple need not contain an individually dependent packet. [Programme B Part 4, §4](../../barrier/programme-b/PART4.md#4-boards-with-one-dependent-gap-packet)

## Reproduction

From this directory, with `gp` on the path for the separate degree certificate and for rational division only when the exact perpendicular sieve returns a relation:

```sh
nice -n 19 gp -fq strip_height_bounds.gp
nice -n 19 python3 -B enumerate_rank_one.py --self-test
nice -n 19 python3 -B enumerate_rank_one.py --minimum 3 "$(python3 -B -c 'print(10**27)')"
nice -n 19 python3 -B enumerate_rank_one.py "$(python3 -B -c 'print(10**56)')"
nice -n 19 python3 -B enumerate_rank_one.py --degree-sieve "$(python3 -B -c 'print(10**80)')"
printf 'print(boards([1,-3,5],[1,2,3]))\nquit()\n' | nice -n 19 gp -fq fixed_word_candidates.gp
```

Each search can be sliced into denominator residue classes with `--parts k --part j` for \(0\le j<k\). Take all parts to reproduce a complete bound. The \(10^{80}\) certificate uses the elementary height floor, the shared-row obstruction, the Bézout height-loss constants and the exhaustive exact replay. The projective degree does not enter the \(10^{56}\) run. Neither run uses ambient packing.
