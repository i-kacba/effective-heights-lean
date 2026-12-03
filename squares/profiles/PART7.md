# Small factors in the three descent columns

**Written proof and exact computations, awaiting review.** On the 29-row Part 6 list, both shifted columns are irreducible over \(\mathbf Q(i,\sqrt2)\), as are the 24 adjacent middle columns. The five endpoint middle columns each have a pair of small factors, of degrees \(7,9,10,15,13\) in \(T=d^2\) in table order. Coprimality gives two forced twists of genus \(3,4,4,7,6\), respectively. It also forces \(d\equiv0\bmod p\) at the corresponding centre-root prime \(p\). All ten twists have local points near \(d=0\). The rank bounds below leave the rational-square parameter problem on all five profiles. The search gives no new all-height exclusion. The prior, independently refereed exclusion of \((0,5,1)\) accounts for one of the 29 input rows. [Part 6 list](remaining-two-support-74.csv) · [Refereed exclusion](../profile-curves/PART2.md)

## 1. Factorisation table

Take the signed saturated coordinates \(U_j,V_j\) of Part 2, using \(a,b\) for the adjacent profile \((0,b,a)\) or endpoint profile \((a,0,b)\). In each column use the numerator
\[
 P_j=U_j+\omega V_j,\qquad
 \omega=\begin{cases}\sqrt2&\text{adjacent},\\ i&\text{endpoints}.\end{cases}
\]
The forced scalar from the first descent has no effect on factor degrees. The table gives one sign of \(\omega\). Its conjugate has the same degrees, and \(d\mapsto-d\) exchanges the two shifted columns. Middle degrees are in \(T=d^2\). The displayed degrees hold over the native quadratic and over the compositum. The middle degrees double on replacing \(T\) by \(d^2\). Bold marks the small endpoint factors studied in §2. [Signed coordinates](PART2.md#3-three-simultaneous-quadratic-unit-tests)

| Profile | Native field | Middle degrees in \(T\) | Either shifted degree in \(d\) | Middle pairwise support | Smallest genus in \(T\) |
| --- | --- | --- | ---: | --- | ---: |
| `(0, 5, 1)` | \(\mathbf Q(\sqrt2)\) | 6 | 12 | — | 2 |
| `(0, 5, 7)` | \(\mathbf Q(\sqrt2)\) | 18 | 36 | — | 8 |
| `(0, 13, 7)` | \(\mathbf Q(\sqrt2)\) | 54 | 108 | — | 26 |
| `(0, 17, 7)` | \(\mathbf Q(\sqrt2)\) | 84 | 168 | — | 41 |
| `(0, 7, 17)` | \(\mathbf Q(\sqrt2)\) | 84 | 168 | — | 41 |
| `(0, 13, 17)` | \(\mathbf Q(\sqrt2)\) | 114 | 228 | — | 56 |
| `(0, 17, 23)` | \(\mathbf Q(\sqrt2)\) | 204 | 408 | — | 101 |
| `(0, 25, 17)` | \(\mathbf Q(\sqrt2)\) | 228 | 456 | — | 113 |
| `(0, 29, 1)` | \(\mathbf Q(\sqrt2)\) | 210 | 420 | — | 104 |
| `(0, 25, 31)` | \(\mathbf Q(\sqrt2)\) | 396 | 792 | — | 197 |
| `(0, 37, 23)` | \(\mathbf Q(\sqrt2)\) | 474 | 948 | — | 236 |
| `(1, 0, 41)` | \(\mathbf Q(i)\) | **7, 7**, 203, 203 | 840 | 2, 29 within a list | 3 |
| `(0, 29, 41)` | \(\mathbf Q(\sqrt2)\) | 630 | 1260 | — | 314 |
| `(0, 41, 31)` | \(\mathbf Q(\sqrt2)\) | 660 | 1320 | — | 329 |
| `(23, 0, 47)` | \(\mathbf Q(i)\) | **9, 9**, 333, 333 | 1368 | 2, 37 within a list | 4 |
| `(0, 37, 47)` | \(\mathbf Q(\sqrt2)\) | 894 | 1788 | — | 446 |
| `(31, 0, 49)` | \(\mathbf Q(i)\) | **10, 10**, 410, 410 | 1680 | 2, 41 within a list | 4 |
| `(0, 49, 41)` | \(\mathbf Q(\sqrt2)\) | 1020 | 2040 | — | 509 |
| `(0, 41, 49)` | \(\mathbf Q(\sqrt2)\) | 1020 | 2040 | — | 509 |
| `(0, 53, 17)` | \(\mathbf Q(\sqrt2)\) | 774 | 1548 | — | 386 |
| `(0, 61, 49)` | \(\mathbf Q(\sqrt2)\) | 1530 | 3060 | — | 764 |
| `(0, 65, 23)` | \(\mathbf Q(\sqrt2)\) | 1188 | 2376 | — | 593 |
| `(0, 23, 65)` | \(\mathbf Q(\sqrt2)\) | 1188 | 2376 | — | 593 |
| `(0, 65, 47)` | \(\mathbf Q(\sqrt2)\) | 1608 | 3216 | — | 803 |
| `(49, 0, 71)` | \(\mathbf Q(i)\) | **15, 15**, 915, 915 | 3720 | 2, 61 within a list | 7 |
| `(0, 61, 71)` | \(\mathbf Q(\sqrt2)\) | 2190 | 4380 | — | 1094 |
| `(0, 73, 7)` | \(\mathbf Q(\sqrt2)\) | 1344 | 2688 | — | 671 |
| `(17, 0, 73)` | \(\mathbf Q(i)\) | **13, 13**, 689, 689 | 2808 | 2, 53 within a list | 6 |
| `(0, 53, 73)` | \(\mathbf Q(\sqrt2)\) | 2034 | 4068 | — | 1016 |

For the rational column polynomial \(H_j=P_j\overline{P_j}\) over its native quadratic, use two copies of the displayed multiset. Over the other quadratic, double each degree in the displayed multiset and keep its multiplicity. Indeed the factors remain irreducible in the compositum, and the involution fixing the other quadratic pairs each factor with its distinct conjugate. Distinctness follows from the coprimality of \(U_j,V_j\).

**Exact degree certificates.** Reduce each shifted factor at primes \(\ell\equiv1\bmod8\), which split completely in the compositum. For \(j=-1\), Part 2 evaluates the homogeneous odd division polynomial at \(((1+d)^2,(1-d)^2)\) and divides by its value at the translated 2-torsion section. For the adjacent middle column use \(T=d^2\) in the ordinary and reversed odd division polynomials. Intersect the sets of subset sums of the factor degrees from the degree-preserving squarefree reductions. Every characteristic-zero factor degree must occur in every set, by primitivity and degree preservation in those reductions. An intersection of \(\{0,\deg P_j\}\) proves irreducibility. The direct sample independently rebuilds each column from PARI's whole multiplication map and checks each reduction's degree multiset by successive Frobenius gcds. [Shifted certificates](part7-shifted.csv) · [Adjacent middle certificates](part7-middle-adjacent.csv) · [Direct sample](part7-crosscheck.out)

**Endpoint middle columns.** For \(c=\sqrt{(a^2+b^2)/2}=p\), Part 4 gives two CM lists of Weber values. One comes from primitive \(\mathfrak p,\mathfrak p^2\)-torsion for a Gaussian prime \(\mathfrak p\mid p\). The other comes from conjugate torsion translated by \((0,0)\), which sends \(T\mapsto1/T\). Their ray fields have degrees \(e=(p-1)/4\) and \(pe\) over \(\mathbf Q(i)\). They are unramified at 2, whereas adjoining \(\sqrt2\) to \(\mathbf Q(i)\) is ramified there, so their degrees are preserved. In the formal kernel at \(\mathfrak p\), a primitive \(\mathfrak p^j\)-point has formal parameter valuation \(1/[p^{j-1}(p-1)]\), normalising \(v(p)=1\). In the height-one Newton polygon, the linear coefficient of the prime endomorphism has valuation one, the coefficients through degree \(p-1\) are divisible by \(\mathfrak p\), and the degree-\(p\) coefficient is a unit. The nonzero kernel gives valuation \(1/(p-1)\). A further preimage has smaller valuation, where the \(p\)-th term is uniquely minimal, giving the factor \(1/p\). Since \(T=1/x^2\) starts with the fourth power of the formal parameter, \(v(T)=1/e_j\) for \(e_j=e\) or \(pe\). Its valuation with integer normalisation in the root field is one, also after the unramified base change at \(p\) to include \(\sqrt2\). The reciprocal has valuation minus one at the conjugate place. Both are nonsquares, proving the degree doubling on the \(d\)-line. [CM factorisation](PART4.md#2-endpoint-factors-and-supports-from-cm)

**Pairwise homogeneous resultants.** Within \(P_j\) only the five endpoint middle columns have pairs. Each of the two pairs within a CM list, of degrees \(e,pe\), has rational support \(\{2,p\}\). The four pairs joining opposite lists have support \(\{2\}\). In good odd characteristic the Weber map identifies only \(\mu_4\)-orbits, and odd torsion and its \((0,0)\)-translate reduce into disjoint cosets even at \(p\). At the ordinary place where a list is formal, its two levels specialise to \(T=0\) for the odd subgroup or \(T=\infty\) for its translate. The other list is étale there. Away from \(2p\), all the torsion of these orders reduces injectively. These facts also show that all pairs joining \(P_j\) to \(\overline{P_j}\) in the endpoint middle columns have support \(\{2\}\): at either place over \(p\), the formal levels in the other polynomial occur in the opposite coset. In the other columns the conjugates have no common odd root by the odd-prime coprimality of the saturated pair. The same supports hold after \(T=d^2\) and after grouping conjugates over the other quadratic, taking unions over any pairs that are grouped.

At 2 the division recurrence gives \(\psi_n(\sqrt T)\equiv(T+1)^{(n^2-1)/4}\) for odd \(n\), since the odd branch has only one term modulo 2. Reversal gives the same power. On the \(d\)-line the reduced multiplication numerator is \(B_n^2\), so \((1+jd)A_{n,j}^2=F_n+jdB_n^2\) gives \(A_{n,j}\equiv B_n\bmod2\). Since \(U_j\equiv V_j\bmod 2\), the Gaussian numerator divided by \(1+i\) reduces to a power of \(T+1\) or \(d+1\) at \(1+i\). For the adjacent numerator reduce directly modulo \(\sqrt2\) to obtain the same shape. Degree is preserved, so every primitive factor reduces to a positive power. This supplies the dyadic prime in all the pairwise supports just stated.

## 2. The five small-factor descents

No row has a factor of degree at most four, the degree range of the elliptic calculations of Parts 4–5. The smallest adjacent middle factor has genus two for \((0,5,1)\), which has the separate Chabauty proof. The remaining adjacent middle curves are \(W^2=(U_0+\sqrt2V_0)/(\delta_b(1+\sqrt2))\) in \(T\), with \(\delta_b=(-1)^{(b-1)/2}\) and genera as in the table. The smallest has genus eight for \((0,5,7)\). The Gaussian \(p=29\) case is \((1,0,41)\), distinct from the Pell profile \((0,29,1)\). [Pell calculation](../sector23/PART4.md#3-second-descent-at-the-pell-index-29)

For each endpoint let \(f_p\) be the monic degree \(e\) factor in the odd subgroup, choosing the sign of \(i\) to match the first-descent polynomial. Put \(\pi=f_p(0)\) and \(f_p^*(T)=T^e f_p(1/T)\). One descent sign contains \(f_p\) and the other contains \(f_p^*\), since the translated subgroup in the same polynomial is conjugated. The exact factors in the replay come from the numerator of \(x([r]P)+x([s]P)\) with \(p=r^2+s^2\), by removing any monomial power and inverting \(x^2\). Its factors represent \([r\pm is]P=O\). The replay independently verifies each selected factor in the reversed \(p\)-division polynomial. It also checks \(\operatorname{Norm}(\pi)=p\), Eisenstein at \(\pi\), and the discriminant support at the dyadic prime and \(\pi\). For example,
\[
 f_{29}(T)=T^7+(1-70i)T^6+(65+148i)T^5+(-183+398i)T^4
 +(459-520i)T^3+(-325+246i)T^2+(-13-76i)T-5+2i .
\]
[All five polynomials](part7-gaussian.csv) · [Exact polynomial checks](part7_gaussian.py)

**Twists and local checks.** At a board write \(d=u/v\) in lowest terms. Clearing the two factors by \(v^{2e}\) preserves their square classes. The resultants in §1 force their valuations to be even outside the dyadic prime and \(\pi\), including at \(\bar\pi\). At 2, \(d\in8\mathbf Z_2\) and the two factors are units with residues \(\pi,1\bmod8\). The possible global classes before the checks are \(i^\epsilon\pi^k\), for \(\epsilon,k\in\{0,1\}\). Enumerate Gaussian squares modulo 8 after division by each candidate. At the inert place 3 use \(d\in3\mathbf Z_3\) and check that the norm of the resulting unit with residue \(\pi\) or \(1\), divided by the candidate, is a square modulo 3. The joint tests force \((\epsilon,k)=(0,1)\) for \(f_p\) and \((0,0)\) for \(f_p^*\) in all five rows. In particular the odd valuation for \(f_p\), which is monic Eisenstein, can only occur when \(p\mid u\). This rules out the pole chart at \(p\) and every finite nonzero residue there. On \(p\mid u\) the direct valuation is one and the reciprocal is a unit. [Local square-class replay](part7-gaussian.csv)

The exact blocking curves over \(\mathbf Q(i)\), up to conjugation, are
\[
 C_p:\ W^2=f_p(T)/\pi,\qquad C_p^*:\ W^2=f_p^*(T),\qquad T=d^2 .
\]
On each curve \((T,W)=(0,\pm1)\) is rational. The binomial square root of the right side converges near \(d=0\) in each completion on taking \(d\) sufficiently small. The two generator values \(1\pm d\) can be kept square on the same disc. At \(p\) the disc lies in the chart \(p\mid u\). The simultaneous local board charts already exist by the endpoint boundary proof. Thus the local tests determine the twists and narrow the parameter charts, leaving strict local solutions. The table gives the genus \(g=\lfloor(e-1)/2\rfloor\) in \(T\); keeping the square-parameter condition in the equation gives genus \(e-1\) on the \(d\)-line. [Local board arcs](PART2.md#4-boundaries-and-what-the-global-tests-still-need)

## 3. Jacobian rank bounds

Let \(K=\mathbf Q(i)\) and \(L=K[T]/(f_p)\). The reciprocal has the same root field. Both twists have good reduction outside \(S=\{1+i,\pi\}\): their branch models are squarefree there and their leading coefficients are units. Write \(s_L\) for the number of primes of \(L\) above \(S\) and \(c_L\) for the 2-rank of the \(S\)-ideal class group. Then
\[
 b_L=\dim_{\mathbf F_2}L(S,2)=e+s_L+c_L,
\]
by the \(S\)-unit sequence, since \(L\) has \(e\) complex places. Here \(L(S,2)\) consists of square classes with even valuations outside \(S\). The ray quotient is \(\mathbf F_p^\times/\mu_4\). The number of primes above 2 is \(e/\operatorname{ord}([1+i])\) in that quotient, and there is one prime above \(\pi\). For odd \(e\), \(J[2]\) is the augmentation kernel on the permutation module of the branch points. The rank is at most \(b_L-3\) by the norm-kernel bound on unramified classes. The norm is surjective onto \(K(S,2)\) because the norm of a class pulled back from \(K\) is its \(e\)-th power. The three generators over \(K\) are the unit \(i\) and the two prime elements.

For \(e=10\) put \(A=\ker(\mathbf F_2^e\to\mathbf F_2)\), so \(J[2]=A/\langle(1,\ldots,1)\rangle\). Use cohomology unramified outside \(S\), since the Jacobian has good reduction away from \(S\) and all places over 2 are in \(S\). The augmentation sequence bounds \(\dim H^1(A)\) by one plus the dimension of the norm kernel, via Shapiro's lemma. The sequence for \(J[2]\) adds at most one dimension from \(H^2(K,S,\mu_2)\). This group injects into the étale \(H^2\) of the \(S\)-integers, where the Kummer sequence identifies it with the 2-torsion in the Brauer group as the \(S\)-class group of \(K\) vanishes. The two local invariants at \(S\) have sum zero. At \(p=41\) the certified class number is one, so generators for any prime of \(L\) above either place give independent norm valuations, with odd residue degrees 5 over \(1+i\) and 1 over \(\pi\). This gives rank at most \(b_L\). These bounds apply to both twists because both have the same branch-module calculation.

| Centre root \(p\) | Genus | \(s_L\) | Unconditional rank upper bound | Class number evidence |
| ---: | ---: | ---: | ---: | --- |
| 29 | 3 | 2 | 6 | PARI-certified class number one |
| 37 | 4 | 2 | 8 | PARI-certified class number one |
| 41 | 4 | 3 | 13 | PARI-certified class number one |
| 61 | 7 | 2 | 346375 | PARI gives one under GRH, giving the conditional rank bound 14 |
| 53 | 6 | 2 | 12 | PARI-certified class number one |

For \(p=61\) the class-number certification exceeded the bounded run. The unconditional bound uses the following general class-group estimate. The ray field has absolute discriminant \(4^e p^{e-1}\) by the conductor-discriminant formula. Minkowski's bound gives generators of the \(S\)-class group among prime ideals of norm at most
\[
 (8/\pi_{\rm real})^e\frac{(2e)!}{(2e)^{2e}}p^{(e-1)/2},
\]
where \(\pi_{\rm real}=3.14159\ldots\). The script counts such primes outside \(S\) using Gaussian prime generators and their residue orders in \(\mathbf F_p^\times/\mu_4\). It uses an integer upper limit for each field. A rank bound below \(2g\) would be a starting point for Chabauty with the parameter restricted to \(\mathbf Q\), followed by an explicit annihilator and control of the zeros. At \(p=29\) one independent local condition cutting the first Kummer bound would put it below \(2g=6\). A local 2-descent on degree-seven units is the smallest of the unresolved endpoint rank calculations. [Class-number replay](part7-class.out) · [Unconditional fallback](part7-rank-bounds.out)

## Replay

Run here with Python, PARI/GP, `cypari2` and `python-flint`. The sample checker is a second construction of each tested column with a separate degree check.

```sh
python3 -B part7_shifted.py > part7-shifted.csv
python3 -B part7_shifted.py --middle-adjacent > part7-middle-adjacent.csv
python3 -B part7_crosscheck.py > part7-crosscheck.out
python3 -B part7_gaussian.py > part7-gaussian.csv
python3 -B part7_rank_bounds.py > part7-rank-bounds.out
gp -fq < part7_class.gp
python3 -B part7_class.py 53
python3 -B part7_class.py --estimate 61
```
