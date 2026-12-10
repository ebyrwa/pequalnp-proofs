# All singleton extensions of the known five-board maps have sharp raw cost 1,288

Each of the six known 184-term five-board symmetry classes gives a four-output linear substitution on every marked axis over F₃. Fix any one of these thirty choices, and extend its map arbitrarily to the six-dimensional matching space. For every four-board source formula, its raw seven-board expansion has at least **1,288 terms**, even when the source uses all sixteen signing labels on the marked board. The 70-term star attains 1,288 for every choice of map, since it uses each balanced label exactly seven times. The bound counts terms before collection. The two original five-board witnesses and four additional children of the exact six-board witnesses supply the maps.

## Counts and finite inequalities

Let B consist of the ten balanced six-coordinate signing vectors with first coordinate positive. The other six projective labels are sᵢ=u−2eᵢ, where u is the all-ones matching target. In a five-board witness, group the signed four-board tails according to the marked label b. The resulting ten tensors define a linear map T on the span of B with T(u)=u⁴. The verifier checks these identities directly. If a group has yᵦ terms, then T(b) has minimum length yᵦ. Replacing it by a shorter decomposition would shorten the optimal 184-term witness. Thus the ten balanced image lengths can be taken equal to their known group sizes, whose sum is 184. Longer choices can only increase the raw cost.

Let x count occurrences of the sixteen labels on the marked source board. Write y for the sixteen image lengths, allowing any extension of T at the singleton labels. The raw cost is x·y. Each detecting covector on the source leaves a three-board formula requiring at least 28 terms. Hence x/28 is in the nonnegative covering polyhedron with its 96 minimal detection inequalities. For each of the 828 minimal subsets spanning u, the corresponding sum of y is at least 70 by linearity and the four-board minimum. These inequalities also hold for a map defined initially on just the used labels by extending to the entire space.

The earlier sixteen-label marked-join proof enumerated 35,421 vertices of the source polyhedron in 132 symmetry classes. Its recession directions are nonnegative. The archived exact cone rays and the optional Normaliz reconstruction are included. Our new rational certificates use the 828 representation inequalities and the additional inequality Σᵦyᵦ≥184. For 130 vertex orbits, these alone give 28X·y≥1,288 for the normalized vertex X. Two exceptional orbits give 105 labeled vertices to test. Each has exactly two positive singleton coordinates, of equal size.

## The two exceptional orbits

At a vertex whose nonzero singleton coordinates are i and j, it suffices to lower-bound their sum yᵢ+yⱼ. Because sᵢ−sⱼ=−2(eᵢ−eⱼ), the two images together express the fixed tensor T(eᵢ−eⱼ) up to a nonzero scalar. This tensor is determined wholly by the balanced map, independently of the extension. The verifier writes eᵢ−eⱼ as a signed difference or sum of two balanced labels and expands the resulting four-board tensor.

Every two-versus-two matching-matrix rank of that tensor is a lower bound on its length. For a second bound, cut two output boards with all 15² pairs of ordinary covectors. The remaining two-board matching matrix of each contraction has rank at most the number of surviving terms. A term survives at most 6² cut pairs, even when singleton labels occur on the two cut boards. Consequently the sum of the 225 ranks, divided by 36 and rounded up, is another valid lower bound. We take the best bounds over all six choices of the two remaining boards. All tensors tested lie in the balanced hyperplane on every output board, so the first five matching coordinates suffice to compute each matching-matrix rank over F₃.

For each of the 105 exceptional vertices, the checker combines this difference bound with the active representation inequalities on the known balanced labels and the two singletons. Exact rational arithmetic verifies the threshold at every vertex for all thirty marked choices. Convexity and nonnegativity now give the result for every source count. A stronger claim for arbitrary four-output maps would require additional information.

This calculation uses the full marked-join cone and the singleton-difference method from the earlier six-board result, the two original five-board witnesses, the four new five-board children, and the balanced seven-board marked-join bound. [Sixteen-label cone and singleton differences](https://github.com/ebyrwa/pequalnp-proofs/blob/fc9b03b7ea3154694fc637d6c58f736f88a1a194/notes/data/pfaffian-number/six-board-full-marked-join-490/README.md) · [Original five-board witnesses and minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Parent six-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Balanced seven-board bound](https://github.com/ebyrwa/pequalnp-proofs/blob/c7a552a8ab87b81f5af00329dc4134acc8fc492b/notes/data/pfaffian-number/balanced-marked-join-seven-eight/README.md)

## Replay

Use Python 3.10 or later with NumPy. Run the following command in the packet directory.

~~~sh
python -B verify.py
~~~

The default checker verifies the archived cone output and all new certificates. To recompute the cone rays with Normaliz, run the following command.

~~~sh
python -B verify.py --normaliz normaliz
~~~
