# All optimal formulas on four copies in characteristic three

A shortest signed-determinant formula for four independently weighted copies of the bipartite graph \(K_{3,3}\) has 70 terms in characteristic three. **Every such formula belongs to one orbit** under independent permutations of each board's six matching coordinates and permutations of the four boards. Normalize every single-board coefficient column to have first entry \(+1\), absorbing its sign in the term weight. These symmetries act on coefficient columns. They include relabelings beyond isomorphisms of the underlying graph.

The proof starts with the [two- and three-board classification and the four-board pair-table theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md). On each board the ten balanced labels have multiplicity seven. The projection onto any two boards is a zero-one table with seventy occupied cells. All such tables form one orbit under independent coordinate permutations and optional transposition. The fifteen four-label blocks on one board each select an optimal 28-term three-board formula. Consequently its projections onto two further boards belong to the previously classified sets of 24 or six tables, after mapping both margins to their representatives.

Choose boards \(A,B\) and normalize their pair table to the previous theorem's representative. The coordinate actions and transposition produce 4,320 distinct labeled pair tables. For the \(A,C\) table, quotient **only by permutations on \(C\)**. This leaves six representatives while keeping both \(A\) and \(B\) fixed. For each representative, enumerate every labeled \(B,C\) table. For each four-label block on \(A\), keep each compatible 28-cell projection contained in the \(B,C\) table. Enumerate those choices. On each occupied \(B,C\) cell, the unknown \(A\) label must belong to exactly those blocks whose selected projection contains the cell. Each allowed assignment is checked against the same block constraints on \(B\) and \(C\). The replay finds exactly two possible projections onto \(A,B,C\), both for the first \(A,C\) representative.

The same argument applies independently to \(D\), keeping \(A,B,C\) fixed. Because each occupied \(A,B\) pair identifies a unique term, any two choices of projections on \(A,B,C\) and \(A,B,D\) force the entire support. Two of the four combinations repeat labels on the \(C,D\) projection and fail its seventy-cell condition. The remaining two exchange \(C\) and \(D\), giving a single potential orbit.

For a representative, exact elimination modulo three shows that its 70 columns have rank 70. The unique weight vector has no zero entries, and direct substitution checks all \(6^4=1,296\) coefficients. Over any extension field of characteristic three the same pivots and weights work. This proves both existence and uniqueness up to the stated symmetries.

## Replay

Compile both portable C++20 programs. Place both Python sources in the same directory. The final program also prints the 70 terms of a representative. Each term is a quadruple of zero-based column labels followed by its weight modulo three. The columns appear in lexicographic sign-bit order, as defined by the array A in the source.

```sh
g++ -std=c++20 -O3 TernaryMargins.cpp -o ternary_margins
g++ -std=c++20 -O3 SeventyPairs.cpp -o seventy
python3 ternary_four_optima.py ./ternary_margins ./seventy
```