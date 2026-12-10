# Every four-board formula of length 72 has balanced grouped coefficients

Work over F₃ on four independently weighted copies of K₃,₃. Normalize each signed determinant to have first matching coefficient +1, and absorb its orientation into the term coefficient. A balanced signing has three positive and three negative matching coefficients. The ten balanced projective signings span the hyperplane H defined by zero coordinate sum.

In every 72-term formula, choose any board and group the terms by their three normalized signings on the other boards. **Each resulting coefficient vector belongs to H.** The formula admits a balanced-only expression of length at most 72. The statement about grouped coefficients holds for the original expression, even with repeated signing tuples.

The argument uses the established three-board optimum of 28 and its classification. Every 28-term three-board optimum uses balanced signings on every board. The matching-vector model and the earlier near-optimum calculation are due to the project. [Project's classification of characteristic-three optima](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Earlier five-board lower bound and replay](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

## Proof

Choose a board A. On each other board B, write xᵢ for the number of occurrences of its six singleton signings and ten balanced signings. Every covector f with f(u)=1 detects at least 28 terms, where u is the all-ones vector. Call f tight if it detects exactly 28. The induced expansion on the other three boards is then a 28-term optimum. Hence a term with a singleton label on A must use a B-label invisible to *every* tight f on B.

There are 18 possible one-board degree orbits before any signed-overlap filter. For 13 of them every used label is visible to a tight cut. For two orbits there is one invisible used label, and for three orbits there are two. Any two distinct projective signings are linearly independent. It follows that the possible tails of the A-singletons belong to a tensor product of three independent sets. Their distinct tensor products are linearly independent.

Contract on A with the coordinate-sum functional. It kills the target and every balanced A-label. At each fixed tail, the sum of the remaining scalar coefficients must vanish by the tail independence. This says exactly that the original grouped coefficient on A has coordinate sum zero.

For y ∈ H, its shortest expansion using all sixteen projective signings has the same length as its shortest expansion using only balanced signings. The checker proves this on all 243 elements of H by two breadth-first searches. Replace the grouped coefficients on A by balanced expansions. Length can be preserved if desired. For a nonzero coefficient, replace one term by two copies of its negative to add one place. A zero group of size at least two can be made from cancelling pairs and triples of one balanced signing. The other-board labels remain fixed during a replacement. Apply the preceding argument on every board in turn.

## Degree enumeration

Use the 15 normalized covectors indexed by pairs of matching positions. The covector for {i,j} has entries 1 at those positions and 2 elsewhere. It detects a singleton exactly on the five pairs incident to its exceptional matching coordinate. A balanced signing is detected on the six pairs whose two positions have equal signs.

Let mₑ be the degree detected by the pair e, let n=72, and let s be the total singleton degree. Then Σmₑ=6n−s and mₑ≥28. For each label i sum mₑ over its incident pairs. This sum is 4xᵢ+2n for a balanced label and 4xᵢ+2n−s for a singleton. These identities follow by counting common incident pairs of two columns. They recover the candidate vector x from its 15 pair totals and s.

Modulo two, the pair totals have the form c+pᵢ+pⱼ. A singleton gives a cut of the six matching positions and a balanced label gives the complement of such a cut. Complementing all pᵢ leaves their pair sums unchanged. Up to a permutation, one can take at most three of the pᵢ equal to one. The verifier enumerates both values of c, all such parity patterns and every allocation of the remaining even excess. It checks nonnegative integer degrees and all normalized covector cuts before quotienting by coordinate permutations.

## Replay

Run the command with Python 3.

~~~sh
python verify.py
~~~

The standard-library checker reconstructs the 18 orbits and verifies both distance tables.
