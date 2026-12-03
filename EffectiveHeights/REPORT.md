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
