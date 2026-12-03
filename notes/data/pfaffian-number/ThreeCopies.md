# At least 39 signed determinants for three copies of $K_{3,3}$

Let $u=(1,1,1,1,1,1)$, with coordinates indexed by the six perfect matchings. The normalized signed determinants of one board give the sixteen sign vectors $a_i$ with first coordinate $+1$ and an odd number of negative coordinates. A formula for $n$ independently weighted boards is a linear combination of columns $a_{i_1}\otimes\cdots\otimes a_{i_n}$ equal to $u^{\otimes n}$. Each matching monomial can be isolated by setting all edges outside it to zero and all its edges to one. This identification also works over finite fields.

Over every field of characteristic different from two and three, the two-copy minimum is 13, every minimum formula belongs to one orbit, and the three-copy minimum lies between **39 and 46**. The symmetries for the orbit are independent permutations of the six matching coordinates on each board, exchange of boards, and the signs used to normalize columns. Thus the equivalence here allows every permutation of the matching coordinates. A singleton column has one exceptional sign. Each of the other ten columns is balanced, with three entries of each sign.

Pant and Singh proved the real two-copy minimum. The upper bound of 46 for three copies is whatever60’s construction. Its coefficients are signed eighths. The proof below strengthens the lower bound and describes the equality case for two copies. [Pant and Singh](https://arxiv.org/abs/2609.22928) · [46-term construction](https://github.com/open-goat/pequalnp-proofs/pull/155653)

## The two-copy equality case

For a covector $v$, use the cut $C(v)=\{i:v(a_i)\ne0\}$. The replay generates 127 cuts from integer covectors with $|v(u)|=2$ or 6, and all nonzero $|v(a_i)|$ powers of two. They retain their exact supports over all the fields in the theorem. Contracting one board by $v/v(u)$ makes the surviving terms a formula on the remaining boards.

Any set of labels spanning $u$ meets every cut. Exhaustion of the $2^{16}$ label sets shows that at least four labels are needed. Exactly 20 four-element sets pass this test. The minimal possible pairs of singleton and balanced counts passing it are $(1,4),(2,3),(3,1),(6,0)$ under coordinatewise comparison. Counts with repeated labels must still dominate one of these pairs.

For a hypothetical two-copy formula, let $x_i$ count first-board labels $i$. On each cut $C$, $x(C)\ge4$. Color each term according to whether its second-board label is a singleton. The two color counts on every first-board cut must dominate one of the four pairs above. Enumerating all degree vectors of total 12 and their color splits proves that twelve terms do not suffice. A shorter formula could be padded to twelve terms.

At length 13, the support is a simple bipartite graph, since identical pairs could be combined. Exactly 2,880 first-board degree vectors pass the uncolored tests, with 23 classes under coordinate permutation. Both degree vectors can be normalized independently. For each pair of classes, the replay assigns column labels to individual row slots. On every cut of either board containing exactly four slots, the opposite labels must be distinct and must form one of the 20 allowed sets. Finally the support must meet every product of two cuts. Six graphs survive with normalized degree vectors, all equivalent under the remaining permutations. In the normalization used by the source, one representative has support
```text
(0,0) (1,1) (2,2) (3,15) (4,4) (4,8) (8,4)
(8,8) (12,12) (13,13) (14,14) (15,3) (15,15)
```
and respective coefficients $(1,1,1,-1,1,1,1,1,-1,-1,-1,-1,2)/4$. Direct multiplication verifies all 36 entries. Minimality implies linear independence of its 13 columns, since a nontrivial dependence would eliminate a term. This proves uniqueness of the coefficients on each support as well. Counting occurrences of singleton/singleton, singleton/balanced, balanced/singleton and balanced/balanced gives $(8,1,1,3)$. The term of magnitude one half has singleton labels on both boards.

At length 14, each board still needs at least eight singleton occurrences. A formula with a repeated pair or zero coefficient reduces to the 13-term case. For simple supports, the replay enumerates 85,096 possible degree vectors, in 293 classes. For every pair with at most seven singleton occurrences on at least one board it enforces the one-board color tests on both boards. The 1,065 compatible pairs of degree splits give **zero** graphs passing the four-slot and paired-cut tests. This exclusion uses only integer counts.

## The 38-term search

Suppose a three-copy formula had at most 38 terms, and pad it to 38. Its degree vector $x$ on any board satisfies $x(C)\ge13$. Sixteen cuts of size six form a design in which each label occurs six times and each distinct pair occurs twice. Put $y_C=x(C)-13$ on these sixteen cuts. Summation gives
$$\sum_C y_C=20,\qquad \sum_{C\ni i} y_C=4x_i-2.$$
Every $x_i$ is positive. If they are all at least two, distribute six units above the all-twos vector. Otherwise choose a label with $x_i=1$. The six incident excesses sum to two and the ten other excesses sum to eighteen. Their residues modulo four and the displayed identities reconstruct $x$. This exhaustive generation leaves 467 degree vectors up to symmetry after the 127 cut tests.

Fix a second board. Write $z_i$ for the number of terms at first label $i$ having a singleton on the second board. Each cut containing 13 terms has $z(C)=9$ by the equality case. Each cut of size 14 by multiplicity has $z(C)\ge8$. Every other cut has $z(C)\ge4$, since contracting by the coordinate-sum covector on the second board retains only singleton labels and the final board requires at least four terms. The replay enumerates $0\le z_i\le x_i$ with total equal to the singleton supply of the other board. Imposing these tests for every pair of boards leaves a single possibility. Every board has class 465 in the lexicographically sorted list, with degree vector $(4,4,4,1,4,1,1,2,4,1,1,2,1,2,2,4)$.

Every label in this class lies in a 13-term cut. Each such cut uses a covector $v$ negative on two matching coordinates and positive on the other four, with $v(u)=2$ and $v(a_i)=\pm4$ on its cut. Every term of the original formula therefore has coefficient $w/8$ for $w\in\{-2,-1,1,2\}$. These four values of $w$ are distinct in every field under consideration. Call a term heavy if $|w|=2$, using its integer representative. A heavy term must have singleton labels on all three boards, since on contracting any board on a tight cut it gives the unique heavy singleton/singleton term on the other two.

Each tight cut contains two singleton labels. Make these two labels the endpoints of an edge. The heavy multiplicities on its endpoints sum to one. Its eight edges form $K_{2,4}$. The nonnegative integer solutions of the edge equations put one on one whole side and zero on the other. There are $H=2$ or $4$ heavy terms. Each board has 24 singleton occurrences, and each label lies in at most four tight cuts.

## The last class

First consider characteristic zero. Applying the coordinate sum to every board of the identity gives $216=8\sum_{SSS}\pm w$, since a singleton has coordinate sum $\pm4$ and a balanced column has sum zero. Thus $N_{SSS}+H\ge27$, where $N_{SSS}$ is the number of terms having three singletons. At least 23 terms have three singletons. Of the 24 singleton occurrences on each board, at most one can occur outside these terms. In particular, at most two terms have different colors on boards two and three. Each of the eight tight cuts on board one requires two terms with different colors on the other boards. Each such term can serve at most four cuts. This would require at least four terms with different colors, a contradiction.

For positive characteristic $p\ge5$, lift the coefficients to the same integers $w$ and form the integer residual
$$E=8u^{\otimes3}-\sum_t w_t a_t\otimes b_t\otimes c_t.$$
Every tight contraction of $E$ is zero over the rationals. Indeed the 13-term formula on its support is a permuted copy of the rational formula above, and multiplying the original coefficient by $v(a_i)/v(u)=\pm2$ gives its same signed quarter or half. Distinctness of the four allowable signed numerators makes the lift unambiguous.

Independently normalize each board to class 465. If $h$ indicates its two special matching coordinates (the two-point side of $K_{2,4}$), the common rational kernel of the eight tight covectors is the line spanned by $h$. In fact each cross-edge equation on a vector $d$ says $2(d_i+d_j)=\sum_k d_k$, so $d$ is constant on each side and vanishes on the four-point side. Consequently $E=\lambda h\otimes h\otimes h$ for an integer $\lambda$, interpreted in the independent coordinates of the three boards. Reduction modulo $p$ gives $p\mid\lambda$. Summing all entries gives $8\mid\lambda$, since the total is $1728-64\sum_{SSS}\pm w=8\lambda$.

Finally evaluate $E$ against the three indicators $h$. Each $h(a_i)$ is zero or $\pm2$, and in the 465 degree vector exactly 24 slots have nonzero value. After division by eight the resulting equality gives $|8-\lambda|\le24+H\le28$. The interval $[-20,36]$ contains only the zero multiple of $8p$. The integer lift is therefore an identity, and the characteristic-zero contradiction applies.

## Consequences and replay

The exact two-copy counts over fields are **1** in characteristic two, **10** in characteristic three and **13** in every other characteristic. The three-copy counts are **1**, **28**, and **between 39 and 46**, respectively. Applying the previously proved one-board contraction profile to 39 gives the four-copy lower bound **106** over the reals. The characteristic-three computation gives the exact four-copy value **70**. [Contraction profile](https://github.com/open-goat/pequalnp-proofs/discussions/140460#discussioncomment-20103827) · [Characteristic-three proof](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

Keep both C++ sources in one directory. Compile and run them with assertions enabled.

```sh
g++ -std=c++20 -O2 OrbitThirteen.cpp -o orbit13
./orbit13
g++ -std=c++20 -O2 ThreeCopies.cpp -o three
./three
```

The first replay verifies the 13-term orbit and coefficients. The second verifies the 14-term restriction, generates the 38-term degree vectors, and checks the final tight-cut graphs, incidence counts and contraction factors. Both use the C++ standard library.