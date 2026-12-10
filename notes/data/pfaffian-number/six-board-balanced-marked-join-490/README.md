# A balanced marked substitution needs at least 490 raw terms on six boards

Take a formula for four independent K₃,₃ permanents over F₃. Assume its marked board uses only the ten balanced signing labels. Replace each marked label by the indicated three-board expression of a linear map T on the balanced matching hyperplane, with T(u)=u³. Here u is the one-board target and powers denote tensor powers. The expanded six-board list has **at least 490 raw terms**. The published seven-term star substitution attains equality. Equality requires seven occurrences of every marked label on each side.

If the four-board expansion that specifies T has length at most 73, the same bound holds after combining identical signed product sites. More generally, a cancellation saving requires two distinct marked labels with the same three-board tail on each side of the join. The unrestricted six-board minimum remains open. Pant and Singh introduced the independent-board problem. The earlier star construction supplies the upper bound and its Lean certificate. [Independent-board problem](https://arxiv.org/abs/2609.22928) · [Project star construction](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

## The sharp raw bound

The ten projective balanced columns bᵢ are the six-entry sign vectors with first entry +1 and three negative entries. Their span contains u. Let xᵢ count the occurrences of bᵢ on the marked input board. Let yᵢ count the three-board terms in the specified expression for T(bᵢ). The raw cost is their dot product. The other boards may use any of the sixteen projective signings.

For each normalized matching covector f with f(u)=1, the active input terms give a three-board formula after contraction. Therefore Σxᵢ over its support is at least 28. The checker finds 15 inclusion-minimal supports, all of size four. In the opposite direction, every signed expression u=Σcᵢbᵢ gives a three-board formula ΣcᵢT(bᵢ). Therefore Σyᵢ on its support is at least 28. The checker enumerates all ternary coefficients and finds 87 inclusion-minimal supports, fifteen of size four and 72 of size five. [Three-board minimum and optimal words](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

Put X=x/28 and Y=y/28. The nonnegative polyhedron for X has the fifteen cut lower bounds of one. A vertex on a positive support of size k must satisfy k independent tight cut equations there. The verifier enumerates all supports up to the 720 matching permutations and solves all 12,856 remaining square systems by integer elimination and rational back substitution. It discards redundant cut supersets after restriction to a support. Its 283 vertices have five orbits.

| Representative numerator | Denominator | Orbit size | Certified lower bound on X·Y |
|---|---:|---:|---:|
| 0001001011 | 1 | 15 | 1 |
| 0001010111 | 1 | 72 | 1 |
| 0002011112 | 2 | 180 | 3/4 |
| 0011101011 | 2 | 15 | 3/4 |
| 1111111111 | 4 | 1 | 5/8 |

For each row the verifier supplies a nonnegative rational packing of signed representation supports. Its total load in coordinate i is at most Xᵢ. Summing their Y inequalities gives the reported lower bound. The polyhedron has nonnegative recession directions, so these five orbit checks give x·y ≥ 28²·5/8 = 490. The same argument gives 5/8 times the product of the two complementary target minima for any number of boards in this kind of marked substitution.

Equality requires the uniform vertex in the convex combination of vertices for X. Hence X is coordinatewise at least 1/4. Since every ordinary cut gives a signed representation of u, adding the fifteen constraints on Y gives ΣYᵢ≥15/6. Equality requires every cut sum to equal one. Each label occurs in six cuts and each pair of labels occurs in two cuts. The Gram matrix of their incidence matrix is 4I+2J, so these cut sums determine the uniform Y. It is strictly positive, forcing X also to be uniform. Both original marked profiles are therefore (7,…,7).

## When duplicate products can cancel

Reduce each factor at identical full sites before forming a join. Products from two different marked labels can agree only if their three-board tails agree both in the input formula and in the marked substitution. In particular, distinct output triples across all labels rule this out.

A reduced four-board list of length at most 73 is either an even word, a star, or differs from a star along a four-site coordinate line. This uses the unrestricted raw-73 classification and the earlier 70–72 classifications. An even word has simple triple projections. A star has simple pair projections. The replay reconstructs the project’s canonical 70-term star and verifies directly that its four marked substitutions are linear on the balanced hyperplane and send u to u³. Independent permutations of the matching positions and of the boards preserve that statement. [Raw 72 classification](https://github.com/ebyrwa/pequalnp-proofs/blob/c4d14fc6503629bcfc798ed1b5e75357224db171/notes/data/pfaffian-number/four-board-72-raw-classification/README.md) · [Unrestricted raw 73 classification](https://github.com/ebyrwa/pequalnp-proofs/blob/068c87ac658e2dc48b9651731ff57980bd790881/notes/data/pfaffian-number/five-board-balanced-184-and-raw73/README.md)

If the varying coordinate of a nonzero line change were the marked input, the difference from the star map would have four nonzero input labels and a fixed nonzero signed output tensor. Evaluating an output matching coordinate gives a linear functional on the balanced input hyperplane. It kills u because both maps send u to u³. The replay shows that every nonzero such functional is nonzero on six or nine balanced labels. This excludes a four-label change on the marked input.

If the line varies on an output board, all its terms use the same marked label and share the other two output labels. The line contains a site of the star, since otherwise the modified reduced formula would have at least 74 terms. Pair simplicity means the star has no other site sharing these two output labels. A new output triple on that line therefore cannot duplicate an output triple at a different marked input. The reduced marked map has disjoint output triples across its ten input labels. Consequently collecting duplicate sites in a join with this map preserves the 490 lower bound.

## Replay

Python 3.9 or later is required. The verifier uses the standard library.

~~~sh
python -B verify.py
~~~
