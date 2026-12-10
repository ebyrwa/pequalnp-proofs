# Eight ternary boards need at least 2,857 terms

The product of the permanents of eight independently weighted K₃,₃ boards needs at least **2,857 signed determinant products over F₃**. The preceding one-step count was 2,856. The ordinary single-axis count then gives **7,144 on nine boards**, up from 7,142. These are lower bounds. The inputs are the five-board minimum of at least 182, the six-board minimum of at least 456, and the two-step seven-board bound of 1,142 with its equality profiles. The replay rebuilds all 736 necessary seven-board pair tables used below. [Seven-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/6877c38a2ab5327896f8b7d62196945ac39b1d5f/notes/data/pfaffian-number/ternary-seven1142-two-step/README.md) · [Equality profiles and pair-table derivation](https://github.com/ebyrwa/pequalnp-proofs/blob/fd917144d6c578cb79acd6e77e531e9394922571/notes/data/pfaffian-number/two-step-equality-all-balanced-profiles/README.md)

## Raw restrictions at seven boards

The ten balanced signing labels each have three positive and three negative matching coordinates. A singleton signing has one exceptional coordinate. The fifteen ordinary design cuts each use four balanced and two singleton labels. An axis degree is the number of raw terms carrying a particular label.

In a length-1,142 formula, independently replace the signings on each board using between one and four distinct singleton labels by balanced signings. To do so, orient each singleton as u+eⱼ with u the six-vector of ones. Choose two unused positions and let v have its two negative entries there. Replace each used singleton by v+eⱼ, which is balanced. The signed sum of its singleton tails is zero by coordinate sum on that board, so this replacement preserves the tensor and the raw counts on every other board. A shorter result after combining terms would contradict the seven-board lower bound. Boards with at least five distinct singleton labels would therefore survive this procedure. The equality table test excludes such a board whenever every axis is balanced or uses at least five singleton labels. Consequently all weakly mixed boards can be normalized and no strongly mixed board existed.

Any two normalized axes at 1,142 have the same one of the two degree orbits from the preceding proof. Fix the normalizations on all other boards. Every allowed pair of unused positions on the remaining board must lead to that same orbit. The verifier tries every choice for each of the 18 raw axial orbits. Only six survive. Two are balanced, and each of the other four has exactly four singleton occurrences. Every balanced label has raw degree 113, 114 or 115 in these six orbits. A restriction of raw length 1,142 can be used directly: a collision of projected terms would give a shorter formula.

## Integer tables at eight boards

Suppose length 2,856 is possible. Normalize boards with at most four distinct singleton labels as above. For every ordinary cut, at least 1,142 terms survive. On each board the fifteen cut sizes sum to 6·2856−s, where s is the singleton total. This leaves only six excess incidences above the demands. Subtract 240 from the degree of every balanced label. The result totals 456 and has ordinary demand 182. The inverse design identities and the parity enumeration in the seven-board proof give three raw degree orbits. Two obey the singleton normalization:

- A balanced axis has four degrees 45 and six degrees 46 after subtraction. Twelve cuts have size 182 and three have size 184.
- A mixed axis has all ten balanced degrees 45 and six distinct singleton degrees one. Every cut has size 182.

The ordering of the degrees relative to the fifteen blocks is also fixed up to permutation of the six matching positions. The verifier uses the full labeled vectors for this reason.

For a pair of boards subtract 24 from every balanced-by-balanced entry of its raw pair table. A balanced column has true degree d≤286. For any ordinary cut on the opposite axis, its size n≤1144 and the six-board lower bound gives its degree in the projection at least ceil((6·456−2n)/4)≥112. Summing the six cuts through a balanced row i gives 4Mᵢⱼ+2d≥672; hence the true entry Mᵢⱼ is at least 25. The subtracted table is nonnegative. It has the 456-term margins above. One ordinary cut reduces the column's degree by 96 and two cuts reduce their total by 384. A cut tight at length 1,142 therefore has one of the six raw degree orbits above after subtracting 96 from its balanced degrees. Every pair of ordinary cuts must contain at least 72 in the subtracted table.

For each balanced column the verifier enumerates its fifteen ordinary block totals. At a tight cut the column's block total belongs to {17,18,19}. For a loose cut of subtracted size n use the general bounds ceil((6·72−2n)/4) through n−ceil(9·72/4). The inverse design identities give the column itself from these totals and its total degree. For a singleton column of degree one, enumerate every possible row. Apply the same tests to the rows.

The search variables are the table rows and columns and the complete projected degree vector for every tight cut on either axis. Each tight vector is selected from all allowed relabelings of the six raw child orbits, within the margins available on the opposite axis. A row or cut on one axis and a column or cut on the other must agree on the sum over their intersection. For a pair of loose cuts impose the lower bound 72 directly. The exhaustive search leaves zero mixed/mixed tables, zero mixed/balanced tables and exactly **336 balanced/balanced tables** when both axis degree vectors are in a fixed canonical ordering. These are integer tables satisfying necessary conditions.

## An obstruction on three axes

Fix three of the eight boards. Write M₁₂, M₁₃ and M₂₃ for their subtracted pair tables. Independent matching-coordinate permutations put each degree vector in the same canonical ordering. Its stabilizer has order 48. Under the independent action on these three axes there are precisely 500 orbits of ordered choices for the three tables. The verifier first fixes a representative for M₁₂, next for M₁₃ under the remaining permutations, and finally for M₂₃ under the common stabilizer.

For a tight cut e on board 1, the seven-board child is all balanced. Its degrees on boards 2 and 3 are read from M₁₂ and M₁₃ by summing rows in e and restoring 96. If their types disagree there is no child. Otherwise choose all seven-board pair tables with those two labeled margins, by relabeling the 720 or 16 canonical tables. These lists contain every possible joint count on boards 2 and 3 after the restriction.

Choose a tight cut f on board 2 as well. From each candidate table for the e-child, sum the entries on the board-2 labels hit by f. This gives a ten-entry degree vector on board 3. Reverse the order: take the f-child and restrict its board 1 by e. The two sets of possible ten-entry vectors must intersect, since the original terms surviving both cuts are the same. At the first cut there are no collisions, so these are genuinely the raw joint counts. Apply the same condition with each of the three boards as the board whose degrees are read. **All 500 orbits fail.** This rules out length 2,856.

The ordinary one-step lower bound at demand 4a+1 is 10a+4. Using 2,857 = 4·714+1 gives the nine-board bound. The field bounds also hold over any characteristic-three extension: apply an F₃-linear map from the finite-dimensional coefficient span to F₃ sending one to one.

## Replay

Python 3.10 or later, NumPy and a C++17 compiler are required. Run the following command from a Linux terminal.

    python3 verify.py

The replay generates all degree lists and all pair tables in a temporary directory. It checks the 500 orbits and needs no archived candidate table. The final line reports the exclusion of eight-board length 2,856.
