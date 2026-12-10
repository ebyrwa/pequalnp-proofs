# Six to ten boards after the five-board lower bound of 305

For products of signed determinants on independently weighted copies of K₃,₃, the following bounds hold in characteristic zero and in every prime characteristic greater than 216,064. The input is the lower bound of 305 on five boards. The last step uses a finite two-axis consistency check. [Five-board lower bound of 305](https://github.com/ebyrwa/pequalnp-proofs/blob/c30a93cd719a6197eb549a6568cdaaaaa31202c1/notes/data/pfaffian-number/independent-boards-five305/README.md)

| Boards | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|
| Lower bound | **816** | **2,176** | **5,804** | **15,478** | **41,278** |

## Six boards

Use the sixteen six-label design cuts on one axis. Each label occurs in six cuts and any two distinct labels occur together in two. If a formula has K terms, label i occurs xᵢ times and the child lower bound is Q, then 4xᵢ + 2K ≥ 6Q. Also 6K ≥ 16Q. With Q = 305, every label at K = 814 would occur at least 51 times, which would require at least 816 terms.

At K = 815, each label occurs at least 50 times. Some label occurs exactly 50 times. The six cuts through that label each have mass 305 because their masses sum to 4×50 + 2×815 = 6×305.

The fifteen other labels correspond to edges of K₆ on those six cuts. Each edge carries its label multiplicity. At every vertex these edge weights sum to 305−50 = 255. The ten design blocks avoiding the low label are the ten complementary pairs of triangles in K₆. The crossing edges of a three-against-three partition have odd total weight, by summing the degrees at three vertices. All fifteen edges have odd total weight 765, so the two triangles have even total weight. Every one of the ten remaining blocks therefore has size at least 306. Their total is exactly 3,060. It follows that each label other than the low label occurs exactly 51 times.

Choose two axes and let Mᵢⱼ be the number of terms with labels i and j. Each source block has mass 305 or 306. In each such contraction every opposite label has multiplicity at least 18, by the four-board bound of 114. The six source blocks through i count an opposite label j at least 108 times. Their total is 4Mᵢⱼ + 2xⱼ, with xⱼ ≤ 51. Thus every cell Mᵢⱼ ≥ 2. [Four-board lower bound of 114](https://github.com/ebyrwa/pequalnp-proofs/blob/c091138743e3f1934131c73cc6bb4cce8e292d5c/notes/data/pfaffian-number/four-board-lower-114-three-board-52-singletons/README.md)

Subtract two from every cell. The resulting nonnegative integer table has total 303. A single-axis block contains 96 cells and therefore has mass at least 305−192 = 113. A block-by-block rectangle has 36 cells and therefore has mass at least 114−72 = 42. The previous two-axis parity argument excludes every table with these properties. It uses only the two margins and the rectangle lower bounds. The replay checks the design identities and all 1,555,840 parity candidates used in that argument. Hence K = 815 is impossible. [Original two-axis parity obstruction](https://github.com/ebyrwa/pequalnp-proofs/blob/96ec201d6cd8fb1aa4a07bb8baac3dc08ccaa2d4/notes/data/pfaffian-number/independent-boards-five304-ten41108/README.md)

## Seven to ten boards

Apply the two inequalities above successively. They give 2,176 on seven boards, 5,804 on eight and 15,478 on nine. On ten boards the first integer candidate is 41,276.

At equality on nine boards every label occurs either 967 or 968 times. The lower bound follows by summing the six cuts through one label. For the upper bound, compare their excess above the child minimum with the excess on all sixteen blocks. In general this gives xᵢ ≤ K−ceil(5Q/2). There are six heavy labels. Every design block must meet their set at least twice, as 5,804 = 6×967+2. Among all six-element sets, precisely the sixteen design blocks have that property.

At K = 41,276 use the two-axis counting verifier. It enumerates every rooted one-axis margin with a minimum at label zero, then takes equivalence under permutations preserving the sixteen blocks. This gives 70 rooted margins and three classes. Given a source margin and one opposite label, the algorithm lists every column of the joint count table compatible with the grandchild lower bound. Only one pair of margin classes admits all required individual rows and columns. On a tight cut, the high labels must form one of the sixteen design blocks just classified. Requiring the sixteen rows and columns to describe identical cells excludes the final class pair in 89 search nodes. At 41,277 the same check gives 1,050 rooted margins, seven classes and three pairs. It excludes every pair in 268 search nodes. Thus the ten-board lower bound is **41,278**. The extra exclusion strengthens the 41,277 bound in the initial appendix. [Initial appendix](https://github.com/ebyrwa/pequalnp-proofs/blob/f8205f25ff1c145b7d0451cad806e1c99d2c93e9/notes/data/pfaffian-number/six-to-ten-board-bounds-after-305/README.md) [Two-axis verifier and proof of its coverage](https://github.com/ebyrwa/pequalnp-proofs/blob/96ec201d6cd8fb1aa4a07bb8baac3dc08ccaa2d4/notes/data/pfaffian-number/independent-boards-five304-ten41108/README.md)

## Replay

Use Python 3.10 or later. The verifier uses the standard library.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check that the last line starts with `PASS`.
