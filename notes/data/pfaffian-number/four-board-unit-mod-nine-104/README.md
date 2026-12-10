# Four unit boards require at least 104 terms modulo nine

Over ℤ/3ᵗ for every t≥2, at least **104 signed-determinant products** are needed for four independent K₃,₃ unit boards. The same four-board lower bound holds for a scalar target r over any commutative ring R with 3r outside 9R. The new three-board statistics are at least **53 singleton occurrences at length 38** and **33 at length 40**. The preceding work gives 42 at length 39. Combining these bounds shows that a list of 103 four-board terms would fall short by at least two singleton visits. [Four-board lower bound of 103 and the length-39 statistic](https://github.com/ebyrwa/pequalnp-proofs/blob/902dddd4e865018370c338698c9131303bcbf50c/notes/data/pfaffian-number/four-board-unit-mod-nine-103/README.md)

## The two-board inputs

A projective signing is balanced if its six matching signs split into two triples, and singleton if one sign differs from the other five. The all-ones cut sees exactly the six singleton labels. A class-0 covector has unit pairing with the target u modulo nine. A class-1 covector has pairing three or six. Their 96 and 127 inclusion-minimal detecting sets are generated directly from all covectors modulo nine.

A unit two-board formula needs thirteen terms. Every length-13 one has singleton distribution (9,9,8), where the third count is the number of terms singleton on both axes. The earlier length-14 calculation enumerates 66 necessary distributions after transposition; each marginal singleton count lies between six and eleven. For unit formulas of arbitrary length, each axis has at least four singleton occurrences, by its all-ones cut. For a two-board target of additive order three, an n-term list on a chosen axis has at most 6n−60 singleton occurrences. Its fifteen ordinary cuts each need four one-board terms, and they count each balanced term six times and each singleton term five times. [Unique two-board optimum](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md) · [Length-14 colored enumeration](https://github.com/ebyrwa/pequalnp-proofs/blob/044e9c28409f9681ce4d14c0bd3d4a87e6cd11a4/notes/data/pfaffian-number/four-board-unit-mod-nine-102/README.md)

## Why length 38 needs 53 singleton occurrences

The earlier cut generator finds 547,780 labeled axial margins x, in 1,401 matching-permutation orbits. Let s be the singleton total on a second axis. Consider all cuts of one fixed type and size on the first axis. Repeat each label's number of visits to this family xᵢ times. The bottom s and top s values bound the total visits by the opposite singletons. Apply this to the class-0 cuts of size 13 and 14, with opposite singleton ranges [9,9] and [6,11], and to class-1 cuts of sizes 10 and 11, with ranges [0,0] and [0,6]. Fifteen unordered triples of axial orbits with total singleton count at most 52 pass these checks in all directions.

For a fixed source margin x and opposite singleton total s, enumerate the integer vectors z with 0≤zᵢ≤xᵢ and sum s. Here zᵢ counts terms singleton on the opposite axis at source label i. Test every minimal cut. At a class-0 cut use the preceding 13-, 14- or larger-size bounds, and at a class-1 cut use the upper bound 6n−60. The search prunes a partial assignment only when its current mass exceeds a required maximum or the remaining mass cannot reach a minimum.

For each pair of axes, its shared singleton count must occur in the enumerations from both directions. Only two triples survive these intersections. In each, the axes have singleton totals (16,18,18), and the two degree-18 axes have the same margin type. In the first triple the degree-16 axis must share six singleton terms with each other axis. In the second it can share two or six.

Fix either candidate degree-16 margin x. Let v and w be any enumerated vectors marking the singleton terms of the other two axes at each input label. If z counts their joint singleton occurrences, the necessary coordinate bounds are

    max(0,vᵢ+wᵢ−xᵢ) ≤ zᵢ ≤ min(vᵢ,wᵢ).

Every class-0 cut of size 13 must have z-sum eight. In a size-14 cut f the three sums (f·v,f·w,f·z) must be one of the 66 allowed distributions. The verifier enumerates all such v,w and the complete bounded choices of z. Neither candidate triple survives. Thus the singleton sum of a 38-term unit formula is at least 53.

## A 40-term formula needs 33 singleton occurrences

Each axis has at least ten singleton occurrences because the all-ones cut leaves a two-board target of additive order three. If their total were at most 32, each individual count would lie in [10,12]. For each of these three source totals, apply the integer weighted-visit bound of the preceding four-board proof. It gives at least eleven singleton occurrences on either opposite axis. Every axis is opposite to another, so all three would have at least eleven, a contradiction.

For completeness, the replay rebuilds all axial margins needed here and for the four-board count below with the weighted-edge generator. Index the ordinary cuts by the edges of the six matching coordinates. Let n be the list length, q their cut floor, s the source singleton total, and sᵢ the individual singleton degrees. The edge weights are cut excesses above q. The sum at vertex i is 4sᵢ+2n−s−5q by the symmetric design identity. Each balanced label splits the coordinates into two triples. Its degree times four equals 6q−2n plus the total weight of the six edges internal to those two triples. Permute the singleton degrees into sorted order, generate all nonnegative integer edge weights with the six vertex sums, and check integrality and every detecting set. The length-40 inputs are q=13 and the class-1 cut floor ten. [Weighted visit method and edge enumeration](https://github.com/ebyrwa/pequalnp-proofs/blob/902dddd4e865018370c338698c9131303bcbf50c/notes/data/pfaffian-number/four-board-unit-mod-nine-103/README.md)

## Excluding length 103

Suppose a four-board formula has at most 103 terms; pad its raw count to 103. Every ordinary cut leaves a three-board unit target needing at least 38 terms. If the cut has size 38, 39, 40 or at least 41, the three uncut axes need at least 53, 42, 33 or 30 singleton occurrences, respectively. For the last bound take an all-ones cut on each uncut axis. For a tight cut any padding can only leave an underlying shorter formula, which already supplies the required singleton bound.

On a source axis of singleton total s, the fifteen cut sizes sum to 618−s, so s≤48. The all-ones cut leaves a three-board target of order three needing at least 28, so s≥28. The same edge enumeration now uses n=103, q=38, and class-1 floor 28. For each feasible s, add the requirements 53, 42, 33 or 30 over its fifteen cuts. The minimum over admissible margin vectors is:

| Source total s | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 42 | 43 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum required | 605 | 608 | 609 | 620 | 629 | 636 | 649 | 660 | 669 | 688 | 706 | 717 | 729 | 740 |

The other source totals in [28,48] do not admit a margin. Every entry requires at least 16s+52 visits. If S is the singleton sum over all four axes, the total demand is therefore at least 16S+208. The order-three three-board lower bound holds also when the original coefficients have higher order. [Order-three descent](https://github.com/ebyrwa/pequalnp-proofs/blob/275fb64c0a526f4b16fa297abffc9f82a5f89fdb/notes/data/pfaffian-number/five-board-order-three-exact-184/README.md)

An individual term with k singleton labels supplies exactly 18k−k(k−1) such visits: for each of its k singleton labels the three other source axes supply six cuts each, with one fewer for each other singleton. Since k(k−1)≥2k−2, the term supplies at most 16k+2. Over all 103 terms the supply is at most 16S+206, two short of the demand. This excludes 103 terms. Reduction modulo nine and the previously established fixed-support diagonal argument give the stated precision and coefficient-ring extensions. [Fixed-support transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md)

## Replay

Run `python3 -B verify.py` with Python 3 and a C++20 compiler named `g++`. The program uses the standard libraries. It regenerates the full 14-term color table and 38-term margin orbits, the bounded overlap vectors, and the length-40 and length-103 margin checks. The cut and axial generators are adapted from the cited preceding proofs.
