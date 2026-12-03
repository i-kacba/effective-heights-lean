# Stage III for magic squares of squares

**Refereed.** A magic square of nine distinct integer squares has at least one independent principal axis. The count with **both** axes dependent is zero at every height, including on every relation locus. **Proved here from the refereed counts.** Among oriented primitive boards with **exactly one** dependent axis and central root at most \(E\), at most \(2^{7160}E^{1/10}\) lie outside the one-axis union below. Existence of a board with axis ranks \((2,3)\) remains **open**. [Squares theorem, §§4–5](../../squares/THEOREM.md) · [Exclusion referee, §§6–7](../../reviews/squares-theorem/REVIEW.md) · [Stage III count referee](../../reviews/general-theorem/REVIEW-5C.md)

## Which dependence is counted?

**Setup (refereed).** Write the squared entries in additive order as \(m+iS+jD\), \(i,j=-1,0,1\), where \(m=e^2>S+D\) and \(S>D>0\). Counts are for this oriented chamber, with positive primitive roots and \(e\le E\), \(E\ge2\). Scaling the roots preserves the marked ranks. A progression \(u^2,v^2,w^2\) of step \(a\) gives the mark \((v^2,uvw)\) on \(E_a:y^2=x^3-a^2x\). The three progressions with step \(D\) give the row marks \(P_i^D\), and the three with step \(S\) give the column marks \(P_j^S\). Write \(r_D,r_S\) for the ranks of the subgroups these triples generate over \(\mathbf Z\). They consist of rational doubles, so their relations modulo torsion are exact. Every mark is nontorsion. [Grid instance, §3](INSTANCES.md#3-magic-squares-of-squares) · [Squares referee, §2](../../reviews/squares-theorem/REVIEW.md)

| Rational boards under consideration | Statement and evidence |
|---|---|
| The full six-mark list, or the eight-mark list including the central marks of steps \(S-D,S+D\) | **Refereed, Theorems 5a and 5c.** For every \(\eta>0\), dependent boards outside an explicit finite union of proper relation loci lie in a fixed Serre-thin set and number \(O_\eta(E^\eta)\). Dependence of the full list means dependence in at least one block of equal squarefree step class after untwisting. The union includes mixed words in such blocks. [Theorems 5a and 5c](THEOREM.md) · [Grid referee](../../reviews/general-theorem/REVIEW-INSTANCES.md) · [5c referee](../../reviews/general-theorem/REVIEW-5C.md) |
| \(r_D\le2\) and \(r_S\le2\) | **Refereed, squares exclusion theorem.** Zero boards, for every \(E\), regardless of whether the two classes coincide. This supersedes both the Stage III exception count in this sector and the comparison of the two rank-two boxes with the norm-74 pair sieve. The standalone written proof includes the lower ranks and needs no sieve. [Exclusion referee, verdict and §6](../../reviews/squares-theorem/REVIEW.md) |
| Exactly one of \(r_D,r_S\) is below three | **Proved here by restricting the refereed counts.** The same numerical bounds hold outside the smaller union of pure axis words specified below, even when the two classes coincide. [Strict boxes and small-class counts, (S2a)–(S3)](INSTANCES.md#3-magic-squares-of-squares) · [5c referee, §§3–4](../../reviews/general-theorem/REVIEW-5C.md) |

**Scope (refereed).** With distinct principal step classes the two triples belong to different quadratic character spaces. With equal classes, even \(r_D=r_S=3\) leaves open whether the spans of the two triples intersect modulo torsion. The eight-mark list also tests relations involving the diagonal marks. The simultaneous-axis exclusion leaves both kinds of dependence under the full Stage III estimate. The local theorem alone allows \((1,3)\) as well as \((2,3)\), up to exchange. Adding Heard’s separate Theorem 1.1 rules out \((1,3)\). The squares referee checked the statement of that working paper only. The counts here require no input from Heard. [Character splitting](INSTANCES.md#3-magic-squares-of-squares) · [Exclusion referee, §6](../../reviews/squares-theorem/REVIEW.md) · [Heard, Theorem 1.1](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf)

## The explicit one-axis union

**Refereed inputs.** Set \(n_a=\operatorname{sf}(a)\), the positive squarefree part of the step. Theorem 5a gives the finite-word alternative. For the square count, Theorem 5c uses full rational 2-descent on the congruent-number twists, with ambient rank at most \(2\omega(2n_a)\) (where \(\omega\) counts distinct primes), and the fact that two specified invariant abscissae recover the oriented board. For fixed \(0<\delta\le1\), boards with a principal class \(n_a\le E^\delta\) number at most \(E^{\delta+o(1)}\) by elementary packing. Smith’s rank moments give \(O_\delta(E^\delta)\) with an uncomputed constant. At the two numerical cutoffs below, (S2a) bounds this event for either principal axis in one count. For \(n_a\ge e^\delta\), (S3) applies to the three marks of that step on their own curve, independently of any other marks of the same class. At marked rank \(r=1,2\) it gives an exact nonzero word of norm at most
\[
 B_1(\delta)=\lceil\sqrt{2/\delta}\rceil-1,\qquad
 B_2(\delta)=\lceil4/(\sqrt3\,\delta)\rceil-1 .
\]
Dividing by the coefficient gcd preserves exactness. On a physical axis every primitive relation has even coefficient sum and at least one coefficient of absolute value five or larger. [Square instance, (S1)–(S3)](INSTANCES.md#3-magic-squares-of-squares) · [5c referee](../../reviews/general-theorem/REVIEW-5C.md) · [One-axis norm and parity referee, §§4–5](../../reviews/squares-theorem/REVIEW.md)

**Sector count (proved here from these inputs).** For prescribed \(\eta>0\) put \(\delta=\min(1,3\eta/4)\). Take the union \(U_{\rm ax}(\delta)\) of the loci
\[
 W_{a,c}=\left\{\sum_{i=-1}^{1}[c_i]P_i^a=O\right\},
 \qquad a\in\{D,S\},\quad c\in\mathbf Z^3\ \text{primitive up to overall sign},
\]
over \(r=1,2\) and the words with \(5\le\|c\|_\infty\le B_r(\delta)\) and even coefficient sum. These are proper algebraic loci on the root chart by generic independence. For concrete equations, normalize the central root to 1, use the three displayed progression marks on the curve of step \(a/e^2\), and evaluate the word by the group law. Both signs of each coefficient are allowed. The union uses one triple at a time.

A board in the one-dependent-axis sector outside \(U_{\rm ax}(\delta)\) must have \(n_a<e^\delta\le E^\delta\) on its dependent axis. Otherwise that triple supplies a word in the union. Applying the existing small-class count proves \(O_\eta(E^\eta)\) for the two choices of dependent axis together. In particular the following bounds hold for every \(E\ge2\). They also hold for the full dependent list outside its own, larger union. [Refereed small-class count and numerical boxes](../../reviews/general-theorem/REVIEW-5C.md) · [Exact constants script](instances.py)

| \(\eta\) | \(\delta\) | \(B_1\) | \(B_2\) | One-dependent-axis boards outside \(U_{\rm ax}(\delta)\) |
|---|---|---:|---:|---:|
| \(1/10\) | \(3/40\) | 5 | 30 | \(\le 2^{7160}E^{1/10}\) |
| \(1/100\) | \(3/400\) | 16 | 307 | \(\le 2^{178361}E^{1/100}\) |

**One-axis sieve (refereed computation).** At rank two one can further restrict the words of norm at most 74 to the recorded one-axis sieve survivors. Of 176,213 primitive magnitude profiles through 74, 20,349 pass the tests through \(p=947\). Each still has to satisfy the norm-five condition and the applicable box above. Whether any surviving profile occurs on a physical board is **open**. [Profile records](../../squares/effective/single-axis-74.csv.gz) · [Independent replay, §4](../../reviews/squares-22/REVIEW-PART3.md)

**Restrictions on a board in the sector (refereed).** If \(r_D=2\), its primitive relation \(c\) is unique up to sign. Write \(n=n_D\), \(b_n=4n(6/\gcd(6,n))^2\), \(\kappa(n)=\sqrt{(b_n+1)^2+b_n^2}\), and \(\rho=\log(2e^2)/\log\kappa(n)\). At every class and height it satisfies
\[
             5\le\|c\|_\infty<2\rho/\sqrt3,\qquad
             \sum_i c_i^2<3\rho^2 .
\]
For **any** singular \(D\)-axis, including marked rank one, the opposite common pole depth satisfies
\[
 K_S=\tfrac12\log\!\left(\frac{S}{\prod_{j=-1}^1\gcd(m+jD,S)}\right)>0.23\log e .
\]
The depth estimate assumes \(e\ge65\), which every physical primitive board satisfies. Exchange \(D,S\) for a dependent column triple. The coefficient estimate uses the dependent axis’s own class. A lower bound for its own depth proportional to \(\log e\), or an absolute upper bound for its primitive rank-two word, remains **open** in this sector. [Squares theorem, §§3 and 5](../../squares/THEOREM.md) · [Referee, §§5–7](../../reviews/squares-theorem/REVIEW.md)

**Rank-one specialization (proved here by substitution).** Without Heard’s input, a hypothetical rank-one triple has two independent relations. Theorem 1 with \(\gamma_1=1\), the refereed mark height ceiling \(h<\rho f(n)\), and the minimum bound \(M\ge f(n)=\tfrac12\log\kappa(n)\) give a choice of two independent primitive words, each of norm \(<\sqrt\rho\). The norm-five lower bound applies to each. In rank one this bounds selected words in a rank-two kernel. [Theorem 1 and referee](../../reviews/general-theorem/REVIEW.md) · [Class floor and mark ceiling, §3](../../squares/THEOREM.md) · [Squares referee, §5](../../reviews/squares-theorem/REVIEW.md)

## One union for all exponents

**Refereed, unconditional.** For either full mark list there is one finite union \(Z_*\) of proper relation loci outside which the dependent count is \(O_\eta(E^\eta)\) for **every** \(\eta>0\). Bruin–Thomas–Várilly-Alvarado prove that the square root surface has only finitely many geometric curves of genus zero or one. Choose a word for each such curve occurring as a component of a relation locus meeting the chart. For each prescribed exponent the other curve components of its explicit union have finitely many rational points by Faltings on their normalizations. The defining words of \(Z_*\) are unknown. [Fixed-union referee, §3](../../reviews/general-theorem/REVIEW-EXTENSIONS.md) · [Bruin–Thomas–Várilly-Alvarado, Theorem 1.5](https://arxiv.org/abs/1912.08908)

**What the exclusion identifies (proved here).** For any nonzero axis words \(c,c'\), the physical rational part of \(W_{D,c}\cap W_{S,c'}\) is empty. The norm-five lemma also makes every individual pure locus of primitive norm at most four empty of physical rational boards. Such loci can be discarded in counting. The geometry of a complex intersection and the words required in \(Z_*\) are undetermined by the exclusion. For the one-dependent-axis sector alone, the same finite-curve argument can choose words solely from the pure unions \(U_{\rm ax}(\delta)\). Every low-genus component occurring in any such union can be covered by one of its pure words. For each exponent Faltings applies to the remaining curve normalizations over fixed fields of definition. The singular points of those curves and the point components form a finite set. Which pure words must actually be retained, and whether a physical \((2,3)\) board exists, remain **open**. [Exclusion referee](../../reviews/squares-theorem/REVIEW.md) · [Fixed-union criterion and its proof](../../reviews/general-theorem/REVIEW-EXTENSIONS.md)

**Scope of the count (refereed comparison).** The \(O_\eta(E^\eta)\) estimates above count the complement of the stated unions. The instance report also records the same owner’s earlier \(o(E^{2/7})\) count for boards with a rank-two axis, including points on those loci, as prior written work whose proof the cited review did not check line by line. An all-board subpower estimate for this sector remains **open**. [Instance comparison](INSTANCES.md#3-magic-squares-of-squares) · [Prior-results review, §2](../../reviews/prior-squares/REVIEW.md) · [Grid referee](../../reviews/general-theorem/REVIEW-INSTANCES.md)
