# Eighteen possible coefficient magnitudes for a real 41-term checkpoint formula

On every minimal real support in the supplied three-board length-41 checkpoint, each scaled coefficient W=8c has absolute value in

    1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 32, 36, 48, 54, 64, 72.

At least one must exceed two. This result gives a finite coefficient search on all 587,980 rooted triples of the checkpoint. Its scope depends on the archived list of 57 candidate color histograms and 314 margins, as in the integrality proof. The unrestricted real interval remains 41–45. [Integer numerator theorem and input provenance](https://github.com/ebyrwa/pequalnp-proofs/blob/c59d9039da3199261a478aa1ba232b536df5f8fb/notes/data/pfaffian-number/real41-checkpoint-eighth-integrality/README.md) · [Exclusion of the four smallest signed coefficients](https://github.com/ebyrwa/pequalnp-proofs/blob/85d130e89663fd663b3f588704ff2b19051f1a00/notes/data/pfaffian-number/bounded-coefficient-three-board-42/README.md)

## Prime divisors and short contractions

Let a signing column contain its six matching signs, and let u be the vector of ones. The three-board matching equation is Σ W a⊗b⊗d=8u⊗u⊗u. By the earlier result on this checkpoint, W is an integer. If a prime p≥5 divided W, reduction modulo p would delete its term. Dividing the resulting equation by eight would give a formula of at most 40 terms over the field of p elements. The established three-board lower bound there is 41. Thus |W| is a product of powers of two and three. [41-term lower bound over fields](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

The 41 columns of a minimal support are rationally independent. Choose 41 rows giving a nonsingular square matrix. Cramer's rule and Hadamard's determinant inequality give |W|≤8·41²¹. Each row of the sign matrix has Euclidean length √41, including after any one column is replaced by the all-ones column. The nonzero denominator determinant has absolute value at least one.

An ordinary cut on a board uses a six-coordinate covector with two minus signs, so it has value two on u and absolute value four on each retained label. The real 13- and 14-term two-board classifications imply that every original nonzero term seen alone in its projected position has |W|≤2 on a cut of either size. If a position repeats in a raw 14-term cut, exactly two terms occupy it and the merged position belongs to the 13-term minimum. Their signed W values sum to ±1 or ±2. Therefore if either term has absolute value greater than two, the two positive magnitudes differ by one or two. [Exact short-slice weights](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/weights.py)

Enumerating all positive 3-smooth integers up to the determinant bound gives these pairs at distance one or two:

    (1,2), (1,3), (2,3), (2,4), (3,4), (4,6), (6,8), (8,9), (16,18).

Consequently all weights touched by a raw 13- or 14-term ordinary cut have magnitude at most 18. An odd weight touched by such a cut is at most nine. At most seven of the original weights are even. Indeed the binary reduction on the odd terms needs at least 32 terms, and their count is even. If 32 odd terms occurred, every one of the sixteen labels would occur twice on each board. Every supplied margin has an entry less than two, which rules this out. [Binary minimum and its marginal equality case](https://github.com/ebyrwa/pequalnp-proofs/blob/972c45dceb6949cc067f8b495e3016609ca0b518/notes/data/pfaffian-number/odd-coefficient-binary-tensors/README.md)

## Isolating a remaining coefficient

Call an active label free if no ordinary cut of raw size 13 or 14 contains it. Of the 314 source margins, 199 have no free labels, 109 have one, and six have two. Only a term with three free labels can have magnitude above 18.

To bound such a term, fix its label a on one board. If a is the only free label, use the functional ℓ(x)=a·x/6. When a second free label b exists, take z=6a−(a·b)b and set ℓ(x)=(z·x)/(z·a). This gives ℓ(a)=1 and ℓ(b)=0. Its absolute value on every signing label distinct from a is less than one. Choose one such functional on each board. Their product takes value one on the selected triple and kills every other triple of free labels.

Take the absolute value of the matching equation under this product functional. For every other term let w be the product of the three absolute functional values. The following three sums bound its total possible contribution.

- Give every other term a base contribution of 2w.
- Add 7w for terms missed by ordinary 13-cuts on all three boards.
- Add a further 9w for at most seven of those terms, allowing for even weights.

Terms with three free labels have w=0 unless they are the selected triple, which is omitted from these sums. The three levels therefore bound the contribution of every other term. Add 8 times the absolute value of the product of the three functionals on u.

The verifier bounds each sum using the three source margins. On a single board it lists the positive functional levels in increasing order. A product of levels is the sum of products of their successive increments, over all threshold triples below those levels. At each threshold triple, the number of retained terms is at most the smallest of the three marginal counts and the applicable total cap. The selected term is removed before all counts.

At a threshold of one, that coordinate must equal the selected label. Two thresholds of one fix a pair of labels. If a cut through either label retains n terms, the other fixed label appears at most n−11 times by the two-board degree bound. Subtract one for the selected term to obtain an upper bound on the other occurrences of that pair. Three thresholds of one leave no other term because a minimal support has distinct triples. [Two-board degree bound](https://github.com/ebyrwa/pequalnp-proofs/blob/c59d9039da3199261a478aa1ba232b536df5f8fb/notes/data/pfaffian-number/real41-checkpoint-eighth-integrality/README.md)

The largest rational upper bound over all relevant margins and free triples is **1189/16**. The greatest positive 3-smooth integer below that value is 72.

## Replay

Use Python 3.10 or later. The replay uses the standard library and the unchanged public checkpoint input.

1. Open a terminal in this directory.
2. Run `python3 replay.py`.
3. Check the list of 18 magnitudes and the final `PASS`.
