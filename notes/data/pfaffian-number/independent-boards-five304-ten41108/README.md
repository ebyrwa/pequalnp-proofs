# Five independent boards require at least 304 terms

For products of independently weighted K₃,₃ permanents, the following numbers are lower bounds on the number of signed-determinant products. They hold in characteristic zero and in every prime characteristic covered by the unrestricted three-board lower bound of 42. This includes every prime greater than 378. The five-board result has a direct counting proof. The eight- and ten-board results also use a finite two-axis check.

| Boards | Earlier lower bound | New lower bound |
|---:|---:|---:|
| 5 | 303 | **304** |
| 6 | 811 | **812** |
| 7 | 2,164 | **2,166** |
| 8 | 5,774 | **5,780** |
| 9 | 15,398 | **15,414** |
| 10 | 41,064 | **41,108** |

The arithmetic input is the unrestricted lower bound of 42 on three boards and 113 on four boards. Each bound counts raw terms, so it still applies before merging equal projected products or removing zero coefficients. For the starting two-board bound and the independent-weighted-board problem, see the original work of Priyanshu Pant and Ranveer Singh. [Published characteristic-zero lower bound of 42](https://github.com/ebyrwa/pequalnp-proofs/blob/0f6188958a972c5fde4e4a8cb360008b64fed8d6/notes/data/pfaffian-number/real-three-board-lower-42/README.md) · [Earlier four-, five- and six-board bounds over all fields outside characteristics two and three](https://github.com/ebyrwa/pequalnp-proofs/blob/38d9225e65fbb9ff7d554894ec2107c1b94158ec/notes/data/pfaffian-number/all-fields-113-303-811/README.md) · [Pant and Singh](https://arxiv.org/abs/2609.22928)

## The design

Normalize each determinant signing by multiplying its six matching-coordinate signs by an overall sign so that the first is positive. There are sixteen columns with an odd number of negative entries up to this normalization. The all-ones covector and the fifteen covectors with two negative coordinates select sixteen blocks. Each block contains six labels, each label belongs to six blocks, every two labels belong to two common blocks, and every two blocks meet in two labels. The target evaluates to six or two, and on the selected columns the covector takes values of magnitude four. Restriction to a block on one board therefore gives a formula on one fewer board after rescaling.

Let K be the length on the selected board, xᵢ a label multiplicity, and mᵦ a block size. A child lower bound Q gives

~~~text
Σᵦ mᵦ = 6K,       Σᵦ∋ᵢ mᵦ = 4xᵢ + 2K,
ceil((6Q−2K)/4) ≤ xᵢ ≤ K−ceil(5Q/2).
~~~

The upper bound follows because all block excesses above Q sum to 6K−16Q.

At four-board length 113, taking Q=42 makes every xᵢ at least seven. Exactly one label has multiplicity eight, and all fifteen others have multiplicity seven. Six blocks have size 43, and ten have size 42.

## A parity condition at four-board length 114

Here the same inequalities give 6≤xᵢ≤9. Write xᵢ=6+2sᵢ+rᵢ with sᵢ,rᵢ in {0,1}. Denote their supports by S and R. Then 2|S|+|R|=18. Every block B must satisfy 2|B∩S|+|B∩R|≥6. We show that at least four entries of x are odd.

If |R|=0, there are nine points in S, and every block contains at least three. At any point outside S, the six intersections with S in the blocks through that point have total 2·9=18. All six intersections therefore have size three. Any block with more than three S-points must lie entirely in S. Two such blocks cannot fit because their union has size ten. The only possible excess above three is at most three, yet the sum of all excesses is 6·9−16·3=6.

If |R|=2, there are eight S-points. A block containing fewer than three must contain exactly two S-points and both R-points. At most two blocks do so. At every one of the eight points outside S the six signed excesses |B∩S|−3 sum to 2·8−6·3=−2. Each negative excess equals −1, so that point must lie on both deficient blocks. Their intersection contains only two points. These are all possibilities with at most two odd entries, since the total is even.

## The five-board contradiction

The known lower bound is 303. At length 303 take Q=113. Each axis has a label of multiplicity 18, since every label has multiplicity at least 18 and 16·19>303. Fix this low label on board A. The six blocks through it have total mass 4·18+2·303=678 and therefore each has exactly 113 terms.

View those six blocks as vertices of K₆. Each of the fifteen other A-labels belongs to two of them, hence defines their joining edge. All fifteen edges occur. The ten blocks not containing the low label are precisely the unions of two triangles on complementary triples of vertices. This can be checked directly from the displayed sign-vector construction. The degree at each vertex, using the edge multiplicities as weights, is 113−18=95. The two triangle weights for any complementary triples are equal. Their three vertex degrees have equal sums and count the same crossing weight. Thus each of these ten blocks has even mass, at least 114. Their total forces all ten to have exactly 114. Each of the fifteen other labels then has multiplicity (2·113+4·114−2·303)/4=19. The same classification applies on each board.

Fix a second board B, and choose a label j of raw multiplicity y. Let z count terms using j on B and the low label on A. Let Nⱼ count the six tight A-blocks of mass 113 for which j is the unique opposite label of multiplicity eight. Counting j's appearances in these six blocks gives

~~~text
42+Nⱼ = 6z+2(y−z) = 4z+2y.
~~~

For the low B-label (y=18), the possibilities for (z,Nⱼ) are (2,2) and (3,6). For each other label (y=19) they are (1,0) and (2,4). Since each of six cuts has exactly one opposite heavy label, ΣNⱼ=6. At least fourteen of the fifteen normal B-labels therefore have (z,Nⱼ)=(1,0).

Restrict attention to an individual such B-label. On each of the six vertices its edge degree in the A-label graph is 7−1=6. In each union of complementary triangles its two triangle weights are again equal. Consequently the count of this B-label is even on every 114-term A-cut. Each such cut has at least fourteen even multiplicities on B, contrary to the four-board parity condition. This excludes length 303.

## Six through eight boards

For six boards the block-size sum gives K≥811 from Q=304. At K=811 each of sixteen labels would occur at least 51 times, exceeding 811. Thus K≥812. For seven boards the block-size sum gives K≥2,166. At equality every label count is 135 or 136, with precisely six larger labels. Every block must meet the six larger labels at least twice because 812=6·135+2. Testing all six-subsets shows that the only sixteen possible exceptional sets are the design blocks.

On eight boards the first candidates are 5,776 and 5,777. All first-axis labels have count 361, except possibly one of count 362. Every block has mass 2,166 or 2,167. Choose a second-axis label of multiplicity 361. Its multiplicity in first-axis block b is 135+dᵦ with 0≤dᵦ≤2, by the grandchild bound 812. Its total appearances imply Σdᵦ=6. If zᵢ counts pairs with first-axis label i, the sum through that point gives 4zᵢ+722=810+rᵢ with rᵢ=Σᵦ∋ᵢ dᵦ. Hence every rᵢ is 0 or 4. It follows that Σrᵢ²=4Σrᵢ=144. The two-intersection design gives instead Σrᵢ²=2(Σdᵦ)²+4Σdᵦ²≤72+4·12=120.

The remaining finite check tests the next two lengths. For any pair of axis margins, a sixteen-by-sixteen nonnegative integer table must give their joint label counts. Given a source-axis margin, consider one opposite label with multiplicity y. In each source block of size m its count lies between ceil((6R−2m)/4) and m−ceil(5R/2), where R is the grandchild lower bound. Its counts over all sixteen blocks sum to 6y. At each source label i their sum over blocks through i equals 2y+4zᵢ. The verifier enumerates these possibilities exactly, first testing individual columns and then enforcing equality between the row and column definitions of every cell. On each tight restriction of mass 2,166, the six high opposite labels must form one of the sixteen design blocks.

The margin generator subtracts Q from all sixteen source-block masses. Fix a smallest label at position zero by a design symmetry. The sums of the six excesses through that position and the ten others are fixed. Their incidence sums determine the complete margin by the preceding identity. The generator enumerates the six excesses directly, and the ten others first modulo four, then in multiples of four. It checks every possible minimum. Canonical representatives use only permutations that preserve all sixteen blocks. The finite problem uses the design alone, so these permutations may identify two margins even when they come from different matching-coordinate orbits.

At 5,778, 505 rooted margins give nine design orbits. Only two orbit pairs pass the separate column test. Both fail the joint table check. At 5,779, 6,515 rooted margins give 28 design orbits. All 101 pairs passing the separate column test fail the joint check. The finite search branches on every still-available assignment if elementary equality propagation is insufficient. Thus eight boards require at least 5,780.

## Nine and ten boards

For nine boards the block-size sum gives K≥15,414. At equality every multiplicity is 963 or 964, with six larger entries meeting every block at least twice because 5,780=6·963+2. As before, those six labels form one design block.

For ten boards the block-size sum gives K≥41,104. The same two-axis verifier excludes each of 41,104 through 41,107. In fact the relevant parameters are the eight-board tests translated by the uniform sixteen-by-sixteen table of cell value 138. This increases the total by 256·138, the child lower bound by 96·138, and the grandchild lower bound by 36·138. The verifier independently runs each ten-board case with its actual parameters. Its last two search counts match the earlier tests.

## An additional restriction at four-board length 113

Fix three board labels and vary the fourth. Any two distinct light labels on the fourth board occur together in two design blocks. At most one of the two blocks can contain the heavy label, since distinct blocks intersect in exactly two labels. Some tight 42-term cut would therefore contain both terms. Their projections to three boards would coincide, giving a formula with at most 41 terms. Thus every doubled fiber uses the fourth board's heavy label, and no fiber has more than two members. The full tuples are distinct because the four-board minimum is at least 113.

The heavy label and its partner occur together in two of the six 43-term cuts. At most one doubled fiber can occur in any of those six cuts, since merging two pairs would produce a three-board formula of length at most 41. There are at most three doubled fibers on each choice of varying board.

## Replay

Use Python 3.10 or later. The checker uses the Python standard library.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check that the last line starts with `PASS`.

The verifier also checks all 1,555,840 parity assignments used in the elementary 114-term obstruction. The two-axis generator and exact table checker are the previously published eight- through ten-board incidence verification, used here with the new parameters. [Earlier two-axis verifier and numerical bounds](https://github.com/ebyrwa/pequalnp-proofs/blob/808f3ca6b7022e8d1625a2970a04674dba7557d3/notes/data/pfaffian-number/joint-margins-5774-15398-41064/README.md)
