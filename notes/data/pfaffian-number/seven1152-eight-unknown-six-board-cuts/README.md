# Eight of twelve tight cuts at seven-board equality need other six-board optima

Suppose a seven-board signed determinant formula of length 1,152 over the field of three elements exists. Choose a minimum representative with the fewest singleton occurrences. On each board it has twelve tight cuts, each an optimal 460-term formula on the other six boards. **At least eight of these twelve on every board must lie outside both published 460-term orbits.** At least one additional six-board optimum orbit would therefore be needed to attain the seven-board lower endpoint.

Call the two known orbits witness 1 and witness 45. The starting material is ebyrwa’s six-board construction, the orbit-12 five-board word from which it was built, and the project’s classification of the seven-board equality margins. The new computation excludes disjoint tight cuts from the two known orbits, including pairs from the same orbit. [Exact six-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Seven-board equality margins](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md)

## The compulsory opposite intersections

Every axis is balanced, with four labels of degree 114 and six of degree 116. Its fifteen ordinary cuts are edges of the complete graph on six matching coordinates. The three loose edges form a perfect matching. The other twelve edges are tight. Between any two parent boards a pair of labels occurs eleven or twelve times. Permutations of matching coordinates on each board and permutations of the boards are allowed throughout.

Two disjoint ordinary edges survive on exactly two balanced labels. Those labels split the six coordinates into two triples and put the two edges in opposite triples. The normalized cut values are opposite. Thus two disjoint tight six-board children share at least 228 distinct opposite terms, with at least 22 terms at every signing label on every remaining board. All opposite occurrences are distinct sites because each child has minimum length 460.

Take one further ordinary cut on a remaining board B. Its four balanced labels retain at least 2·4·11 = 88 of the shared occurrences. Their signs remain opposite. The two resulting five-board children each have 184 terms. Indeed, each of the fifteen ordinary cuts on that board needs at least 184 terms, and their sum is 6·460 = 15·184. Each resulting child is minimum and thus contains no repeated site. The 88 occurrences therefore remain distinct after this second projection.

## When one child is witness 1

This word has three matching tuples at which every individual term has integer value +1. The three tuples differ at every board. The other child would need at least 228 simultaneous negative terms at their three images, including at least 22 terms from each signing label on every board.

The replay computes all 15⁶ correlations between coordinatewise distinct matching tuples using their six unordered local matching pairs. With integer matching coefficients x,y and correlation c, the common-negative count is (460+c−x−y)/4. The verifier enumerates all pairs that can reach 228, builds their graph, and checks its triangles. Witness 1 gives no triangles. For witness 45 only three matching triples reach 228, and each contains 256 simultaneous negatives. Each triple has a label of size 16 among those negatives on every board. This rules out both pairs involving witness 1.

## Two copies of witness 45

On board 0 of a fixed witness-45 copy, the physical edge {1,2} gives exactly the published five-board orbit-12 word in the supplied coordinates. The corresponding physical edge of a second copy may be any of fifteen edges on any of six boards. The checker obtains all 90 second children from the edge masks. It verifies their signed transformations from the known five-board representatives term by term.

Any allowed transformation of the two six-board copies induces a five-board transformation with at least 88 opposite common sites on this pair of children. The matching-coordinate group on each of the five boards has order 720. The program verifies six signed self-map generators of orbit 12. Their closure has order 720, projects onto all 120 board orders, and has six elements fixing all boards. The six latter maps reduce the first local matching permutation to 120 representatives. Composition on the source permits one fixed board order and these 120 initial permutations in the search. Restoring all 720 source symmetries accounts for every transformation.

For each representative pair the C++ program loops over the remaining local matching permutations. Every triple projection of both five-board words has 184 distinct sites. After fixing three local maps, a matching triple selects at most one full target site for each source site. Mapping the last two boards can only remove such candidates. A branch with fewer than 88 candidates cannot qualify. The final test uses their signed coefficients and all five local orientation factors.

| Second child | Orbit 12 | Witness 1, cut {0,3} | Witness 1, cut {3,4} | Witness 45, cut {0,3} | Witness 45, cut {3,4} |
|---|---:|---:|---:|---:|---:|
| Reduced maps with at least 88 opposite sites | 0 | 1 | 48 | 2 | 6 |
| Number of second children in this class | 18 | 18 | 6 | 36 | 12 |

For each reduced map, restore the source symmetries and the checked transport to the actual second child. Exactly 48 physical permutations of the remaining board carry the fixed edge onto the chosen second edge. The verifier counts opposite full six-board sites for all 15,552,000 extensions of its 324,000 five-board maps. The largest opposite count is 184. The required count is at least 228.

The tight edges from known orbits must consequently be pairwise intersecting. A pairwise intersecting family of graph edges is contained in a star or is a triangle. Removing a perfect matching from the complete graph on six vertices gives maximum degree four. Thus at most four of the twelve tight edges can give a known optimum.

## Replay

Use Python 3.10 or later, NumPy, and a C++17 compiler. Use WSL on Windows. Run these commands in the packet directory.

~~~sh
python -B peaks.py
python -B verify.py --work work
~~~

The five-board comparison code adapts the earlier signed search used to classify the two original five-board words. The masks, the five-board transport records and their physical action come from the published six-board and child classifications. The replay checks those data locally before it uses them.

