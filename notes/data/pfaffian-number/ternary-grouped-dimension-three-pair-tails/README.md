# Rank-three formulas with two-board tails

For n independent K₃,₃ permanents over F₃, choose any two boards on the right and group terms by their right-hand signing pairs. If the span of the left grouped coefficient tensors has dimension at most three, then the formula has at least **(15/2)Nₙ₋₂** terms, where Nₖ is the k-board minimum. Thus this direction costs at least **210 on five boards** and **525 on six boards**. Along with the previous argument for two boards on the left, the same bound now holds in either direction. In particular, at length at most 490 on six boards, both sides of every two-versus-four and three-versus-three split have grouped dimension at least four. [Previous grouped-dimension result](https://github.com/ebyrwa/pequalnp-proofs/blob/d4246e8326099244722938980bc56709a25fe492/notes/data/pfaffian-number/ternary-grouped-dimension-three/README.md)

## Two different cheap tests have little overlap

Write W for the grouped coefficient span and u for the left target. Evaluating the right boards at a matching gives u∈W. Every linear functional on W taking value one on u gives a formula for the two-board target by contraction. Its right signing pairs are distinct, since terms with the same right pair were already grouped. Two-board formula lengths below twelve are classified. Every ten-term support is an optimal signing graph. Every eleven-term expression repeats a position. Thus every test here has size ten or at least twelve. [Optimal signing graphs](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Eleven-term classification](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md)

If two normalized functionals on W are distinct, their signed right coefficient lists differ, since the grouped coefficients span W. The coefficients on an optimal support are unique: a nontrivial dependence on its ten atoms would let one remove a nonzero coefficient. Distinct size-ten tests therefore give different graphs. Such graphs share at most four positions, as checked in the preceding result.

## Only one fractional orbit needs an additional bound

Put H=Nₙ₋₂. Each nonzero left direction has cost equal to its shortest left expression, divided by H. The target direction costs one. Left directions spanning u have combined cost at least one. The previous result already gives the assertion for dimension at most two. Assume dim W=3. Use u=(0,0,1), identify the twelve other directions with the affine lines of F₃², and let m₀,…,m₁₂ count the distinct right signing pairs in each direction, including u last.

The previous exact vertex enumeration applies to any left costs. Seven of its eight orbits have normalized cost at least 3/4. The remaining orbit has three weights 1/4 and two weights 1/2. If it also costs at least 3/4 under every affine relabeling, the previous fractional proof gives length at least (3/4)·10H, including groups at u. Otherwise use the relabeling where this orbit costs less. Let its five costs be a≤b≤c and d≤e. The check of its stabilizer confirms that these two orderings can be chosen independently.

In these coordinates DE and each pair from ABC together with D span the target. With nonnegative costs this puts (a,b,c,d,e) in the bounded polytope

    0 ≤ a ≤ b ≤ c,   0 ≤ d ≤ e,   d+e ≥ 1,
    a+b+d ≥ 1,       a+b+c+2d+2e ≤ 3.

The exceptional directions have indices (2,5,8,10,11) when labels are listed as (1,j,k) in lexicographic order, then (0,1,k). Any two lines of the same parallel class span the target as coefficient directions. Hence all thirteen group costs, including the target, dominate this list:

    (1−a,1−a,a, 1−b,1−b,b, 1−c,1−c,c, 1−d,d,e, 1).

This lower cost list is affine in the five variables. For any fixed m it suffices to verify the required bound at the vertices. Solving all five-row systems in the eight inequalities gives the six vertices

    (0,2,2,2,2)/4,    (1,1,1,3,3)/5,    (1,1,1,2,2)/4,
    (1,1,2,2,2)/4,    (1,1,1,1,2)/3,    (2,2,2,3,3)/6.

## The exact certificate

For test i let hᵢ be its thirteen-entry hit vector. The coordinate for the target group is always one. A size-ten test has hᵢ·m≥10. A larger test has hᵢ·m≥12. For each pair of size-ten tests, the coordinatewise product satisfies (hᵢhⱼ)·m≤4 by the graph overlap bound. Each m entry is nonnegative.

The file `packings.json` has sixteen cases. A case specifies for an initial sequence of tests whether each has size ten or at least twelve. Exactly one case applies to every possible set of size-ten tests. For every case and each of the six cost vertices, the file gives nonnegative rational multiples of the stated inequalities. After multiplying and adding, their left coefficients are no larger than the cost list and their right side is at least 15/2. This proves the result after restoring the factor H.

Run `python verify.py` with Python 3. The standard-library checker verifies the relabelings, reconstructs the six vertices, checks coverage of all 512 possible test sets, and verifies every rational inequality.
