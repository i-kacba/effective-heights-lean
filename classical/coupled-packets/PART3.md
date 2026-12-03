# Coupled packets III

**Result.** In a positive rational semi-magic square of nine distinct nonzero cubes with \(D\ne0\), the rank-two case is excluded in the following ranges. Here \(\Delta\) is the largest absolute pair determinant of the marks in their **generated** free lattice.

- Torsion-free marked group, \(\Delta\le7\), with every rank-two packet's primitive word of sup-norm at most two.
- Torsion-free marked group, \(\Delta\le3\), with arbitrary words.
- Any marked torsion, \(\Delta\le2\), with arbitrary words.

The first and third statements are computer-assisted, using the exact re-enumerations, local and real tests, and lifting arguments below. Their inputs are the earlier cube attack's six-shape theorem and scalene rank-one classification, the packet-plane identity classification and Cayley certificates of Parts I–II, Fermat at exponent three, Olson's classification as specialized to rational Mordell twists, the PARI two-descent upper bounds in Part II (including \(y^2=x^3-48\)), and the kernel-checked `EffectiveHeights.CubeGrid.mark_ne_neg`. The arbitrary-word torsion-free range follows already from the three label caps of Part I. The uniform rank-two exclusion still lacks a global determinant bound or an obstruction that works without one. [Part I](REPORT.md) · [Part II repair review](../../reviews/coupled-packets/REVIEW-PART2-REPAIR.md) · [Lean statement](../../EffectiveHeights/CubeCellMarks.lean#L147) · [Programme B proof and referee](../../reviews/programme-b/REVIEW-PART5.md)

## 1. Which branches change

The new input excludes equality with the **negative of an actual point**, for a common scaling and all rational nonzero cube roots. In the torsion-free enumeration it excludes \(v_i=-v_j\) outright. With torsion labels \((v_i,t_i)\) it excludes \(v_i=-v_j\) with \(t_i+t_j=0\bmod m\). The noncancelling pairs remain. The equal-mark theorem puts one equal pair in a matched-gap locus: the perpendicular gap classes coincide and their indicated Fermat readings agree. Six distinct gap classes would exclude equality too. The present theorem has no distinct-gap-class hypothesis. It retains one equal pair inside the unique possible nonscalene packet. An all-equal packet forces \(y^2=x^3-48\) up to twist isomorphism, and its descent bound excludes marked rank two. [Matched readings](../../EffectiveHeights/CubeCellMarks.lean#L198) · [Part V, rational consequences](../../barrier/programme-b/PART5.md#3-the-squares-axis-step-fails-placewise)

- **Part I, `1 and `5.** The within-packet exclusion \(y_i+y_j\ne0\) and the one-collision-per-additive-axis-family fact previously permitted up to two opposite pairs on distinct smallest additive axes. The abstract label caps \(3,5,7\) at \(\Delta=1,2,3\) now need no sign enumeration: at least eight actual points are distinct, and without exact opposites there must be at least eight unoriented labels. The six old short-word Cayley cases are all removed. Equality still enters the allowed two-slot word, the rank-one packet branch and the repeated-pair condition of the sign screen. The incidence cycles and the opposite-parity packet exclusions in ``2–5 concern incidence or equality of actual marks and shapes, rather than opposition of two cell marks. The geometric examples over real algebraic extensions, the Latin excess and the geometric finiteness prescription retain their original hypotheses. [Part I, exact sieve](REPORT.md#5-the-six-incidence-rows-and-finite-lattice-checks)
- **Part II, `2.** The old enumeration accepted opposite pairs on distinct additive axis families, then located them on the smallest axes with opposite signs in the sign screen. Its real-log and Cayley-order stages likewise used the axis placement and the opposite-sign ties from labels \(v,-v\). In the new run there are no such ties. Equal labels still give the same reading and the same sign. The identity \(w(-P)=w(P)^{-1}\) and the two-chord use of auxiliary negatives remain valid, since these auxiliary points need not be cell marks. The ordinary real necessary comparisons between two ordinates of different signs also remain. [Part II enumeration](PART2.md#2-bounded-exact-computation) · [Part II two-chord argument](PART2.md#13-two-chords)
- **Part II, `3.** At \(\Delta=1\) the old proof retained configurations with one duplicate and two actual inverse pairs. This included two inverse pairs sharing one endpoint, and the repaired old sign test correctly allowed that pattern with a single positive mark. The new input removes the entire branch. There are at most three unoriented free labels and at most two allowable actual inverse classes over each, so without opposites there are at most six distinct points. At \(\Delta=2\) this pigeonhole count only gives ten. The new torsion enumeration keeps exact equality inside a packet, where both equal points are negative, and excludes only exact opposites after applying shifts. [Part II torsion](PART2.md#3-torsion)

The Part I scripts and Part II torsion enumerator remain runnable. The ordinary Part III enumerator adds an early pair rejection under `-DCUBEGRID_NO_OPPOSITES`. In the new torsion enumerator, the order-two translate reverses the ordinate sign. For order three, choose \(T=(0,\sqrt{B})\) on \(y^2=x^3+B\). On the positive-abscissa locus the readings are \(w>0\), and \(\rho(w)=1/(1-w)\) can take one positive value to another only from \(0<w<1\) to \(w>1\). Its inverse reverses the direction. Thus the aligned pair \(P,P+T\) has signs \((-,+)\), with the opposite signs for \(P,P-T\). For opposite free labels one first negates the earlier actual point before comparing the two signs. [Torsion code](torsion_no_opposites.cpp) · [Cayley translation formulas](PART2.md#3-torsion)

## 2. New counts and the boundary exclusion

The table is for torsion-free local word bound two. Orbit counts and local survivor sets come from fresh corrected runs. “Local” uses Part II's inert primes \(5,11,17,23,29,41,47,53,59,71\). The Part II tests in the fourth column use the exact restriction of their previously verified real and Cayley outputs for \(\Delta=8,9,11\). The fresh local sets at all eleven determinants were checked to equal the no-opposite restriction of the old local sets. The real and Cayley tests were also rerun directly through \(\Delta=7\). The new tests in the last column are described below.

| \(\Delta\) | Orbits | Local survivors | Undecided after Part II tests | Undecided after Part III tests |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 11,938 | 28 | 0 | 0 |
| 5 | 1,134 | 1 | 0 | 0 |
| 6 | 120,817 | 3,694 | 25 | **0** |
| 7 | 27,274 | 616 | 6 | **0** |
| 8 | 1,874,172 | 55,218 | 1,361 | 831 |
| 9 | 89,116 | 9,366 | 274 | 58 |
| 10 | 1,660,003 | 51,013 | — | 863 |
| 11 | 160,388 | 3,611 | 120 | 64 |

For \(\Delta=10\) the newer residue test came first. It left 22,299, the real test left 886, and the Cayley test left 863. At \(\Delta=3\) the new all-word run also has zero orbits. The word-bound-two real survivors at \(\Delta=6,7,8,9,11\) number \(27,7,1422,296,122\). At \(\Delta=6\), 22 of the 25 candidates left by the Part II tests have an equal pair. All six at \(\Delta=7\) do. These cases are included before local exclusion. [Fresh enumeration](bounded.cpp) · [Extra residue test](formal_boundary.cpp)

### 2.1 The previously untreated order-three reduction

In good reduction at an inert prime \(p\ge5\), an order-three subgroup on the nonsquare unit model is made of nonflexes with \(x^3=-4B,\ y^2=-3B\), besides \(O\). In a packet with all three marks finite in this subgroup the homogeneous trace is \(-8B\) if their signs agree and \(4B\) otherwise. With two identities and one finite point the trace is also nonzero. The only possible footprints are therefore three identities, or one identity with a pair of finite opposite points. The all-identity footprint requires the Part II cubic condition on the common leading slope. For a finite pair the two lifts are opposite order-three points, and the derivatives of their ordinates in invariant parameter are both \(3x^2\), a unit. The third mark has a pole whose reciprocal ordinate has order three. The packet equation forces the sum of the two finite leading forms to be zero. Checking one common projective slope over \(\mathbb F_p\) across all packets supplies the new refinement. The other good and inertia cases use the Part II necessary tests unchanged. The nonflex refinement at \(p=5\) discards **23 of 25** residual \(\Delta=6\) orbits and **all six** residual \(\Delta=7\) orbits. [Exact calculation](formal_boundary.cpp) · [Part II local proof](PART2.md#2-bounded-exact-computation)

### 2.2 The two remaining determinants-six arrays

In a basis \(X,W\) the two configurations are
\[
\begin{pmatrix}
 X & \varepsilon[2]W & -X-W\\
 -[6]W & -X+[4]W & X-W\\
 -X+[3]W & X-[5]W & [4]W
\end{pmatrix},\qquad \varepsilon\in\{1,-1\}.
\]
The replay verifies the exact orbit keys and checks the good models over \(\mathbb F_{11}\) by finite point addition. Both good models force \(\overline W=O\), with eight square-model and ten nonsquare-model assignments per array outside the small subgroups. The small order-two and flex order-three cases only admit \(\overline W=O\) either. In the all-formal case the common cubic slope is \((1:0)\), implying that \(W\) has strictly greater depth than \(X\).

The first packet gives \(w(X+W)/w(X)=w(\varepsilon[2]W)\). Pass to a good normalization \(y^2=x^3+1\), where \(w=(y+1)/(y-1)\) and the valuation is normalized by \(v(11)=1\). If \(t\) is the formal parameter of \(W\), the right side differs from 1 to order \(3v(t)\). Indeed \(w-1\) at \(O\) begins in degree three with unit coefficient, and doubling preserves depth here.

- If \(X\) reduces to a finite nonflex, the derivative \(d\log w/d\ell=-6/x\) in the invariant differential is a unit. The left side differs from 1 to order \(v(t)\).
- If \(X\) reduces to \(O\), write \(s\) for its formal parameter. Here \(v(s)<v(t)\), and \(z(X+W)-z(X)\) has valuation \(v(t)\) by the integral formal group law. Differences of the cubic leading term in \(w-1\) have valuation \(2v(s)+v(t)<3v(t)\). The higher terms have larger valuation.
- If \(X\) reduces to a flex, choose the sign of \(\sqrt{B}\) so the normalized residue is \((0,1)\). The raw ordinate then satisfies \(y_{\rm raw}(X)^2/B\equiv1\), so \(B\) is square in \(\mathbb Q_{11}\). Near the flex put \(u=x/(y+1)^{2/3}\), using the unit cube root in \(\mathbb Q_{11}\) for the normalized ordinate. This is a local coordinate with unit derivative. The ratio \(u(X+W)/u(X)\) belongs to \(\mathbb Q_{11}\), since both raw abscissae are rational and their normalization factor cancels. Its cube is \(w(\varepsilon[2]W)^{-1}\). The cube map on \(\mathbb F_{11}^{\times}\) is injective, so the ratio differs from 1 to order \(3v(t)\). This would give \(v(u(X+W)-u(X))=v(u(X))+3v(t)>v(t)\), against the unit derivative. The value \(u(X)=0\) would make \(X\) a torsion point.

Each case contradicts \(W\ne O\). This removes both configurations and closes \(\Delta=6\) at word bound two. The lifting argument is written here and its finite inputs are checked by an independent direct enumeration in the replay. [Footprint checker](transverse_boundary.py)

## 3. Torsion at determinant two

The three index-two Cramer charts provide the free labels. The pivot offsets are reduced modulo the action of changing two basis lifts, without requiring the two pivot vectors to be independent modulo the torsion order. During assembly the exact signs in `1 are intersected with the 34 possible positive masks. These are the empty set and the nonempty subsets of individual additive axes, since a lower ideal meeting each packet at most once cannot extend in both additive directions. In the order-three case there are exactly three positives. At primes \(5,11,17,23\), good images larger than the torsion subgroup are tested by homogeneous trace. Images in the two-torsion or flex subgroup are screened with the Part II small-image first-order conditions, adding the given torsion offsets to the reductions and ignoring them in the leading forms. A nonzero rational torsion point is prime-to-\(p\) torsion at these primes, so its moved formal log is zero. Bad inertia at these primes only admits the indicated small subgroup.

For every completed array the gcd of the free minors is one. Since the minor bound is two, some actual pair is unimodular. To deduplicate, try the 72 packet grid symmetries. In each, use its first unimodular pair as basis, set its two offsets to zero by choosing lifts, and take the least resulting array. This also detects the torsion-free graphs, whose offsets all become zero. The real stage uses shifted elliptic logarithms and the original exact rational polygon test. It allows a superset of the preferred sign patterns, so any failure there is sufficient. [Strict torsion enumeration](torsion_no_opposites.cpp) · [Shifted real test](torsion_real.py)

| Marked torsion order | Chart descriptions before first-order tests | After first-order tests | Orbits with nontrivial torsion | Real survivors | Undecided |
|---:|---:|---:|---:|---:|---:|
| 2 | 15,879,040 | 47,272 | 459 | 11 | **0** |
| 3 | 30,134,666 | 1,270,996 | 20,092 | 0 | **0** |

For the eleven order-two survivors, at \(p=5\) neither a bad model nor a nonsquare unit model has an admissible footprint. The square good model is locally sixth-power equivalent to \(E_1:y^2=x^3+1\). Its six rational torsion points, successive multiples of \((2,3)\), reduce bijectively to \(E_1(\mathbb F_5)\). Each survivor has exactly two admissible good footprints. Lift both free generators by those rational torsion representatives, with \(T=(-1,0)\), and use the two formal parameters around the lifts. All six homogeneous packet trace equations vanish at the lift. The Jacobian of two of them has determinant \(\pm216\), a unit at 5. The calculation differentiates a finite ordinate by \(3x^2\) in the invariant differential and \(1/y\) at \(O\) with derivative zero. The two-variable Hensel uniqueness theorem forces the torsion tuple as the sole lift in its residue disc. This contradicts free rank two. The independent residue calculation checks all 22 footprints and the actual minors. [Torsion lift check](torsion_residues.py)

**Independent enumeration checks.** The torsion-free calculation agrees on all 1,134 determinant-five keys with the independent Part II keys restricted by the direct wedge test \(\det(v_i+v_j,v_k)=0\) for all \(k\). The torsion calibration uses one index-two chart, the adjacent pivot, and only \(p=5\), with a separate direct implementation of additive lower ideals, fixed cell order, finite-field point operations and local choices. It agrees on the exact sets of 63,976 order-two and 174,486 order-three marked arrays. Those checks and the exact residue lifts are included in the replay. [Enumeration comparison](check_part3_enumeration.py)

## 4. What would cover the uniform target

In the favourable height sector \(h/\mu<97\), the earlier Hermite estimate \(\Delta\le112\) can be tightened by an exact planar calculation to \(\Delta\le109\), and every rank-two packet primitive word then has sup-norm at most 109. Normalize \(\mu=1\), choose a Gauss-reduced basis and write the norm as \(a^2+2tab+sb^2\) with \(|t|\le1/2,\ s\ge1\). Each coordinate has absolute value at most 11, since the norm is at least \(3\max(a^2,b^2)/4\). Replacing \(s\) by 1 can only help any chosen pair of vectors fit below 97. The resulting two strict linear inequalities in \(t\) and the interval \([-1/2,1/2]\) give maximum pair determinant 109 by exact rational enumeration. It is attained at \(t=-49/100,\ s=1\) by \((11,7),(-3,8)\). Seven further small distinct unoriented vectors, for instance \((1,0),(0,1),(1,1),(2,0),(0,2),(2,1),(1,2)\), keep the height bound and generate the lattice. This sharpness concerns the metric hypotheses alone. [Exact planar bound](favourable_minor.py) · [Programme B referee](../../reviews/programme-b/REVIEW.md#4-coefficient-bounds-and-counts-claim-4)

For the uniform target, the new \(h/q<100\) and \(q\ge1/2\) do not bound \(\Delta\) or the words. Here \(q\) is an axial difference height, and \(\mu\) is the shortest positive height anywhere in the generated lattice. Both estimates admit the following exact nonopposite configurations in additive order with the Euclidean quadratic form:
\[
v_{ij}=(1,N(3i+j+1)+{\bf1}_{(i,j)=(0,0)}),\qquad 0\le i,j\le2,\quad N\ge2.
\]
They generate \(\mathbb Z^2\), since differences include \(N\) and \(N-1\) in the second coordinate. They have \(\mu=1,\ h=1+81N^2,\ q_{\rm row}=4N^2,\ q_{\rm col}=36N^2\), and \(\Delta=8N-1\). The diagonal transversal has primitive word \((4N,-(8N-1),4N-1)\) up to sign. This is an example of lattice data meeting both scalar estimates and the nonopposition and distinct-label requirements. It makes no claim to a semi-magic cube square. A uniform bound \(q/\mu\le C\) on even one axis would give an explicit sufficient simultaneous bound \(\lfloor200C/\sqrt3\rfloor\) on \(\Delta\) and the local words by Hermite's inequality. Alternatively any absolute determinant bound on actual rank-two boards would give a word bound of the same size, with a corresponding finite torsion offset enumeration. The current proof closes only the ranges in the outcome above. [Gram-cone referee and its scope](../../reviews/gram-cone/REVIEW-PART5.md)

**Measured search cost.** The corrected word-bound-two geometry stages at \(\Delta=4,5,6,7,8,9,10,11\) took respectively \(2.84,0.22,15.45,1.65,226.14,7.08,122.69,11.50\) wall seconds, before the local and real tests. The node counts for the larger slices were \(87,839,542\) at 8, \(4,963,055\) at 9, \(66,104,286\) at 10 and \(8,152,199\) at 11. The number of charts varies with the divisors of \(\Delta\), so these figures give measured slice costs rather than a fitted power law. They also hold at word bound two only. The determinant-five small run peaked at about 13 MiB. The completed bounded runs and independent comparisons fit the shared-machine budget. The remaining uniform gap is a bound or a new structural exclusion. A longer run at the current word bound cannot address it. [Earlier unrestricted label counts](../../reviews/coupled-packets/REVIEW.md#16-section-6-size-of-the-remaining-search-count_growthpy-find_delta4py)

## 5. Replay and Lean candidates

From the repository root, set `PYTHON` to an absolute path for Python with SymPy and cypari2. Run the stages sequentially unless assigning separate slices under the machine's memory rules.

```sh
cd classical/coupled-packets
scratch="$(mktemp -d)"
mkdir -p "$scratch"
nice -n 19 c++ -O3 -std=c++17 -DCUBEGRID_NO_OPPOSITES bounded.cpp -o "$scratch/bounded"
nice -n 19 c++ -O3 -std=c++17 local_screen.cpp -o "$scratch/local"
nice -n 19 c++ -O3 -std=c++17 formal_boundary.cpp -o "$scratch/refine"
nice -n 19 c++ -O3 -std=c++17 torsion_no_opposites.cpp -o "$scratch/torsion"
nice -n 19 "$PYTHON" -B favourable_minor.py
nice -n 19 "$PYTHON" -B uniform_cayley.py

for d in 1 2 3 4 5 6 7 8 9 10 11; do
  nice -n 19 "$scratch/bounded" "$d" 2 "$d" > "$scratch/boards-$d"
  nice -n 19 "$scratch/local" "$d" 5 11 17 23 29 41 47 53 59 71 \
    < "$scratch/boards-$d" > "$scratch/local-$d"
  real_input="$scratch/local-$d"
  if [ "$d" -eq 10 ]; then
    nice -n 19 "$scratch/refine" "$d" 5 11 17 23 29 41 47 53 59 71 \
      < "$real_input" > "$scratch/early-10" 2> "$scratch/early-10.log"
    echo 'delta 10' >> "$scratch/early-10"
    real_input="$scratch/early-10"
  fi
  nice -n 19 "$PYTHON" -B real_log_screen.py < "$real_input" > "$scratch/real-$d"
  nice -n 19 "$PYTHON" -B multiples_cayley.py --all --witnesses \
    < "$scratch/real-$d" > "$scratch/cayley-$d"
  nice -n 19 sed -n 's/ undecided .*//p' "$scratch/cayley-$d" > "$scratch/undecided-$d"
  if [ "$d" -ne 10 ]; then
    nice -n 19 "$scratch/refine" "$d" 5 11 17 23 29 41 47 53 59 71 \
      < "$scratch/undecided-$d" > "$scratch/refined-$d" 2> "$scratch/refined-$d.log"
  fi
done
nice -n 19 "$PYTHON" -B transverse_boundary.py < "$scratch/refined-6"
nice -n 19 "$scratch/bounded" 3 3 3

for m in 2 3; do
  nice -n 19 "$scratch/torsion" 2 "$m" --jets --orbits > "$scratch/t-$m"
  nice -n 19 "$PYTHON" -B torsion_real.py < "$scratch/t-$m" > "$scratch/t-real-$m"
  nice -n 19 "$PYTHON" -B torsion_residues.py "$m" --hensel < "$scratch/t-real-$m"
  nice -n 19 "$scratch/torsion" 2 "$m" --calibration --jets --emit > "$scratch/t-cal-$m"
  nice -n 19 "$PYTHON" -B check_part3_enumeration.py "$m" "$scratch/t-cal-$m"
done
nice -n 19 "$PYTHON" -B check_part3_enumeration.py ordinary \
  ../../reviews/coupled-packets/out/part2_independent_D5.keys "$scratch/boards-5"
```

Finite Lean candidates are the 34 sign masks, the degree-two primitive chart-lattice normalization, the two residue footprint tables at 11, the 22 Jacobian minors at 5, and the rational interval check giving 109. The underlying no-exact-opposites statement already has a kernel proof.
