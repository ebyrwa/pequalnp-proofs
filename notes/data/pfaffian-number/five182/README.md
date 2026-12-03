# Five independent boards require at least 182 signed determinant terms in characteristic three

For five disjoint copies of $K_{3,3}$ with separate edge variables, the minimum number of signed determinants needed to express the permanent in characteristic three lies between **182 and 196**.

The upper witness replaces one column in each term of a 28-term formula by a seven-term expression. The replay constructs 196 explicit edge signings and checks their sum on all 7,776 matching monomials. The lower bound excludes a formula with 181 terms by comparing six different restrictions of its first board. The earlier bound of 181 is included in the replay. [196-term edge-signing witness](upper196.txt) · [Standalone Lean upper certificate](upper-lean/FiveBoards196.lean)

## Reproduce the bound

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. From this folder, run the following command.

```sh
python3 -u replay.py --work-dir ./checked
```

The replay builds its search programs, regenerates the earlier lower bound of 181, enumerates the 181-term pair tables, classifies the required four-board formulas, and checks the final obstruction. The replay also writes the upper witness to checked/upper/upper196.txt and verifies the lower bound by an independent nine-cut calculation. The package requires only the Python standard library for this replay.

## The nine restrictions

A normalized signing column records its six matching coefficients, with its first coefficient positive. Ten of the sixteen columns have three positive and three negative entries. Call these ten *balanced labels*. For a hypothetical 181-term expression over the three-element field, the marginal reduction shows that on every board all terms use balanced labels. One label occurs 19 times and each of the nine others occurs 18 times. Only five types of two-board count tables survive. On each board label its distinguished 19-fold column zero. [Marginal reduction](margins/README.md)

A cut applies one linear functional to the six matching coordinates on a board. Normalize the functional to take value one on the target. There are nine different signed cuts supported on four balanced labels and avoiding zero. Each selects 72 raw terms. The surviving two-board tables force all ten counts on every other board to be even. The exact four-board classification gives a single signed orbit for these 72-term cuts. Its representative has 72 distinct four-tuples. Board permutations and independent permutations of the six matching coordinates generate the orbit. The corresponding sign on a term comes from restoring the normalization of its four columns. [Four-board classification and signed representative](even/README.md)

Consider the 162 raw terms with first-board label different from zero. Every label occurs in four of the nine cuts. Every pair of different nonzero labels occurs together in at least one cut. If two terms had the same remaining four labels, they would appear in a common cut and repeat its four-tuple. Consequently all 162 four-tuples are distinct. A shared first-board label contributes exactly 18 common four-tuples to two cuts. Their coefficients agree when the two cut coefficients agree on that label and are opposite when the cut coefficients are opposite.

## Six restrictions cannot coexist

The nine cuts form a three-by-three array. Two in the same row or column share two labels with opposite cut coefficients. Two outside a common row or column share one label with the same coefficient. The verifier uses only six of the cuts. Start with a reference cut at the upper left, its two row neighbors, its two column neighbors, and the cut at the intersection of the second row and second column. Their signed overlaps must be either 36 opposite or 18 equal as just described.

Fix the upper-left cut at the signed representative. Enumerate the 24 orders of the four boards and the 720 possible matching-coordinate permutations on each board. Retain placements with at least 36 opposite coefficients. The reference has a simple first-two-board projection. Each transformed term therefore has at most one possible reference match after its first two labels are fixed. Counts of potential matches on either remaining board give upper bounds and allow entire classes of permutations to be discarded. Checking the remaining label and sign matches gives exactly 16,384 placements, producing 64 distinct signed formulas. Every one shares exactly 36 terms with the reference, all with opposite coefficients. A saved permutation taking the reference to each neighbor allows the same complete neighbor list to be constructed at that neighbor. A second enumeration uses 32 symmetries of the signed reference and counts the sign needed on the fourth coordinate after fixing three coordinates. It recovers the same 16,384 transformations and compares all 64 sorted signed formulas entry by entry. [Independent neighbor enumeration](neighbor-audit/README.md)

There are 32 unordered pairs of reference neighbors that share 36 opposite coefficients with each other. These supply the two further cuts on one line. Taking two lines through the reference and requiring the four cross-line overlaps to contain 18 equal terms gives 1,536 ordered five-cut arrangements.

For each surviving two-board table, choose a permutation on its first board fixing zero and any permutation on its second board. Allow both orientations. Sum the table rows selected by each cut. The resulting ten counts have four sixes and six eights. The four labels with count six encode the complete marginal. On a fixed remaining board, the marginal patterns of **all six cuts** must arise from one common labeled table. The four remaining boards may choose their tables independently.

Only 128 of the 1,536 arrangements pass this test on their first five cuts. The sixth cut must be a neighbor of both the second-row and second-column reference neighbors. Intersecting their full neighbor lists gives 128 extensions in total. None has admissible six-cut marginals on all four remaining boards. This contradiction excludes 181 terms.

## Independent check with all nine restrictions

A second checker enumerates the full three-by-three arrangement from the signed neighbors. On each line the third coefficient vector is the negative of the sum of the first two. The checker reconstructs 640 candidate grids and the first-board label of every one of their 162 distinct four-tuples. Delete the distinguished row from a required pair table and count entries of each size from zero to four. The only possible frequency lists are (9,0,81,0,0) and (0,27,54,9,0). Every candidate grid gives (6,27,36,21,0) or (0,36,45,0,9) on each remaining axis. These lists are disjoint, so all 640 candidates fail. [Independent grid checker](audit/independent_grid.py)

## Coefficients and scope

The calculation is over the three-element field. A representation of the unscaled target over any nonzero commutative ring of characteristic three gives one over the three-element field on the same or a smaller support. Indeed, take the finite-dimensional prime-field span of 1 and the finitely many coefficients. Apply a linear functional on that span taking 1 to 1 to every matching equation. The same argument works for a target scaled by a nonzero ring element, taking that element to 1. Conversely the prime-field upper formula can be scaled by that element. More generally, reduction modulo the ideal generated by three gives the same lower bound whenever the target scalar is nonzero in that quotient. The exact five-board minimum in characteristic three remains open.

The previous stage proves the lower bound for smaller support sizes and supplies the signed-optimum and near-optimum data used by the 181-term marginal reduction. [Previous five-board proof](previous/README.md)
