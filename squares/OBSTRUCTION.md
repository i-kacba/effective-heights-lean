# The remaining \((2,3)\) sector

The first unresolved profiles are **\((2,3,5)\) and \((2,5,3)\)**. An **unrefereed all-height proof** excludes \((0,5,1)\) by Chabauty on its rational genus-five quotient. Three-column descent and two individual all-height exclusions leave **31 two-support profiles through norm 74** and **231 placed pairs through norm 500** on the current lists. The two-support descents leave all **14,560 full-support survivors through norm 74** for separate treatment. The bounded lists do not control the tail. [Norm-five proof](profile-curves/PART2.md) · [Norm-74 data](profiles/two-support-74.csv) · [Norm-500 data](profiles/two-support-500.csv)

## Refereed starting point

- Each axis has marked rank at least two, and at least one has rank three. If the other has rank two, its primitive word has norm \(5\le\|c\|_\infty<0.652\log e+0.226\) for primitive central root \(e\). The opposite depth satisfies \(K_S>0.23\log e\), and the opposite least Gram eigenvalue exceeds \((\log e)/200\). The sector count up to \(e\le H\) is \(O_\eta(H^\eta)\) for every \(\eta>0\). [Two-axis theorem](THEOREM.md) · [Second referee pass](../reviews/squares-theorem-second/REVIEW.md) · [Rank and word bound](../reviews/squares-sector23/REVIEW-PART2.md) · [Count](../reviews/squares-sector23/REVIEW.md)
- Each odd division cover has local points in the strict chart everywhere. Its smooth projective models have irregularity zero, which rules out maps to a curve of positive genus. [Cover review](../reviews/squares-covers/REVIEW.md)
- The Pell profiles \((0,n,1)\), \(k^2-2n^2=-1,\ n>1\), have open local arcs of distinct square entries at every completion, separately. Their rational step-zero boundary has rows \((k^2,n^2,1)\) after scaling. The exact opposite local rank uses an **unrefereed** proof. The first Pell index \(n=5\) illustrates that these arcs can coexist with an all-height exclusion over \(\mathbb Q\). [Pell review](../reviews/squares-profile-curves/REVIEW.md#4-claim-iv-the-pell-family) · [Local ranks](profiles/REPORT.md#5-exact-local-mixed-rank-families-for-the-residual-words)

## Remaining profiles and curves

The independently checked sieve uses coprime magnitude triples \((a,b,c)\), \(0\le a\le c\), and norm \(\max(a,b,c)\). It leaves 14,663 profiles through norm 74 before the unit descent, with 103 two-support and 14,560 full-support. For full support, set \(X_i=(1+i s)/d\), where \(d=D/m,\ s=S/m,\ m=e^2\), and \(u_i=x([|c_i|]P_i)\) on the normalized elliptic curve with \(x(P_i)=X_i\). Substitute into
\[
  \left(\sum_{i<j}u_i u_j+1\right)^2=4\left(\sum_i u_i\right)\prod_i u_i
\]
and lift to the nine cell roots. The two norm-five curves have plane degree 73, normalization genus 52, CM quotient genus 25 and 16 geometric root components of genus 853. The referee checked the genus arguments for consistency and independently reproduced the plane equations and the residue discs at 43. [Sieve and data](profiles/REPORT.md) · [Full-support equation and genera](profile-curves/REPORT.md) · [Referee scope](../reviews/squares-profile-curves/REVIEW.md#3-claim-iii-the-triangles-235-and-253)

For two supports, equation (12) gives the missing three roots over a rational generator parameter. The **independently checked** three-column test leaves 33 of 103 through norm 74. At norm 500, 233 of 76,050 placed pairs pass through 5000, including eight without either square boundary expression. Both lists still contain \((0,5,1)\) and \((1,0,7)\). The latter is excluded in an **unrefereed** second descent onto a rank-zero elliptic curve, so subtracting these two reported exclusions gives the counts above. An exhaustive second descent on the survivors is in progress. [Root equations](sector23/PART2.md#7-explicit-residual-curves-for-all-two-support-profiles) · [Norm-74 certificate](profiles/PART2.md) · [Norm-500 certificate and second descent](profiles/PART3.md)

## Reach of the current methods

| Method | Established scope |
|---|---|
| Scalar heights and signed Gram test | The **refereed** six-square family on fixed \(E_{4896}\) has genuine depths and unbounded word norm, and passes simultaneous local square tests at any prescribed finite set of primes. The exact sign test rejects its large indices. **Unrefereed** Sector Part 3 identifies the compatible exact sign test on a profile curve with square completion. A numerical kernel off that curve remains open. [Part 2 review](../reviews/squares-sector23/REVIEW-PART2.md) · [Signed system](sector23/PART3.md) |
| Coupling digits and depths | **Refereed with corrections.** Theorems A and B give denominator divisibility and height bounds for the aligned differences. A \(59\)-adic example refutes the original local valuation range. The size models tested exclude no profile. No impossibility theorem for depth arguments follows. [Depth review](../reviews/squares-depth/REVIEW.md) |
| Local solubility | The **refereed** extra triadic digit excludes \((1,4,5)\) and removes 177 entries of the earlier table. Pell arcs rule out exclusion solely by failure of local solubility. [Triadic review](../reviews/squares-profile-curves/REVIEW.md#1-claim-i-145-and-the-177) · [Pell review](../reviews/squares-profile-curves/REVIEW.md#4-claim-iv-the-pell-family) |
| Three-column quadratic descent | **Unrefereed.** Excludes \((0,q,1)\) for \(q\equiv\pm3,\pm7,\pm9,\pm11\bmod28\), at every height. Pell profiles lift to the first descent at every place. The second descent for \((1,0,7)\) shows that a square boundary does not settle global solubility. [Unit descent](sector23/PART3.md) · [Second descent](profiles/PART3.md#4-a-second-descent-excludes-107) |
| Fixed curves and quotients | **Unrefereed.** On the genus-five quotient for \((0,5,1)\), the two relevant 3-adic discs have just the two rational boundary points. The \((0,q,1)\) root components have genus \(24q^2-31\), and their smallest positive-genus automorphism quotient has genus \((q^2-5)/4\). Maps to a fixed positive-genus target with growing degree remain possible. [Chabauty](profile-curves/PART2.md) · [Tail geometry](tail/REPORT.md) |
| Classical orbifold bases | **Unrefereed.** Compact one-axis division covers are simply connected, ruling out classical hyperbolic orbifold fibrations and projective étale covers of positive irregularity. The natural pencils have negative orbifold canonical degree also with minimum multiplicities. Arbitrary minimum-multiplicity pencils remain open. [Fibrations](fibrations/REPORT.md) |
| Step classes and lattice searches | The radius-512 half-coordinate search (marked radius 1,024) excludes that box for 53 rank-two classes through 1,000. The **unrefereed** step-class corollary gives squarefree parts at least 1254 on a rank-three axis and 34 on the other. The lattice tails remain. [Search](classes/REPORT.md) · [Class bounds](classes/PART2.md) |

## Work in progress

- A conditional word cap under the uniform common-divisor hypothesis \(G(\kappa)\), \(\kappa<0.9959\). The required common-divisor estimate is open.
- Further second descents on first-descent survivors, including the Pell law and a second descent at \(q=29\).
- A descent for full-support relations and rational-point work on the two norm-five triangles.
