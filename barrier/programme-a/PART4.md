# Programme A, part 4 — results at interruption

**Proved here, awaiting independent review.** Of 31 parallel role orbits on the six displayed packet branches, three have no rational physical board, 25 give qualitative finiteness, and three remain open. A single crossing pair also gives qualitative finiteness. For fixed saturated lattices of rank six there is a finite Plücker exception for boards of marked rank at most three, using the prior lower-rank finiteness results. The geometric genus of the three-conic residual on the original projective model is between 298 and 6,733. Its exact genus remains open.

The limited Part 2 repairs add the birationality step at the two primes, correct the slot involution and the scope of the parallel exceptions, mark sign-incompatible crossing pairs, clarify the fields of the genus-zero Latin curves, and add its replay commands. Part 3 was left with the referee. [Part 2 review](../../reviews/programme-a/REVIEW-PART2.md)

## Parallel and crossing packets

**Exact independent enumeration.** Put the three positive slots on the diagonal. The superscripts \(+\) and \(-\) for \(B,E\) put slot \(b\) of the displayed parametrization forward and backward respectively. The other four branches have interchangeable off-slots. The direct script puts literal roles in nine cells, acts by relabelling the array with two transpositions, and builds orbits by closure. It compares all representatives with Part 3's separate parity implementation. The full sets agree, including the two cyclic orders with opposite roles. [Direct replay](parallel_roles_direct.py) · [Part 3 calculation](part3_checks.py) · [Branch definitions](REPORT.md#six-positive-seeds)

**Proved here, with exact certificates.** On positive discriminant write the off-readings as \(u_i,v_i\in(0,1)\), with \(u_i=dv_{i+1}\) and \(d>0\). The three fractional-linear graphs are \(v=1/(1+u)\) for \(E^+\), \(v=(1-u)/u\) for \(E^-\), and \(v=1-u\) for \(F\). A row of either type \(E\) or \(F\) forces the common discriminant to be a rational square for rational boards. Compose \(z\mapsto d\,v_i(z)\) around the cycle and impose the fixed point. This gives the following quotients for the \(E,F\)-only configurations.

| Word | Quotient and consequence |
|---|---|
| \(E^-E^-F\) | \(Y^2=(d+1)(d^3+3d^2-d+1)\), rank zero, order \(5\) torsion |
| \(E^-FF\) | \(Y^2=(d^2-d+1)(d^2+3d+1)\), rank zero, order \(4\) torsion |
| \(E^-FE^+\) | \(V^2=(U+2)(U^3-3U-14)\), rank zero, order \(3\) torsion |
| \(E^-E^-E^+\) | \(s^3=(t^3+1)/(t^3-3)\), genus \(4\) from six simple branches |
| \(E^-E^+F\) | \(t^3=(d^2+d+1)/(d^2+d-1)\), genus \(2\) from four simple branches |

For the first two rank-zero quotients, the two infinities and \((0,\pm1)\) give four points, with the additional \((-1,0)\) for \(E^-E^-F\). They exhaust the rational points, none with positive finite \(d\). For the third the two infinities and \((-2,0)\) exhaust the rational points, while the physical parameter gives \(U=t+1/t>2\). The ranks are checked independently by two-descent and nonzero modular symbols. Good reduction counts plus the rational halving test on the middle model cross-check the torsion orders. For the two positive-genus quotients, fixing the displayed parameter and radical fixes all readings and hence leaves finitely many original root lifts. [Fixed-point equations](parallel_ef.py) · [Rank and torsion arithmetic](parallel_ef_rank.gp)

**Proved here by exact divisor computation.** For one initial symmetric row \(C\) or \(D\) with off-readings \((a,b)\) and remaining graphs \(v=f_j(u),v=f_k(u)\), use \(a=d f_j(d f_k(db))\). Over the oriented shape of the first row, normalize this equation, adjoining the \(j\)-th cube for linear cases. The oriented base has equation \(y^2=9t^2+14t+9\) for \(C\) and \(y^2=(t^2-t+1)(t^2+3t+5)\) for \(D\). The replay uses the norm and common factors of each primitive pair \(r(t)+s(t)y\), including the reciprocal chart at infinity and the ramification of the initial quadratic. For the noncyclic cubic \(bd^3-d^2+d-a=0\), a unit \(a\) at a simple pole of \(b\) proves irreducibility by the Newton polygon. In the depressed cubic, odd discriminant order detects a transposition, and the denominator-three Newton slope detects a 3-cycle. Conversely, at a 3-cycle the three root orders agree and cannot be integral, since then their leading coefficients would agree and their sum could not vanish. This gives the indicated connected quotient genera and finite fibres on the physical chart. [Exact ramification replay](parallel_shape_curves.py)

| Remaining roles \(j,k\) | Genus after \(C\) | Genus after \(D\) |
|---|---:|---:|
| \(E^-E^-\) | 7 | 9 |
| \(E^-E^+\) | 4 | 7 |
| \(E^+E^-\) | 14 | 13 |
| \(E^-F\) | 7 | 9 |
| \(E^+F\) | 7 | 7 |
| \(FF\) | 14 | 15 |

**Proved here, with exact plane certificates.** Use off-readings \((a,b),(c,e)\) for two retained oriented shape rows. Then \(d=a/e\) and the third row has off-readings \((ab/e,ce/a)\). Substituting these into the third correspondence and taking norms in the orientation coordinates where needed gives a plane eliminant. For two \(C\) rows and an \(E,F\) row use the rational parameter of the \(C\) orientation conic. For the nonsquare-discriminant cases, take both norms, so the plane coordinates are original rational shape parameters, using \(q=t^3\) for each \(B\). For each configuration in the table the eliminant has a unique mixed factor. Fixing both retained shapes leaves finite fibres on the physical chart. Any univariate factor constrains one fixed row, which gives original genus at least two by Part 3's fixed-mark argument. [Eliminants and independent direct point check](parallel_one_fractional_row.py)

| Word | Mixed bidegree | Certificate |
|---|---:|---|
| \(CCE^-\) | \((8,8)\) | four smooth charts modulo \(101\), genus \(49\) |
| \(CCF\) | \((12,12)\) | 32 nodes, genus \(89\) |
| \(CDE^-\) | \((16,8)\) | 49 smooth affine points modulo \(29\) |
| \(CDE^+\) | \((16,8)\) | 132 modulo \(101\) |
| \(CDF\) | \((24,12)\) | 133 modulo \(101\) |
| \(DDE^-\) | \((16,16)\) | 139 modulo \(101\) |
| \(DDF\) | \((24,24)\) | 125 modulo \(101\) |
| \(CCD\) | \((48,48)\) | 56 modulo \(37\) |
| \(CDD\) | \((48,48)\) | 103 modulo \(83\) |
| \(AAB^-\) | \((20,21)\) | 147 modulo \(97\) |
| \(B^-B^-B^+\) | \((10,15)\) | 30 modulo \(19\) |

For \(CCF\) the nodes are at \(a=e=0\) and \(a=e=\infty\), with 16 in each group. The four-chart modular test gives singular length 32 and nonzero Hessians, proving the lift by upper semicontinuity and the 32 prescribed singularities. The characteristic-zero plane normalization independently returned 89. The other counted factors retain bidegree and are irreducible modulo the stated prime, with smooth rational points certifying geometric irreducibility. All counts exceed the genus-one Hasse–Weil ceiling. Specialization gives genus at least two in characteristic zero. Faltings gives the finiteness claimed above.

**Open at interruption.** The \(AB^-B^-\) and \(AB^+B^-\) eliminants have one mixed factor each, of bidegrees \((21,20)\) and \((20,20)\) after moving \(A\) to the third row. The \(AB^-B^+\) eliminant has two, of bidegrees \((7,7)\) and \((14,14)\). The geometric components, original genera and physical occupation of those three configurations remain open. Finite lists of rational points have not been computed for the cases proved finite.

**Proved here from refereed inputs.** A crossing pair on the indicated branches gives a rational pair of projective packet shapes. Every compatible crossing shape curve has genus at least two, or the pair is already excluded. Faltings gives finitely many shape pairs. For each pair supporting a rational physical board, choose that board as a seed. Its four rational constants in the frozen-cross model depend only on the two ordered shapes. The model over that pair has genus 82 on the original root chart, with at most finitely many choices of phase. A second application of Faltings gives qualitative finiteness for the pair, without any further packet word or marked-rank restriction. [Crossing-shape referee](../../reviews/programme-a/REVIEW-PART2.md) · [Frozen-cross proof](REPORT.md#3-the-original-frozen-cross-curve)

## Lattices at marked rank at most three

**Proved here from Part 3 and the refereed surface exclusion.** Let \(R\subset\mathbb Z^9\) be saturated of rank \(k\ge6\), with \(s=9-k\) and connected kernel \(A_R\) on the normalized elliptic product. Only finitely many torsion translates occur for rational boards under multiplication by six. Their intersections with the mark fourfold have dimension at most one through physical points. Any genus-at-most-one original curve has a lift with nonidentity scalar stabilizer, by the elliptic-translate exclusion. Hence its minimal abelian translate is torsion: its class is fixed by a nontrivial scalar, whose difference from one is an isogeny. Its minimal direction \(A\) lies in \(A_R\) and has dimension \(2\le m\le s\). Part 3's Hadamard bound before rounding the exponent gives \(\max_I|p_I(A)|\le 2D_*^{m/2}\). Thus the containment of a catalogued smaller direction is a necessary test for such curves, with no analogue required for isolated points. If \(A_R\) contains no direction in this finite catalogue, Faltings gives finiteness on \(W_R\). [Part 3 catalogue](PART3.md#the-explicit-catalogue-and-its-arithmetic-scope) · [Surface referee](../../reviews/exceptional/REVIEW-PART3.md)

At exact marked rank \(s\) one has \(A=A_R\). Indeed a torsion translate of smaller dimension would lower the rank over the CM field. Rational marks have equal CM and rational ranks, since moving an Eisenstein relation back to the original rational curve and conjugating over \(\mathbb Q(\omega)\) gives the two rational relations modulo torsion. For \(s=3\) a sufficient exclusion from the finite exception is \(\det(RR^\ast)>84\cdot4 D_*^3\). The earlier attack gives qualitative finiteness for all exact rank-two boards, and a finite cutoff at rank at most one. With those prior results a fixed rank-six \(W_R\) outside the span-three box has finitely many rational physical boards of all ranks at most three. The statement concerns a fixed \(R\). Inside the box, rational occupation on original genus-zero and genus-one curves of minimal direction exactly three remains open. [Prior rank-one and rank-two results](../../reviews/prior-cubes/REVIEW.md#22-marked-rank-two-chow-height-and-lang-lower-bounds)

## Residual three-conic genus

**Proved here with exact certificates.** The bounds are \(298\le g_{\rm root}\le6733\). Fix one row at either zero of \(4t^2+7t+4\), where its pair equals \((1,1)\), and let \(z=1/d\). After swap and inversion on the third row the two slice equations are \(S(u,z)=S(1/(uz),z)=0\). Away from \(z=0,\pm1,\infty\) the resultant has factors of degrees 8 and 12 with multiplicities one and two. The gcd in \(u\) is respectively linear or quadratic, squarefree and coprime to the two-equation Jacobian in both cases. This gives 32 transverse places for each fixed discriminant root. The other two row phase functions are units there. The six slices are disjoint, giving at least 192 oriented phase places. The Part 2 referee's genus lower bound gives \(g_o=2g_v+5\ge9\). The Part 3 formula \(g_{\rm root}=(9g_o-61+3b_o)/2\) gives the lower bound. [Resultant and direct finite-field replay](residual_phase_slice.py)

The compact complete intersection has degree 75 on each row projection. At \(d=0\) with the first row generic the possible remaining corner pairs are \(((\infty,\infty),(0,\infty)),((0,\infty),(0,0)),((0,\infty),(0,\infty))\). There are \(2,2,4\) of them with multiplicities \(3,3,1\). The local parameters give order three at equal corners and one at mixed corners. Substituting the two relations to the generic row into the final equation yields the displayed multiplicities. Inversion gives another 16 at \(d=\infty\), and the Latin component uses at least one, so the residual row degree is at most 42. The six possible phase support places on each row now give \(b_o\le756\). With \(g_o\le1251\) this gives the upper bound. [Compact model and phase formula](PART3.md#2-normalization-of-the-residual-curve)

**Open at interruption.** The phase slice leaves the local branches at \(d=0,\infty,\pm1\) and the mixed corners to resolve. At finite nonzero \(d\), multiplying the leading reading ratios at the three corners forces \(d^3=-1\) for equal edge signs or \(d=-1\) otherwise. The remaining adjunction route also needs the torus delta invariants after separating the boundary components with their multiplicities. Where both logarithmic derivatives are nonzero, the torus Jacobian uses their exact ratio \(-t(t^2+2t+2)/(2t^2+2t+1)\), verified in the replay. The large plane normalization hit its memory cap in Part 3. Direct extension-field point counting would still need the missing branch places to certify a zeta numerator. The four projective rational boundary images established in Part 3 were not changed.

## Replays

From this directory use Python with SymPy and python-flint, with PARI/GP and Singular for the indicated checks.

    python3 parallel_roles_direct.py
    python3 parallel_ef.py
    gp -q parallel_ef_rank.gp
    python3 parallel_shape_curves.py
    python3 residual_phase_slice.py
    python3 parallel_one_fractional_row.py CC - --smooth --characteristic 101 | Singular -q
    python3 parallel_one_fractional_row.py CC F --smooth --characteristic 101 | Singular -q
    python3 parallel_one_fractional_row.py CC F --genus | Singular -q
    while read -r rows role prime; do
        python3 parallel_one_fractional_row.py "$rows" "$role" --count --characteristic "$prime"
        python3 parallel_one_fractional_row.py "$rows" "$role" --characteristic "$prime" | Singular -q
    done <<'CASES'
    CC F 101
    CD - 29
    CD + 101
    CD F 101
    DD - 101
    DD F 101
    CD C 37
    DD C 83
    AA B- 97
    B-,B- B+ 19
    CASES

The \(CCF\) normalization took 468.584 seconds and peaked at 69,448 KiB. The modular chart check took 0.283 seconds and peaked at 81,292 KiB. The shape divisor replay took 7.454 seconds and peaked at 554,900 KiB. A symbolic nested-norm pilot exceeded its memory budget and was stopped. Sparse FLINT norms replaced it and the capped retries completed. The residual slice took under five seconds and peaked below 560,000 KiB. No further normalization or relation-lattice enumeration was scheduled after the priority change.
