# Per-class saturation and the small-class bound

**Theorem.** Every primitive positive integral \(3\times3\) semi-magic square of nine distinct cubes with signed sixth-power-free Heron class \(0<|d|\le3000\) has largest cube root
\[
Z>\exp\left((64-\log(36)/6)/2\right)>5\cdot10^{13}.
\]
The bound uses the refereed height comparison \(\max_i\widehat h(P_i)\le2\log Z+\log(36)/6\), with \(\widehat h\sim h(x)/2\). The rank and torsion certificates (including the central-value tests and Coates–Wiles at rank zero), finite height-ball and packet searches, and the height-64 cover test at \(d=2887\) are the independently refereed inputs. The saturation step now uses the per-class certificates below, Hermite's inequality and PARI's \(\texttt{ellsaturation}\). The finite bound is independent of the earlier attack's uniform height floor, Gram intervals and packet classification. For \(d=2887\), the finite bound requires only the descent upper bound on rank. [Part IV review](../../reviews/parity/REVIEW-PART4.md) · [Part V review](../../reviews/parity/REVIEW-PART5.md) · [Saturation certificates](cube-part6-saturation.csv)

## Height enumeration and saturation

For \(k=16d\) and \(t=x^3/k\), the fixed equation \(Y^2=X^3+1\) gives
\[
-\log(72)/6\le\widehat h-h(t)/6\le\log(9)/6.
\]
These are the fixed-model constants in Theorem 1 and (5) of the refereed duplication comparison. The map \(X=x/\sqrt[3]{k}\) applies over a finite extension and preserves the absolute heights used there. For \(\widehat h\le1/2\), the reduced numerator and denominator of \(t\) are bounded by \(M=2048\), since \(72e^3<2048\). Write \(x=a/b^2\) with \(b>0\) and \(\gcd(a,b)=1\), by the pole valuations of the integral Weierstrass equation. Cancellation in \(t=a^3/(kb^6)\) divides \(k\). Hence \(b^6\le M\) and \(|a|^3\le |k|M\). The enumerator visits every pair in this box, tests \(a^3+kb^6\) for an integer square and tests the reduced height of \(t\). After removing the certified torsion abscissae, the class floor is the minimum of \(1/2\) and the lower height endpoints of all remaining points, computed by exact duplication. [Fixed-equation height comparison](../../general/gram-formula/REPORT.md#2-small-universal-constants-for-the-special-fixed-equations)

The replay compares complete abscissa sets on 92 classes with a direct implementation. The second loop takes arbitrary reduced fractions \(x=u/v\), with \(v^3\le M\) and \(|u|^3\le|k|M\), and tests directly for a rational square \(x^3+k\). It includes every class whose floor falls below \(1/2\), and controls of both signs, with torsion and through rank four. Every comparison agreed. The only floors below \(37/500\) are the certified lower endpoints for \(d=432\) and \(d=5\), approximately 0.07055 and 0.07281; these are lower endpoints of height enclosures, not heights (the referee's computation gives minima 0.0751 and 0.0768, both above \(37/500\)). These still certify an upper index of one in both classes.

For each exact searched basis, the certified upper Gram determinant \(U\) and the class floor \(\mu\) give \(I\le\lfloor\sqrt{\gamma_r^r U/\mu^r}\rfloor\). The largest bounds for ranks one through four are \(11,17,24,17\). PARI saturation below one more than the applicable bound returned the same basis on all 3,741 classes, including both classes with the smaller lower endpoints. These are precisely the 2,857 rank-one generator classes and 884 height-ball classes in the reviewed searches. [Hermite index calculation](PART3.md#basis-lattice-and-packet-search) · [New exact checks](cube_part6.py)

## Class 2887

The extended search on the original 2-cover finished in 318 seconds at parameter-height bound \(10^7\) without a generator. The BSD estimate assuming trivial \(\Sha\) predicts a generator height of about 35.56. The Part V finite cover certificate was also checked by direct homogeneous square tests on every primitive numerator–denominator pair at the caps for \(d=2887\) and \(d=2739\). The two affine counts are zero, with no rational point above infinity.

**All heights, with the earlier Gram intervals.** The same cover certificate shows that any generator \(G\) in class 2887 has \(g=\widehat h(G)>64/9\), since \(G\) represents the nonzero class modulo \(2E(\mathbf Q)\). Torsion is trivial. The two transversal inequalities of Part IV give \(g(n_jn_k-n_i^2)\le1.9345\) and \(g(-2n_jn_k-n_i^2)\le5.026\) for every permutation. Both integer factors are therefore at most zero. If all signs agree, the product of the two larger absolute indices exceeds the square of the smallest, since the packet abscissae are distinct. With mixed signs write the indices as \(a,b,-c\), \(1\le a\le b\). The inequalities give \(ab\le c^2\) and \(2bc\le a^2\), which are incompatible. Thus class 2887 is excluded at every height using the earlier Gram intervals and the cover bound \(\widehat h(G)>64/9\). This deduction uses neither a generator search nor the earlier packet classification. [Transversal inequalities](PART4.md#1-direct-low-rank-tests) · [Direct cover check](direct_quartic_check.cpp)

## Reproduction

Run from the repository root with PARI/GP 2.17.4 and a C++ compiler supporting 128-bit integers.

    nice -n 19 python3 -B exotic/parity/cube_part6.py
    mkdir -p exotic/parity/replay
    nice -n 19 c++ -O3 -std=c++17 exotic/parity/direct_quartic_check.cpp -o exotic/parity/replay/direct-quartic
    nice -n 19 exotic/parity/replay/direct-quartic 18602 -36 100 36 0 3
    nice -n 19 exotic/parity/replay/direct-quartic 19142 -1 124 6 0 3
    PYTHONPATH=exotic/parity nice -n 19 python3 -B -c 'from cube_class_search import nonzero_central_value; print(nonzero_central_value(16*2887*(-23)**3,"gp",4_000_000))'

The original-model generator retry uses the Part V command with \(\texttt{--classes 2887 --bound 10000000 --timeout 720}\).
