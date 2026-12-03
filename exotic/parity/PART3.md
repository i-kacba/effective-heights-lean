# Certified finite height bounds for small Heron classes

## Statement

Let \(d\) be a signed sixth-power-free Heron class with \(0<|d|\le1000\). Consider a positive integral semi-magic square of nine distinct cubes, with invariant \(D=ds^6\), \(s>0\), and its nine marks on \(E_d:y^2=x^3+16d\). Normalize the absolute canonical height by \(\widehat h\sim h(x)/2\). For each row labelled **bounded** or **bounded_Part2_refereed** in the [class table](cube-class-table.csv), the exact finite certificate gives no square with all nine marked heights at most \(h_0(d)\). Hence its largest primitive cube root \(Z\) must satisfy \(Z>10^{N(d)}\), where \(N(d)\) is the recorded integer. The rank-zero rows **excluded_rank_zero_torsion** are excluded at every height by the torsion and scalene packet argument below. Only the low-rank rows **excluded_by_rank_floor_Prior** use the earlier attack's scalene-packet rank floor (Prior, independently refereed within that attack). The bounded certificates use the referee-checked finite-list search and height comparison, independently of prior class-by-class exclusions. [Rank floor and its scope](../../reviews/prior-cubes/REVIEW.md#7-correctness-and-review-findings) · [Finite-list search](../../reviews/wildcard/REVIEW.md#2-search-on-a-fixed-twist) · [Independent replay and checks of this table](../../reviews/parity/REVIEW-PART3.md)

## Rank and torsion

**Exact computation.** The rank driver uses PARI/GP 2.17.4. It uses ellrankinit on each curve and calls bnfcertify with full certification on the actual cubic BNF inside that descent state. When the polynomial splits as a linear and a quadratic factor, the linear field is rational and the quadratic state is certified with bnfinit and bnfcertify. Then ellrank on the same state supplies lower and upper ranks and the independent rational points. Elltors computes the rational torsion and its generators. The staged driver retains both bounds if they differ. It checks every output class against a separate sixth-power-free enumeration. [Rank driver](cube_class_ranks.gp) · [Certified descent inputs and generators](cube-class-ranks.jsonl) · [PARI's ellrank documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank)

**Exact central-value certificate.** If the 2-descent only gives \(0\le r\le2\) and \(w=+1\), the driver can certify analytic rank zero without a numerical order-of-vanishing test. By modularity, split the weight-two Mellin integral at \(1/\sqrt{N_E}\) and use the functional equation to obtain
\[
\frac{L(E,1)}2=\sum_{m\ge1} \frac{a_m}{m} q^m,\qquad
q=\exp(-2\pi/\sqrt{N_E}).
\]
The numerator \(a_m\) is computed by PARI's ellan. The Hasse bound at good primes, the local Euler factors at bad primes and multiplicativity give \(|a_m|\le\tau(m)\sqrt m\le2m\). The error past \(M=32768\) is at most \(2q^{M+1}/(1-q)\) for the displayed half-value. Machin's formula with alternating rational arctangent series, an integer square root of the scaled conductor, and alternating exponential series give outward rational endpoints for \(q\). The truncated sums use outward integer arithmetic at scale \(2^{96}\). A resulting interval strictly disjoint from zero proves rank zero by Coates–Wiles, since these curves have complex multiplication. Modularity and Gross–Zagier–Kolyvagin also give the implication. [Coates–Wiles, *On the conjecture of Birch and Swinnerton-Dyer*](https://doi.org/10.1007/BF01402975) · [Coefficient generation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellan) · [Exact central-value implementation](cube_class_search.py)

## Basis, lattice and packet search

**Written proof with exact checks.** PARI saturates the independent points below 53. Let \(G\) be the canonical Gram matrix of this subgroup, \(r\) its rank, \(\mu\) a lower bound for the minimum positive height on the full lattice, and \(I\) its index. The geometry-of-numbers estimate
\[
I^2\le\frac{\gamma_r^r\det G}{\mu^r}
\]
follows by applying the Hermite inequality to the full lattice of determinant \(\det G/I^2\). We start with the prior uniform floor \(0.074\), independently replayed in this attack. We certify a sharper class-specific \(\mu\) by enumerating the abscissae of all possible points below height \(1/2\). Indeed, \(t=x^3/(16d)\) satisfies \(h(t)/6-\widehat h\le\log(72)/6<0.72\) for either sign of \(d\), by base change to the fixed CM curve. A rational point on the integral equation has \(x=a/b^2\), with \(b>0\) and \(\gcd(a,b)=1\). If \(t\) has numerator and denominator bounded by \(M\), then \(b^6\le M,\ |a|^3\le16|d|M\), since the common cancellation divides \(16|d|\). Test \(a^3+16db^6\) for squareness, omit the known torsion abscissae and bound each remaining height after exact duplication. We combine the resulting minimum with the independent uniform floor. If needed, a cutoff of \(4/5\) sharpens this step. [Height comparison](../../general/gram-formula/REPORT.md#2-small-universal-constants-for-the-special-fixed-equations) · [Independent uniform-floor replay](../../reviews/rarity/REVIEW.md#6-extra-independent-checks) · [Hermite constants](../../general/theorem/INSTANCES.md#2-semi-magic-squares-of-cubes)

The diagonal entries of \(G\) come from height intervals for the generators, and the off-diagonal entries from the height difference of their sums and differences. Bit lengths, rational bounds on \(\log 2\), and the post-duplication tail bound give the intervals. With the off-diagonal midpoint as central value, subtract the interval radius from both corresponding diagonals for a lower form, and add it for an upper form. Exact LDL decompositions give positivity and bound \(\det G\) by the upper determinant. The resulting integer upper bound for \(I\) proves \(I=1\) if it is below 53. The driver has a higher-saturation path for a larger finite bound. The lower LDL form enumerates a superset of every required height ball by recursively solving the coefficient intervals with integer square roots. The selected \(h_0\) is the largest affordable entry in the stated discrete menu, subject to the budget and starting-scale rule in the driver. The full run used a soft cap of 1,800 lattice points including torsion translates. Including the rational torsion translates covers the whole group.

On the good reduction primes from the rank driver, \(s^2=16d\), and the packet identity implies the product of \((y+s)/(y-s)\) is 1, exactly as in [Part II](PART2.md). The screen rejects a prime if any eligible reduction is infinite or any transformed value is undefined. It uses buckets for congruent ordinates and keeps all points of any candidate modular packet. The column packet_survivors counts these retained points. If all supplied primes fail, the whole exact list goes to the finite-list search. The elliptic identity and torsion points of nonpositive abscissa may be dropped, since physical marks have positive abscissa. Finally, the referee-checked grid search receives the resulting exact rational points and tests positive, distinct grids. No claim of exclusion rests on a numerical height cutoff or solely on a reduction heuristic. [Driver and certificate](cube_class_search.py)

For comparison with the root size, the raw \(t\) numerator and denominator are bounded by \(4Z^{12}\) and \(3Z^{12}\), respectively. Thus every mark has \(\widehat h\le2\log Z+\log(36)/6\), with the same bound for either sign of \(D\). The column \(N(d)\) is the floor of \((h_0(d)-0.6)/(2\cdot2.30259)\), using rational upper bounds on \(\log(36)/6\) and \(\log 10\). Empty height and root bounds mark the all-height exclusions, by torsion at rank zero and by the Prior classification in the low-rank rows if the rank is one. [Derivation of the root-size comparison](PART2.md#3-complete-height-balls-on-classes-68-181-and-199)

## Results

**Exact full run.** There are 1,968 signed classes in the range. All descent number fields certified. There were six intervals \([0,2]\) with \(w=+1\), in classes \(-285,-505,-690,-789,-873,-938\). In each of these the central-value interval was disjoint from zero and establishes rank zero. Five descent rows have unconditional rank at most one: \(-390,-466,-782,-817,-998\). Their raw PARI lower bound of 1 assumes evenness of \(\dim\Sha[2]\) because the descent supplies no point. The appended `rank_status` flag records this distinction and uses the Part IV rational witnesses for the other rank-one rows. Rank zero is excluded by torsion and rank one by the Prior classification. The 269 new height searches and three reused independently refereed searches have zero survivors.

| Ambient rank | Classes | Certified consequence |
|---:|---:|---|
| 0 | 733 | Excluded by the elementary torsion argument |
| 1 | 958 | Excluded by the Prior rank floor |
| At most 1 | 5 | Rank zero excluded by torsion. Rank one excluded by the Prior classification |
| 2 | 251 | Bounded exclusion, including the three Part II bounds |
| 3 | 21 | Bounded exclusion |

For the newly searched rank-two curves, \(h_0\) ran from 96 to 2,048 and the median ellipse had 1,524 points. For rank three these figures were 32–128 and 1,265. The largest height-based index upper bounds before using prime saturation were 13 and 20, respectively, so saturation below 53 sufficed throughout. The median wall seconds per class were 0.392 (rank two) and 0.257 (rank three), counting the descent and search. The sum of recorded per-class times, omitting the reused rows, was about 126 seconds. Classes 229 and 257 attain the smallest threshold \(h_0=32\).

On a rank-zero curve every mark would be torsion. A positive packet mark has \(x>0\) and \(y\ne0\), since ordinate zero would be a rational counterexample to Fermat at exponent three. The certified torsion lists allow positive abscissae with nonzero ordinates only in classes \(4\) and \(-27\), with a single such abscissa in each. Equivalently, every rank-zero torsion list already has fewer than three distinct positive abscissae. Sorting both sets of offsets in the additive layout gives an aligned transversal with distinct positive coefficients, hence three distinct positive abscissae. This contradiction proves the rank-zero exclusion directly. In the rank-one classes the torsion lists and the same ordinate test make every mark nontorsion, so the precise Prior scalene-packet classification applies to the aligned transversal. [Referee's low-rank check](../../reviews/parity/REVIEW-PART3.md#3-the-1696-classes-of-rank--1) · [Aligned transversal proof](PART4.md#1-direct-low-rank-tests)

**Checks.** An independent brute-force coefficient box from the diagonal cofactors of the inverse form agreed with the recursive ellipse count on five test classes, including negative rank-three class \(-107\) and a curve with rational 3-torsion (361). The same small searches agreed with and without the modular prefilter. The repaired starting-grid discriminants, dyadic and triadic packet residues, and the two root signs for classes 1 and 289 were replayed. The corrected repeated grid has \(D(z_0)=0\) and derivative \(-4p^9\) at the tested primes \(2,3,5,7,11,101\). The real examples give \(D=-3,6000\). [Referee's layout replay](../../reviews/parity/layout_check.py)

### Calibration to 300

The calibration used a 1,400-point soft cap and two workers. There were 592 classes. The exact PARI rank counts were 235 of rank zero, 292 of rank one, 60 of rank two and four of rank three. The \(d=-285\) row initially had descent interval \([0,2]\). The stage recorded 64 bounded rows and no grid. It preceded the rigorous central-value fallback.

| Ambient rank | Classes with height bounds | \(h_0\) range | Median ellipse size | Median wall seconds per class | Maximum wall seconds per class |
|---:|---:|---:|---:|---:|---:|
| 2 | 60 | 128–1,536 | 1,169 | 0.276 | 0.399 |
| 3 | 4 | 32–64 | 1,125 | 0.249 | 0.384 |

The work is quadratic in the finite list size at the modular sieve stage. Before applying the point budget, lattice size at rank \(r\) grows on the order of \(h_0^{r/2}\) in a fixed class, explaining the lower height range in rank three. The wall figures sum rank work and exact search per row and are machine-dependent. The full range was started after this calibration.

### Lower end of the counted exception

The refereed cube specialization result counts dependent marked boards outside the explicit proper union (C3) in the sector \(\log|d|<\delta\log Z\). The table applies on the entire physical locus, hence to the part of that counted exception with \(0<|d|\le1000\). Using the Prior rank floor when the low-rank rows have rank one, any board in that slice has \(Z>6{,}500{,}000\), since \(2\log(6.5\cdot10^6)+0.6<32\). The row-specific integer powers give stricter exclusions in most classes. Also, using the same four-mark inverse and packing argument as (C2) with the actual rank \(r_d\), each surviving candidate class contributes at most \(t_d^4(1+2\sqrt{(2\log Z+0.6)/0.074})^{4r_d}\) ordered primitive boards, where \(t_d\) is its torsion order. Summing only rows whose root threshold has been crossed gives an explicit \(O((1+\log Z)^6)\) bound for this finite slice, since \(r_d\le3\). The finite search leaves larger-height boards in these classes and boards in larger classes. [Refereed cube instance of the general theorem](../../general/theorem/INSTANCES.md#2-cube-grids)

### Reproduction

Run from the repository root with PARI/GP 2.17.4 and Python 3.

    nice -n 19 python3 -B exotic/parity/cube_class_search.py --hi 300 --workers 2
    nice -n 19 python3 -B exotic/parity/cube_class_search.py --hi 1000 --target 1800 --reuse-part2

Use the --gp option to select the PARI executable. The --reuse-part2 option copies the three stronger referee-replayed height bounds and their replay wall times. Omitting it redoes those three at the uniform finite point budget. To replay the height certificates with the same descent inputs, pass --ranks exotic/parity/cube-class-ranks.jsonl. Omitting --ranks regenerates those inputs with PARI.
