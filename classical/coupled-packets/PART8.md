# Cyclic centres and deformations of the packet equations

**Written partial result and exact factor computation.** The signed multiplier triples in the box \([-11,11]\) give 1,242 exceptional irreducible factors for cyclic centres outside the origin and the parameters \(y(W)^2/B=0,1\). The factor-to-packet incidence gives an exact description of the arrays. Every nontorsion centre with an origin is excluded by a linear trace comparison. Among the fully finite centres, a common packet multiset is excluded by comparisons through degree three. The bound on the order of the remaining torsion centres is a finiteness statement for each box. The heterogeneous finite centres and the all-origin disks with nonrational tangent still require deformation analysis.

## 1. Sector and characteristic-zero field

Use the height lattice modulo torsion and a Gauss-reduced basis. With \(Q=h/\mu\), each coordinate has absolute value at most \(2\sqrt{Q/3}\). The refereed bound \(Q<97\) under \(S,\rho\le T\) gives \(H=11\). Under \(S\le T\) alone, \(Q<2000\) gives \(H=51\). The Programme B author also reports the smaller box \(H=32\) there in exact marked rank two, from \(Q<800\). The latter refinement is a reported input for this part. The cyclic-centre analysis takes \(H\) as a parameter. It treats free labels \((n_i,b_i)\), with untagged centres \((W,O)\). A bounded change of basis to such a centre, and the treatment of arbitrary marked torsion tags, are separate requirements for a sector theorem. [Refereed narrow sector](../../reviews/programme-b/REVIEW.md#3-favourable-sector-claim-3) · [Height lattice and box calculation](../rank2-uniform/PART8.md#1-which-sector-gives-a-bounded-label)

**Written distinction.** The Lean theorem `rankOne_scalene_line` concerns a rational `Line` with primitive integer raw packet coefficients and their specific rational points. Those coefficients are distinct from the integral group multipliers considered here. The exact centres of local footprints can be defined over number fields. In particular a scalene cyclic triple \((-3,1,2)\) occurs with \(W\) nontorsion. Set \(z=y(W)^2/B\). For this triple the chord through \(W,2W,-3W\) has normalized intercept \((-z^2+36z-27)/(6\sqrt z(z+3))\). The trace is zero precisely when three times the squared normalized intercept plus one vanishes. The resulting polynomial is
\[
z^4-60z^3+1422z^2-1836z+729.
\]
It is irreducible modulo 7. It has simple roots \(3\bmod5\) and \(-1\bmod11\), at which the basis point below reduces to a point of order 6 and 4, respectively. If the point were torsion, these two reductions would have the same prime-to-55 part of its order. They have prime-to-55 orders 6 and 4. Thus this single factor gives nontorsion centres for the specified triple and for the array whose three rows cyclically permute it. [Lean hypotheses](../../EffectiveHeights/RankOne/RankOneCore.lean) · [Lean theorem](../../EffectiveHeights/RankOne/RankOne.lean)

## 2. Exact packet and array list in factored form

**Written proof of the parameter and enumeration.** Let \(B\ne0\). For a finite \(W\) with \(z\ne0,1\), every geometric isomorphism class with parameter \(z\) is represented by
\[
B=z^3(z-1)^2,\qquad W=(z(z-1),z^2(z-1)).
\tag{1}
\]
This really has \(y(W)^2/B=z\). Scaling by \((x,y,B)\mapsto(\lambda^2x,\lambda^3y,\lambda^6B)\) recovers the other representatives, including the flex-coordinate CM rotations and negation. For a finite rational \(W\) and rational \(B\) the parameter must be rational, and (1) realizes every rational parameter in the list. At \(z=0\) the point has order two, and a triple passes exactly when the number of odd multipliers is even. At \(z=1\) it has order three. The permitted triples modulo three are three zeros, one zero with the other two opposite, and three nonzero residues of mixed sign. All arrays pass at \(W=O\).

For other \(z\), write \(x([n]W)=x(W)r_n(z)\) and \(y([n]W)=y(W)s_n(z)\) for \(n\ne0\). Negation changes the sign of \(s_n\). For doubling, set \(q=3(z-1)r_n^2/(2z s_n)\). For a sum of distinct positive multiples set \(q=(s_m-s_n)/(r_m-r_n)\). In both cases the multipliers of the sum are \(r=zq^2/(z-1)-r_n-r_m\) and \(s=q(r_n-r)-s_n\), with \(m=n\) in the doubling case. These are the chord and tangent formulas. Put \(s_i=A_i/C_i\) in lowest terms, so the projective ordinate of a nonzero multiple is \([y(W)A_i:C_i]\), including its poles. For a triple of nonzero labels the trace polynomial is
\[
F_L(z)=z(A_1A_2C_3+A_2A_3C_1+A_3A_1C_2)+C_1C_2C_3.
\tag{2}
\]
With one zero label it is \(A_1C_2+C_1A_2\) for the other two. With two zero labels it is \(C_1\) for the remaining label. Three zeros give the zero polynomial. Since the homogeneous ordinates never have both coordinates zero where \(z\ne0,1\), factoring (2) loses neither torsion nor poles, and introduces no extraneous centre there.

The zero-polynomial packets are \((0,0,0)\) and permutations of \((m,-m,0)\). For all nonzero labels, an identity would give \(\prod_i f([n_i]W)=1\) as rational functions of \(W\), with \(f=(y+\sqrt B)/(y-\sqrt B)\). Its divisor has a triple zero and pole at the negative and positive flexes. If \(m\) is the largest absolute multiplier, take \(W\) of order \(3m\) with \([m]W\) the positive flex. Any strictly smaller multiplier avoids both flexes at that point. Cancellation requires equal multiplicities of \(m\) and \(-m\), and the same argument applies after cancellation. For the one-zero packets, equality of opposite ordinates identically requires equal absolute indices, by the same pole argument or the degrees of the ordinate maps.

Here is the list of arrays as a join of the packet tables. For every irreducible factor \(G\) returned by the replay, let \(P_G\) be the table of signed triples whose polynomials vanish on \(G\), together with the zero-polynomial triples. Include every permutation of each triple. For two rows \(r,s\in P_G\), put \(C_j=\{c:(r_j,s_j,c)\in P_G\}\) for \(j=1,2,3\). Take as third row each element of \((C_1\times C_2\times C_3)\cap P_G\). Use the lexicographically least form under independent row and column permutations, transposition and global sign, with the same factor \(G\). For \(z=0,1\) use the residue rules above as the packet tables. This description keeps the list compact for low-order torsion, where each slot can have many integer representatives. The proof of completeness is that the two known entries in a column impose exactly the displayed set of third entries, and all six traces must hold at the same parameter. The direct small-box check examines the definitions independently of this join. [Factor tables and array join](part8_centres.py) · [Independent affine and small-box checker](part8_direct.py)

**Exact computation with a small-range cross-check.** In the box 11 there are 1,156 sign-and-permutation classes of unordered triples. Twelve have the zero polynomial. The remaining 1,144 produce 1,143 distinct nonzero primitive trace polynomials, counted up to common sign. Their factorizations give 1,242 factors other than \(Z,Z-1\). For 1,185 factors the nonidentity packet list is a single unordered triple and its negative. The 57 other factors and their complete packet lists are retained below. This is a factored list of centres and a join prescription for arrays. The run that attempted to materialize every array stopped during the first low-order fibre. The independent computation agrees on every packet factor through \(H=3\) and every joined array and symmetry representative through \(H=2\). For example \((1,1,2)\) has the nonflex factor \(5Z+27\) and the model \(E_{-2160}, W=(24,108)\). For the unscaled box \([-H,H]\), the number of sign classes is \((\binom{2H+3}{3}+H+1)/2\), giving 23,969 at 32 and 93,756 at 51. The normalized ordinate as a map on the ordinate line has degree \(n^2\), since the degree-three ordinate quotient commutes with \([n]\). The numerator and denominator of \(s_n(z)\) therefore have degrees at most \(\lceil n^2/2\rceil\), and (2) has degree at most \(1+3\lceil H^2/2\rceil\). The same proof applies to both larger boxes. Their full factoring and subsequent deformation searches have not been run. [57 factors with multiple packet types](part8_heterogeneous_factors.txt)

## 3. First and second variations

**Written formulas.** Let \(u=\ell(U-W)\) and \(v=\ell(V)\), with \(\ell\) the invariant formal logarithm. At slot \(i\) the displacement is \(L_i=n_i u+b_i v\). At a finite centre \((x_i,y_i)\) use
\[
y_i(L)=y_i+3x_i^2L+6x_i y_i L^2+O(L^3).
\]
At an origin use the chart \([1:1/y_i(L)]=[1:-L^3+O(L^9)]\). Substitute these in the homogeneous trace to obtain its linear functional \(D_Lu+E_Lv\) and its quadratic part \(Q_L(u,v)\). At first order a deformation with \(u=s v+O(v^2)\) requires \(E=-sD\). If \(D\ne0\), a pivot determines \(s\) and the next step requires \((Q_L(s,1))_L\) to be proportional to \(D\), with the proportionality determined by the second coefficient of \(u\). If \(D=E=0\), the leading homogeneous quadratic is required on the first slope. Singular slopes need higher-order or ramified-parameter tests.

With all centres finite nonflex it is simpler to use the sum of the three local logarithms of the Cayley functions, after division by their central readings. The linear part, omitting a common scalar \(-6\sqrt B\), is
\[
D_L=\sum_{i\in L}n_i/x_i,\qquad E_L=\sum_{i\in L}b_i/x_i.
\]
The quadratic term before removing the scalar is \(6\sqrt B\sum_{i\in L} y_i L_i^2/x_i^2\). The weighted incidence map \(b\mapsto E\) has rank five over the centre field, because the six packet vertices form the connected bipartite graph \(K_{3,3}\) and all nine weights are nonzero. Its image has equality of the three row and column sums. Thus elimination of the first slope imposes four independent linear conditions over that field when \(D\ne0\), and five when \(D=0\). On integral \(b\), take the kernel over \(\mathbb Q\) by expanding entries in a basis of the centre field. Those conditions apply to heterogeneous centres as well. A slope with \(v\) deeper than \(u\) can occur only when \(D=0\).

## 4. Excluded families of branches

Here a physical branch has nine labels with at most one repeated pair and no opposites, and every mark is generically finite off the flexes. In particular an identically zero mark and any triple repetition are excluded. [Prior shape inputs](PART6.md)

**Written theorem, nontorsion centre with a pole.** If the cyclic centre is nontorsion, a mark is at the origin exactly for multiplier zero. In a packet with one origin, the two finite ordinates are negatives. Two points with opposite ordinates are opposite up to an abscissa rotation by a cube root of unity. For multiples of nontorsion \(W\), the rotation must be trivial: a nonzero CM endomorphism has finite kernel. Consequently the two exact multipliers are opposite, and their sum on the proposed branch is \((b_i+b_j)V\). The third mark is \(b_k V\). Differentiating the translated Cayley product along the pair sum gives a nonzero linear term in \(v\) when \(b_i+b_j\ne0\), whereas the Cayley value at the pole differs from 1 first in degree three. Hence \(b_i+b_j=0\). The finite marks are then exact opposites and the packet forces the third mark to be the origin. A nonzero array containing an origin must have a one-origin packet: if every packet containing an origin were all-origin, propagation along rows and columns would make the whole array zero. An all-zero multiplier array has free rank at most one.

**Written theorem, one finite packet multiset.** Suppose \(W\) is nontorsion and all six packets use the same unordered nonzero multiplier triple. No physical branch with \(v\ne0\) exists. This also handles a factor having only one nonidentity triple up to sign: that triple contains no exact opposite pair because its trace would then be \(-x_i^3\), and the two orientations have disjoint support. Each shared slot therefore forces the same orientation throughout the graph.

If the triple has three distinct multipliers, they occur in a Latin square. Write \(F_j(U,b,v)\) for the local Cayley logarithm at type \(j\) with second coordinate \(b\). Choose a type \(j\) whose three second coordinates \(X_i\) are distinct, and take a second type \(k\). Match the rows and columns through the third type, and cyclically number the rows so that the compared row and column have type-\(j\) entries \(X_i,X_{i+1}\) and type-\(k\) entries \(Y_i,Y_{i-1}\), respectively. With \(r=x_k/x_j\), the coefficient of \(v\) at the centre gives
\[
Y_i-Y_{i-1}=r(X_{i+1}-X_i),\qquad Y_i=C+rX_{i+1}.
\]
In particular \(r\) has to be rational when the \(X_i\) are distinct. The exact packet differences can now be written as equal values at \(X_i,X_{i+1}\) of
\[
G(U,X,v)=F_j(U,X,v)-F_k(U,C+rX,v).
\]
Divide consecutive differences by \(X_i-X_{i+1}\) and subtract. Terms constant or linear in \(X\) cancel identically for every \(U\). The coefficient of \(v^2\) that remains is a nonzero multiple of \((y_j-y_k)/x_j^2\), since the two ordinates are unequal for distinct multiples of nontorsion \(W\). This argument does not require \(u\) to have order at least that of \(v\).

If one multiplier occurs twice in the triple, its six slots complement the matching of the minority type. Compare the row and column through a shared minority slot. Their majority pairs have equal sums of second coordinates by the coefficient of \(v\). Subtraction at degree two imposes equal sums of squares, since the majority Cayley second derivative is \(12\sqrt B\,y/x^2\ne0\). The two unordered pairs of second coordinates are equal. Their slots are disjoint, giving two repeated pairs or a higher repetition. For the advertised centre \(E_{-2160}\) the ordinary trace derivatives with respect to the three displacement logs are \(110592,110592,165888\). Its first slope satisfies \(10s=-(2b_i+2b_j+3b_k)\) in every packet. The shared-minority comparison above rules out all physical labels passing this first-order system.

If the three multipliers are equal, the first two comparisons impose equality across the packets of the first and second power sums of the three \(b_i\). At the centre \(3y^2+B=0\), and the third Cayley derivative is \(-12\sqrt B(1+4B/x^3)\ne0\). Comparing the cubic terms forces equality of the third power sums. Newton's identities give identical unordered triples of second coordinates in all rows. This gives triple repetitions. All three arguments are independent of \(H\).

**Written theorem, unbounded torsion order.** On each fixed nonzero bounded multiplier array there are exact cyclic torsion tuples of unbounded order precisely when every packet polynomial is identically zero. If any is nonzero, its finite root set fixes the curve and the point up to scaling, so the possible torsion orders form a finite set. For the identically zero case, every vertex of the occupied subgraph of \(K_{3,3}\) has degree two or zero. It is a single cycle of length four or six, with entries alternately \(m,-m\) and all other entries zero. For any torsion \(W\) these indeed are solutions. When \([m]W\) is finite nonflex, the same translated argument as for a nontorsion origin packet excludes every branch. In particular this covers every order greater than \(3H\) in these unbounded families. If the cycle centres are flexes over an inert local coefficient field, cubing of leading units is injective. The exact opposite-flex comparison gives \(e(L_i+L_j)=e(L_i)+3e(b_kV)\), while the nonzero sum \((b_i+b_j)V\) has the same order as \(b_kV\). That is impossible. A zero sum gives exact opposites and forces the pole to stay at the origin. The all-origin case requires its own tangent analysis. [Independent small-centre and torsion-cycle treatment](../rank2-uniform/PART8.md#4-all-origin-slopes-and-larger-centres)

## 5. Bounded-census addendum

**Exact computation.** The free \(\Delta=9\) pipeline finished. Its 5,698 orbits after the additional \(\mathbb Q_5\) test reduced to 1,724 at the additional \(\mathbb Q_{11}\) test and 1,721 after the split-prime tests. Exact algebra excluded 1,699 by the extended multiple map, seven by cross-direction coupling and one by a repeated-mark certificate. The 14 remaining orbits are the full list at the end of that pipeline. They are inputs to further tests. [Free determinant-nine ledger](part8_delta9_open.txt) · [Prior stages and replay](PART7.md#5-bounded-computations-and-replay)

**Exact partial computation.** For actual \(C_2,\Delta=6\), the \((1,0)\) and \((2,0)\) charts emitted 1,233,382 and 571,255 orbits. Only the first chart completed postprocessing. Its 1,221 orbits after the additional \(\mathbb Q_5\) test reduced to 127 at the additional \(\mathbb Q_{11}\) test and five at the split-prime stage. Cross-direction coupling excluded four. The remaining first-chart orbit is
\[
((6,0,0),(0,1,0),(-4,1,0),(-2,0,1),(2,-1,1),(-2,-1,0),(1,-1,0),(3,-1,0),(-1,-1,1)).
\]
The next chart \((2,1)\) was interrupted before emitting a completion marker. The remainder was waiting for memory and was stopped at the pause. The original and restarted \(C_3,\Delta=6\) runs also stopped without a completed chart. These partial results advance no torsion bound.

## State at the pause

**Proved in writing.** The packet factor formulas and array join classify the cyclic points over characteristic zero. The order-six and order-four reductions prove nontorsion in the quartic example. The exact deformation exclusions cover nontorsion centres with a pole, finite centres using one nontorsion packet multiset, and the alternating cycles at orders above \(3H\). The last assertion also holds at any order for which the active centres are finite nonflex.

**Computed.** The box-11 packet factoring finished. The 57-row packet table retains the multiple-type fibres for the next exact comparison. The independent small-range replay passed. The two determinant-six torsion enumerations are partial. The completed determinant-nine tests leave the 14 recorded orbits.

**Open.** The factors supporting different finite packet multisets require a comparison beyond the shared-slot proof. Finite-order exceptional centres can make different multipliers equal as points, even when their first-coordinate derivatives differ. The all-origin case with a nonrational tangent, the exceptional torsion orders in alternating cycles, noncyclic characteristic-zero centres and arbitrary actual tags remain. The one-variable description covers \((W,O)\) in the given bounded basis. Cyclicity of a good residue group alone does not bound the basis change that puts a chosen residue basis in that form. No sector exclusion follows yet.

**Next step.** Replay the direct checker and reproduce the multiple-type table. For each of its 57 factors, determine whether (1) is torsion by using good-prime reductions and exact multiplication in \(\mathbb Q[Z]/(G)\). For finite-order fibres, complete the row join on residue types first and then lift each entry to the integers in the box. On the nontorsion fibres discard arrays with an origin or a single packet multiset by §4, solve \(E=-sD\) over the centre field and compare the quadratic terms on the remaining integral labels. The following commands use Python with SymPy and python-flint.

```bash
cd classical/coupled-packets
scratch="$(mktemp -d)"
export SYMPY_GROUND_TYPES=flint
nice -n 19 "$PYTHON" -B part8_centres.py 11 --factors-only > "$scratch/centre-factors-11"
awk 'NR > 2 {s=$0; if (gsub(/\), \(/,"",s)>1) print}' \
  "$scratch/centre-factors-11" > "$scratch/heterogeneous-factors"
cmp "$scratch/heterogeneous-factors" part8_heterogeneous_factors.txt
nice -n 19 "$PYTHON" -B part8_direct.py
```
