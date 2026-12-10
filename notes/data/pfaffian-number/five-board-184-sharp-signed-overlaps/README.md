# Sharp signed overlaps of the two known five-board optima over F₃

Fix one formula from either of the two published 184-term orbits for five independent K₃,₃ boards. Compare it with a distinct formula from either orbit. Each five-board site is a tuple of five projective signing labels, each normalized to first matching coordinate +1. Let I count common sites and M count those common sites carrying opposite coefficients.

| Orbit pair | Largest I | Largest M | Largest I+M | Shortest negative sum of two distinct words |
|---|---:|---:|---:|---:|
| 0 and 0 | 88 | 88 | 176 | 192 |
| 0 and 12 | 84 | 84 | 168 | 200 |
| 12 and 12 | 76 | 76 | 152 | 216 |

Each row's three maxima occur in the same pair, with opposite signs at every common site. The negative sum of two normalized formulas is another normalized formula in characteristic three. Its length after collecting identical sites is 368−I−M. The replay recovers a pair attaining each row and checks the resulting formula on all 7,776 matching coordinates.

The inputs are ebyrwa's two 184-term edge-mask witnesses. The five-board minimum 184 and the exact signed construction are prior work. [Five-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Balanced optimum and cover arguments](https://github.com/ebyrwa/pequalnp-proofs/blob/068c87ac658e2dc48b9651731ff57980bd790881/notes/data/pfaffian-number/five-board-balanced-184-and-raw73/README.md)

## Consequence for a six-board formula of length 460

On each board, sum the fifteen ordinary cut inequalities. Each cut is indexed by an edge of K₆ on the six matching positions. It keeps six occurrences across the cut family for each balanced label and five for each singleton label. Every cut needs at least 184 five-board terms. Since 15·184=6·460, every board in a length-460 formula must be entirely balanced and each of its fifteen cuts must have exactly 184 terms.

Each balanced label occurs in six ordinary cuts, and two different balanced labels occur together in two. If a label occurs n times in the 460-term formula, the sum of the sizes of its six incident cuts equals 4n+920. Thus 4n+920=6·184, so each of the ten labels occurs 46 times.

Consider two ordinary cuts indexed by disjoint edges of K₆. They are both nonzero on two balanced labels. The signs are opposite on each label, since the two disjoint pairs must lie in different triples of the balanced partition. After normalizing both cuts to preserve the target, their two raw 184-term children therefore share 92 opposite occurrences. Each child is optimal, so it has no repeated projected tuple. Those 92 occurrences are 92 distinct opposite sites.

The overlap table excludes every pair of distinct known optima from having 92 opposite sites. Identical optima have no opposite sites. Hence on any board the cuts from the two known orbits are indexed by pairwise intersecting edges of K₆. There are at most five such edges, with equality only when they form a star. **At least ten of the fifteen cuts on every board of a length-460 formula must belong to as-yet-unclassified optimum families.** This is conditional on a length-460 formula existing. The same argument also prevents any signed nine-cut grid with two adjacent known optima in the 92-opposite positions.

## Exhaustive signed comparison

All permutations of the six matching coordinates are allowed independently on every board, along with all permutations of the five boards. The replay generates the action of each physical permutation on all ten normalized balanced labels and records its orientation sign. It also verifies that the original support on each orbit has simple projections onto every three boards. The source and target can coincide only when both their supports and their coefficients coincide: an optimal support is linearly independent, since a dependence can cancel a coefficient and shorten the formula.

For each of the 120 board orders, the first pass asks whether matching-coordinate permutations carry the entire formula to itself. A support-preserving transformation must preserve its pair degree table. The search tests all 720² possibilities on the first two boards and only uses this pair-table condition in the full-support automorphism pass. The resulting board permutation stabilizers have orders 12 and 120. The verifier checks closure. Independent relabelings on the two sources reduce the arbitrary relative board order to three double cosets for orbit 0 against itself, one across the orbits, and one for orbit 12 against itself.

For each of the five surviving relative board orders the full comparison tests every first pair of matching-coordinate permutations without the pair-table restriction. It counts supported matches after each possible third permutation by looking up projected triples. No triple is repeated. Each matched triple therefore specifies at most one full target site. The fourth and fifth board permutations can only discard candidates. The program rejects a prefix if fewer than 64 sites can match. Such a pair has I≤63, M≤63 and I+M≤126, below every reported maximum. The orientation is multiplied across all five coordinates on the last board. The extrema are calculated on distinct supports and their attaining examples are independently reconstructed from the original masks.

## Replay

The replay requires Python 3, Bash and a C++20 compiler. Windows replay uses WSL. No numerical package is required.

~~~sh
python -B verify.py --work work
~~~
