# The raw four-board 72-term layer

For four independently weighted K₃,₃ permanents over F₃, **every raw 72-term formula is either in the known all-even 72-term orbit, or is an enlargement by two terms of a 70-term star**. The possible enlargements are as follows.

- Add a cancelling pair of identical projective tuples with opposite coefficients.
- Split two terms, replacing each chosen term by two copies of its negative.
- On one board, replace a single signed column by a sum of three signed columns equal to it. Keep the other three labels fixed.

These operations preserve the target. Repeated splits at the same original term are included in the cancelling-pair case. The alternatives can overlap. The classification includes the original raw lists, including repeated tuples and unrestricted singleton signings. In particular, after combining identical tuples, a 72-term list is the all-even representative, a 70-term star, or differs from such a star in at most four signed positions.

## Short-cut enumeration on a balanced marked board

Start with an expression balanced on all boards and mark one board. The 18 raw degree orbits at length 72 include five balanced orbits. Every ordinary normalized cut of size 28 or 29 leaves, after combining equal terms, a three-board optimum of size 28. At size 29 precisely one term has been split. The two signed 28-term orbit representatives are the project's earlier classification. The matching dictionary has ten projective balanced labels. [Three-board orbit classification](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Raw 29-term split theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/714f3085855b6ac7f2a9093b6b6032d5e43d1e70/notes/data/pfaffian-number/three-board-29-single-splits/README.md)

An embedding assigns one signed three-board optimum to every such short cut. Normalize one assigned word to either known representative. To construct its candidates, enumerate the two signed orbits. For each source consider all choices of board order and of matching permutations on the first two boards. Retain one three-label signed template per distinct first-two-board support pattern. Its 720 third-coordinate permutations are all distinct, since each third label occurs and the projection on the first two boards is simple. Different patterns produce disjoint sets. This gives exactly 1,728,000 and 972,000 words, respectively, equal to the full orbit sizes. Independent stabilizer enumeration gives sizes 1,296 and 2,304 inside the group of order 6·720³. Each reference is checked on all 216 matching tuples.

For two assigned restrictions with sizes n₁,n₂, at most 2(n₁+n₂−56) compulsory raw matches can be disturbed by their splits. Compare the compulsory equal, opposite and total matches with those of the candidate words. If the words have I common positions and N opposite signs there, their ternary sum and difference have weights 56−I−N and 56−2I+N. Each weight must fit within its raw covector bound. For every nonanchor short cut the checker tests that these conditions exclude every I<6, even allowing all 0≤N≤I. Thus only 4,690 or 4,353 signed neighbors of the selected anchor are needed. Gen.cpp verifies the signed intersections across each neighborhood. Auto.cpp reconstructs the anchor stabilizers and verifies their actions on the complete neighborhood.

The depth-first search checks the pair conditions at each assignment. It limits the support union to 72 sites and uses the remaining stabilizers to choose orbit representatives. Any linear relation on the assigned covectors must hold on their signed words, and the weight at every vector in their span is bounded by its raw restriction length. For each observed three-label site, use its assigned signed values to find the least-cost compatible grouped coefficient. The costs are the additive distances in the six-matching balanced hyperplane, computed using all oriented balanced columns. The sum of the local minima cannot exceed 72.

| Sorted degree profile | Embeddings at first anchor | Embeddings at second anchor | Reconstructed grouped coefficients |
|---|---:|---:|---|
| 6×4, 8×6 | 2 | 1 | 72 single atoms |
| 6×2, 7×4, 8×4 | 0 | 0 | Impossible |
| 6, 7×6, 8×3 | 4 | 2 | 70 single atoms |
| 7×9, 9 | 4 | 2 | Rank four, puncture case below |
| 7×8, 8×2 | 4 | 2 | 70 single atoms |

Outside the rank-four row, the assigned cut values distinguish all 243 possible balanced grouped coefficients. The replay recovers each of the 1,000 grouped vectors and verifies the full four-board tensor at all 1,296 matching tuples. In the first row each of the three results is transported explicitly to the known all-even reference, including all coefficient signs. In each of the twelve other full-rank results, 70 different sites have one signed atom each, giving a 70-term optimum. The 70-term classification identifies these optima with the star. With only two raw terms beyond those 70 minima, the listed enlargements exhaust the possibilities. Two copies are needed for the first nonempty zero group. A two-term expansion of one signed column must be the split, by independence of every three distinct projective signing columns. [70-term star and the earlier 72-term all-even orbit](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

If a balanced formula has a board outside the rank-four row, apply the full-rank calculation to it. Otherwise every board has degrees (7×9,9). The 63 terms off any distinguished label have a unique 70-term star completion. These completions coincide: each lies within 16 signed positions of the given raw reduced word, and different stars have ternary Hamming distance at least 84. The raw formula agrees with the common star outside the sole all-distinguished tuple. At that tuple the two extra terms have total coefficient zero, giving a cancelling pair. [Nine-fiber completion](https://github.com/ebyrwa/pequalnp-proofs/blob/19747ef5de56914cde1ddfbfedf870158bda8f78/notes/data/pfaffian-number/nine-seven-term-fibers-rigid/README.md)

## Raw formulas with singleton signings

Fix a mixed board B. Its singleton terms must avoid every size-28 and size-29 cut on each complementary board, since those three-board layers consist entirely of balanced signings. Only two of the 18 unrestricted profiles have any eligible label. In each it is unique. One is the balanced (7×9,9) row, with the 9-label eligible. The other has seven occurrences of every balanced label and two occurrences of a single singleton label, which alone is eligible.

If another board is mixed, the same test with that board marked shows that B also has the second profile. The two B-singleton terms use the same B label and share the unique eligible tail of the other boards. Their scalar coefficients sum to zero by coordinate-sum contraction on B. They therefore form a cancelling pair. Removing it leaves a 70-term optimum.

If B is the only mixed board, the other three boards all have the 9-label puncture profile. Their unique star completions coincide by the same distance argument, and the raw terms outside the three distinguished labels agree with this star. The star has at most one term at their joint fiber by pair simplicity. If it has none, the two remaining terms cancel. If it has one, the three raw terms in that fiber must sum to its column on B. This gives precisely the single-column replacement in the statement.

## Replay

Python 3, NumPy and a C++20 compiler are required. The checker uses WSL on Windows. Only the original two three-board signed references and the earlier 72-term all-even reference are supplied as numerical inputs. All orbit neighborhoods, stabilizers and degree lists are regenerated.

~~~sh
python -B verify.py --work work
~~~
