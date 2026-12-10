# Three boards with at most fourteen singleton terms per board

Over the reals, a three-board signed-determinant formula with at most fourteen singleton terms on each board has at least **45 terms**. The same proof holds over every field of characteristic zero. In particular, every formula of length at most 44 has a board with at least fifteen singleton terms.

A singleton is a signing column whose six matching coefficients have one exceptional sign. A balanced column has three coefficients of each sign. Multiplying an entire column by −1 changes only its term coefficient. Orient each singleton to have coordinate sum four, and denote its exceptional coordinate by its label.

The proof uses two established two-board results. The minimum length is 13. Its unique support orbit has nine singleton occurrences on each board, with eight terms singleton on both. For a 14-term formula, the possible triples of these counts are (8,10,7), (9,9,8), (9,10,8), and (10,10,9), up to exchange. Every coefficient in a minimum formula, or in a simple irreducible 14-term formula, is a multiple of one quarter. These statements include the coefficients on balanced columns. [13- and 14-term support and coefficient classification](https://github.com/ebyrwa/pequalnp-proofs/tree/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone)

## Terms with singleton labels

Combine repeated triples and discard zero coefficients. These operations can only lower the length and the singleton counts. The all-ones contraction on any board retains exactly the terms with singleton labels there. Its target on the other two boards is six times the product of their permanents. Each retained term has its coefficient multiplied by four. After normalizing the target to one, an original coefficient `c` becomes `2c/3`. The two-board minimum forces each of our three singleton counts to be 13 or 14.

Call a term exceptional if `8c` is outside `3ℤ`. A 13-term singleton contraction contains no exceptional term. At length 14, there is just one other possibility besides a simple support with quarter-integral coefficients. Two retained terms project to the same pair of labels. They combine into one term of the 13-term optimum. If either is exceptional, both are exceptional and their scaled coefficients sum to a multiple of three.

An exceptional term cannot have singleton labels on two axes. Indeed, its exceptional partner for the first axis differs only in that axis and also has a singleton on the second. Both terms would belong to the unique exceptional pair for the second axis. Such a pair must agree in the first coordinate. Thus every exceptional term with a singleton belongs to a pair with balanced labels on both other axes. There is at most one exceptional pair per axis. Denote their number by `e`.

## A line-count bound

On each board choose a pivot matching coordinate `p`. If the board has an exceptional pair, choose `p` outside its two singleton labels. Map a six-vector `v` to the five entries `(vₚ+vᵢ)/2` for `i ≠ p`. The target vector maps to five ones. A balanced column maps, up to sign, to the unsigned incidence vector of an edge of the complete graph on five vertices. A singleton outside the pivot maps to the all-ones vector with its exceptional coordinate set to zero. The singleton at the pivot maps to zero.

Multiply the formula by eight. Subtract every regular term containing a singleton from the target. Its transformed entries are integer multiples of three. For each exceptional pair, keep the integer multiple of three on one member and subtract that regular contribution as well. The remainder from this pair is a scalar times the difference of the two oriented singleton columns, tensored with the two balanced columns. After transformation it is an edge with opposite signs at its endpoints, tensored with two unsigned edges.

Every entry of the residual target is now an integer congruent to two modulo three. Its terms consist of the original balanced triples and the `e` exceptional contributions. Each is a product of three edges. At most one edge product has opposite endpoint signs in any specified axis.

Fix a line parallel to that axis. All five entries are nonzero. A representation with three edges would have to consist of an isolated edge and a path of length two. The center entry of the path is a signed sum of its two leaf entries. All three entries are two modulo three. Both leaf contributions would therefore have to enter with a minus sign. This requires two edges with opposite endpoint signs in this axis, which is impossible. Each line consequently needs at least four edge products.

There are 25 parallel lines. Each edge product meets four of them. If `b` denotes the number of original all-balanced terms, then `4(b+e) ≥ 100`. Thus `b+e ≥ 25`. The modular step uses an equality among three integer entries. It places no integrality condition on the remaining unknown real coefficients.

## Counting all terms

Let `d` be the number of axes whose singleton count is 14. The sum of the three singleton counts is `39+d`. Let `pᵢⱼ` count terms singleton on both indicated axes, and let `t` count terms singleton on all three axes.

If any axis has singleton count 13, then `t=8`. If all three have singleton count 14, their two-board profiles allow `t=7,8,9`. The case `t=7` is impossible. The two pair counts incident to every axis would be eight and ten. An odd cycle cannot have alternating edge values.

At `t=9` all three pair counts are ten and there are no exceptional pairs. Splitting an exceptional pair would add a balanced-balanced term to the 13-term profile, which has `t=8`. Inclusion–exclusion gives 21 terms with at least one singleton. The line count gives at least 25 more, hence at least 46 terms.

At `t=8` all pair counts are nine, except possibly one count of ten. Write `a=0` or `1` for the number of counts of ten. The two boards incident to a count of ten both have singleton count 14, and neither can have an exceptional pair. An exceptional pair adds only a balanced-balanced term to its 13-term contraction. Therefore `e ≤ d−2a`. Inclusion–exclusion counts the terms containing at least one singleton as

```text
39 + d − (27 + a) + 8 = 20 + d − a.
```

Adding the `b ≥ 25−e` all-balanced terms gives a total of at least `45+a`, as claimed.

## Replay

The check uses Python 3.10 or later and the standard library.

1. Open a shell in this directory.
2. Run the checker.

```sh
python3 check.py
```

The last line reports 15 possible labeled profiles and a lower bound of 45. The checker reads the complete candidate support lists from the linked two-board classification. It solves each rational coefficient system and checks the raw profiles. For all 1,066 line patterns, it finds an integer vector orthogonal to the proposed edges whose coordinate sum is nonzero modulo three. This verifies the line obstruction over the reals.
