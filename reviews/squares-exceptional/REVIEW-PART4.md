# Referee report: `squares/exceptional/PART4.md`

**Verdict: no clear defects.** Every number I could recompute agrees, and every proof I checked holds.
Three points need wording, none of them mathematical:

1. **Dependence on the sieve.** "No board in the 393 orbits" is a theorem only conditional on the
   norm-40 sieve, which is not yet refereed in a committed report.
2. **Uncommitted reviews.** The two sibling reviews that PART4 cites are uncommitted drafts.
3. **The last orbit.** A point covered by the orbit \((222,222)\) need not lie on \(J_0\). For rational
   boards covered by that orbit nothing new is proved, beyond excluding those that lie on \(J_0\).

| Claim | Verdict |
|---|---|
| §1 Coverage, menu \(\|c\|_\infty<0.347(L+0.347)\), 15 small classes | Correct. The menu follows from the refereed Gram review (S12–S15) together with the 2-descent bounds for 15 classes, which I replayed. |
| §1 From 73 to 25 on the 393 orbits | Correct. All 455 weighted certificates were verified from the definitions, and the distribution matches entry for entry. The conclusion "no board in these orbits" is conditional on the sieve. |
| §2–3 Weighted sections; nine radius-100 selectors; height bounds on 464 of 465 orbits (419 within \(B\le40\), 431 within 56) | Correct. The J₀ intersection test proves that all 10 failures are genuine, and the radius-100 argument holds after a one-sign slip (§2). |
| §3 \((222,222)\) | Correct as stated: it contains real algebraic points of unbounded height on \(J_0\), and the congruence mod 144 excludes primitive boards there. Not every point of the orbit lies on \(J_0\) (§2). |
| §4 Sign-invariant quartics are exactly \(J_0\), \(J_1\) | Correct. The replays match. A contact-free direct computation confirms that \(J_0\) and \(J_1\) satisfy the pure-block equations; the full solution set of that system did not finish within 30 min (over \(\mathbf Q\)) or 25 min (mod \(p\)). The unrestricted quartics are open, as the text says. |
| Informative or vacuous | Bounds are informative on 399 of the 464 bounded orbits. They are vacuous on 65, which have \(\log e\le10.65\) by elementary means. \((222,222)\) has no bound. |

Scope: `PART4.md` and its scripts and logs at commit `4eab6ec`, unchanged at the current `main`. The
uncommitted files that appeared in `squares/exceptional/` (`root_genus*`, `quartic_long_*`,
`symmetric_bound.py`, …) are not reviewed.

While I worked, the author began **uncommitted** edits to `PART4.md` and `REPORT.md`. The REPORT.md edits
apply my three earlier weak-concern wordings (c1)–(c3), and they read correctly. The PART4.md edit now
says "the independent local-sieve audit verifies the norm-40 theorem" and cites
`reviews/squares-effective/REVIEW.md`. At 13:35 that file was an uncommitted draft with two unfilled
placeholders. The new sentence is right **once** that review and `reviews/squares-22/REVIEW.md` are
committed in final form, and not before.

## 1. Section 1: coverage and the coefficient menu

**Coverage.** For each axis of a board with both axes of rank two:

1. Take the primitive relation \(c\). It is unique up to sign, because the marks span a torsion-free
   group of rank 2.
2. Round \(4c/\|c\|\) to nearest integers. At a tie either choice is allowed.
3. Take absolute values (deck signs), and identify endpoint reversal on each axis and exchange of the
   axes.

The orbit covering the board is the resulting unordered pair. Every such board is covered by **at
least one** of the 465 orbits, whatever its height and whether its classes are distinct or coincide.
This is the definition I used in my PART3 report.

The extra remark is also correct: the sphere never touches the extreme squared norms of a box, because
the sum of \(k\le3\) odd squares is \(\equiv k\bmod 8\). So every eligible cell is a relatively open
spherical patch.

**Coefficient menu (`part4_checks.py`, part A).** S15 of the Gram review
(\(\|c\|_\infty<\frac2{\sqrt3}(L+\frac12\log2)/\max\{4L_{\rm old}(n),K_D^{\rm fin}\}\)) gives the menu
once \(4L_{\rm old}(n)>3.3304\) on every rank-two axis.

- The squarefree \(n\) with \(b_n<552\) are exactly the 15 listed. The smallest \(b_n\ge552\) is 552,
  at \(n=138\), and \(4L_{\rm old}\ge\frac14\log610513=3.33051\).
- \(\frac2{\sqrt3}/3.33051=0.34670<0.347\) and \(\frac12\log2=0.34657<0.347\).
- I replayed `small_class_upper.gp` (identical output). Every one of the 15 curves \(y^2=x^3-n^2x\) has
  2-descent upper bound \(\le1\), so none carries a rank-two axis. PARI's `ellrank` upper bound is an
  unconditional Selmer bound.

So the menu has level "refereed Gram formula plus an exact descent computation". It replaces the Gram
referee's appeal to Heard's list.

**From 73 to 25.** The improvement is the projected rounding error. With \(u=c/\|c\|\),
\[
\widehat h(a\cdot P)=q\bigl((a-(a\cdot u)u)\cdot P\bigr)\le\bigl(\|a\|^2-(a\cdot u)^2\bigr)H_R ,
\]
which is sharper than \(\frac34H_R\). The weighted divisor \(L_\Phi-\ell_RM_R-\ell_CM_C\) with
\(\ell>\epsilon\) is the Part 3 construction with rational diagonal loads. The place comparison changes
only through the negative-weight loss, \(\frac53\sum(-A)^+\), and \(L\le(1+C/2\min(\ell-\epsilon))\log2\)
follows exactly as in Part 3.

**Checks (`part4_checks.py`, B–D; `part4_extra.py`).**

- **Direction errors \(\epsilon(a)\).** I recomputed the supremum over the rounding cell with my own
  scan. The author's values, rounded up to hundredths, dominate it for all 30 rows (slack \(\le0.01\)).
  The author's face enumeration also lists maxima as candidates, but the minimum is always attained on
  a lower-dimensional face, which is enumerated, so the result is sound.
- **Certificates.** All 455 weighted certificates were checked from the definitions: \(x\ge100c(b)\),
  \(y\ge100c(a)\), cell totals, pencil-centre loads, \(C\), \(H\) and \(B\), with a certified rational
  interval for \(\log2\).
- **Counts.**
  - The original 393 have maximum \(B=25\). The six orbits at \(B=25\) all use rows from
    \(\{123,132,213\}\), with \(H=(2887/27)\log2\).
  - The distribution equals PART4's list entry for entry.
  - Totals: 419 orbits within 40, 431 within 56, 441 within 73. The maximum among the 62 new orbits is
    1720.
- **Replays.** The author's `orbit_sieve_targets.py` and `weighted_boundary.py --all` replay
  byte-identically.

**What "no board with both axes of rank two is covered by the 393 orbits" depends on.**

1. **Height bounds.** Part 3 sections (refereed, my PART3 report) or the weighted sections here
   (refereed in this report). Both use the companion Gram formula's local estimates (refereed,
   `reviews/squares-gram/`).
2. **The coefficient menu.** Gram review S12–S15 (refereed), plus the 15-class descent computation
   (exact, replayed here).
3. **The norm-40 sieve** of `squares/effective/` (\(B\le25\) would suffice). The README still says
   "referee in progress". A referee report on it exists only as an **uncommitted draft** in the working
   tree, so this dependence must be stated.

The text's claim that "the sibling's coupled Gram argument now has a refereed global bound of 23" cites
`reviews/squares-22/REVIEW.md`, which is also **uncommitted**. That draft referees the analytic part
(coefficients \(\le23\) for every \((2,2)\) board) and states that the conclusion is conditional on the
same sieve. If both drafts are committed as written, the 393-orbit statement is subsumed by the global
one.

## 2. Sections 2–3: weighted sections, larger radius, the last orbit

**The J₀ obstruction: verified, and it explains all ten failures.**

- **Intersection formula.** On the unit-sum lift of \(J_0\) each coordinate map has degree 8: \(J_0\)
  misses all six pencil centres (\(J_0(-i,1,0)=3i^4-6i^2-1\ne0\)), so the plane pencil has degree 4, and
  the lift has degree 4 over the plane curve.
- **Degree pairing.** From \(\langle f_i,\sum_jf_j\rangle=0\) the off-diagonal entries are \(-4\).
- So \((L_\Phi-\ell_RM_R-\ell_CM_C)\cdot C=8(\|a\|^2-c(a)+\|b\|^2-c(b))-24(\ell_R+\ell_C)\). A boundary
  section needs this to be \(\ge0\) with \(\ell>\epsilon\).
- **All ten failures violate it** (`part4_checks.py`, E), so no weighted boundary section exists there,
  whatever the loads. None of the 455 certified orbits violates it.
- **The 72 originally failing orbits.** 50 already fail the test at \(\ell=1\). I confirmed that none of
  the 72 is feasible at \(\ell=1\) with loads in \(\frac16\mathbf Z\) (`part4_extra.py`).

**Radius-100 selectors (nine orbits): correct, after one sign.**

- Every entry of the unit direction lies in \([3/8,\sqrt{23/32}]\), and the sum is \(>1.59\).
- \(c(a')\ge10^4c(\alpha)-100\sum\alpha_i-\frac38\). The text writes \(+\frac34\), but
  \(\sum_{i<j}e_ie_j\ge-\frac38\) for \(|e_i|\le\frac12\). The conclusion \(c(a')>7225\) survives:
  \(10^4\cdot0.764-173.3-0.4>7400\).
- The range argument (an entry \(\ge5/8\) and one \(<9/16\), rounded difference \(\ge6\), half-sum of
  squared differences \(\ge27\)) is right. The loads \(x=c(b')\), \(y=c(a')\) exceed every centre
  demand.
- \(C<88409\) and \(L\le11789\log2\).
- On 180,000 sampled direction pairs: the minimum of the budget expression is 58 (claimed \(\ge27\)),
  the minimum of \(c(a')\) is 7828, and the maximum height factor is 11663.

**The orbit \((222,222)\).**

- **What is proved: unbounded points.** Points over \(\overline{\mathbf Q}\) in this orbit have
  unbounded height. Take real points of the unit-sum lift of \(J_0\) near \(t=3\), with rational \(t\)
  of growing height. The two-mark projections are transverse in \(E^2\) (degree pairing
  \(\begin{psmallmatrix}8&-4\\-4&8\end{psmallmatrix}\)), so points of rank \(\le1\) there have bounded
  height. Along an unbounded sequence each axis therefore has rank exactly 2, with primitive relation
  \((1,1,1)\), which rounds to \((2,2,2)\). No primitive rational board lies on \(J_0\), since
  \(J_0\equiv3\bmod144\).
- **Is every point of the orbit on \(J_0\)? No.** The orbit is defined by rounding.
  - Any \((2,2)\) point whose two directions lie in the \((2,2,2)\) cell is covered, for example
    relations such as \((10,10,11)\).
  - Habegger (or the Part 2 tower bound) bounds the heights of rank \(\le4\) points off the anomalous
    locus. So *unbounded* families in the orbit must lie on anomalous curves whose relation directions
    round to \((2,2,2)\) on both axes. \(J_0\) is one; unclassified curves of degree \(\ge4\) without the
    sign symmetry are not excluded.
- **What is proved for rational boards covered by \((222,222)\).**
  - Nothing new from PART4 except the exclusion of those on \(J_0\).
  - From elsewhere: the Part 2 tower bound if the point is off the full anomalous locus; the
    coefficient menu; and, conditionally on the sieve, exclusion of boards whose two relations have
    coefficients \(\le40\).
  - The draft sibling result (coefficients \(\le23\) for every board) would close this orbit too,
    conditionally on the same sieve.

**Corollary worth recording** (optional; finding (d)1). The boundary sections give *field-independent* height bounds
on 464 orbits. So every anomalous curve lying in a torsion coset cut out by two split integral
relations has both relation directions in the \((2,2,2)\) cell. That constrains the open part of the
classification.

## 3. Section 4: the even quartics

**Argument: checked.**

- For \(F\) even in \(r,t,z\), the four lines \(r=\pm t\pm z\) (and the pairs \(r=\pm t\),
  \(r=\pm z\)) carry equivalent restrictions under \(z\mapsto-z\), \(t\mapsto-t\). Those maps preserve
  the arrangement.
- The necessary conditions are correct:
  - the restriction to \(r=t+z\) is (linear forms at an even number of arrangement points) \(\times\) a
    square;
  - the even binary quartics on the other forbidden lines either have discriminant 0 or have their
    squared roots among the arrangement parameters (\(\{0,\infty,1,\frac14\}\) on \(r=t\), as I
    recomputed).
- The pure-block reduction (all nine cell-line restrictions squares) and the fibre Wronskians at
  \(t=3,5\) are valid necessary conditions. Pure means two triples of distinct classes. If all six marks
  share a class, a four-set pattern covers the curve.
- The "reducible family" test is right: if the quadratic form in \((r^2,t^2,z^2)\) is singular, \(F\) is
  a product of two conics.
- An irreducible quartic invariant up to sign under each sign change is even.

**Replays.**

- `even_quartic_certificate.py` passes.
- `even_quartics.py center --pure --fibres` reproduces `even_quartics_pure.out` byte-identically, in
  about 30 s.
- `even_quartics.py axes` finishes all 28 charts with the same planes. Its two positive-dimensional
  families are now labelled "reducible family" instead of "unresolved family", because the committed
  script contains the singular-quadratic test, which the stored log predates. So the stored axes log is
  not reproduced byte for byte by the committed code. The certificate script checks the old log.
  Optional: regenerate the log or adapt the certificate.

**Independent direct computation (`part4_even_pure_direct.py`, `part4_even_pure_modp.py`).**

- **Set-up.** Without any contact conditions, take \(F=r^4+Br^2t^2+Cr^2+Dt^4+Et^2+G\) with symbolic
  coefficients. Impose that the three row forms and the three column forms are each dependent on the
  curve: both \(3\times3\) Wronskians must vanish modulo \(F\). This gives \(27+27\) coefficient
  equations, in a few seconds.
- **Membership.** \(J_0/3\) and \(J_1/5\) satisfy all of them.
- **The full solution set did not finish.** I tried for 30 min over \(\mathbf Q\) and 25 min modulo
  32003, presumably because the positive-dimensional families of squares make the Gröbner basis heavy.
- **Consequence.** The completeness of the even classification rests on the author's contact-reduced
  elimination. I replayed it and audited its necessary conditions above, but I did not reproduce it by
  a second method.
- **Next attempt.** Run the direct system after saturating by the discriminant of \(F\) as a binary
  form in \((r^2,t^2)\) (to remove the squares), or on the compute slot without a time limit.

**Scope.** This settles the sign-invariant quartics only. The five unrestricted quartic charts timed
out (exit 124 after 240 s and 3.5 GiB). The general quartic classification remains open, as stated.

## 4. Informative or vacuous

I used the elementary model of my PART3 report (heights of marks, recovery of the board from any two
marks, triangle inequality in the Mordell–Weil plane) with exact suprema \(R(a)\)
(`part4_checks.py`, G).

| Class (465 orbits) | Count | Among | Status |
|---|---:|---|---|
| Both rows dominant, \(S=R_a^2+R_b^2<1\) | 65 | 65 original | **Vacuous**: \(\log e\le10.65\) elementarily, stronger than the section bound |
| Both rows dominant, \(S\ge1\) | 106 | 87 original, 19 new | Informative; needs two relatively small marks |
| One row dominant | 216 | 203 original, 13 new | Informative; needs one relatively small mark |
| Both rows admit balanced relations | 78 | 38 original, 30 new, the nine radius-100 orbits, \((222,222)\) | Informative; generic large boards are elementarily possible |

So the bounds are informative on **399** of the 464 bounded orbits. On the 9 radius-100 orbits they are
informative but huge: \(B\approx2.8\cdot10^3\). On \((222,222)\) there is no bound, and over
\(\overline{\mathbf Q}\) none is possible.

## 5. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. **§1, dependence on the sieve.** State that "the bound-40 certificate suffices for all 393 orbits"
   is conditional on the norm-40 sieve. Its referee report is not yet committed, and the README says
   "referee in progress". Also, `reviews/squares-22/REVIEW.md` is cited as refereed but is not
   committed; the link is dead in the public repository until it is.
2. **§3, the last orbit.** Say explicitly that not every point covered by \((222,222)\) is on \(J_0\).
   Only the exhibited unbounded family is. For rational boards covered by that orbit, only those on
   \(J_0\) are excluded.

**(c) Weak concerns.**

1. §3, radius 100: the term \(+\frac34\) should be \(-\frac38\). The conclusion is unaffected.
2. §4: the stored `even_quartics_axes.out` predates the committed script. Regenerate it so that
   replays are byte-identical, and adjust the certificate script, which expects "unresolved family".

**(d) Optional remarks.**

1. The corollary in §2 above: anomalous curves with split exact relations lie in the \((2,2,2)\) cell.
2. The 65 elementarily bounded orbits need only a search to \(e\approx4.2\cdot10^4\), well inside the
   exhaustive search to \(2^{18}\).

## 6. Verdicts and paste-ready README text

| Claim | Verdict | Level |
|---|---|---|
| Coverage; menu \(0.347(L+0.347)\) | Correct | Refereed (Gram review plus a replayed descent computation) |
| 393 orbits need \(B\le25\) | Correct | Refereed computation; the exclusion is **conditional on the norm-40 sieve** |
| Height bounds on 464 orbits (455 weighted, 9 at radius 100) | Correct | Written proof, certificates verified |
| \((222,222)\): unbounded on \(J_0\), no primitive board on \(J_0\) | Correct | Proved; the rest of the orbit is open |
| Even quartics are \(J_0\), \(J_1\) | Correct | Proved and computed; replayed and audited. The contact-free cross-check is incomplete (membership of \(J_0\), \(J_1\) only) |

**Paste-ready README row** (status column of the "fourth report on rounding orbits" row):

> **Refereed** (no clear defect; all 455 weighted certificates and the 393/419/431/441 counts recomputed;
> the 10 failures are explained by the intersection with the quartic J₀; even quartics replayed and
> audited). The exclusion of boards in the 393 orbits is conditional on the
> norm-40 sieve, whose referee report is not yet committed. 65 of the bounded orbits are already bounded
> by an elementary argument (`log e ≤ 10.65`); the others carry real information. In the last orbit
> `(222,222)` only boards on `J₀` are excluded.

## Reproduction

```sh
nice -n 19 gp -fq ../../squares/exceptional/small_class_upper.gp                 # identical
(cd ../../squares/exceptional && python3 -B orbit_sieve_targets.py)             # identical CSV
(cd ../../squares/exceptional && python3 -B weighted_boundary.py --all)         # identical
nice -n 19 python3 -I part4_checks.py ../../squares/exceptional/weighted_boundary.out > part4_checks.out
nice -n 19 python3 -I part4_extra.py ../../squares/exceptional/weighted_boundary.out > part4_extra.out
bash part4_replay_even.sh "$SAGE_PYTHON"          # even_quartics.py axes, center --pure --fibres (~30 s)
nice -n 19 "$SAGE_PYTHON" part4_even_pure_direct.py > part4_even_pure_direct.out   # timed out at 30 min
nice -n 19 "$SAGE_PYTHON" part4_even_pure_modp.py > part4_even_pure_modp.out       # membership only; solve timed out
```

| File | Content |
|---|---|
| `part4_checks.py` / `.out` | Menu constants, direction errors, the 455 certificates, distributions, J₀ obstruction, radius-100 sampling, elementary classification |
| `part4_extra.py` / `.out` | Per-B distribution; weight-1 infeasibility with loads in sixths |
| `part4_replay_even.sh`, `part4_even_axes.out`, `part4_even_pure.out` | Replays of the even-quartic eliminations |
| `part4_even_pure_direct.py`, `part4_even_pure_modp.py` / `.out` | Contact-free direct computation for the pure even case (J₀, J₁ membership; the full solve timed out) |
| `part4_author_*` | Re-runs of the author's scripts (identical to the stored outputs) |
