# Disjoint tight cuts next to the first known six-board optimum

Suppose a seven-board formula of length 1,152 over the field of three elements exists. Use a minimum representative with the fewest singleton occurrences. On every board there are twelve tight ordinary cuts of length 460. If one tight cut belongs to the first published 460-term orbit (witness 1), then all five tight cuts disjoint from it belong to neither of the two published 460-term orbits. At most four tight cuts on one board can belong to witness 1.

The conclusion concerns a hypothetical formula at the lower endpoint. The inputs are ebyrwa’s two exact six-board edge-mask witnesses and the published classification of seven-board equality in the ordinary-cut bound. [Six-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Seven-board pair table](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md)

## The shared terms

In the equality classification, every axis uses four labels of degree 114 and six of degree 116. An ordinary cut is an edge of the complete graph on the six matching coordinates. The three loose edges form a perfect matching; the twelve remaining edges are tight. In the table of two parent axes every label pair occurs at least eleven times (exactly twelve if both labels have the same degree).

Fix two disjoint tight edges on an axis. Each balanced signing partitions the six coordinates into two triples. A cut survives precisely when its two coordinates have the same sign, and its normalized value is that sign. Exactly two labels survive both edges, with opposite values on the two cuts. They yield at least 228 shared terms of opposite sign. Each remaining axis contributes at least 22 such terms at every one of its ten labels, by the pair table. Each projected child has minimum length 460, hence all 228 or more projected sites are distinct. These are lower bounds and allow other shared sites.

## Integer evaluation at three matchings

On the first 460-term witness, three matching tuples give integer coefficient +460. Every individual term therefore has value +1 at all three tuples. The three tuples differ on each of the six boards. Signed physical equivalence permits independent permutations of the six matching coordinates and permutations of the boards. Such transformations preserve this property. If a second child shares the required opposite occurrences, it has three coordinatewise distinct matching tuples at which at least 228 of its terms are simultaneously negative. On every board and for every label at least 22 terms must be among those simultaneous negatives.

The verifier checks all 46,656 matching coefficients of each witness directly from the edge masks. It then builds a graph on matching tuples. It joins a pair when the two tuples differ on each board and share at least 228 negative terms. For values x and y in {-1,+1}, (1−x)(1−y)/4 is the indicator that both are negative. Consequently the common-negative count for a pair is (460+c−z₁−z₂)/4, where c is the sum of their termwise products and z₁,z₂ are their integer coefficients. The correlation c depends only on the six unordered pairs of local matching coordinates. The verifier computes all 15⁶ such values. The minimum possible z₁+z₂ gives a safe filter, and all 32 distinct assignments of endpoints to the two tuples are checked for each surviving pattern.

| Candidate second child | Nonisolated vertices | Edges | Triangles | Triples with at least 228 common negatives |
|---|---:|---:|---:|---:|
| Witness 1 | 36 | 18 | 0 | 0 |
| Witness 45 | 17 | 16 | 10 | 3 |

Each of the three surviving triples for witness 45 has 256 simultaneous negatives. On each board at least one label contains only 16 of them. This contradicts the required 22.

Each tight edge has exactly five tight edges disjoint from it. Also, a pairwise intersecting collection of edges is contained in a star or is a triangle. The tight-edge graph has degree four. These facts give the two stated counting consequences.

## Replay

Use Python 3.10 or later with NumPy. Run the following command in the packet directory.

~~~sh
python -B verify.py
~~~
