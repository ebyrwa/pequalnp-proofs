# Three type-4 axes exclude 2,882 terms

Consider three pure axes in a signed determinant formula. On each axis, all raw terms use one of the ten balanced projective signing labels of a single board. The upstream pair classification at 2,882 terms gives two representative pair tables. This certificate proves that three such axes cannot occur together. It applies over any coefficient ring for which the upstream pair and tight-child classifications hold and every surviving triple cut requires at least 184 terms. In particular, the five-board lower bound holds for every scalar of additive order three.

## Input from the pair classification

Each axis has eight labels of degree 288 and two of degree 289. An ordinary cut is indexed by a pair of the six matching coordinates. Its covector has entries −1 on that pair and +1 elsewhere. It retains the four balanced labels on which its value is nonzero modulo three. Five ordinary cuts have size 1,152. These are the **tight cuts**. The other ten are the **loose cuts**.

The accompanying pair classification supplies two matrices in `pair-tables.dat`. They are the actual size-2,882 tables, in row-major order. Permutations of the six matching coordinates can act independently on the two axes. With the axis margins fixed, these actions produce 32 labeled matrices.

The other input is the seven-board equality classification. After a tight cut on one axis, the two other axes each have four labels of degree 114 and six of degree 116. The number of terms at a pair of labels in this child is 12 when their degrees agree and 11 otherwise. Its row and column sums agree with the original pair tables restricted by the tight cut.

## Triple-cut certificates

Let C be the unknown 10 by 10 by 10 table of term counts. The original pair tables prescribe its total on all planes perpendicular to an axis. The tight-child rule prescribes the five tight-cut planes perpendicular to each axis. Together these give six known contractions for each axis.

Each row of `loose-triples.json` specifies a list of triples of loose cuts. For such a triple (f,g,h), its size is the contraction of C with the product of the three indicator vectors. Each triple must retain at least 184 terms. If some of the triples overlap, those terms count once in each corresponding triple size.

The verifier shows that the sum of the indicated sizes is *fixed* by the known planes. It does this with exact integer arithmetic. Let W have one all-ones row and the five tight rows. For each loose indicator f the checker writes 2f = aW + r, where r is supported on four positions. Expanding the product (2f)(2g)(2h) one axis at a time leaves known plane sums and one product of three residual vectors. All residual products cancel in each full certificate. Dividing the resulting integer by eight gives the prescribed sum of the original triple sizes.

For example, the first orbit has two loose triples whose sizes sum to 348. The required sum is at least 368. Across all 16 orbits, each certificate uses two, four, or twelve triples. The deficits are 20, 22, 68, or 72 terms. The checker verifies all 32³ labeled triples of pair tables up to separate coordinate permutations and permutation of the three axes.

## Transfer to an odd parameter

Suppose the upstream classification at parameter u translates each admissible pair table into a reference table at u = 11 by adding 5(11−u)/2 to every cell. Suppose also that the child cell at a tight cut is u or u+1 according to whether its two label degrees differ or agree. The loose triple floor is 16u+8.

Set D = (11−u)/4. Add D to each of the 1,000 entries of a hypothetical real triple table. Every original pair plane receives 10D per cell, the required pair-table shift. A tight cut selects four balanced labels, so every tight child cell receives 4D = 11−u. A loose triple selects 4³ cells, so its floor changes by 64D to 184. The translated table would satisfy all reference equalities and loose lower bounds, contradicting the certificates. The checker uses neither the signs of the entries of the triple table nor an integrality condition.

## Replay and sources

Run `python -B verify.py` with Python 3. The checker uses the standard library. Its five output fields give the representative triple of matrices, the number of loose triples, their prescribed total, the required total, and the deficit. See `output.txt` for all sixteen rows.

The pair-table inputs come from the accompanying eight-board classification, in `material-917-1810/tables.dat`. The signed matching dictionary and the tight-child rule follow the earlier project work on equality in iterated ordinary cuts. The five-board order-three lower bound, including its hypotheses on the coefficient ring, is available in the [exact five-board result](https://github.com/ebyrwa/pequalnp-proofs/blob/275fb64c0a526f4b16fa297abffc9f82a5f89fdb/notes/data/pfaffian-number/five-board-order-three-exact-184/README.md).
