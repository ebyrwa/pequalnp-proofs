# How many balanced cuts have each small support?

Over F₃ let D = 4ⁿ for n independent K₃,₃ boards with balanced signing labels. Count the distinct multilinear forms on their balanced spans. For detecting forms fix the target value to one. For target-zero forms count both nonzero scalar multiples. The zero form is excluded.

On two boards the 28-hit detecting forms number **16,650**. Exactly 1,800 are products of a seven-hit one-board form and an ordinary four-hit form. The other **14,850** have matrix rank two. There are also 7,200 detecting forms with 31 hits. The formulas below give all counts at all lengths for supports below 2D.

These counts use the balanced-cut classification. Its normalized minimum products each choose one of the 15 ordinary pair cuts on every board. Every smaller-than-2D form with target value one is either a minimum product or −(P+Q) for two normalized minimum products. Every nonzero target-zero form in this range is P−Q. [Project discussion on balanced characteristic-three formulas](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

## Counts

For each ordered pair P,Q let s count positions where their local pairs are different and adjacent, and r those where their local pairs are disjoint. For s+r ≤ n, the number of ordered pairs of this type is

    A(n,s,r) = 15ⁿ · binom(n,s) · binom(n−s,r) · 8ˢ · 6ʳ.

Each chosen pair has eight adjacent pairs and six disjoint pairs available. There are 15ⁿ normalized detecting forms at the minimum D.

For j = 1,…,n, the number of normalized detecting forms with support 2D−4ⁿ⁻ʲ is half the sum of A(n,s,r) over s+⌊r/2⌋ = j. For k = 1,…,n, the number of target-zero forms with support 2D−2·4ⁿ⁻ᵏ is the sum of A(n,s,r)/m(s,r) over s+⌈r/2⌉ = k. The multiplicity m equals four at (s,r) = (1,0), equals three at (0,1) and (0,2), and equals one elsewhere.

| Boards | Support and count at target one | Support and count at target zero |
| ---: | --- | --- |
| 1 | 4 → 15, 7 → 60 | 6 → 60 |
| 2 | 16 → 225, 28 → 16,650, 31 → 7,200 | 24 → 4,500, 30 → 36,000 |
| 3 | 64 → 3,375, 112 → 1,073,250, 124 → 3,726,000, 127 → 864,000 | 96 → 162,000, 120 → 5,265,000, 126 → 5,616,000 |

## Why representations can be counted

Remove the sites where the two products agree. If they differ at three or more sites, flatten along any differing site. The two tail products differ projectively on at least two other sites. Their linear span contains exactly those two pure lines, because their nontrivial linear combinations have a flattening of rank two. A second representation must use those same tail lines. Their first factors are then determined, and normalization removes scalar ambiguities. Flattening ranks determine which sites differ.

When exactly two sites differ, the local span of two adjacent ordinary cuts contains exactly two ordinary projective lines. The span of two disjoint ordinary cuts contains exactly three. In the disjoint case write the three normalized forms as A,B,C, with A+B+C = 0. These local facts follow from the one-board support counts for sums and differences. If either site's two pairs are adjacent, its two ordinary lines are determined, and the representation is unique up to ordering for a sum and unique with the chosen signs for a difference.

It remains to take disjoint pairs at both sites. Choose the two left factors A and B and the right factors X and Y. Replacing A by −B−C in A⊗X+B⊗Y leaves coefficient Y−X on B. This is target-zero and cannot be an ordinary line, so that sum has only its original unordered representation. Replacing A in A⊗X−B⊗Y leaves coefficient −X−Y on B, which is the third ordinary right factor. Each of the three unordered left bases gives exactly one oriented difference. This explains m(0,2) = 3.

With one differing site, an adjacent sum has a unique unordered representation. An adjacent difference depends only on its two noncommon matching indices. There are four choices of shared index. For disjoint pairs the six indices form a matching of three pairs. Their three ordinary cuts A,B,C satisfy A−B = B−C = C−A over F₃, giving three representations of each directed difference. Adjacent and disjoint differences yield distinct one-board forms. The direct one-board enumeration in the checker verifies these multiplicities.

## Replay

Run the command in this directory with Python 3. It uses the standard library.

    python verify.py

The verifier rebuilds every ordered one- and two-board pair, checks the representation multiplicities, and compares the counts to the formulas.
