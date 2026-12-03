# Magic squares of squares in the same owner's earlier attack

- **Standard geometry.** The projective root variety of \(3\times3\) magic squares of squares is an integral surface of degree 64 in \(\mathbf P^8\).
- **Lean-checked reduction.** Its entries, after rearrangement, are \(m+ia+jb\) for \(i,j=-1,0,1\), where \(m=e^2\). The four distinct absolute offsets \(|a|,|b|,|a+b|,|a-b|\) must each occur in an opposite pair about \(m\).
- **Axis dictionary.** An axis with parallel step \(D\) and transverse step \(S\) gives three doubles on \(E_n:y^2=x^3-n^2x\), with \(x_i=(m+iS)/k^2\) and \(|D|=nk^2\), \(n>0\) squarefree. The rational torsion is \((\mathbf Z/2)^2\).
- **Rank floor from the literature.** Heard's rational theorem gives marked rank at least two on each physical axis. Each marked rank is therefore two or three.
- **Written geometry with Lean-checked identities.** After quadratic normalization the three marks on each axis lie on the abscissa-progression surface in \(E^3\), where \(E:y^2=x^3-x\) has CM by \(\mathbf Z[i]\) and \(j=1728\).
- **Written geometry with Lean-checked identities.** The six marks on both axes lie on an irreducible surface in \(E^6\). Its abscissae are \(r+it\) and \((r+j)/t\), with \(r=m/b\) and \(t=a/b\).
- **Written finiteness.** For any fixed squarefree step class there are finitely many primitive boards at all heights.
- **Lean-checked height floor.** Put \(b_n=4n(6/\gcd(6,n))^2\), \(T_n=(b_n+1)^2+b_n^2\), and \(K_n=\sqrt{T_n}\). The normalized duplication-limit height of a nontorsion rational point is at least \(\log(T_n)/16\).
- **Written independence theorem with Lean-checked inputs.** On either axis the three marks are independent if \(2e^2\le K_n^7\). The same cutoff applies to the three largest reduced squares on the separate lines. The relations of coefficient magnitudes \((1,2,3)\), \((1,2,5)\) and \((3,4,5)\) are excluded at every height.
- **Written sharper cutoff with a Lean-checked gap.** Let \(p\) be the largest odd prime of \(n\), or 1 if none. With \(b=b_n\), \(F^2=b^2+\max\{b+1,((p^2+1)/2)^2\}^2\) and \(H^2=b^2+(b+(32b^2)^{1/3})^2\), independence holds if \(2e^2\le F^6\max(F,H)\).
- **Written support criterion with Lean-checked local and lattice estimates.** Put \(\rho=\log(2e^2)/\log K_n\). In marked rank two, the part of \(|S|\) supported on the primes of \(D\) is less than \(\max(9\rho^4/4,128\rho^2/(3\sqrt3))\). In particular the step supports are incomparable when both axes have rank two.
- **Written chord identity.** For two marks \(P,Q\) on the same axis, on the integral physical model, \(B(P+Q)B(P-Q)=|x(P)-x(Q)|\), where \(B\) is the square root of the reduced abscissa denominator.
- **Written counting theorem.** Primitive boards with center root at most \(E\) number \(O(E^{3/8}(\log(2E))^{12})\) up to symmetry. The count with at least one rank-two marked axis is \(o(E^{2/7})\).
- **Written exceptional-curve results with Lean-checked identities.** A curve through a real admissible lift that projects to a line or conic, or has a constant elliptic relation supported on at most two coordinates, lies in no coset of codimension at least two.
- **Review deduction, written and pending independent review.** The sharp generic Habegger index of the six-mark surface is \(s_0=2\). The generic bounded-height range is marked rank at most \(6-s_0=4\), which includes two rank-two axes.
- **Open for this reduction.** Effective height constants, the remaining anomalous curves through physical points, and the joint rank-five and rank-six arithmetic remain to be treated.

