# Five independent copies require at least 181 signed determinants in characteristic three

Over a field of characteristic three, the minimum number of signed determinants on five disjoint, independently weighted copies of \(K_{3,3}\) lies between **181 and 196**. The lower bound excludes equality in the previous bound of 180. The upper bound comes from a published 196-term construction. The same interval holds for every nonzero commutative ring of characteristic three, by reduction to a residue field and extension of the explicit upper formula. [Previous bounds, exact minima on one to four boards, and the 196-term construction](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

## Replay

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. Run the following command from this directory. The replay uses only standard libraries and generates every search input, including the full signed-overlap histogram of four-board optima.

~~~sh
python3 replay.py --work-dir ./checked
~~~

## Signed restrictions from small projections

Write \(u\) for the six matching coefficients of the permanent, all one. There are sixteen determinant columns after normalizing the first sign. Ten are balanced, with three entries of each sign, and six are singleton columns. A term chooses one normalized signing per board and a nonzero scalar coefficient. Since the five-board minimum is already at least 180, any formula of length 180 has distinct full signing tuples. A covector with value one on \(u\) contracts one axis to a formula for the same target on the remaining boards. We call the number of selected terms its raw length, before combining equal projected signing tuples.

Suppose there are 180 terms. The 15 pair covectors and 96 minimal covector supports on a single axis give 4,482 possible normalized multiplicity vectors. This is the same integer degree enumeration as in the [previous five-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md). Every raw length-70 or length-71 projection gives a 70-term optimum after merging equal terms. At length 71 exactly two raw terms share the repeated signing. The signed overlap histogram of two normalized optima and this classification are rebuilt by the [included near-optimum proof](near/README.md).

Fix two normalized covectors \(v,w\) selecting 70 or 71 terms. Let \(P,N\) count raw terms seen by both with equal and opposite cut signs, respectively. Write \(e=(L_v-70)+(L_w-70)\). Discarding at most \(2e\) raw terms removes all the repeated positions on these lists. Any resulting pair of optima with \(a\) equal-sign and \(b\) opposite-sign shared positions must satisfy
\[
 a\ge P-2e,\qquad b\ge N-2e,\qquad a+b\ge P+N-2e .
\]
The support sizes of their sum and difference are \(140-a-2b\) and \(140-2a-b\). These are bounded by the raw numbers of terms seen by \(v+w\) and \(v-w\), even before discarding any repeated terms. The only identical signed pair has \((a,b)=(70,0)\). The replay also requires consistency whenever two pairs force equality of their optimum vectors. A single singleton occurrence on an axis is impossible since the sum of its matching coordinates would leave one nonzero term and zero target. These necessary tests leave 28 possible axis margins.

Every term in a length-70 or length-71 projection uses balanced labels on the other axes. Thus a singleton on a second axis must occur above a first-axis label outside every such cut. Among the 28 candidates there is one uniform vector, with all ten balanced labels appearing 18 times. The other 27 have positive singleton counts. For every pair of nonuniform candidates except one repeated candidate, the available slots on at least one side are fewer than the singleton occurrences on the other.

In the exceptional pair, each axis has 18 singleton occurrences, and the only uncovered label on the other axis is a balanced label of multiplicity 18. The pair table must assign every occurrence of each axis's singletons to that sole label on the other. One of the length-70 cuts on the first axis selects just six singleton occurrences there. It would therefore see just six copies of that balanced label on the second axis. A 70-term optimum uses each balanced label exactly seven times. Consequently **at least four of the five axes are uniform**.

## The uniform pairs

Choose two uniform axes \(A,B\). Their pair table has ten rows and ten columns, all summing to 18. Any of the fifteen design blocks on \(A\) selects four labels and therefore 72 terms. The resulting marginal on \(B\) must occur in a 72-term four-board expression. The one-axis degree enumeration gives five balanced shapes, yielding 175 labeled vectors. The same test applies with the axes exchanged. Every entry of such a 72-term marginal is between six and nine. Enumerating the rows of sum 18 satisfying all fifteen block bounds gives 535 possibilities. An exhaustive search over those rows, with the 175 permitted block sums in both directions, leaves **15 pair tables** up to the independent coordinate permutations and transposition.

For each table, examine every rectangle formed by a design block on \(A\) and a design block on \(B\). When the rectangle contains exactly 28 terms, contracting both axes gives a three-board optimum. Every one of its terms uses balanced labels on the remaining three axes. Every one of its pair projections is simple, and any single-axis multiplicity vector has either all ten entries odd or all ten even. These facts follow from the two known three-board optimum types. The degree and projection checks used by this replay are also included in the near-optimum package.

Every occupied cell of each of the 15 pair tables belongs to at least one such 28-term rectangle. Therefore every term uses balanced labels on **all five axes**. Among the 28 candidate margins only the uniform margin has this property, so each of the ten axis pairs has a table from the 15 listed types.

## A parity obstruction and the last table

For one table call two distinct cells compatible if no 28-term rectangle contains both. If two terms coincide on a disjoint coordinate pair \(C,D\), their \(A,B\) cells have to be distinct and compatible. Otherwise that 28-term projection would repeat a \(C,D\) pair. The 15 tables have at most 30 singleton cells, so at least 150 of the 180 terms share their \(C,D\) cell with another term. At least 150 terms must therefore lie above \(A,B\) cells incident to a compatible pair. Only five table types have this capacity.

Fix a block on \(A\). Its 72-term four-board slice has a marginal \(x\) on \(B\). Take all blocks on \(B\) selecting exactly 28 of these terms. For every one of the five remaining table types, every block on \(A\), and either orientation, the incidence vectors of these tight \(B\)-blocks span the all-ones ten-vector over \(\mathbb F_2\). This is a small bitwise enumeration.

On any other axis \(C\), the label counts in each of those tight blocks all have the same parity, since they are counts of a 28-term optimum. Take the sum modulo two over blocks whose sum gives the all-ones vector on \(B\). Each occurrence in the whole 72-term slice is counted an odd number of times. Hence the ten \(C\)-label counts in that slice all have the same parity. A distinct axis \(B\) is available for every ordered pair \(A,C\), so this test applies to every block in both directions of every remaining pair table. Only **one type** passes.

That type has 30 cells of multiplicity one, 60 of multiplicity two, and ten of multiplicity three. Its graph of compatible cell pairs has 90 edges and no triangles. Now choose a cell of multiplicity three in the disjoint \(C,D\) pair table. The three terms over it must give three distinct, pairwise compatible cells on \(A,B\). They would form a triangle. This is impossible, excluding length 180.