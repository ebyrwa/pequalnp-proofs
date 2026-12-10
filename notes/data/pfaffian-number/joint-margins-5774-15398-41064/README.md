# At least 5,774, 15,398, and 41,064 terms on eight through ten boards

Each board is a separate 3-by-3 matrix of indeterminates. A term is a product of one signed determinant on each board. The following lower bounds hold for formulas for the product of the permanents, over every field of characteristic other than two or three.

| Boards | Earlier lower bound | New lower bound |
|---|---:|---:|
| 8 | 5,772 | **5,774** |
| 9 | 15,392 | **15,398** |
| 10 | 41,046 | **41,064** |

The earlier lower bounds of 811 on six boards and 2,164 on seven are the inputs. The new finite proofs use the same sixteen design cuts, with joint counts on two axes. The new bounds also hold over commutative rings with two invertible when the target scalar has infinite additive order. In finite additive order, divisibility by `3^34`, `3^35`, and `3^36` suffices on eight, nine, and ten boards respectively. [Six-board field proof](https://github.com/ebyrwa/pequalnp-proofs/blob/38d9225e65fbb9ff7d554894ec2107c1b94158ec/notes/data/pfaffian-number/all-fields-113-303-811/README.md) · [Earlier seven- through ten-board bounds](https://github.com/ebyrwa/pequalnp-proofs/blob/7896472f65c2a207a68b73dd1c9046b581a39b90/notes/data/pfaffian-number/dyadic-ten-board-195745/README.md) · [Scalar-order transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/README.md)

## The incidence bounds

Use the six matching monomials of each board as coordinates. Up to overall sign, the sixteen signed determinant columns have first coordinate +1 and an odd number of minus signs. The target has six entries equal to one. The all-ones functional and the fifteen functionals with two minus signs select sixteen blocks of labels. Their values on the target are 6 and 2, respectively, and their values on surviving labels are ±4. Restriction gives a formula on one fewer board. Each block has six labels, each label belongs to six blocks, and every two labels belong to two common blocks.

Given raw length K, let xᵢ count the occurrences of label i on one axis. For a block b let rᵦ be its raw size. If Q is the lower bound on each rᵦ, then

~~~text
Σᵦ rᵦ = 6K,              Σᵦ∋ᵢ rᵦ = 4xᵢ + 2K,
ceil((6Q−2K)/4) ≤ xᵢ ≤ K−ceil(5Q/2).
~~~

The upper bound follows because the excess over Q through i cannot exceed the full excess `6K−16Q`. All counts are taken before merging equal projected terms. For a ring scalar, restriction can remove at most one factor of three from its additive order. Thus the corresponding bounds at consecutive board counts apply throughout the proof.

## Generating the margins

A margin is the vector of sixteen counts on one axis. Write `sᵦ=rᵦ−Q`. Its entries are nonnegative, its sum is `6K−16Q`, and `Σᵦ∋ᵢ sᵦ=4xᵢ+2K−6Q`. The sixteen incidences therefore determine all multiplicities.

On eight boards, the inequality `6K ≥ 16·2164` gives at least 5,771. At 5,771 the lower label bound is 361, which forces at least 5,776 terms. At 5,772 every axis has a label of multiplicity 360. The total slack is eight. The checker enumerates every sorted multiset of eight blocks in two halves of size four. It retains the 196 integer margins.

At 5,773 every axis still has minimum 360. Fix one minimum label at zero. The six blocks through zero have slack totaling two. For the other ten blocks, enumerate residues modulo four in two groups of five. Impose the incidence congruences, then distribute every remaining multiple of four. This gives 1,050 labeled margins with a minimum at zero, in seven incidence classes. The same procedure works at the two candidate ten-board sizes below. Its upper and lower bounds cover every possible minimum label count.

The symmetry reduction uses all 720 permutations of the six matching coordinates, with overall sign normalization, followed by sixteen translations on the four label bits. The checker directly verifies that all 11,520 label permutations preserve the set of sixteen blocks and that they act transitively on labels. All tests after this reduction concern only the block incidence structure. The independent permutations on distinct axes consequently preserve the tests. The reduction requires no symmetry of the permanent formula itself.

## Two axes at eight-board length 5,772

Fix a first-axis margin x and a second-axis label occurring y=360 times. Let fᵦ be its multiplicity in first-axis restriction b. Each such restriction has length rᵦ and its own cuts have size at least 811. The incidence bounds give lower and upper limits for each fᵦ. Writing zᵢ for the joint count before restriction gives

~~~text
Σᵦ fᵦ = 6y,              Σᵦ∋ᵢ fᵦ = 4zᵢ + 2y.
~~~

The checker exhausts the sixteen integers fᵦ within these intervals. It requires the specified total and incidences congruent to 2y modulo four. This excludes all 196 margins at 5,772.

## Two axes at eight-board length 5,773

At seven-board length 2,164 every label count is 135 or 136. Exactly four labels have count 136, and they must meet every block because every six-board restriction has length at least `811=6·135+1`. The checker enumerates all four-label subsets. Exactly 80 meet every block.

For each pair of first- and second-axis margin classes, form a sixteen-by-sixteen table of joint counts. For each row and each column, enumerate all possible integer vectors z using the fᵦ intervals, their total, the sixteen congruences, and the resulting exact zᵢ. The row and column choices must agree in each cell. For each first-axis block of size 2,164, introduce a variable choosing one of the 80 four-label sets on the opposite axis. The column sums on that block must equal 135 plus its indicator. Impose the symmetric condition on every second-axis block of size 2,164.

The verifier removes choices that have no compatible choice across an equality. If choices remain, it branches on each allowed value of a variable with the fewest choices. It omits no branch and uses no search limit. All 28 unordered pairs fail, in 4,408 search nodes. This gives the eight-board lower bound 5,774.

## Nine and ten boards

On nine boards the incidence sum now gives `K ≥ ceil(16·5774/6) = 15398`. At equality every label has count 962 or 963. Exactly six labels have count 963. Every block must contain at least two of these six labels, since `5774=6·962+2`. The checker tests all six-label subsets. Precisely the sixteen design blocks meet this condition.

On ten boards the incidence sum gives `K ≥ ceil(16·15398/6) = 41062`. Repeat the joint-count test, with 15,398 as the tight restriction length, 5,774 as the lower bound one board further down, and 962 as the baseline in a tight slice. The sixteen allowable exceptional sets are the design blocks just determined. At 41,062 the 10 labeled rooted margins form one class. At 41,063 the 150 labeled rooted margins form two classes. All four unordered pairs over the two separate lengths fail at initial constraint propagation. This proves the lower bound 41,064.

## Replay

Use Python 3.10 or later. The checker uses the standard library.

1. Open a terminal in this directory.
2. Run `python -B verify.py`.
3. Check that the last two lines report the three lower bounds and `PASS`.

The first stage also checks weaker intermediate counts. The final lines report the strongest results. The two halves of each integer enumeration match on an ordinary sum and sixteen residues modulo four. The checker uses two bit masks for the low and high residue bits.

