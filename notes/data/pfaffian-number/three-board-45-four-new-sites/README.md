# Four new signing sites cannot shorten the 45-term three-board formula

A formula for three independent K₃,₃ boards over the ternary field needs at least **five new signing tuples** to improve on the published 45-term dyadic formula. Within four new tuples there are exactly **330 other supports of length 45**. Every one gives an exact dyadic formula. The same local lower bound applies modulo every power of three and over the dyadic rationals by reduction modulo three. The reference formula and the earlier three-new-site lower bound modulo nine are prior work. [Published 45-term formula](https://github.com/ebyrwa/pequalnp-proofs/blob/fe92ff09f1a7b9df40d4b1aa386c7dfbea3d2317/notes/data/pfaffian-number/six-board-transfer-prime-power-237/starts/formula45.txt) · [Earlier proof that an improvement modulo nine needs at least three new sites](https://github.com/ebyrwa/pequalnp-proofs/blob/cba14c6abbf1c8ed476de1b4377d0ba09dd08e94/notes/data/pfaffian-number/prime-power-unit-and-lift-bounds-through-twelve/README.md#changing-the-45-term-three-board-upper-formula)

A site is a tuple of three normalized signing labels, one per board. The support is the set of sites with nonzero coefficients. Count new sites relative to the one published support. All 45 original coefficients may change. These bounds describe this neighborhood of a fixed formula. The following counts are on labeled boards.

| New sites | Other supports of length 45 | Shorter supports |
| ---: | ---: | ---: |
| 1 | 0 | 0 |
| 2 | 24 | 0 |
| 3 | 36 | 0 |
| 4 | 270 | 0 |

The 331 supports, including the original, meet **307 symmetry orbits**. Here symmetry permits independent permutations of the six matching coordinates on each board and permutations of the three boards. Within this list, 283 orbits occur once and 24 occur twice.

## Why the search covers every support

Write M for the 216-by-4,096 integer matrix of three-board signing tuples on six matching coordinates per board. The 45 input weights satisfy the integer equation M c = 8𝟙. The verifier checks every entry of this equation. Eight is invertible modulo every power of three.

The 45 seed columns reduce to the first 45 unit vectors by row operations over ℤ/9. Each pivot is also a unit modulo three. The last 171 entries of every seed column now vanish. For any proposed nonzero coefficients on new columns, their weighted sum must vanish on these 171 rows modulo three. The first 45 rows then determine all original coefficients. A k-site addition must cancel at least k of them to keep the length at most 45.

The search assigns each outside coefficient either +1 or −1 in the ternary field. For up to four distinct new sites, split their sorted list into two signed lists of size at most two. A zero residual requires their sums to be negatives. To find the matches, the program first takes 64 fixed linear measurements of each residual. It sorts the signed singletons and pairs by a hash that treats a measurement and its negative alike. Every exact relation gives a match, including when a pair has zero measurement. The program checks matches against all 171 residual coordinates and tests both overall signs on the 45 pivot rows. A hash collision can add checks but cannot remove a solution. Every one-site measurement is nonzero, and the original pivot columns give a unique zero-new-site solution.

There are 42, 2,079 and 52,993 residual relations, up to overall sign, on two, three and four distinct new sites. For each k, no orientation cancels more than k original coefficients. The orientations that cancel exactly k give the 24, 36 and 270 alternatives in the table. The checker verifies that all supports are distinct.

## Lifting the alternatives

For each surviving ternary coefficient at a new site, try its three lifts modulo nine. Check the 171 residual rows and use the pivot rows to recover all old coefficients. Exactly one lift preserves the 45-term support in each case. With all coefficients chosen in the interval [−4,4], direct integer multiplication gives **8 at all 216 matching triples**. Dividing by eight gives the unit formula over the dyadic rationals, and reduction gives all precisions modulo powers of three.

In fact each of the 331 supports is linearly independent modulo three. Otherwise, one could use a nonzero dependence on that support to cancel one coefficient in its formula. The shortened formula would still use at most four new sites, contradicting the enumeration. A full-column-rank minor modulo three stays invertible modulo every power of three. Thus the coefficients on each of these supports are unique at each ternary precision.

To count orbits, first minimize the 16 label multiplicities on each board under all 720 matching-coordinate permutations. Sort the three resulting margins. Among all local and board permutations that realize those margins, take the lexicographically least sorted site list. This representation agrees exactly on supports in the same orbit.

## Replay

The check requires Python 3, NumPy, a C++17 compiler named `g++`, and about 0.5 GB of working memory. Run `python3 -B verify.py` from the packet directory. With Python on Windows and the compiler in WSL, run `python -B verify.py --wsl --work-parent .`. The verifier builds all search data in a temporary directory. Add `--formulas alternatives.json` to save the 330 integer identities. Each entry contains pairs of a zero-based site index and an integer numerator, with common denominator eight. The site index for labels (i,j,k) is 256i+16j+k.
