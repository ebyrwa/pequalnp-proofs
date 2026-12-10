# The unrestricted exchange graph of shortest order-four supports

Fix any admissible scalar of additive order four and n independently weighted K₃,₃ boards. Make every minimum signing support a vertex. Join different supports whenever at most four old sites are replaced by the same number of new sites. The repeated matching triples may change on any move. For n tending to infinity, **every vertex has degree Θ(n⁴), and the graph has diameter Θ(n²/log n)**. On two boards the entire 6,400-vertex graph has diameter three.

The [fixed-menu diameter theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/4eeb948c8aa94f6fd6d90db8b1d0f940edbe6b57/notes/data/pfaffian-number/order-four-exchange-diameter-asymptotics/README.md) applies when the three repeated matchings on each board stay fixed. Allowing arbitrary menus can add two- and three-site moves. We bound the number of new neighbors and show how to synchronize changes of menu over the boards.

## How many menus can change?

Let m=2n+2, and assume n≥2. Fix a shortest support and a subset K of k≤4 term positions to delete. On each board normalize the repeated matching signs to be positive. In the binary term-index space the four distinct negative masks on that board are 0, J+a, J+b, J+a+b, with J the all-ones vector. There is exactly one matching pattern with multiplicity three, and each other pattern occurs once. Modulo J, the three nonzero masks are the nonzero points of the board's own symplectic plane. The planes are mutually orthogonal and form a direct sum. [Support matrix and plane structure](https://github.com/ebyrwa/pequalnp-proofs/blob/3b54d0557a8739c91147d0e81fa67dbac116f4bb/notes/data/pfaffian-number/order-four-two-symplectic-simplices/README.md)

If a board could acquire a different repeated triple after removing K, the new triple includes at least two coordinates with distinct old patterns. Their patterns must agree on every retained position. Equality of two signs on a board is independent of the local choice of overall sign. Consequently the difference of those old masks is supported within K. This is a nonzero even vector, and its class modulo J is nonzero in the old board plane.

For this fixed K, choose one such difference for each board that could change in *any* completion. These vectors are independent, because their nonzero classes belong to different summands. They are pairwise orthogonal, and each is orthogonal to itself. A totally isotropic subspace supported on k coordinates has dimension at most floor(k/2), by nondegeneracy of the binary dot product in those k coordinates. Hence **at most two boards could change** for this deletion set. There are at most 20² choices for all the new menus together.

## Counting completions once the menus are known

Encode the retained sites in the chosen new menus. If any retained site does not belong to them, there is no completion. Augment each encoded point p with a leading one. Over all m sites the Gram sum of these augmented columns is fixed by m even, AJ=0 and AAᵀ=S, with S the standard symplectic matrix. Thus the Gram sum YYᵀ of the k missing augmented columns is determined by the retained sites alone in those menus.

The columns of Y are independent: a dependence would be an even dependence among at most four site points, whereas the sole nonzero even dependence in a shortest support uses all m≥6 sites. Hence Yᵀ is surjective and the image of YYᵀ is exactly the k-dimensional column span of Y. If a completion exists, the possible added points all belong to the first-coordinate-one slice of that known span. There are at most 2^(k−1) such points. For 1≤k≤4, this leaves at most 70 possible k-element completions.

Summing over the deletion sets shows that every degree is at most 20²·70 times the sum of binom(m,k) for k=1,…,4. The [four-site exchange theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/7651f2399128844e6b985d8788f6efa411161d87/notes/data/pfaffian-number/order-four-four-site-exchange-connectivity/README.md) supplies binom(m,4) different neighbors in the original menus alone. This proves the two-sided degree bound uniformly over all vertices. The total vertex count is at least the fixed-menu count with binary logarithm 2n²−O(n log n). The number of endpoints of walks of length D is at most (1+maximum degree)ᴰ. This gives a diameter of at least (1/2−o(1))n²/log₂ n.

## Changing all menus in three rounds

We can prepare one support permitting a specified swap on every board at the same time. In m term positions choose disjoint pairs P₁,…,Pₙ, leaving two unused positions. Use the binary indicators of these pairs. Their classes in the even-weight space modulo J are independent and mutually orthogonal. They extend to one half of a symplectic basis. Choose one coordinate row on each board to be J+Pᵢ and choose the complementary basis rows. The support test then holds. Name the three singleton matchings at that board so the matching to be swapped has negative mask J+(J+Pᵢ)=Pᵢ. Exactly two sites use a negative sign on it. All repeated matchings are positive in this normalization.

A swap of the specified singleton matching with one repeated matching therefore changes exactly two sites. It gives a new shortest support with the new repeated triple. A swap on another board leaves the local labels on this board unchanged, so these swaps can be performed consecutively in at most n moves. The verifier also constructs explicit complementary basis rows for all the pairs.

Any two triples of six matching coordinates differ by at most three such single-coordinate swaps. Schedule at most one per board in each of three rounds. Within each current set of menus, move to the support prepared for the round using the fixed-menu diameter bound. Perform the swaps and continue in the new menus. A final fixed-menu path reaches the desired support. This takes at most four fixed-menu diameters plus 3n additional moves. Applying the fixed-menu upper bound proves the asserted Θ(n²/log n) unrestricted diameter.

## All two-board distances

On two boards each of the 6,400 supports is the union of two disjoint three-edge stars, one with its center on each board. The number of triple-negative center labels distinguishes the three symmetry classes under arbitrary matching coordinate permutations and exchange of boards. These symmetries preserve the present graph. [Two-board classification](https://github.com/ebyrwa/pequalnp-proofs/blob/2cc8ac52aba2656a62d81853b38afa9f3bcff591/notes/data/pfaffian-number/order-four-two-board-support-stars/README.md)

| Triple-negative centers | Supports in the class | Neighbors | At distance two | At distance three |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 3,600 | 315 | 5,976 | 108 |
| 1 | 2,400 | 265 | 6,134 | 0 |
| 2 | 400 | 95 | 5,332 | 972 |

Run `python3 -B verify.py` with Python 3.10 or later. It constructs all 6,400 supports using the sixteen normalized projective signing labels on each board. Six-term supports are adjacent exactly when they share two or more sites. The program indexes those pairs and computes shortest-path distances from each symmetry class. It also checks the simultaneous-bridge matrix identities through 64 boards.
