# Nine seven-term fibers determine a four-board optimum

Work over F₃ on four disjoint, independently weighted copies of K₃,₃. Choose a marked board. Suppose all its terms use balanced signings, with exactly seven occurrences of each of nine labels. The tenth label may occur any number of times. **The 63 terms off that tenth label extend to exactly one 70-term formula.** Uniqueness identifies projective signing tuples and their signed coefficients, independently of term order.

In particular, a 72-term formula with marked degrees (9,7,…,7) differs from a 70-term optimum only in the terms above the distinguished label. Its nine terms there and the seven terms in the optimum give exactly the same tensor on the other three boards. This statement permits singleton signings on the other boards in the original distinguished fiber.

The proof uses two earlier classification results from the project. The 28-term three-board optima comprise two signed orbits. In every 70-term four-board optimum, each axis uses every balanced signing seven times and each projection onto two axes has no repeated signing pair. The two signed representatives in references.json are the project's earlier 28-term formulas. The signed-grid method adapts the project's previous nine-cut five-board proof. [Classification and signed representatives](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Earlier signed-grid calculation](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

## The nine cuts

Normalize the distinguished balanced label to zero in the lookup table. There are nine distinct normalized restrictions that meet four ordinary labels and avoid the distinguished label. Each detects 28 terms, so each projected signed tensor is a three-board optimum. Every two different ordinary labels occur together in some cut. It follows that the 63 ordinary terms have distinct three-board tails. Repeated tails among terms with the same ordinary label are also impossible since that label occurs in a tight cut.

Arrange the nine cuts in a three-by-three square. Each row and column sums to zero as a covector on the ten balanced labels. A pair of cuts on one line has 14 common terms, with opposite signs on every one. A pair off a line has seven common terms, with equal signs. The checker reconstructs the cut geometry and the signed map from a nine-cut stamp to its ordinary label.

## Complete enumeration

Fix the top-left three-board optimum to either signed representative. Near28.cpp enumerates all six board orders and all independent matching permutations. After the first two permutations, the program bounds how many terms the third permutation can match. Every permutation that can give 14 signed opposite matches is tested. The four reference/source pairs give 27, 27, 48 and zero distinct neighbors. Each retained neighbor has an explicit signed transporter.

Choose the two adjacent neighbors on different lines. Their end points are forced by the line-sum identity. The center belongs to both transported neighbor lists. The other three cells are forced by the same identity. The checker tests all pair overlaps, decodes each surviving grid, and eliminates repeated normalized arrays. There are 1,728 arrays at the first anchor and 1,536 at the second.

## The seven-term completion

In each array all six projections of the 63 terms onto a pair of axes are simple. On every unmarked board seven labels occur six times each and the other three occur seven times each. A completion of length 70 must restore each deficient label once and use only pairs that have not already occurred. These restrictions leave 25 possible three-board words.

The checker expands the 63 terms and factors the residual as the distinguished one-board signing times a three-board tensor R. Gaussian elimination over F₃ shows that the 25 candidate words are independent and that the unique solution for R uses exactly seven of them. This verifies existence and uniqueness separately on all 3,264 arrays.

## Replay

Python 3, NumPy and a C++20 compiler are required. On Windows, the checker uses WSL for compilation and execution.

~~~sh
python verify.py --work work
~~~

The final line confirms all 3,264 unique completions. The enumeration requires no downloaded data or precomputed neighbor lists.
