# The unit on two boards takes exactly thirteen terms modulo nine

For two independently weighted copies of K₃,₃, the minimum number of products of signed determinants for the unit target over **Z/3ᵗ is 13 for every t ≥ 2**. Coefficients and signings are unrestricted. At t=1 the minimum is 10. In particular, a formula obtained by lifting a minimum ten-term ternary support needs at least fifteen terms modulo nine, while a different support attains thirteen. [Ternary optimum and orbit classification](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

The six coordinates on a board index its perfect matchings. A signed determinant has an odd number of negative matching coefficients. Normalize the first coordinate to +1, absorbing the overall sign into the coefficient. There are sixteen signing labels. Ten have three negative entries and are called balanced. The other six are singleton labels. Write u for the six-vector of ones.

## The upper witness

The supplied thirteen distinct pairs and integer numerators reproduce 4u⊗u. The label order is the lexicographic product with +1 first in the last five coordinates, restricted to an odd number of minus signs. The verifier evaluates all 36 matching coefficients over the integers. Division by four gives the upper bound at every odd modulus. This witness is the previously published dyadic two-board seed. [Dyadic seed file](https://github.com/ebyrwa/pequalnp-proofs/blob/fe92ff09f1a7b9df40d4b1aa386c7dfbea3d2317/notes/data/pfaffian-number/six-board-transfer-prime-power-237/starts/base-2.txt)

## The lower bound

Work first modulo nine. A covector f on one board detects exactly the labels a with f·a ≠ 0. Class 0 consists of covectors with f·u a unit. In class 1, f·u is 3 or 6. Enumerating all 9⁶ covectors and dropping supersets within each class leaves 96 and 127 inclusion-minimal detecting sets, respectively.

After contraction on the first board, a class-0 cut leaves a one-board unit multiple of u. Its labels must intersect every detecting set of both classes. A class-1 cut leaves a nonzero multiple of 3u and must intersect every class-0 detecting set. A cut can include terms with vanishing effective coefficients or repeated labels. Keeping these occurrences only increases its singleton and balanced counts. Testing all 2¹⁶ one-board masks gives the following coordinatewise minimal pairs of counts necessary for each target.

| Target after contraction | Minimal pairs (singleton, balanced) for the detecting-set test |
| --- | --- |
| Unit multiple of u | (1,4), (2,3), (3,1), (6,0) |
| Nonzero multiple of 3u | (0,4), (2,3), (3,1), (6,0) |

In particular, every detecting cut needs at least four raw terms. Suppose that a two-board formula has at most twelve terms. Pad its list of label pairs to length twelve for these necessary counting tests. Write xᵢ for the resulting number of terms with first label i. The sixteen covectors with entries ±1, first entry +1 and an even number of minus signs all detect the target. Each sees six labels. Each label occurs in six of the cuts and each pair in two. For any label i, the ten cuts missing i contain every other label four times. They need at least forty incidences. Hence 4(12−xᵢ) ≥ 40 and xᵢ ≤ 2.

The checker enumerates all vectors x in {0,1,2}¹⁶ of sum twelve. It requires every minimal detecting set to contain at least four terms. Permuting the six matching coordinates and renormalizing signs leaves five possible vectors up to symmetry. On each representative, enumerate zᵢ from zero to xᵢ. Here zᵢ counts the terms with a singleton on the second board. On a detecting set B, the two counts are Σᴮzᵢ and Σᴮ(xᵢ−zᵢ). They must dominate at least one terminal pair for the corresponding class. **No assignment survives.** This excludes every length at most twelve. Reducing a unit formula modulo nine proves the lower bound at every higher power of three.

The same lower-bound proof works in any commutative ring R with scalar target r such that 3r does not belong to 9R. Pass to R/9R, where 3r is nonzero and every ordinary integer unit modulo nine remains invertible. The upper bound applies when four is invertible in R. In particular, the two-board minimum is thirteen for every target of additive order nine in a commutative ring of characteristic nine.

Run `python3 -B verify.py` with Python 3 and a C++20 compiler named g++.
