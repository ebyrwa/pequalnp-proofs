# The unique two-board optimum and a three-board lower bound modulo nine

For every t≥2, the unit target on two independent K₃,₃ boards over ℤ/3ᵗ has **one orbit of minimum formulas**, of length 13. The support and coefficients are the reduction of the known dyadic formula, up to independent permutations of the six matching coordinates and orientation of term signs. On three boards the unit target requires **at least 38 terms** over every such ring. On two boards over ℤ/3, the minimum is ten and uses a different support. [Earlier proof of the 13-term minimum at higher precision and its dyadic witness](https://github.com/ebyrwa/pequalnp-proofs/blob/f935288be626bc5844260dfb95b1bb564635d998/notes/data/pfaffian-number/two-board-unit-mod-nine-exact-thirteen/README.md) · [Ternary minimum formulas](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

## Detecting sets

Write u for the all-ones matching vector and choose the orientation of each signing so its first coordinate is positive. Ten labels are balanced, with three plus and three minus signs. Six are singleton labels, whose signs differ in exactly one position from a constant vector.

Work first modulo nine. A covector f retains labels a for which f·a is nonzero. Among the 9⁶ covectors, classify those with f·u a unit as class 0, and those with f·u equal to three or six as class 1. The respective families have 96 and 127 inclusion-minimal retained label sets. A support for a one-board unit target must meet every set in both families. A support for a nonzero multiple of 3u must meet every class-0 set. The resulting minimal allowed pairs of counts (singleton, balanced) are

| Target | Minimal count pairs passing the support test |
|---|---|
| Unit | (1,4), (2,3), (3,1), (6,0) |
| Three times a unit | (0,4), (2,3), (3,1), (6,0) |

These are necessary conditions. They also apply to raw lists containing repeats. Each target needs at least four terms.

## Classifying a minimum two-board formula

The sixteen standard covectors consist of the all-ones covector and the fifteen sign vectors with two minus signs. Their supports form a design in which every label occurs six times and every two distinct labels occur together twice. For a length-13 two-board unit formula, each of the sixteen cuts needs at least four terms. The ten cuts avoiding a label of degree xᵢ contain every other label four times, so 4(13−xᵢ)≥40 and xᵢ≤3.

The verifier generates all integer row degrees x in this range, of total thirteen. The class-0 and class-1 cut tests leave 2,880 labeled vectors, belonging to 23 matching-coordinate orbits. For a fixed x, let zᵢ be the count at first label i and a singleton on the second board. On each cut, sums of z and of x−z must satisfy the corresponding necessary count pair. These tests leave 56 assignments on the 23 fixed representatives. There are 25 colored orbits after applying the permutations that preserve the degrees.

A raw formula of length thirteen has distinct sites and nonzero coefficients, since the established two-board minimum is thirteen. Choose compatible colored representatives for the rows and columns of its simple bipartite support. The two boards admit independent matching permutations, so this choice preserves all possible formulas up to relabeling. Enumerate the possible edges in each row, enforcing the two required color sums at both endpoints. For every completed support solve its 36 matching equations modulo nine. Unit pivots eliminate variables and equations. Once every remaining matrix entry is a multiple of three, each remaining right-hand side must also be a multiple of three. Dividing that remaining system by three reduces it to linear equations over the field with three elements.

There are **76,032** support tests with the colored representatives fixed. Exactly six supports pass. The verifier explicitly finds matching permutations carrying the supplied dyadic support to each of them. Each has 13 independent columns modulo three. A 13-by-13 minor is therefore a unit modulo every power of three. The dyadic coefficients solve on this support at every precision and that minor makes the coefficients unique. Conversely, every 13-term formula at higher precision reduces to a 13-term formula modulo nine, since losing any term would violate the two-board minimum there. This proves the classification.

In particular, any length-13 unit formula has **nine singleton occurrences on each axis, eight shared**. This distribution is read from the witness or any of its six accepting supports.

## Excluding 37 terms on three boards

Suppose a three-board unit formula has at most 37 terms. Pad its list of labels to length 37 for the necessary counting tests. A class-0 cut leaves a two-board unit target and needs thirteen terms. A class-1 cut leaves a target of additive order three and needs ten. For the latter bound, apply the fifteen ordinary two-minus-sign covectors to the two-board formula. Each has unit target value on u and therefore leaves a nonzero one-board target needing four terms. Each term occurs in at most six of the fifteen restrictions. Hence the required length is at least 15·4/6=10.

For one axis of the padded list, index its degree vector by the sixteen signing labels. Use the ordinary design cuts with floor thirteen, and the all-ones singleton cut with floor ten. Their sixteen nonnegative excesses have total

    6·37 − (15·13+10) = 17.

Write D for the design incidence matrix, with cuts as rows. Since DᵀD=4I+2J, the excess vector e determines all label degrees. For a label i,

    4xᵢ = 78 − 2·37 − 3·1{i is singleton} + (Dᵀe)ᵢ.

The verifier enumerates each half of e separately and matches the total and all sixteen residues modulo four. It imposes all 96 class-0 and 127 class-1 lower bounds. Exactly 15,498 labeled degree vectors remain, in 77 orbits. This step uses only integer arithmetic.

For such a vector x, let F be its class-0 cuts of degree exactly thirteen. For each label i count the members of F containing i. Repeat that number xᵢ times and sort the resulting 37 numbers in decreasing order. Suppose a second axis has s singleton occurrences. The sum of the first s numbers is an upper bound on their total visits to F. Each cut in F is an actual 13-term two-board unit formula, even in the padded list, because any dummy or vanishing term would give a shorter representation. Every cut therefore needs nine visits from the second axis. Its degrees are compatible with x only if the first s numbers sum to at least 9|F|. Apply the same test in the opposite direction. **No pair among the 77 orbits passes both tests.** This proves the three-board lower bound. Reduction modulo nine gives the same lower bound for all t≥2.

The lower bound also applies to the target r·u³ over any commutative ring R such that 3r does not belong to 9R. In R/9R the image of r has additive order nine and does not belong to 3(R/9R). For any proposed support, diagonalize its matching matrix over ℤ/9 by row and column operations. The same operations act on the quotient-ring equations. A zero diagonal row enforces the same condition as for the unit target because r has order nine. A diagonal entry three cannot accommodate a unit multiple of r on the right. All remaining diagonal conditions are solvable over ℤ/9. Thus a support for the scaled target in the quotient would already support the unit target over ℤ/9.

## Replay

Run `python3 -B verify.py` with Python 3 and a C++20 compiler named `g++`. The optional environment variable `CXX` can specify a different C++20 compiler. The replay regenerates all intermediate tables in a temporary folder. The cut geometry and colored-margin method build on the earlier two-board minimum proof. The supplied dyadic witness is the same thirteen-term seed. [Earlier two-board verifier](https://github.com/ebyrwa/pequalnp-proofs/blob/f935288be626bc5844260dfb95b1bb564635d998/notes/data/pfaffian-number/two-board-unit-mod-nine-exact-thirteen/margins.cpp) · [Original dyadic seed](https://github.com/ebyrwa/pequalnp-proofs/blob/fe92ff09f1a7b9df40d4b1aa386c7dfbea3d2317/notes/data/pfaffian-number/six-board-transfer-prime-power-237/starts/base-2.txt)
