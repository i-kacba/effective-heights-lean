# Removing the packet classification from the small-class bound

**Theorem (exact computation with the inputs below).** Let \(Z\) be the largest root in a primitive positive integral \(3\times3\) semi-magic square of nine distinct cubes. Suppose its common Heron invariant is \(D=ds^6\) with \(s>0\), \(d\) signed sixth-power-free, and \(0<|d|\le3000\). Then \(Z>\exp((64-\log(36)/6)/2)>5\cdot10^{13}\). The nine marks on \(E_d:y^2=x^3+16d\) have no such square with all nine canonical heights at most 64 in the normalization \(\widehat h\sim h(x)/2\). The earlier attack's scalene-packet classification and the rank-one diagonal and transversal Gram intervals are unnecessary for this finite bound. [Refereed height comparison](../../reviews/parity/REVIEW-PART3.md#5-the-headline) · [Refereed class search](../../reviews/parity/REVIEW-PART4.md)

The proof in this part uses the referee-checked finite class searches and rank-zero torsion argument of [Part IV](PART4.md), the certified height comparison, and the uniform nontorsion height floor \(37/500\) (Prior, refereed there, finite verification replayed here) for saturation. [Part VI](PART6.md) replaces the uniform floor with per-class enumerations. The finite rational packet test for the rank-one classes is the one independently checked in Part IV. The derivative, generator and bounded-cover computations below are certificates computed here. They use no assumption on \(\Sha\). [Height floor replay](../../reviews/rarity/REVIEW.md#4-shared-height-inputs) · [Finite-list search review](../../reviews/wildcard/REVIEW.md)

## 1. The ranks of the 79 curves

The original [1,968-row table](cube-class-table.csv) recorded five rows with only a certified upper bound of one, at \(d=-390,-466,-782,-817,-998\). They also occur in the [5,900-row table](cube-class-table-3000.csv), whose 79 such rows describe 79 distinct curves. In these rows the raw PARI descent lower bound of 1 in the absence of a point uses conjectural evenness of \(\dim\Sha[2]\). The flags preserve that historical status. The rank certificates in this part resolve all 79 rows. The former exclusion covered rank zero by torsion and rank one by the Prior classification. [Table notes](README.md) · [Part IV referee, §4](../../reviews/parity/REVIEW-PART4.md#4-the-79-rows-that-still-use-the-prior-classification) · [PARI's ellrank documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank)

**Written certificate and exact computation.** Write \(N\) for the conductor, \(\alpha=2\pi/\sqrt N\), and \(a_n\) for the Dirichlet coefficients. PARI's exact local root-number algorithm and the explicit formula from Part I both give \(w=-1\) for all 79 rows. Split the Mellin integral for \(\Lambda(s)=\alpha^{-s}\Gamma(s)L(E,s)\) at 1 in the rescaled variable. The functional equation with sign \(-1\) gives
\[
\Lambda(s)=\int_1^\infty f(iu/\sqrt N)\left(u^{s-1}-u^{1-s}\right)\,du.
\]
At \(s=1\), \(L(E,1)=0\), so \(L'(E,1)=\alpha\Lambda'(1)\). Differentiating and integrating each exponential against \(\log u\) gives
\[
L'(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\operatorname E_1(\alpha n),
\qquad \operatorname E_1(x)=\int_x^\infty \frac{e^{-t}}{t}\,dt .
\]
Since \(\lvert a_n\rvert\le\tau(n)\sqrt n\le2n\) and \(\operatorname E_1(x)\le e^{-x}/x\), the absolute tail after \(M\) terms is bounded by
\[
\frac{4e^{-\alpha(M+1)}}{\alpha(M+1)(1-e^{-\alpha})}.
\]
The driver obtains exact \(a_n\) from PARI and uses Arb at 96 bits to enclose each exponential integral and the tail. It takes \(M=2(\lfloor\sqrt N\rfloor+1)\), at most 124,126, and rounds the resulting endpoints outwards in units of \(10^{-9}\). Every lower endpoint is positive, the smallest being \(20.023403041\) at \(d=-2793\). Consequently all 79 curves have analytic rank exactly one. For 78 of them an exact nontorsion point gives the arithmetic lower bound directly. [Arb exponential integral](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb.expint) · [Derivative certificates](cube-part5-derivatives.jsonl)

For \(d=2887\), the rank proof combines modularity and Gross–Zagier with a nonvanishing quadratic twist. The nonvanishing theorem of Bump–Friedberg–Hoffstein supplies an imaginary quadratic \(K\) in which every prime dividing the conductor splits, with \(L(E^K,1)\ne0\). Then \(L'(E/K,1)=L'(E,1)L(E^K,1)\ne0\), so Gross–Zagier gives a nontorsion Heegner trace. Complex conjugation acts on it modulo torsion by \(-w(E)=+1\), so tracing to \(\mathbf Q\) gives a nontorsion rational point. Descent gives rank at most one. Kolyvagin supplies the additional finiteness of \(\Sha\). The bounded-cover exclusion in §3 only uses the descent upper bound. [Bump–Friedberg–Hoffstein, *Nonvanishing theorems for L-functions of modular forms and their derivatives*, Invent. Math. 102 (1990), 543–618](https://doi.org/10.1007/BF01233440) · [Murty–Murty, *Mean values of derivatives of modular L-series*, Ann. Math. 133 (1991), 447–475](https://doi.org/10.2307/2944316) · [Gross–Zagier, *Heegner points and derivatives of L-series*, Invent. Math. 84 (1986), 225–320](https://doi.org/10.1007/BF01388809)

An explicit choice is \(K=\mathbf Q(\sqrt{-23})\). The bad primes \(2,3,2887\) split, the twist has conductor \(1{,}904{,}728{,}090{,}032\) and root number \(+1\), and the Part III central-value certificate with 4,000,000 terms verifies its nonvanishing. [Replay in Part VI](PART6.md#reproduction)

## 2. Finding and certifying generators

On the hard test \(d=-998\), the analytic BSD regulator estimate was \(59.87\) in PARI's full-abscissa convention, assuming \(\lvert\Sha\rvert=1\). With 160 decimal working digits, PARI's \(\texttt{ellheegner}\) timed out after 150 seconds and peaked at 67,004 KiB of child RSS. Its exact 2-cover search found a point with parameter of height 938,151 in 0.83 seconds and peaked at 16,052 KiB. RSS was measured using the operating system's child resource counters because GNU time was unavailable. The BSD regulator estimate was used only as a guide to search cost.

The driver uses \(\texttt{ell2cover}\) and \(\texttt{hyperellratpoints}\) on \(E:y^2=x^3+k\) and, when needed, on its degree-three isogenous curve \(E':y^2=x^3-27k\). For \(a=-27k\), a point \((x,y)\) on \(E'\) maps back to \(E\) as \(((x^3+4a)/(9x^2),\,y(x^3-8a)/(27x^3))\). Each resulting point is checked on \(E\) with rational arithmetic. The first pass, up to 2,000,000 in the cover parameter, produced 77 points, 50 directly and 27 using the isogenous model. All five classes shared by the two historical tables were solved on this pass. The original-model retry at bound 10,000,000 found the point for \(d=2739\) after 258 seconds. [PARI's 2-cover algorithm](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ell2cover)

The only class without a generator is \(d=2887\). Its exact rank is one by §1. The BSD estimate assuming trivial \(\Sha\) predicts generator height about 35.56 in our normalization, or 106.69 on the isogenous model. The two searches at bound 2,000,000 completed without a point. At bound 10,000,000, the original, reciprocal, and shifted reciprocal parameters timed out at 360, 240 and 150 seconds respectively. The historical table retains its \(\texttt{certified\_at\_most\_one}\) and Prior classification flags. The stronger finite exclusion below suffices for the uniform theorem.

For each point \(P\), the exact height enclosure uses the same fixed invariant \(t=x^3/k\) and four homogeneous duplications as Part IV. If its upper endpoint is \(g_+\), the index of \(\langle P\rangle\) in the free rank-one group is at most \(\lfloor\sqrt{g_+/(37/500)}\rfloor\). Calling \(\texttt{ellsaturation}\) with one more than this integer removes any possible prime divisor of that index. The resulting exact generators, height intervals, saturation bounds and packet counts are in the [generator certificates](cube-part5-generators.jsonl). The largest index bound before saturation is 28. The finite search examines all \(\lvert n\rvert\le74\) and the trivial torsion group, using the checked modular prefilter and exact packet equation. It finds zero positive scalene packets. For lower height endpoint \(g_-\) of a saturated generator, the cutoff is \(\lceil75^2g_-\rceil-1\), with a minimum of 132,725 at \(d=-1497\). All-height exclusion from the same search uses the earlier attack's diagonal and transversal Gram intervals and the floor \(37/500\) at the evidence levels stated in Part IV. [Part IV saturation and packet review](../../reviews/parity/REVIEW-PART4.md#3-the-new-rank-one-argument) · [PARI's saturation documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellsaturation)

## 3. A finite cover certificate for the two hardest classes

**Written proof with exact checks.** The curves for \(d=2739,2887\) have trivial torsion. Three distinct abscissae in the positive aligned packet require three distinct positive absolute multiples of a generator. If every marked height is at most 64, at least one of the absolute multiples is \(\ge3\), so \(\widehat h(G)\le64/9\). The generator is outside \(2E(\mathbf Q)\) and must lift to the unique nonzero quadratic Kummer coset. The driver certifies the actual cubic BNF in the descent state and obtains one cover from that state. Its affine equation is \(b^2=R(u)\), with no rational point above infinity, and the abscissa map is \(x=N(u)/R(u)\).

For \(H\) the multiplicative rational height, the refereed fixed-model comparison gives \(H(x(G))\le(72|k|)^{1/3}\exp(128/9)\). Clear common denominators in \(N,R\) and homogenize them to degree four. In each of the charts \(u=a/v\) and \(1/u=v/a\), a verified rational Bézout identity of degree at most three in the multipliers homogenizes to \(U N+V R=Cv^7\) or \(U' N+V' R=Ca^7\), after choosing a common integral clearing denominator \(C\). At primitive \((a,v)\), \(\gcd(N(a,v),R(a,v))\) therefore divides \(C\). Let \(B\) be the larger coefficient \(\ell_1\) norm of the two pairs of integral multipliers. Applying the identity from the chart whose monomial has magnitude \(C H(u)^7\) gives \(H(u)^4\le B H(x(G))\).

The resulting inclusive bounds on \(H(u)\) are 18,602 for \(d=2739\) and 19,142 for \(d=2887\). The exact quartic search finds zero points under either bound. Thus these two classes satisfy the height-64 exclusion by a finite computation on their 2-covers. The full Mordell–Weil search for \(d=2739\) supplies the larger cutoff of 190,376. Part VI gives an all-height exclusion for \(d=2887\) from this cover bound and the earlier Gram intervals. [Fixed-model height estimate](PART3.md#basis-lattice-and-packet-search) · [Exact bounded-cover certificates](cube-part5-finite.jsonl) · [All-height argument](PART6.md#class-2887)

## Reproduction

Use PARI/GP 2.17.4 and Python 3 with python-flint 0.9.0. Run from the repository root.

    nice -n 19 python3 -B exotic/parity/cube_part5.py derivative \
      --table exotic/parity/cube-class-table-3000.csv
    nice -n 19 python3 -B exotic/parity/cube_part5.py covers \
      --table exotic/parity/cube-class-table-3000.csv
    nice -n 19 python3 -B exotic/parity/cube_part5.py covers \
      --table exotic/parity/cube-class-table-3000.csv --classes 2739 2887 \
      --model original --bound 10000000 --timeout 360
    nice -n 19 python3 -B exotic/parity/cube_part5.py finite \
      --table exotic/parity/cube-class-table-3000.csv --classes 2739 2887

Use \(\texttt{--gp}\) to select the PARI executable and \(\texttt{--classes}\) to partition either full run by signed class. For the other two discovery attempts on \(2887\), use \(\texttt{--parameter reciprocal --timeout 240}\) and \(\texttt{--parameter shifted\_reciprocal --timeout 150}\) on the original-model retry command. The optional native helper is the same one as in Part IV. [Driver](cube_part5.py)
