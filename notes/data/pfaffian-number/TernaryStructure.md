# Optimal formulas in characteristic three and a five-copy lower bound

On five independently weighted copies of $K_{3,3}$, the minimum number of signed determinants in characteristic three lies between **180 and 196**. For two copies there is **one** orbit of minimum 10-term formulas. For three copies there are **two** orbits of minimum 28-term formulas. Every minimum 70-term formula on four copies uses only balanced labels, and the two labels on any chosen pair of boards identify each term uniquely.

We identify formulas under independent permutations of the six matching coordinates, permutations of boards, and the associated normalization of signs. The coefficient model and the previously proved one- through four-copy minima (4, 10, 28, 70) are given in the [original proof and Lean formalization](https://github.com/open-goat/pequalnp-proofs/discussions/153984).

## The ten balanced labels

A balanced label is a sign vector with three signs of each kind, up to overall sign. Equivalently it is a partition of the six matching coordinates into two triples. On one board the pair covector $v_e$ is negative on an unordered coordinate pair $e$ and positive elsewhere. Its value on the target is 2. For balanced $P$, its value on $P$ is nonzero precisely when both endpoints of $e$ lie in one of the triples of $P$. Among the ten balanced labels, each of the fifteen pair covectors selects a block of four. Each label is in six blocks, and each pair of labels is in two.

In a minimum two-copy formula each balanced label occurs exactly once on either board. Consequently the support is the graph of a permutation of ten labels. A pair contraction leaves a four-term one-board formula. The fifteen blocks above are exactly the four-element sets of balanced labels spanning the target, as one can check by row reduction mod three. The support permutation preserves the block design. The replay computes its automorphism group by extending a permutation one image at a time, preserving the number of design blocks containing each assigned subset. The 720 survivors are exactly the actions of permutations of the six matching coordinates. Conversely, each action gives a formula by applying the coordinate permutation to the diagonal identity $\sum_P a_Pa_P^T=uu^T$. On each support the coefficients are unique by minimality.

## Marginal and pair tests

Write $x_i$ for the number of terms using label $i$ on one board and $k=\sum_i x_i$. Suppose contraction on any one board needs at least $q$ surviving terms. The replay uses 96 covector supports, obtained by checking the $3^6$ covectors over the prime field, retaining those nonzero on the target and discarding nonminimal supports. In particular $y_e=x(C(v_e))-q\ge0$. If $s$ is the total number of singleton labels on this board, then
$$\sum_e y_e=6k-15q-s.$$
For a balanced label $i$ let $D_i$ be its six internal pairs. For a singleton $i$ let $D_i$ be the five pairs incident to its exceptional matching coordinate. The incidence counts give
$$4x_i=|D_i|q+\sum_{e\in D_i}y_e-2k+s\,1_{i\text{ singleton}}.$$
Thus the excesses determine $x$. Their parities have the form $y_{ab}\equiv c+d_a+d_b\pmod2$. A singleton contributes a star indicator to an edge, and a balanced partition contributes one plus the sum of its endpoint bits. Up to relabeling and complementation of $d$, it is enough to try two constants and vertex subsets of size zero through three, then distribute the remaining even excesses.

For a pair of boards with candidate margins $x$ and $x'$, fix a label $j$ on the second board. Let $z_i$ count terms having labels $(i,j)$. Then $0\le z_i\le x_i$ and $\sum z_i=x'_j$. If a cut of the first board selects $L$ terms, its $z(C)$ must be a possible multiplicity of $j$ in an $L$-term formula on the remaining boards. Suppose the next contraction after that has minimum $r$, with $q=5r/2$ here. The same pair identities show
$$
0\le z(C)\le L-q\quad (j\text{ singleton}),\qquad
\left\lceil(6r-2L)/4\right\rceil\le z(C)\le L-9r/4\quad(j\text{ balanced}).
$$
For instance the upper bound for a balanced label uses $\sum_{e\in D_j}y_e\le6L-15r-s$. These restrictions are purely on integer term counts.

## Three boards

Set $k=28,q=10,r=4$. The first enumeration has 99 margin orbits. The two-board test leaves only two compatible pairs of margin classes, each paired with itself. Thus all three boards use the same type and every label in the support is balanced.

- In one type, one of the ten labels occurs once and each of the other nine occurs three times.
- In the other, four labels in one design block occur four times and the remaining six occur twice.

Every label in either type belongs to a tight cut selecting ten terms. Each opposite label occurs exactly once in such a cut. In particular every entry of a two-board projection table is zero or one. Enumerating these tables with both margins normalized and all tight-cut constraints gives 24 possibilities in the first type and six in the second. Choose the three pair tables of a three-board support, modulo the stabilizers of the normalized margins and board permutations. There are six candidate triples of tables for the first type and three for the second.

To complete a triple of tables, match the prescribed neighbors of each first-board label on boards two and three. Each tight contraction must project to a ten-label design automorphism, as proved above. The replay applies this condition while assigning the neighbors, then tests the full 216 equations in characteristic three. Under the symmetries described above each type gives **exactly one orbit**. The numbers of supports with their three margins fixed to the displayed representatives are 1,728 and 288, respectively.

## Four boards

In an optimal 70-term formula every label on every board is balanced and occurs seven times. Each pair covector selects a three-board optimum of length 28, since the total incidence bound is an equality. Fix any two boards and write $M$ for their $10\times10$ joint multiplicity table. Its row and column sums are seven. For each of the fifteen blocks $D$, summing the four rows indexed by $D$ gives one of the 25 three-board margin vectors just classified. The same condition holds with rows and columns interchanged.

The replay enumerates the ten-entry columns of sum seven whose block sums lie in $\{1,2,3,4\}$, giving 480 candidate columns. During assembly, each partial block-sum vector must extend to one of the 25 possibilities. It also enforces the row sums and checks the transpose conditions when all ten columns are present. After independent coordinate normalization and optional transposition, **one joint table** remains. Its entries are seventy ones and thirty zeros. The known four-board construction realizes it. Thus no two terms can agree on even two board labels. This classifies the two-board projections of all four-board optima.

## Five boards

If five boards admitted a formula of length at most 179, pad it to 179. Apply the marginal tests with $k=179,q=70,r=28$. The first stage gives 536 normalized degree vectors. Checking the single-label vectors $z$ in both directions leaves 87 candidate unordered pairs of degree classes.

For each nonempty subset $I$ of the active labels on the first board, minimize and maximize $z(I)$ among the finite choices for each opposite label $j$. Their sums must bracket $x(I)$, the exact number of terms using these first-board labels. The same test applies after exchanging boards. Exactly twelve unordered pairs survive. In the program’s lexicographic indexing these are the edges of the complete bipartite graph with sides $\{19,20,97\}$ and $\{21,22,23,31\}$. There are no loops or triangles. Any three of the five boards would require three pairwise compatible classes, a contradiction. Hence the minimum is at least 180. Applying the previously constructed seven-term substitution to the 28-term formula gives the upper bound of 196.

These counts hold over every field of characteristic three. For a fixed support, linear consistency descends to the prime field, and a minimum support is linearly independent there. The upper formulas use prime-field coefficients. Reduction modulo a maximal ideal extends the numerical lower bounds to nonzero commutative rings of characteristic three.

## Replay

Keep the three source files in one directory. The replay uses C++20 and Python 3. All arithmetic in the proof checks is integer, rational, or modulo three.

```sh
g++ -std=c++20 -O3 TernaryMargins.cpp -o ternary_margins
python3 ternary_optima.py ./ternary_margins
g++ -std=c++20 -O3 SeventyPairs.cpp -o seventy
./seventy
```

The Python program verifies the design automorphisms and both three-board orbits. The first executable also checks the five-board obstruction. The second executable prints the unique four-board pair table, encoding each row as ten octal digits.