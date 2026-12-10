# Characteristic-zero lower bounds on four, five, and six boards

The product of four independent `K₃,₃` permanents needs at least **113** products of signed determinants. Five boards need at least **303** terms, and six boards need at least **811**. These bounds hold over every field of characteristic zero, including the real and complex numbers, and over fields of prime characteristic at least 113. The characteristic-zero argument uses the three-board thin-slice theorem. The earlier bounds of 112 on four boards and 302 on five boards hold over fields of characteristic other than two or three. [Thin-slice proof](thin/README.md) · [Large-prime proof](LARGE-PRIMES.md) · [Earlier proof and attribution](previous/README.md)

## Excluding 112 terms

Choose the six perfect matchings of one board as coordinates. Up to sign, the determinant signing vectors have sixteen possible matching columns. Six have one exceptional sign, and ten have three signs of each kind. Call the first type singleton and the second type balanced. A formula can have repeated projected terms after a contraction. Every count below is a raw term count, before any such terms are combined.

Assume a four-board formula has length 112. The earlier equality classification makes every label occur seven times on each axis. Fix any axis. The all-ones covector and the fifteen covectors with two minus signs give sixteen design cuts. Each contains six labels, and each label belongs to six cuts. All sixteen cuts on this axis therefore have 42 terms. Each opposite axis has 42 singleton occurrences before the cut. Summing these occurrences over the cuts and the three opposite axes gives `6·3·42 = 756`. At least one cut has at most 47 singleton occurrences on its remaining three boards, since `16·48 > 756`. No individual label occurs more than seven times in this cut.

On each board of the cut, contraction by the all-ones covector leaves at least 13 raw terms, by the two-board minimum. Consequently its singleton count lies between 13 and 21. The possible counts in the eight color classes BBB, BBS, BSB, BSS, SBB, SBS, SSB, and SSS form 583 histograms. The order of the three singleton counts fixes an axis order. The generator applies the two-board profiles at each all-ones contraction. For raw size at least 16, it uses only the two opposite singleton counts being at least four and the double-singleton count being at least one. These inequalities follow from further all-ones contractions to one and zero boards.

Generate one-axis multiplicity vectors of total 42 with singleton count at most 21. On each of the 127 projective cut supports, require a mass of at least 13. This gives 1,555,056 representatives under permutations of the six matching coordinates. Vectors with a multiplicity greater than seven cannot occur in our slice. The generator uses the incidence identity `4xᵢ + 2k = Σ rᵦ`, summing over the six design cuts containing label `i`. It enumerates the nonnegative excesses of the design cuts above the required mass. Residue matching modulo four recovers all integral margins. The six-coordinate permutation action identifies equivalent margins.

For each histogram and each axis, assign binary colors to the entries of a proposed margin. Test five counts on the two opposite boards, in both orders when necessary. These counts select the terms with two singleton labels, two balanced labels, one specified mismatch, a singleton on one specified board, or either mismatch. The necessary 13-, 14-, and 15-term cut profiles constrain each count separately. The binary tests leave 167 histograms with a possible margin on all three axes.

The next test assigns all four color classes simultaneously to the entries of each proposed one-axis margin. The total in every label and every global color pool is fixed. On cuts of size 13, 14, or 15, the four counts must fit an established raw two-board color profile. For size 16, an independent enumeration of necessary profiles uses all 127 cuts and the one-board support inequalities. It retains a profile only when its two directional tests pass. [Two-board classifications and earlier work by Pant and Singh](previous/README.md)

The exact verifier partitions the four colors into two pairs. At every label it assigns a number of entries to the first pair. It then assigns the number of entries in one color within each pair. At each partial assignment it intersects the remaining possible cut counts with the permitted cut counts. Each pruning step removes only assignments that cannot fit a cut or global total. A search that reaches its node limit is inconclusive. Every exclusion in the final replay completes below that limit. The 256 requests in `queries.json` specify where to check. The replay reconstructs the margins from source and checks that the completed exclusions cover every claimed histogram.

Two histograms remain:

| Histogram in BBB through SSS order | Singleton counts by board |
| --- | --- |
| 22, 3, 3, 1, 3, 1, 1, 8 | 13, 13, 13 |
| 21, 3, 3, 1, 3, 1, 1, 9 | 14, 14, 14 |

The thin-slice theorem requires at least 45 terms in both cases. It applies to raw cuts too, since merging equal terms can only reduce the length and the singleton counts. This contradicts the slice length of 42. [Thin-slice theorem and complete finite check](thin/README.md)

## Propagation to five and six boards

For total length `k` and a lower bound `q` on each contracted formula, the design gives `6k ≥ 16q`. A label of multiplicity `x` satisfies

```text
6q ≤ 4x + 2k ≤ 6q + (6k − 16q).
```

For five boards take `q = 113`. The first inequality requires `k ≥ 302`. At length 302 each label would occur at least 19 times, requiring at least 304 terms. Thus five boards need at least 303 terms.

For six boards take `q = 303`. The design requires `k ≥ 808`. At 808 each label would occur at least 51 times, requiring at least 816 terms. At 809 every multiplicity would be 50 or 51, with precisely nine labels occurring 51 times. Every design cut must contain at least three of those nine labels. The replay checks all 11,440 nine-label subsets. Each misses the required count in at least one cut. This excludes length 809.

### Excluding six-board length 810

At five-board length 303 each label has multiplicity at least 18. Some label has multiplicity exactly 18. Its six cuts all have mass 113 by the incidence identity. The fifteen other labels are the edges joining pairs of those six cuts. Each vertex has weighted degree 95. Each of the ten other design cuts is a pair of complementary triangles. Their internal weights agree because the two vertex sets have equal total degree. Each such cut therefore has even mass, at least 114. The total mass `6·303 = 6·113 + 10·114` forces every such cut to have mass 114. Applying the incidence identity to each other label gives multiplicity 19. The replay also checks this conclusion by enumeration.

There are fifteen marginal classes on one axis at six-board length 810, so there are 120 unordered pairs. Fix a first-axis margin and an opposite label of multiplicity `y`. Write `zᵢ` for their joint count at first-axis label `i`. A design cut of mass `k` uses this opposite label `19+dᵦ` times. At mass 303 the deviation is −1 or zero. At every larger mass, the four-board bound of 113 gives

```text
ceil((678 − 2k)/4) ≤ 19+dᵦ ≤ k−283.
```

The design incidences give `Σdᵦ = 6y−304` and `4zᵢ = 114−2y + Σdᵦ`, summing the last expression over cuts containing `i`. The checker generates the deviations on two groups of cuts and joins matches by their sum and residues modulo four. This produces every possible integral vector of joint counts for the label. It repeats the construction on both axes. Each table cell must agree in its row and column. Every double cut must contain at least 113 terms. Enforcing these conditions and branching on remaining row or column choices excludes all 120 pairs. The checker retains a pair whenever it reaches its search limit.

## Replay

The checker requires Python 3.10 or later and a C++20 compiler on Linux or WSL.

1. Open a shell in this directory.
2. Run the following command.

```sh
python3 -B replay.py --include-previous --work ./replay-output
```

The last line reads `Six-board lower bound: 811.` The command includes the earlier uniformity proof. For a separate replay of the new stages, omit `--include-previous`.

The `previous` directory contains the complete earlier source package and its cold log. The `thin` directory contains the characteristic-zero argument, its exact checker, the 13- and 14-term support fixtures, and the source attribution. The 15-term profiles rely on the published 15-term classification linked in the earlier package.
