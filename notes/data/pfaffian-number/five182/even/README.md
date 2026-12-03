# The balanced 72-term four-board formula with even label counts

Over a field of characteristic three, consider four boards and 72 nonzero terms. Suppose each term uses only balanced labels and each of the ten label counts on each board is even. There is exactly one orbit of such formulas under permutations of the four boards and independent permutations of the six matching coordinates on each board. Its coefficients lie in the prime field.

`reference72.txt` gives a representative in the orientation required by the five-board distance calculation. Each row gives four zero-based balanced-label indices followed by the coefficient, either +1 or −1. Enumerate the six-coordinate vectors in lexicographic product order with +1 before −1. Keep vectors whose first coordinate is +1 and which have exactly three negative coordinates. This orders the ten balanced labels. The target has value one at each of the 1,296 matching coordinates.

## Replay

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. This folder reads `TernaryMargins.cpp`, `geometry.py`, `tight_slices.py`, and `linear.py` from its sibling `../previous/near/` directory. Those sources regenerate the 28-term projections. The linked prior package supplies their classification and the exact three-board minimum of 28. [Earlier characteristic-three proof and replay](https://github.com/ebyrwa/pequalnp-proofs/blob/2730b7b18415a8f59365f38ed22e90db09aaf207/notes/data/pfaffian-number/five181/README.md)

1. Open a shell in this directory.
2. Run `python3 replay.py --work-dir ./checked`.
3. Check that the last line reports 1,296 verified coordinates on each support.

`checked/even-distance.in` starts with 720 coordinate permutations, including the signs needed to restore the first-coordinate normalization. The last 72 lines contain the signed representative. Its SHA-256 with Unix line endings is `2a7e57923f4ddcdc22d7a04fa3317f15f13c4bf9cd86c8038755a5508a12a842`.

## Why the enumeration is exhaustive

The 15 four-label cuts form a design on the ten balanced labels. Each label occurs on six cuts. Each pair occurs on two. Let $x$ be an even axis marginal and write $y=x/2$, so $\sum y_i=36$. Each cut selects at least 28 terms, so its slack $s_T=\sum_{i\in T}y_i-14$ is a nonnegative integer. The cut slacks sum to six. For any label $i$, summing the slacks on the six cuts through $i$ gives $4y_i-12$. Hence every $y_i$ is three or four. Choosing the four labels with $x_i=6$ leaves 15 assignments satisfying the cuts. They form one orbit. In its canonical orientation the counts are $(6,6,8,8,8,6,8,6,8,8)$. Twelve cuts are tight, meaning they select exactly 28 terms.

On a tight cut the other three boards realize a minimum formula. The earlier classification gives 25 possible one-axis marginals and simple pair projections. The replay regenerates the two canonical 28-term degree shapes and the 24 and six corresponding pair matrices before applying the 720 coordinate permutations. Every label belongs to a tight cut. Repeated global terms would force a repetition on such a cut.

The C++ search enumerates two-board intersection tables with the canonical row and column counts. On each tight cut it checks the opposite ten-entry marginal. It retains eight table orbits under independent marginal-preserving permutations. Distinct terms in one table cell must have different labels on each of the other boards. Those different labels cannot occur together on a tight cut there, since the tight cut would repeat the original pair. The graph of label pairs missed by every tight cut is a matching of three edges. Thus each cell has multiplicity at most two.

Each double cell requires one collision on the opposite pair of boards. For a pair of opposite cells to supply such a collision, both labels must belong to the missing matching and both must change to their unique partners. Between two such cells, at most the smaller cell count can contribute. Each term can serve only one double occurrence of the original pair. Requiring this bound in both directions leaves pair-table classes 0, 1, 2, 6, and 7.

Fix the first pair table $AB$. The search tries every $AC$ table up to permutations on $C$, then every compatible $BC$ table. Each occupied $BC$ cell receives one possible $A$ label or two labels paired in the missing matching. For every tight cut on $A$, the selected cells must realize one of the earlier 28-term pair matrices. The search then checks the full pair counts and the tight cuts on $B$ and $C$. Classes 0 and 7 leave four and two triple lists, respectively. The other classes leave none. Every surviving triple list has two simple pair tables and one with 48 occupied cells. Class 0 is the unique simple pair-table orbit, so the boards can always be ordered with $AB$ in class 0.

Once $AB$ is fixed and simple, the $ABC$ and $ABD$ lists can be normalized independently on $C$ and $D$. Joining all 16 combinations produces eight distinct four-board supports after checking the $CD$ table and all tight three-board slices. Exact elimination over the prime field gives rank 72 and a unique solution for each support. Rank 72 persists over every field extension of characteristic three. The replay also evaluates every matching coordinate directly. All eight supports are equivalent under the allowed permutations, so uniqueness of the coefficients gives a single signed orbit. The named representative has 44 positive and 28 negative coefficients.
