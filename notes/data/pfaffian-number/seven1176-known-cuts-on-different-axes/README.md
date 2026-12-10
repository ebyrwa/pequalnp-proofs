# Two known six-board children on different axes require at least 1,176 parent terms

Let a seven-board formula for the product of the permanents over the field of three elements have two ordinary cuts on different boards. Suppose each retains exactly 460 raw terms and produces a physical copy of one of the two published six-board formulas. **Then the parent has at least 1,176 terms.** This applies with arbitrary parent margins and with all sixteen projective signing labels allowed. It does not require that the parent be minimum.

The inputs from ebyrwa’s earlier work are the two exact six-board edge-mask witnesses and their signed five-board child classifications. The cross-axis comparison supplies the possible 4-by-4 tables. The new step gives a certified cost to each table, using only the five- and six-board minima and integral counts. [Exact six-board witnesses and lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Five-board minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md)

## The table of two parent labels

Let M be the nonnegative 16-by-16 table counting pairs of labels on the two distinguished boards. Its entries sum to the parent length. The fifteen rows of C are the zero-one detection indicators of the ordinary cuts. The normalized field covector of each cut takes the target to one. Thus each of the 225 entries of C M Cᵀ is at least 184. Every one-board cut has size at least 460.

Move the two distinguished physical edges to {0,1} on their respective axes. Each resulting six-board child contains exactly 46 terms at each of the ten balanced labels of the other board, and zero at each singleton label. Hence the first row of C M and the first column of M Cᵀ are fixed.

Applying both cuts in either order yields the same signed five-board optimum with 184 distinct sites. Each child partitions those sites by the retained label on its additional board. These are four classes of size 46. Intersecting the partitions specifies the 4-by-4 balanced corner of M. Permuting the four surviving balanced labels arbitrarily is valid here. Each such label is determined by the third matching coordinate in the triple containing {0,1}. The physical permutations of the four remaining positions give every permutation of these four labels.

The checker recovers the 180 children from the source masks, verifies their signed transformations to the five representatives, and distinguishes the representatives by their integer evaluation histograms. It enumerates all signed self-maps of each representative by testing all board orders and all matching-coordinate permutations compatible with the projected support and pair counts. Taking every relative self-map gives all possible corner tables, up to independent row and column permutations.

## Rational lower bounds

For every possible corner, the replay takes a weighted sum of the 225 double-cut inequalities, 30 single-cut inequalities, the 32 fixed marginal entries, and the sixteen fixed corner entries. The certificate weights on inequalities are nonnegative. Those on equalities may have either sign. The net coefficient of each of the 256 cells is at most one. Nonnegativity of M makes this sum a lower bound on its total.

| Class of the common five-board child | Distinct tables in the class | Smallest certified total |
|---|---:|---:|
| Original orbit 12 | 6 | 34,091/29 |
| Witness 1, edge {0,3} on board 0 | 2 | 1,212 |
| Witness 1, edge {3,4} on board 0 | 3 | 3,548/3 |
| Witness 45, edge {0,3} on board 0 | 2 | 1,180 |
| Witness 45, edge {3,4} on board 0 | 2 | 31,760/27 |

Some cases occur in several classes. There are ten distinct tables in all. The smallest certified total is 34,091/29, strictly greater than 1,175. Since the parent counts terms, its length is at least 1,176. A numerical linear program supplied candidate weights. The replay verifies every weight, inequality and right-hand side with integers and rational numbers; it needs no numerical solver.

## Replay

Use Python 3.10 or later, NumPy, and a C++17 compiler. Use WSL on Windows. Run the command in the packet directory.

~~~sh
python -B verify.py --work work
~~~

