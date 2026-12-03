# Characteristic three: one extra determinant at lengths 11 and 71

For two copies of \(K_{3,3}\), ten signed determinants suffice. For four copies, the exact minimum is 70. Over **any field of characteristic three**, every expression with eleven nonzero terms on two boards splits one coefficient of a ten-term optimum into two terms with the same normalized signing. Every expression with 71 nonzero terms on four boards likewise splits one coefficient of a 70-term optimum. In particular neither length gives a new expression with distinct normalized signings and nonzero coefficients. Over the prime field the two split coefficients are both the negative of the original coefficient.

The four-board optima also have a separation property. Any two distinct normalized optimal coefficient vectors share at most 32 signing positions. They differ at **at least 84 positions**, counting unequal signs as a difference. The sum of two distinct vectors has at least **76 nonzero coefficients**. Each bound is attained. All three counts refer to fixed, labeled boards and to signings normalized consistently on each board. [Exact minima and optimal-support classifications](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

## Replay

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. Set the environment variable CXX if necessary. The programs use only the standard libraries. Run the following command here. It computes all input patterns and writes the complete signed overlap histogram to the work directory.

~~~sh
python3 run.py --work-dir ./checked
~~~

## Cut counts

One board has sixteen signed matching vectors after orienting each column to start with \(+1\). Ten are balanced, with three entries of each sign, and six are singleton columns. Among the covectors with nonzero value on the all-ones target are the fifteen vectors that change sign at precisely two of the six coordinates. Their supports on the ten balanced labels form fifteen blocks of size four. The tight four-balanced-label supports on one board are precisely these blocks. Each balanced label lies in six blocks.

The degree enumeration uses the fifteen block sizes and their parity constraints. The row counts and the derivation of the enumeration are in the [earlier proof](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md). Two-board length 11 and four-board length 71 each have just two possible single-axis degree vectors up to coordinate permutations. One has exactly one singleton occurrence. This is impossible: contracting the axis with the all-ones covector kills the target and every balanced column, leaving one nonzero term. The other vector gives each balanced label multiplicity one at length 11 or seven at length 71, plus one extra at one distinguished balanced label. Relabeling the six matching coordinates independently on each axis puts that extra label at zero. Nine of the fifteen blocks avoid zero.

## Two boards

The nine ordinary rows, one for each nonzero label, have distinct images on the other axis. Indeed every two of these labels lie together in a block avoiding zero, whose four images must be distinct and form a block. There is one missing image, which defines \(g(0)\) and extends the nine images to a permutation \(g\). The degree counts force the pair table to be the graph of \(g\) plus one occurrence of \((0,0)\). A search over the nine images gives exactly the 720 automorphisms of the block design. Each graph already has a ten-term identity. For 72 permutations \(g(0)=0\), so the extra term repeats. For the other 648, exact row reduction gives rank 11 and the extra coefficient must vanish.

## Four boards

For every pair of axes, each block avoiding zero gives on the other axis a marginal of a 28-term, three-board optimum. There are 25 labeled possibilities from the two known optimum types. Each of the six blocks containing zero gives a marginal of a 29-term formula. The single-axis cut test alone gives 536 degree vectors up to symmetry, including 35 using only balanced labels. All 8,380 labeled versions of those 35 are allowed in the search.

A row-by-row search with both marginal totals and the block restrictions in both directions gives three pair tables, up to independent permutations fixing zero and transposition. Subtracting one \((0,0)\) from each gives a simple table in the 4,320-element orbit of the pair projection of a 70-term optimum. In subsequent searches we allow every table in this orbit plus \((0,0)\), so exchanging the two axes in the first normalization loses no oriented table.

Fix the first two axes \(A,B\). With their labels fixed, symmetry on \(C\) alone gives 60 possible \(AC\) representatives. For each allowed \(BC\) table consider the multiset of \(A\) labels over each \((b,c)\). Its size is the prescribed \(BC\) multiplicity, with a possible double occurrence only at \((0,0)\). On each tight block of \(A\), the induced \(BC\) pairs must be an allowed simple projection of a 28-term optimum. The search tries every compatible multiset, checks both other pair tables, and applies the same tight-block tests on \(B,C\). Each of the three \(AB\) representatives leaves 20 triples. Since \(A,B\) stayed fixed, the same normalization can be applied independently on \(D\).

Join the \(ABC\) and \(ABD\) choices over their common \(AB\) table, trying both matchings above a doubled cell. Use the remaining pair and tight-block constraints and remove duplicates. For each \(AB\) representative, 200 candidate four-coordinate lists remain. The 1,296 matching equations then give the following counts.

| Fixed pair table | Distinct signings with a coefficient forced to zero | Lists with one repeated signing and a solution |
| --- | ---: | ---: |
| First | 198 | 2 |
| Second | 198 | 2 |
| Third | 200 | 0 |

Elimination tracks both a particular solution and a basis of the homogeneous relations. In each of the 596 distinct-signing cases, some coordinate vanishes in the particular solution and in every basis vector. That coordinate remains zero over every extension field. Each of the other four lists has exactly 70 distinct columns and rank 70. Combining its repeated term gives an optimal formula. This proves the classification.

## Distances between optima

Use six matching positions labeled \(0,1,2,3,4,\star\). For each edge \(\{a,b\}\) of the complete graph on the five numbered vertices, orient its balanced column to have \(+1\) at \(\star,a,b\). The reference optimum has coefficient one on the ten constant edge tuples and on the sixty ordered stars \((ab,ac,ad,ae)\) where \((a,b,c,d,e)\) is an odd permutation of the vertices. The replay verifies all 1,296 matching coefficients in this orientation.

The previously proved uniqueness of the 70-term orbit and its stabilizer gives \(720^4/60=4,478,976,000\) labeled supports. Fix the first pair projection, allowing its 4,320 distinct images. For each there are two possible relative orders of the last two axes and 720 independent permutations on each last axis. The replay reduces the first pair images by the 60 simultaneous reference symmetries, retaining the number of elements in each class. The last two independent actions are grouped by which reference positions they hit and by the signs they induce there. The resulting histogram counts all 4,478,976,000 supports, including the reference exactly once.

For intersection size \(I\) with \(N\) opposite coefficients, the number of differing positions is \(140-2I+N\). The support size of the sum is \(140-I-N\). The largest distinct intersection is 32, arising with all 32 signs opposite. The smallest distance is 84, attained at intersection 28 with all signs equal. The smallest sum has support 76, attained at intersection 32 with all signs opposite.