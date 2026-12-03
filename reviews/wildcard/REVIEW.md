# Referee report on `exotic/wildcard` (grid counting, fixed-twist search, Gram certificates)

Independent referee report on [the wildcard report](../../exotic/wildcard/REPORT.md) and its scripts `check_gram.py` and `grid_search.py`. That folder was only read, not changed. All four claims check out. I found **no clear defects (category a)**. There is one fixable gap in the statement of the rank criterion (b), a few weak concerns (c) and some optional remarks (d). Both of the report's own scripts pass. My four scripts in this folder reproduce or test every load-bearing step independently.

| Claim | Verdict | Level after this review |
|---|---|---|
| 1. \(O(Z^{4/3+\varepsilon})\) ordered \(k\times\ell\) grids, and the density inequality | **Correct as stated.** Two wording repairs. | Written proof, refereed here. Depends on Heath-Brown 1997 Thm 1 and the divisor bound |
| 2. Search on a fixed twist: completeness and inverse formula | **Correct as stated.** Make the \(s>0\) sign normalisation explicit. | Written proof, refereed here. Identities checked symbolically, independent brute-force control |
| 3.1 Rank ≥ 4 criterion (\(K\ge14\)) and rank ≥ 3 criterion (\(K\ge6\)) | **Correct with one repair:** state the floor lemma for arbitrary points | Refereed here, conditional on three prior statements (listed in §3) |
| 3.2–3.3 Rank-2 and rank-3 witnesses; the overlap cut | **Correct as stated.** Exact arithmetic. One summary sentence should be narrowed. | Exact computation plus written proof, conditional on the local formulas |
| Sibling's rank-2 solution of the full leading-order model | **Consistent** with §3.2–3.3 | See §4.4 |

## 1. Counting from one rectangle

**The source.** I read [Heath-Brown, *The density of rational points on cubic surfaces*, Acta Arith. 79 (1997) 17–30](https://doi.org/10.4064/aa-79-1-17-30), pp. 17–19. The counting function there is \(N_F(P)=\#\{x\in\mathbb Z^4: F(x)=0,\ |x|\le P\}\), with \(|x|\) the **Euclidean** length. It counts **all integer vectors, not only primitive ones**. \(N^{(0)}(P)\) removes the points lying on some rational line contained in the surface. Theorem 1 states the following. Let \(F\) be a non-singular integral cubic form whose surface contains 3 rational coplanar lines. Then \(N^{(0)}(P)\ll P^{4/3+\varepsilon}\), with the implied constant depending only on \(F\) and \(\varepsilon\). The paper reduces to primitive vectors only inside the proof ("the stated result easily follows").

The report's use is correct on each point the brief asked about:

- **Coverage.** Take \(F=a^3+d^3-b^3-c^3\), the Fermat form after the sign change \((b,c)\mapsto(-b,-c)\). It is non-singular. Its rational lines are \(\{a=b,\ d=c\}\), \(\{a=c,\ d=b\}\) and \(\{a=-d,\ b=-c\}\), and all three lie in the plane \(a+d=b+c\). They are the only rational lines on the surface: a rational point on a non-rational line among the 27 lies on one of these three anyway.
- **Imprimitive points.** Theorem 1 already counts them, and in any case \(\sum_g N^{(0)}_{\rm prim}(Z/g)\) converges since \(4/3>1\).
- **Box versus ball.** Roots \(\le Z\) give \(|x|\le2Z\).
- **Uniformity.** The constant depends on \(F\) and \(\varepsilon\) only, and \(F\) is fixed here.
- **Excluded points.** Pairwise distinct positive entries avoid all three lines. Distinctness kills the first two, positivity the third.

**Completion argument.** It is correct. A new row needs \((c_{i1},c_{i2})\) with \(c_{i1}^3-c_{i2}^3=c_{11}^3-c_{12}^3\ne0\), and a new column is the same with rows and columns swapped. The parametrisation \(b=a+t\), \(t\mid g\), \(g=t(3a^2+3at+t^2)\) gives at most \(\tau(|g|)\) solutions, and \(|g|<Z^3\). The first row and first column determine the grid. The gap is never zero, since it is a difference of two distinct entries of the first rectangle.

**Density inequality.** It is correct. Two columns with distinct levels share at most \(\tau(|g|)\le D_Z\) cube rows. Distinct row levels make the pairs \((c_{ij},c_{ij'})\) distinct across rows. Cauchy–Schwarz gives \(E^2/k\le\sum e_i^2=E+\sum_{j\ne j'}(\text{common rows})\). The consequence \(E\le k+\ell\sqrt{kD_Z}\) follows from \(\sqrt{x+y}\le\sqrt x+\sqrt y\). The square-root version with \(b^2-a^2=(b-a)(b+a)\) is also fine.

**Transfer to semi-magic squares** (remark d). This should be said explicitly in the report. Every \(3\times3\) semi-magic square is \(M_{ij}=e_{j-i}+o_{j+i}\), with indices mod 3, by the Birkhoff decomposition into the three even and three odd permutation matrices. Reindexing \((i,j)\mapsto(j-i,j+i)\) is a bijection of cells onto an additive grid \(P_k-Q_l\). Both spaces have dimension 5. Hence the count of squares of nine distinct positive cubes is at most the count of ordered \(3\times3\) grids, and the corollary holds.

**Literature.** I found no published statement of the grid corollary. Searches covered counts of magic or semi-magic squares of cubes or squares, additive grids of cubes, and applications of Heath-Brown's bound. They surfaced only:

- Heath-Brown's own corollary: \(O(x^{4/9+\varepsilon})\) integers up to \(x\) with two representations as a sum of two cubes.
- Rome–Yamagishi's circle-method existence of \(n\times n\) magic squares of \(k\)-th powers for large \(n\). This is a different regime.
- The algebraic geometry of \(3\times3\) magic squares of squares (arXiv 2609.09351). It has no counts.
- Lower-bound and asymptotic counts of ordinary magic squares.

I did not find an improvement of the exponent \(4/3\) for \(x^3+y^3=z^3+w^3\). If one exists, the grid bound improves with it. The corollary is an immediate consequence of Heath-Brown's theorem and the divisor bound, so I recommend presenting it as an **elementary corollary**, not as a new theorem. The report's sentence "Priority for the grid corollary has not been established" is the right calibration.

**Wording repairs** (b, trivial):

- "The three rational lines … come from pairing opposite entries": they come from the **three pairings** of the four rectangle entries. Only one of them pairs diagonally opposite entries, and it carries signs.
- Cite the counting function as Heath-Brown's \(N^{(0)}\), all integer vectors with Euclidean norm \(\le P\), so that readers can check the imprimitive claim directly.

## 2. The search on a fixed twist

**Identities, proved symbolically** (`verify_identities.py`, sympy). All are polynomial identities in \(P_i,Q_j\) with \(M_{ij}=P_i-Q_j\):

- every cell mark \((4u,4L)\) satisfies \(D=L^2-4u^3=E_2^2-4SE_3\);
- on **all six** transversals, \(y_ay_b+y_ay_c+y_by_c=-16D\);
- on all six transversals, \(y_a+y_b=-8c^3\), with \(c^3\) the product of the two values defining the third cell's line coefficient. The sign is the same on even and odd transversals, so \(y+z\ne0\) for positive roots.
- the inverse \(A_iB_j/v_{ij}=T^2c_{ij}^2/s^{10}\);
- every even and odd permutation of \(S_3\) agree in exactly one place, so the even × odd array is a bijection onto the cells.

Completion uses the unique real cube root. In 200 random positive real grids with distinct roots, the regime where no rational example exists, completion of all 18 (transversal, cell) cases and root recovery from abscissae alone agree to \(2\cdot10^{-58}\).

**Completeness proof.** It is correct. Suppose a grid with positive roots has all nine marks in the list, normalised by \((x/s^2,y/s^3)\) with \(s>0\). Then:

- its four upper-left marks in the even × odd array are visited;
- each completion returns the true third ordinate, since \(y+z\ne0\) and the abscissa is unique;
- the inverse returns the primitive root grid, and the scale \(s\) changes by \(\lambda^2\) under \(c\mapsto\lambda c\);
- the final check accepts the grid.

**Soundness.** Every output is re-derived from its own roots, so it is sound.

**Independent control** (`search_control.py`). The script enumerates by brute force every ordered primitive positive additive grid with roots \(\le34\) and \(D\ne0\): 66,241 grids in 5,849 sextic classes. They include 72 grids with six distinct roots, built from \(3367=15^3-2^3=16^3-9^3=34^3-33^3\). No rational grid of nine distinct cubes is known, so all controls repeat some value. For each class, the search receives:

- all marks, computed from their definition in my own code;
- their negatives;
- chord-sum decoys.

Every brute-force grid is returned. The 396 extra outputs are genuine grids with larger roots whose marks happen to lie in the list, and each was verified. The distinctness filter returns nothing.

**Weak concerns (c) and remarks (d).**

- (c) **Sign normalisation.** Completeness is relative to the \(s>0\) normalisation. If the list contains only the negated marks, the search finds nothing: on the report's own control it returns 36 grids normally and 0 with the marks negated. The cause is that the final coordinate check fixes the sign of \(s\). Lists from a coefficient box or a height ball are closed under negation, so the stated use is unaffected. For the `points` input, either say "closed under negation" or test both signs.
- (d) `read_points` raises `TypeError` if a `basis` point has finite order at most its bound, because \((x,-y)\) is taken of the identity. The documented contract (basis of the free part, torsion separate) excludes this. A one-line guard would help.
- (d) The \(O(N^4)\) count is in the arithmetic model, as the report says. It is fine.

## 3. Rank criteria (§3.1)

**Each prior input is used within its hypotheses.**

1. **Diagonal**, from the earlier cube attack's Gram report as corrected by its referee: \(\hat h(P_i)-(K+X_i)\in[-0.5216,0.36621]\), or \([-0.50571,0.36621]\) for \(D<0\). The report uses \([-0.522,0.367]\). The bound is cell-intrinsic: \(\hat h(P_i)=\sum_v\hat e_i(v)+\Xi\). It therefore holds with the **global** nine-cell \(K\) and \(X_i\). This attack's [same-axis referee](../sameaxis/REVIEW.md) re-certified these constants.
2. **Transversal pairing**, the earlier referee's safe interval: \(2\langle P_a,P_b\rangle-A^{\rm fin}_c-2x_{\infty,c}\in[-4.504,2.825]\). This gives \(|\langle P_a,P_b\rangle|\le X^{\rm line}_c+2.252\). Place by place, the excess over the line minimum is at most the excess over the global minimum. So \(b=(X+2.255)/(K-0.522)\) is valid.
3. **Formal-group floor**, \(\hat h(Q)\ge K_{\rm fg}-0.354\) for rational \(D>0\) and \(K_{\rm fg}-(\log2)/3\) for \(D<0\). The earlier sources state it for non-identity combinations of the **three marks of one line**. The wildcard report applies it to \(P\pm P'\) for two cells on a common axis, which lie on no common line. The proof covers this verbatim. Each counted prime contributes \(\ge k_p\log p\) by the formal-group filtration, which is closed under \(\pm\). The lower bounds at \(2\), \(3\) and \(\infty\) hold for every rational point \(Q\ne O\), and the other places contribute \(\ge0\). **Repair (b):** state the lemma explicitly as follows. If \(Q\in E_d(\mathbb Q)\setminus\{O\}\) lies in the formal group of level \(\ge k_p-v_p(d)/6\) at every prime of a set \(S\) of primes \(\ge5\), then \(\hat h(Q)\ge\sum_{p\in S}k_p\log p-0.354\). Then define \(K_{\rm fg}\) from the minimum over all nine cells, or over the two cells used. Recomposing the earlier referee's component bounds gives \(0.35308\le0.354\) (`verify_rank_criterion.py`).
4. **Non-identity.** \(P+P'=O\) iff \(P'=-P\), and \(P-P'=O\) iff \(P'=P\). Both force equal abscissae. Distinct abscissae therefore make both the sum and the difference non-identity, including under \(y\mapsto-y\). The parallelogram law then gives \(|\langle P,P'\rangle|\le(\hat h(P)+\hat h(P')-F)/2\), which is the report's \(a\).

**Choice of seven cells.** It is correct. Along a row, \(u^3=R^3(A+x)(A+y)/A\) (checked symbolically), and \(f(A)=f(B)\) iff \(A=B\) or \(AB=xy\). The middle row has \(xy<0\). The largest row has \(|x|,|y|<\min(A,B)\). In the smallest row, the three products \(A_1A_2<A_1A_3<A_2A_3\) are distinct. Hence there is at most one coincident row pair and one coincident column pair, and two deletions in different rows and columns always cover them. Each colliding pair offers two choices of cell, and at most one is excluded by each constraint. The result is 10 axis pairs and 11 transversal pairs. An exhaustive check of 1,228,480 distinct positive additive value grids (shifts \(\le30\)) confirms all of this: 16,192 grids have a coincidence, and 98 have both a row and a column coincidence. The phrase "away from the top left corner" plays no role in the argument and can be dropped.

**Trace inequality and arithmetic.** \((\operatorname{tr}C)^2\le\operatorname{rank}(C)\operatorname{tr}C^2\) with \(\operatorname{tr}C=7\) gives rank \(>3\) iff \(10a^2+11b^2<14/3\). The bounds \(a\le(0.575K+0.544)/(K-0.522)\) and \(b\le(0.05K+2.255)/(K-0.522)\) are the worst case of the hypotheses. Both decrease in \(K\). At \(K=14\): \(a=0.63763\), \(b=0.21925\), and \(10a^2+11b^2=4.5945<4.6667\). The exact threshold is \(K\ge13.43\). **Sensitivity (c).** With the earlier Gram report's own proven floor \(K_{\rm fg}-0.5216\), the threshold becomes \(K\ge14.06\). The constant "14" therefore depends on the earlier referee's sharpened \(0.354\). **Rank three:** strict diagonal dominance holds for \(K>5.5911\), so \(K\ge6\) suffices.

**Exact conditionality.** The rank-four criterion is conditional on (1) the diagonal interval, (2) the transversal safe interval, and (3) the floor constant \(0.354\). All three were refereed in the earlier attack, and (1)–(2) were re-certified by this attack's same-axis referee. The constant \(0.354\) itself comes from the earlier referee's sharpened argument, and I only recomposed its arithmetic. It also uses \(D\ne0\), which the earlier attack proved for physical grids. The rank-three criterion needs only (1) and (2). Using the optional same-axis cap \((|H_{ij}|+0.3475)/(K-0.522)\) adds a dependence on the same-axis formula, which is refereed in this attack. The scope is narrow (c): the criterion applies only to squares whose common good-prime depth dominates. It is a sufficient condition and gives no height cap.

## 4. Witnesses and cuts (§3.2–3.3)

### 4.1 Local records
I recomputed all three records independently (`verify_records.py`). Depths come from the line formula \(t(P_a)=4b^3c^3/D\), required to agree on both transversals through each cell. \(D\) is computed from line coefficients and agrees on all six transversals. Bonuses come from the refereed same-axis formula.

| Record | Result |
|---|---|
| \(p=73\) | Every unit is a cube residue, \(v(D)=6\), all depths 1, no excess and no bonus. It contributes \(I_9\) with \(K_{\rm fg}=1\). |
| \(p=31\) | \(v(D)=6\). Depth 1 occurs only at the chosen cell, which reaches all nine cells by cyclic shifts. Excess 1 appears exactly on the two disjoint pairs opposite it. Six axis pairs carry positive bonuses, and these average to zero. |
| \(p=13\) | \(D\) is a unit, all depths are 0, and the bonus is 1 exactly on same-row pairs. Transposition moves it to columns. |

The phase action \(I+J\otimes I+I\otimes J\) is invertible mod 3: \(N^2\ne0\) and \(N^3=0\). The report's reason, that the two terms commute and each squares to zero, is correct.

I averaged the phase couplings by **exact enumeration of all \(3^9\) label assignments** with arbitrary base offsets, not by the report's component argument. Every non-coupled pair has agreement probability exactly \(1/3\).

### 4.2 Witnesses
Rebuilt independently, every one of the 45 entries is reproduced exactly for both the rank-2 and the rank-3 witness. All coupling probabilities lie in \([0,1]\). In each witness the nine vectors are distinct up to sign and generate \(\mathbb Z^r\), so the common floor \(q\ge K_{\rm fg}=1\) holds on all nonzero combinations. Scaling preserves this. The relaxation claim is therefore correct.

The cause is a structural looseness of the relaxation (c). Same-axis entries cost nothing on the diagonal, because record \(C\) carries depth 0. The report's own budget \(B_1\le\log|a-b|\), \(B_\omega\le\log(a^2+ab+b^2)\) would constrain them. I re-derived that budget from \(y-y'=8G\) and \(L^2-4u^3=D\), which give \(v_p(G)=v_p(u-\zeta_0u')+2r-v_p(L+L')\) and \(v_p(Y+Y')\ge-3h\), and it is correct.

### 4.3 Overlap cut
The derivation is correct. The type-1 mass is \((W+2g_i)/3\), and the overlap is at least \(\max(0,2g_1+2g_2-W)/3\). The earlier report's corrected L2 statement (deep root \(\zeta=1\) for type 1) gives \(P_a+P_b\in E_{\ge3h}\) at a single-pole prime. Closure of the formal filtration then gives depth \(\ge3h\) for the four-term word, and the floor lemma of §3 finishes the argument.

For the rank-2 witness the cut is violated at **six of the nine cells**, those in rows 0 and 2. At \(00\): \(W=399\), \((g_1,g_2)=(330,336)\), the requirement is \(934-0.354\), and the word has \(q=1\). The report shows only \(00\). It holds trivially at the three middle-row cells, which have \(g=0\). For the rank-3 witness the cut adds nothing.

**Summary wording (b).** "A stronger, phase-sensitive floor excludes the rank-two witness" is accurate for **this witness and its decomposition**, and the body says so. The summary should say "this witness" and point to §4.4, so that it does not suggest the phase-sensitive model excludes rank two.

### 4.4 Consistency with the sibling's rank-two solution
The sibling's rank-2 solution has rows constant at \((e,e,e+f)\), with \(e,f\) orthonormal. It is certified in `classical/gram-cone/certificates.py` against all 10,035 words of `reviews/gramrank2/check_model.py`. It differs from the wildcard witness in three ways:

- **No common pole.** Its common floor is zero.
- **Same-axis pairs are not modelled.** Those scripts check only the diagonal and the 18 transversal pairings.
- **Identity escapes.** It passes the phase-sensitive words by allowing escapes: words with \(q=0\) are treated as exact relations. In particular, the four-term overlap word vanishes identically at **all nine** cells (`verify_records.py`).

The wildcard cut assumes a non-identity combination and explicitly leaves "a separate branch" for exact identity. The two statements are therefore **consistent**. The leading-order model, phase-sensitive words included, is feasible at rank two, but only on the identity branch or with coincident vectors. The relaxed cone with only the common floor is feasible at rank two with distinct vectors.

A suggested next cut (d): on that branch, a same-axis pair with equal leading vectors must differ by torsion in an exact realisation. When \(E_d(\mathbb Q)_{\rm tors}=0\), that means equal marks, which the §3.1 abscissa lemma allows for at most one row pair and one column pair. Combined with the finitely many classes with torsion, this could close the coincident-vector part of the identity branch. The four-term relations need their own treatment.

## 5. Other remarks (d)

- The report says the same-axis formula has "yet to be independently refereed in this project". That is now outdated: [`reviews/sameaxis/REVIEW.md`](../sameaxis/REVIEW.md) refereed it, with no defects affecting the conclusions. The stronger individual floors still rest on the earlier attack.
- `check_gram.py` and `grid_search.py --self-test` both pass. Neither wrote anything into the source folder.

## Safe statements

1. **(Refereed here; inputs: Heath-Brown 1997 Thm 1 and the divisor bound.)** For fixed \(k,\ell\ge2\) and \(\varepsilon>0\), the number of ordered additive \(k\times\ell\) arrays of pairwise distinct positive integral cubes with all roots \(\le Z\) is \(O_{k,\ell,\varepsilon}(Z^{4/3+\varepsilon})\). In particular, \(3\times3\) semi-magic squares of nine distinct positive cubes with roots \(\le Z\) number \(O_\varepsilon(Z^{4/3+\varepsilon})\). For an additive table with distinct row and column levels, \(E^2/k\le E+\ell(\ell-1)D_Z\). Present this as an elementary corollary; no prior statement was found.
2. **(Refereed here; polynomial identities verified symbolically; no height input.)** For \(d\ne0\) and a finite list \(L\subset E_d(\mathbb Q)\), `grid_search.py` returns exactly the ordered primitive positive root grids whose nine marks, normalised with \(s>0\), lie in \(L\). Completeness also holds for symmetric lists in either normalisation. Search cost is \(O(|L|^4)\) arithmetic operations with \(O(|L|)\) storage.
3. **(Refereed here, conditional on the earlier attack's diagonal interval, transversal safe interval and floor \(K_{\rm fg}-0.354\), and on \(D\ne0\).)** For a positive grid of nine distinct roots, write \(X=\max_iX_i\). If \(K\ge14\), \(X\le K/20\) and \(K_{\rm fg}\ge19K/20\), the nine marks span rank \(\ge4\). If \(K\ge6\) and \(X\le K/20\), they span rank \(\ge3\). With the earlier report's own floor constant \(0.5216\) in place of \(0.354\), replace \(14\) by \(15\).
4. **(Exact computation; conditional on the earlier refereed transversal formula and this attack's refereed same-axis formula.)** The cone of nonnegative combinations of \(p\ge5\) local leading matrices, together with the common floor alone, contains Gram matrices of rank 2 and rank 3 at every scale. The phase-overlap cut, which additionally uses the earlier deep-root statement, excludes the displayed rank-2 decomposition at six cells and adds nothing for the rank-3 witness. The leading-order model with all 10,035 phase-sensitive words admits rank 2 on the identity branch. That branch remains open.

## Replay

Run from this folder, with `nice -n 19`. `verify_identities.py` needs a Python with `sympy`; the others need only the standard library.

| Command | Checks | Runtime |
|---|---|---|
| `python3 -B verify_identities.py` | Symbolic identities and high-precision distinct-root control | about 1 s |
| `python3 -B verify_rank_criterion.py` | Thresholds and the exhaustive seven-cell lemma | about 10 s |
| `python3 -B verify_records.py` | Records, witnesses, overlap cut and sibling words | about 4 s |
| `python3 -B search_control.py 34` | Brute-force completeness control | about 45 s |

The recorded outputs are in the matching `.out` files.
