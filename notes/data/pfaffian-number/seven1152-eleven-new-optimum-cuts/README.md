# At least eleven tight cuts on every seven-board equality axis need other six-board optima

Suppose a seven-board signed determinant formula of length 1,152 over the field of three elements exists. Choose a minimum representative with the fewest singleton occurrences. **At least eleven of the twelve tight cuts on every board must give six-board optima outside both published 460-term orbits.** The remaining three cuts on that board have length 464. The result leaves attainment of 1,152 open.

Call the two published six-board words witness 1 and witness 45. The equality margins, the six-board masks, the five-board orbit-12 word and the signed five-board child classifications are earlier project results. This packet tests all remaining pairs of tight children drawn from the known six-board orbits. [Six-board masks](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Seven-board equality classification](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md)

## Simple projections

On each parent axis, four balanced labels have degree 114 and six have degree 116. Its three loose ordinary cuts form a perfect matching of the six physical positions. A tight ordinary cut uses two light and two heavy labels. Between two axes, a pair of labels has count 12 when both are light or both are heavy, and 11 otherwise.

Dropping any one axis of an optimal six-board child gives 460 distinct five-board tuples. Indeed, all its axes are balanced and every ordinary cut has minimum size 184 by the fifteen-cut count. If two terms had the same five-board tuple, choose an ordinary cut containing both of their remaining labels. Every pair of balanced labels occurs in a common ordinary cut. The length-184 child would then have two terms at the same site. They could be combined to shorten it, a contradiction.

Dropping any one axis A of the seven-board parent likewise gives 1,152 distinct six-board tuples. Otherwise the duplicate projected terms agree on each remaining board B. Their common B label lies in some tight cut, since it is in six ordinary cuts and only three are loose. The resulting length-460 child would repeat a five-board tuple after dropping A, contrary to the preceding paragraph.

## What two tight cuts would share

For disjoint physical edges, the two six-board words must share at least 228 sites with opposite sign. The matching-triple and five-board comparison checks exclude all pairs of known orbits in this case. The separate proof includes the replay details. [Disjoint-edge proof](disjoint.md)

Now suppose that the two tight edges on A intersect. Exactly one balanced label on A puts their three endpoints into the same triple. Only that label survives both cuts, and the two cuts give it the same sign. Simplicity of the six-board projection implies that the intersection of the two six-board support sets is exactly its 114 or 116 sites. The two children agree in sign at every one of them.

Fix a second board B and a tight cut on it. Its four surviving labels have two of each degree. The common A label therefore contributes 2·11+2·12 = 46 terms on this cut. Project the tight B child onto the five boards other than A and B. This projection is simple. Thus, after the B cut, the original two A children have exactly 46 common five-board sites, with equal coefficients throughout.

## Searching the physical transformations

Fix one known six-board child and use its board 0 for B. For either witness, exactly three of its fifteen cuts on B belong to five-board orbit 12, and their edges form a triangle. A perfect matching meets a triangle in at most one edge. At least two of these three edges are tight in the seven-board parent.

Each such tight B edge forces a transformation between the corresponding five-board children with exactly 46 common sites and agreement on all 46 signs. As in the disjoint-edge replay, all physical transformations are permitted. The verifier uses 720 checked self-maps of the orbit-12 word. They permit a fixed board order and reduce the first local permutation to 120 representatives. The search tests all remaining permutations. It drops a partial transformation only if fewer than 46 projected sites can remain. The signed test on the complete sites gives the following counts.

| Five-board class of the other B cut | Orbit 12 | Witness 1, edge {0,3} | Witness 1, edge {3,4} | Witness 45, edge {0,3} | Witness 45, edge {3,4} |
|---|---:|---:|---:|---:|---:|
| Reduced five-board transformations | 272 | 92 | 0 | 88 | 28 |

The verifier restores all 720 source self-maps and uses signed, individually checked transformations to place both children in their actual coordinates. It records which of the three source edges can pair with each of the fifteen target edges for a given transformation of the other five boards. If fewer than two source edges admit a match, that transformation cannot occur. For every transformation that remains, it checks each of the 720 physical permutations of B carrying at least two source edges onto recorded target edges. The six-board comparison uses the signs on all six boards.

| Six-board pair | Candidate extensions per target board | Target boards | Extensions with 114 or 116 common sites and agreement on every sign |
|---|---:|---:|---:|
| 1 and 1 | 12,545,280 | 6 | 0 |
| 1 and 45 | 4,769,280 | 6 | 0 |
| 45 and 45 | 2,108,160 | 6 | 0 |

The 116,536,320 tested extensions contain no compatible pair. Together with the disjoint-edge exclusion, this leaves at most one known optimum among the twelve tight edges.

## Replay

Use Python 3.10 or later, NumPy, and a C++17 compiler. Use WSL on Windows. Run the commands in the packet directory.

~~~sh
python -B peaks.py
python -B verify.py --work work
python -B adjacent.py --work work
~~~

The original edge masks are due to ebyrwa and are preserved in the packet. The C++ seed search adapts the earlier signed five-board comparison. The two-edge compatibility test and six-board extension counts are the new calculations.
