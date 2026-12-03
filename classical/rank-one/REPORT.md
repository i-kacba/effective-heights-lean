# Rank-one standalone handoff

`rankOne_scalene_line` takes a three-field `RankOneDeepInputs` for a primitive scalene line with nontorsion marks and cyclic span modulo torsion. The fields give a real-valued quadratic height, its half-abscissa canonical limit, and the two packet Gram inequalities. [Exact statements and sources](PROOF.md#classification-dependencies)

## Height input verification

- `QuadraticHeight.lean` constructs a quadratic map from the parallelogram law and proves both cyclic identities. `RationalDuplicationHeight.lean` bounds one rational duplication step. `MordellCanonicalHeight.lean` proves the normalized comparison and the uniform floor from the canonical limit and the existing finite certificate.
- `RankOneHeights.lean` changes the bundle to `height`, `canonicalLimit`, and `gram`. It adds the projection from the prior local Gram estimates and derives `floor`, `height_zero_iff_torsion`, `cyclicHeight`, `cyclicPair`, and `naiveComparison`. The only nonstandard remaining input is the prior packet Gram estimate.
- The focused replay rebuilt the height modules and both callers against the existing sieve and torsion imports. The new arithmetic theorems and headline audit list `[propext, Classical.choice, Quot.sound]`. The headline peaked at 2.54 GiB RSS and the largest check at 2.78 GiB RSS, in a memory scope limited to 2,450 MiB of charged memory. [Measured costs](PROOF.md#height-inputs-and-headline-replay)

## Fixed-curve verification

- `MordellOne.lean` reduces the rational abscissa statement to three integer cubes in arithmetic progression with nonzero middle term. `EisensteinCubeNorm.lean` proves the cube-norm factorization and `CubeProgressionDescent.lean` proves the integer statement by descent on the absolute value of the middle cube root. [Mathematical proof](TORSION.md#the-curve-of-coefficient-one)
- `RankOne.lean` applies the resulting abscissa theorem to construct `mordellTorsionFamily_proved`. For the positive sixth-power class the classification uses only that the generator would be torsion. The negative class of coefficient −432 was already handled using Mathlib’s exponent-three Fermat theorem.
- The focused replay reused the existing sieve imports. The new declarations and both headline audits report `[propext, Classical.choice, Quot.sound]`. The final headline peaked at 2.84 GiB RSS under a 2,450 MiB scope limit on charged memory. [Measured costs](PROOF.md#rational-torsion-and-headline-replay)

From the repository root, with the pinned Mathlib cache available, replay the standalone files and print their dependency order with

```sh
python3 -B classical/rank-one/check_standalone.py --plan RankOne
python3 -B classical/rank-one/check_standalone.py RankOne
```

The new source files are `QuadraticHeight.lean`, `RationalDuplicationHeight.lean`, and `MordellCanonicalHeight.lean`. Existing edits in this round are

- `RankOneHeights.lean` now imports `MordellCanonicalHeight`, defines `gram_bounds_of_local`, replaces the fields of `RankOneDeepInputs`, and derives the former inputs as theorems. `presentation_scaled_bounds` consumes the two projected Gram bounds. The module audits the new dependencies.
- `PROOF.md` updates the height proof, outstanding statements, declaration index, axiom audit, checking costs, import order, and classification dependency table.
- `REPORT.md` adds the height handoff while retaining the fixed-curve and sieve evidence.

## Earlier sieve verification

The kernel checked all 422 mask rows outstanding at the start of the previous round and the specialization of the selected ordinates. The grouped mask checker verifies column coverage, the indexed trace lookup, and every stored row. The independent enumeration agrees at 17 and 19 for the 770 order-two and 2,860 order-three cases through index eight. [Checker and replay](generate_mask_buckets.py)

The rational chord formulas and signed residue lookups use actual Mathlib point operations. The infinity chart proof uses the short Weierstrass equation and an affine anchor. The squares sieve can share the relation lemma under the chart conditions listed in the proof. [Reusable point-law proof](InfinityReduction.lean)

The earlier axiom audit for the small chunks, both full mask tables, and large elimination reported `[propext, Classical.choice, Quot.sound]`. The largest mask chunk measured 2.65 GiB. Splitting its four-row window further gave essentially the same peak. The earlier standalone headline replay passed at 2.44 GiB on macOS and 2.71 GiB on Linux.

## Per-file checking costs

The measurements show elapsed time and peak resident memory for the current mask modules and the new point-law and assembly modules. Each platform's RSS has been converted to KiB.

| Lean module | Platform | Seconds | Peak RSS (KiB) |
|---|---|---:|---:|
| `MaskBuckets2_0` | macOS | 3.37 | 2,378,688 |
| `MaskBuckets2_1` | macOS | 3.14 | 2,390,256 |
| `MaskBuckets2_2` | macOS | 3.58 | 2,427,504 |
| `MaskStage2_0` | macOS | 9.69 | 1,993,376 |
| `MaskStage2_2` | macOS | 12.77 | 2,043,392 |
| `MaskStage2_3` | macOS | 17.43 | 2,110,608 |
| `MaskStage2_4` | macOS | 11.69 | 1,980,448 |
| `MaskStage2_5` | macOS | 8.93 | 2,040,528 |
| `MaskStage2_6Data` | Linux | 2.21 | 2,024,112 |
| `MaskStage2_6R0` | Linux | 2.11 | 2,026,000 |
| `MaskStage2_6R4` | Linux | 3.84 | 2,259,872 |
| `MaskStage2_6R8` | Linux | 4.75 | 2,452,236 |
| `MaskStage2_6R12` | Linux | 4.10 | 2,257,788 |
| `MaskStage2_6R16` | Linux | 4.00 | 2,199,624 |
| `MaskStage2_6R20` | Linux | 3.07 | 2,025,440 |
| `MaskStage2_6R24` | Linux | 6.87 | 2,446,156 |
| `MaskStage2_6R28` | Linux | 3.81 | 2,268,996 |
| `MaskStage2_6R32` | Linux | 1.47 | 2,026,288 |
| `MaskStage2_6R36` | Linux | 3.03 | 2,268,548 |
| `MaskStage2_6R40` | Linux | 1.87 | 2,023,140 |
| `MaskStage2_6` | macOS | 1.37 | 1,748,256 |
| `MaskBuckets3_0Data` | Linux | 8.82 | 2,291,228 |
| `MaskBuckets3_0W0` | Linux | 8.41 | 2,373,916 |
| `MaskBuckets3_0W2` | Linux | 6.14 | 2,399,960 |
| `MaskBuckets3_0W4` | Linux | 5.36 | 2,387,580 |
| `MaskBuckets3_0W6` | Linux | 6.01 | 2,386,312 |
| `MaskBuckets3_0` | Linux | 2.23 | 2,029,964 |
| `MaskBuckets3_1Data` | Linux | 5.08 | 2,306,460 |
| `MaskBuckets3_1W0` | Linux | 5.06 | 2,449,792 |
| `MaskBuckets3_1W2` | Linux | 5.58 | 2,457,024 |
| `MaskBuckets3_1W4` | Linux | 6.92 | 2,430,380 |
| `MaskBuckets3_1W6` | Linux | 6.57 | 2,403,512 |
| `MaskBuckets3_1` | Linux | 2.32 | 2,021,220 |
| `MaskBuckets3_2Data` | Linux | 6.59 | 2,307,444 |
| `MaskBuckets3_2W0` | Linux | 7.96 | 2,459,628 |
| `MaskBuckets3_2W2` | Linux | 7.81 | 2,459,644 |
| `MaskBuckets3_2W4` | Linux | 8.29 | 2,464,320 |
| `MaskBuckets3_2W6` | Linux | 5.95 | 2,439,148 |
| `MaskBuckets3_2` | Linux | 2.75 | 2,024,388 |
| `MaskStage3_0` | macOS | 16.45 | 2,260,528 |
| `MaskStage3_1` | macOS | 16.32 | 2,261,008 |
| `MaskStage3_2Data` | macOS | 1.13 | 1,754,240 |
| `MaskStage3_2R0` | macOS | 4.63 | 2,231,520 |
| `MaskStage3_2R4` | macOS | 5.55 | 2,262,240 |
| `MaskStage3_2R8` | macOS | 5.38 | 2,260,688 |
| `MaskStage3_2R12` | macOS | 5.47 | 2,260,400 |
| `MaskStage3_2R16` | macOS | 5.56 | 2,262,192 |
| `MaskStage3_2R20` | macOS | 3.77 | 2,232,112 |
| `MaskStage3_2` | macOS | 1.17 | 1,746,304 |
| `MaskStage3_3Data` | macOS | 1.13 | 1,761,936 |
| `MaskStage3_3R0` | macOS | 5.25 | 2,343,728 |
| `MaskStage3_3R4` | macOS | 5.88 | 2,341,808 |
| `MaskStage3_3R8` | macOS | 7.32 | 2,345,568 |
| `MaskStage3_3R12` | macOS | 5.42 | 2,341,760 |
| `MaskStage3_3R16` | macOS | 6.16 | 2,341,088 |
| `MaskStage3_3R20` | macOS | 5.51 | 2,342,288 |
| `MaskStage3_3R24` | macOS | 5.69 | 2,341,936 |
| `MaskStage3_3R28` | macOS | 2.19 | 2,228,784 |
| `MaskStage3_3` | macOS | 1.22 | 1,749,520 |
| `MaskStage3_4Data` | macOS | 1.21 | 1,764,976 |
| `MaskStage3_4R0` | macOS | 5.52 | 2,232,304 |
| `MaskStage3_4R4` | macOS | 5.36 | 2,192,624 |
| `MaskStage3_4R8` | macOS | 4.65 | 2,183,488 |
| `MaskStage3_4R12` | macOS | 4.87 | 2,191,264 |
| `MaskStage3_4R16` | macOS | 4.87 | 2,192,608 |
| `MaskStage3_4R20` | macOS | 4.68 | 2,185,248 |
| `MaskStage3_4R24` | macOS | 5.26 | 2,192,800 |
| `MaskStage3_4R28` | macOS | 4.36 | 2,233,184 |
| `MaskStage3_4` | macOS | 1.23 | 1,749,744 |
| `MaskStage3_5Data` | macOS | 1.25 | 1,779,104 |
| `MaskStage3_5R0` | macOS | 4.94 | 2,231,760 |
| `MaskStage3_5R4` | macOS | 5.14 | 2,192,672 |
| `MaskStage3_5R8` | macOS | 5.64 | 2,200,512 |
| `MaskStage3_5R12` | macOS | 5.02 | 2,200,096 |
| `MaskStage3_5R16` | macOS | 4.65 | 2,164,224 |
| `MaskStage3_5R20` | macOS | 4.74 | 2,200,464 |
| `MaskStage3_5R24` | macOS | 5.26 | 2,200,816 |
| `MaskStage3_5R28` | macOS | 5.20 | 2,192,144 |
| `MaskStage3_5R32` | macOS | 5.38 | 2,193,552 |
| `MaskStage3_5R36` | macOS | 2.37 | 2,229,024 |
| `MaskStage3_5` | macOS | 1.34 | 1,751,952 |
| `MaskStage3_6Data` | macOS | 1.21 | 1,783,968 |
| `MaskStage3_6R0` | macOS | 4.73 | 2,494,240 |
| `MaskStage3_6R4` | macOS | 7.14 | 2,490,704 |
| `MaskStage3_6R8` | macOS | 7.19 | 2,500,672 |
| `MaskStage3_6R12` | macOS | 7.84 | 2,500,432 |
| `MaskStage3_6R16` | macOS | 6.66 | 2,495,040 |
| `MaskStage3_6R20` | macOS | 6.60 | 2,495,840 |
| `MaskStage3_6R24` | macOS | 7.27 | 2,500,272 |
| `MaskStage3_6R28` | macOS | 8.07 | 2,502,640 |
| `MaskStage3_6R32` | macOS | 6.53 | 2,489,872 |
| `MaskStage3_6R36` | macOS | 6.73 | 2,494,144 |
| `MaskStage3_6R40` | macOS | 2.10 | 2,228,832 |
| `MaskStage3_6` | macOS | 1.26 | 1,753,168 |
| `MaskStage3_7Data` | macOS | 1.29 | 1,786,544 |
| `MaskStage3_7R0` | macOS | 3.95 | 2,271,952 |
| `MaskStage3_7R4` | macOS | 5.33 | 2,268,064 |
| `MaskStage3_7R8` | macOS | 5.41 | 2,267,872 |
| `MaskStage3_7R12` | macOS | 4.82 | 2,260,336 |
| `MaskStage3_7R16` | macOS | 5.17 | 2,263,216 |
| `MaskStage3_7R20` | macOS | 5.73 | 2,268,096 |
| `MaskStage3_7R24` | macOS | 5.12 | 2,264,192 |
| `MaskStage3_7R28` | macOS | 4.86 | 2,259,952 |
| `MaskStage3_7R32` | macOS | 5.38 | 2,268,848 |
| `MaskStage3_7R36` | macOS | 5.31 | 2,270,016 |
| `MaskStage3_7R40` | macOS | 3.99 | 2,273,152 |
| `MaskStage3_7` | macOS | 1.19 | 1,752,544 |
| `MaskStage3_8Data` | macOS | 1.20 | 1,783,968 |
| `MaskStage3_8R0` | macOS | 4.27 | 2,577,632 |
| `MaskStage3_8R4` | macOS | 7.33 | 2,588,224 |
| `MaskStage3_8R8` | macOS | 7.52 | 2,584,752 |
| `MaskStage3_8R12` | macOS | 5.90 | 2,583,520 |
| `MaskStage3_8R16` | macOS | 6.33 | 2,578,304 |
| `MaskStage3_8R20` | macOS | 8.79 | 2,588,576 |
| `MaskStage3_8R24` | macOS | 8.86 | 2,588,928 |
| `MaskStage3_8R28` | macOS | 6.29 | 2,579,104 |
| `MaskStage3_8R32` | macOS | 5.90 | 2,582,368 |
| `MaskStage3_8R36` | macOS | 8.39 | 2,586,928 |
| `MaskStage3_8R40` | macOS | 7.05 | 2,589,360 |
| `MaskStage3_8R44` | macOS | 4.45 | 2,578,256 |
| `MaskStage3_8` | macOS | 1.32 | 1,754,368 |
| `MaskStage3_9Data` | macOS | 1.12 | 1,757,952 |
| `MaskStage3_9R0` | macOS | 1.74 | 2,099,504 |
| `MaskStage3_9R4` | macOS | 3.35 | 2,397,792 |
| `MaskStage3_9R8` | macOS | 4.61 | 2,395,504 |
| `MaskStage3_9R12` | macOS | 2.19 | 2,276,720 |
| `MaskStage3_9R16` | macOS | 1.04 | 1,737,744 |
| `MaskStage3_9R20` | macOS | 5.87 | 2,671,968 |
| `MaskStage3_9R24` | macOS | 2.58 | 2,395,952 |
| `MaskStage3_9R28` | macOS | 6.14 | 2,671,264 |
| `MaskStage3_9R32` | macOS | 2.69 | 2,399,344 |
| `MaskStage3_9R36` | macOS | 1.01 | 1,738,208 |
| `MaskStage3_9R40` | macOS | 4.92 | 2,397,200 |
| `MaskStage3_9R44` | macOS | 2.59 | 2,135,808 |
| `MaskStage3_9R48` | macOS | 3.32 | 2,399,568 |
| `MaskStage3_9R52` | macOS | 1.00 | 1,737,872 |
| `MaskStage3_9` | macOS | 1.26 | 1,755,904 |
| `MaskStage3_10Data` | macOS | 0.99 | 1,736,288 |
| `MaskStage3_10R0` | macOS | 2.08 | 2,227,664 |
| `MaskStage3_10R4` | macOS | 2.75 | 2,456,960 |
| `MaskStage3_10R8` | macOS | 1.05 | 1,736,624 |
| `MaskStage3_10R12` | macOS | 2.82 | 2,460,640 |
| `MaskStage3_10R16` | macOS | 1.00 | 1,737,712 |
| `MaskStage3_10R20` | macOS | 5.39 | 2,773,344 |
| `MaskStage3_10R24` | macOS | 1.03 | 1,737,600 |
| `MaskStage3_10R28` | macOS | 0.96 | 1,737,168 |
| `MaskStage3_10R32` | macOS | 0.97 | 1,737,920 |
| `MaskStage3_10R36` | macOS | 5.41 | 2,774,576 |
| `MaskStage3_10R40` | macOS | 0.97 | 1,737,344 |
| `MaskStage3_10R44` | macOS | 2.82 | 2,463,296 |
| `MaskStage3_10R48` | macOS | 1.03 | 1,739,584 |
| `MaskStage3_10R52` | macOS | 2.78 | 2,458,800 |
| `MaskStage3_10R56` | macOS | 2.07 | 2,229,072 |
| `MaskStage3_10` | macOS | 1.29 | 1,758,160 |
| `MaskStage3_11Data` | macOS | 3.27 | 1,727,888 |
| `MaskStage3_11R0` | macOS | 1.04 | 1,737,216 |
| `MaskStage3_11R4` | macOS | 0.97 | 1,737,600 |
| `MaskStage3_11R8` | macOS | 1.05 | 1,738,384 |
| `MaskStage3_11R12` | macOS | 2.01 | 2,186,752 |
| `MaskStage3_11R16` | macOS | 2.04 | 2,185,792 |
| `MaskStage3_11R20` | macOS | 0.98 | 1,736,832 |
| `MaskStage3_11R24` | macOS | 0.97 | 1,737,136 |
| `MaskStage3_11R28` | macOS | 1.00 | 1,737,888 |
| `MaskStage3_11R32` | macOS | 0.99 | 1,737,168 |
| `MaskStage3_11R36` | macOS | 0.97 | 1,737,984 |
| `MaskStage3_11R40` | macOS | 0.97 | 1,737,424 |
| `MaskStage3_11R44` | macOS | 2.90 | 2,187,792 |
| `MaskStage3_11R48` | macOS | 1.07 | 1,738,144 |
| `MaskStage3_11R52` | macOS | 1.02 | 1,737,680 |
| `MaskStage3_11R56` | macOS | 1.03 | 1,737,808 |
| `MaskStage3_11R60` | macOS | 1.03 | 1,738,368 |
| `MaskStage3_11` | macOS | 1.29 | 1,759,840 |
| `AffineReduction` | Linux | 5.39 | 2,566,980 |
| `InfinityReduction` | Linux | 3.17 | 2,552,168 |
| `ShiftedSeeds` | Linux | 1.85 | 2,529,408 |
| `ResidueAddition` | Linux | 2.22 | 2,540,552 |
| `ResidueTable` | Linux | 3.18 | 2,534,092 |
| `RationalWord` | Linux | 2.60 | 2,578,624 |
| `LargeMaskChecks` | macOS | 1.29 | 1,766,064 |
| `LargeReduction` | macOS | 3.58 | 2,254,080 |
| `LargeShifted` | macOS | 1.96 | 2,351,680 |
| `RankOne` | macOS | 1.71 | 2,560,720 |
