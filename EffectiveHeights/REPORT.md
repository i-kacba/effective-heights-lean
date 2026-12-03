# Lean implementation

[Packet.lean](Packet.lean) proves the curve equations and ordinate relation over a commutative
ring. In the line chart `(cU,cV,−aU−bV)`, the ordinary binary cubic discriminant is `−27 c⁶ D`.

[Depth.lean](Depth.lean) uses `max(1,v(x³/B))`, where `v` is a multiplicative valuation
and `B = 16D`. This is the multiplicative quantity whose logarithm divided by six gives the
finite-place depth for the normalized absolute value. The ordinate relation forces the minimum
to occur at least twice, with no restriction on the residue characteristic.

[Grid.lean](Grid.lean) checks the shapes over all 512 subsets of the grid and applies the
classification at each attained depth level. The union of the transversal excess supports
can omit the corner in the corner-and-block case. The depth array with ones at the corner and
in the opposite block realizes that omission in the combinatorial model.
[CubeGrid.lean](CubeGrid.lean) verifies that the six packets on an additive cube grid have one
common discriminant and that their abscissae yield the same cell depths.

To reproduce the checks with the pinned toolchain from the repository root, run
`nice -n 19 lake exe cache get` followed by `nice -n 19 scripts/check.sh`.
The [index](INDEX.md) lists the verified declarations and the [audit](AXIOMS.md) gives their
kernel axiom dependencies. The cube-grid result assumes the common curve constant is nonzero.

[PacketRelations.lean](PacketRelations.lean) gives the line, conic and order-three quartic
relations in the Weierstrass group. [CubeCounting.lean](CubeCounting.lean) injects each
positive cube pair for a signed gap into the divisors of its absolute value.

[GramRank.lean](GramRank.lean) proves the real symmetric trace inequality.
[GramRankSpec.lean](GramRankSpec.lean) uses the common numerical hypotheses to get rank
at least four for the selected seven-cell correlation matrix.
[GridMatroid.lean](GridMatroid.lean) checks the incidence-rank table for all coordinate masks.
[GapCertificates.lean](GapCertificates.lean) checks frozen-label counts and the wedge coverage
for the two-gap and full-axis Fermat systems modulo 1009.

The rank-one library checks the word table, the bounded height-floor data and the sampled
shifted sieve. The classification still uses both the height and elementary elimination bundles.
[LatticeLemma.lean](LatticeLemma.lean) proves the bound for independent words given Hermite's
inequality. [ProgrammeA.lean](ProgrammeA.lean) holds the frozen-cross and modular witness identities.

[Squares.lean](Squares.lean) proves the tangent and secant identities, the sign equations, the
nonzero Jacobian numerators, the distinct-character noncancellation argument and the multiplicative
odd-place depth identity. [SquaresDuplication.lean](SquaresDuplication.lean) proves the integer gcd
and the parities after reduction.

[FermatThreefold.lean](FermatThreefold.lean) proves rationality of the ruling parameter
on the positive chart and excludes the cube grids by exponent-three Fermat. The explicit
reindexing transfers the result to ordinary semi-magic order.

[HermiteBasis.lean](HermiteBasis.lean) constructs the reduced column basis by induction
using the principal-ideal description of the first-coordinate image. The quotient-index
step uses Mathlib's Smith-normal-form determinant formula. Cramer's rule then bounds the
lifted pivot coordinates by the same maximal minor.
