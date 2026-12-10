# Three grouped coefficient directions cannot support a short ternary formula

Let Nₙ be the shortest signed determinant formula for n independent K₃,₃ permanents over F₃. Choose a split into a left boards and b right boards. Group terms that have identical signing tuples on the right. Each group has a coefficient tensor on the left. Let r be the dimension of the span of these tensors. This definition is directional: interchanging the sides can change r.

If r ≤ 3, the formula length satisfies

    L ≥ (11/16) Nₐ Nᵦ.

For a two-board left side we obtain the stronger **L ≥ (15/2) Nᵦ**. For r ≤ 2 there is a separate universal bound **L ≥ (3/4) Nₐ Nᵦ**. These results apply to each split, including formulas with repeated terms. They extend the earlier grouped-rank method from a single left board to groups of any size. [Earlier grouped coefficient bounds](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

| Boards on left and right | Minimum length when r ≤ 3 |
| --- | ---: |
| 2 + 3 | 210 |
| 3 + 2 | 193 |
| 2 + 4 | 525 |
| 3 + 3 | 539 |
| 4 + 2 | 482 |

In particular, every five-board formula of length 182 through 184 has grouped dimension at least four on both sides of every two-versus-three split. Every six-board formula of length at most 490 has dimension at least four on each two-board side and on each side of every three-versus-three split. These are restrictions on formulas within the existing intervals. The table uses the known two-, three- and four-board minimum lengths 10, 28 and 70. [Two- and three-board classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Four-board minimum and near-optimal formulas](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md)

## The affine plane of local tests

Write u for the target tensor on the left and W for the grouped coefficient span. Evaluating at a fixed matching on every right board expresses u as a linear combination of the grouped coefficients, so u belongs to W. For a nonzero vector y in W, let c(y) be the shortest number of left signing tuples that express y. It is unchanged under negation. If projective points y₁,…,yₛ span u, concatenating shortest formulas with the required nonzero scales gives Σ c(yᵢ) ≥ Nₐ. If some coefficients vanish, the same inequality follows by taking the smaller spanning set.

For each projective point y, let m(y) be the number of distinct right tails with left coefficient ±y. The original length is at least Σ m(y)c(y). Any linear functional f on W that takes value one on u extends to the ambient left tensor space. Applying it gives a formula for the right target, so Σ_{f(y) ≠ 0} m(y) ≥ Nᵦ.

Groups at u cost Nₐ each and survive every test. If there are at least Nᵦ such groups the claim follows immediately. Otherwise subtract their number from Nᵦ and divide the remaining m by this difference to give normalized variables x. It suffices to prove each stated bound with right-hand side one for the normalized cover.

For dimension three take coordinates with u=(0,0,1). The other twelve projective points are

    (1,j,k) for j,k in F₃, and (0,1,k) for k in F₃.

The nine tests have the form f(x,y,z)=s x+t y+z. Associate each projective point with the affine line of tests that kill it. Thus each test must see total x-weight at least one *off* the lines passing through its point. A set of left directions spans u precisely when their affine lines have empty common intersection. Every such set contains a spanning pair or triple, by linear algebra in dimension three.

The feasible x form a polyhedron with nonnegative coordinates and nine covering constraints. A vertex with k positive coordinates has k linearly independent tight covering rows on those coordinates. Conversely these rows determine its coordinates. The verifier enumerates support sets of size at most nine up to all 432 affine symmetries, solves all the corresponding square systems by exact elimination, and checks feasibility. There are 385 vertices in eight orbits. The recession directions are nonnegative, so a minimum for positive costs occurs at a vertex. Dimension below three embeds by adjoining unused directions at a cost of at least Nₐ; the extra tests just repeat the old ones.

## Packing target-spanning subsets

At each vertex the checker supplies nonnegative rational weights on target-spanning pairs and triples. At each direction the sum of these weights is at most its vertex coordinate. If the total packing weight is α, summing the spanning inequalities gives Σ x(y)c(y) ≥ αNₐ. The eight orbits have sizes and certified packing weights

    (12,1), (4,3/4), (108,3/4), (72,1),
    (72,4/5), (36,11/16), (72,3/4), (9,4/5).

This proves the universal bound. On the exceptional orbit the five active directions have weights (1/4,1/4,1/4,1/2,1/2). Call them A,B,C,D,E in that order. The pair DE spans u. So does any pair from A,B,C together with either D or E. Assign costs 1/4 to A,B,C and 1/2 to D,E, and cost one elsewhere. The checker verifies every spanning set costs at least one and the vertex cost is exactly 11/16. This proves sharpness for the abstract covering constraints with real costs.

For dimension two there are three directions other than u. Each normalized test misses one direction and sees the other two. The covering vertices are the three permutations of (1,1,0) and the point (1/2,1/2,1/2). Each pair spans u, so these have cost at least Nₐ and 3Nₐ/4 respectively. Dimension one gives Nₐ directly.

## Why two left boards cost more

Use the project's classification of the ten-term optimum. Its support is the graph of a permutation on the ten balanced signings, induced by permuting the six matching coordinates. Any two distinct optimal supports share at most four positions: among the 720 permutations only the identity fixes more than four balanced projective labels. Also every raw eleven-term formula splits a term of a ten-term optimum. Its distinct positions are exactly the ten positions of that optimum. [Optimal signing graphs](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Classification of eleven-term formulas](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md)

The seven ordinary vertex orbits already cost at least (3/4)·10 = 15/2. On the exceptional orbit let a≤b≤c be the three short-weight direction costs and d≤e the two long-weight direction costs. They are positive integers. The spanning conditions imply d+e≥10 and a+b+d≥10. If the vertex cost were below 15/2, then a+b+c+2d+2e≤29. The only possibilities are

    (1,4,4 ; 5,5), (2,3,3 ; 5,5), (2,3,4 ; 5,5),
    (3,3,3 ; 4,6), (3,3,3 ; 5,5).

Fix one shortest formula for each of the five directions. For each spanning pair or triple used below the required linear combination uses every listed member. This follows also by testing that no proper subset spans u. Its raw formula therefore consists of those fixed support lists, with an overall sign on each.

In the four cases with d=e=5, the pair DE gives a ten-term optimum with disjoint five-position halves. The two cheapest directions from A,B,C contribute a fixed list of length five or six. Adding D gives an expression of length ten or eleven. Its ten-position optimal support contains all five D positions, so it is the same graph as DE. Adding E to the same list gives that graph again by the same reasoning. The fixed list would have to contain all E positions for the first expression and all D positions for the second. It has at most six terms and the ten positions are distinct.

In the other case a=b=c=3 and d=4. Adding D to any two of A,B,C gives an exact ten-term optimum. Any two of these three expressions share seven positions, those of D and the common three-term direction. They therefore use the same graph. All of A,B,C must be pairwise disjoint, because each pair appears in an optimum. Their nine positions together with the four disjoint D positions cannot fit on one ten-position graph. This excludes the final cost pattern and proves the two-board bound.

## Replay

Run `python verify.py` with Python 3. It uses the standard library. The output records each rational packing and the finite checks used in the two-board step.
