# A marked four-board join needs 490 terms with all sixteen signings

The minimum raw cost of a marked four-board/four-board join on six independent K₃,₃ boards is **490** over F₃. The marked board may use any of the sixteen projective signing labels. The unrestricted minimum on six boards is 460. [Exact six-board result](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) At equality, all terms that contribute to the join come from two 70-term stars. The resulting 490 products are distinct. The same conclusions hold over every nonzero commutative algebra with identity over F₃.

A join starts with a signed product formula for four boards. On one marked board, replace each signing label b by a fixed signed three-board expression for T(b). The map T is linear on the span of the marked labels and sends the one-board target u to the three-board target u³. The cost counts the full list of products after substitution and before collecting equal sites. Larger raw lists can have cancellations. The published balanced result proves the same raw bound when the marked source is restricted to the ten balanced labels and supplies an attaining star substitution. Pant and Singh introduced the independent-board problem. [Balanced marked join and the 490-term construction](https://github.com/ebyrwa/pequalnp-proofs/blob/81233753ca4eacf8fdcf2f280f8d66eeace5f3c5/notes/data/pfaffian-number/six-board-balanced-marked-join-490/README.md) · [Independent-board problem](https://arxiv.org/abs/2609.22928)

## Two finite families of inequalities

Use the six matching coordinates on a board and put u = (1,1,1,1,1,1). The ten balanced labels have first coordinate +1 and exactly three negative signs. The remaining six are sᵢ = u−2eᵢ. Orienting a projective column differently only changes its coefficient. Let xᵢ count input terms at label i and yᵢ count terms in its assigned three-board expression. Their dot product is the raw cost. We can extend a partially defined T to the whole six-dimensional space and give any unused label a finite expansion. Its input count is zero. The sixteen signings span the one-board space.

For each matching covector f over F₃ with f(u)=1, the input terms at the labels where f is nonzero give a three-board formula after contraction. Their total count is at least 28. Conversely, on every set of labels that spans u, a linear combination of the assigned expressions gives T(u). Its count is also at least 28. A set of labels spans u exactly when it meets the support of every f with f(u)=1. If u lies outside its span, a linear functional vanishing there can be chosen to take value one on u. This gives the converse and a small exact way to enumerate the sets. [Three-board optimum](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

Put X=x/28 and Y=y/28. The 243 covectors with f(u)=1 give 96 inclusion-minimal cut supports. The nonnegative vector X has sum at least one on each. The checker finds 828 inclusion-minimal representation supports. The nonnegative vector Y has sum at least one on each of these.

## Exact packing certificates

Homogenize the cut inequalities with one coordinate t. The cone is given by X≥0, t≥0, and the 96 cut sums at least t. Normaliz finds 35,421 extreme rays with t>0 and the sixteen coordinate directions at t=0. The finite vertices, normalized to t=1, form 132 orbits under permutations of the six matching coordinates.

For each orbit, the certificate gives nonnegative rational weights on representation supports. At coordinate i their total load is at most Xᵢ. Their total weight is at least 5/8. Summing the corresponding inequalities for Y proves X·Y≥5/8 on that orbit. Every feasible X is a convex combination of vertices plus a nonnegative vector. Thus the raw cost is at least 28²·5/8 = 490. The same finite packing argument gives **5/8 times the product of the two complementary target minima** for any number of boards in this type of substitution.

## What equality permits

Only two vertex orbits have certificate value 5/8. One is the single uniform vertex, with value 1/4 on every balanced label and zero on every singleton. The other consists of fifteen vertices. A representative has value 2/5 on four balanced labels, 1/10 on the other six, and 3/10 on a particular pair of singleton labels.

At equality, every representation support with positive packing weight has Y-sum one. This also holds after any matching permutation that fixes the vertex. Exact row reduction of those tight equations forces Yᵢ=1/4 on every balanced label, for both orbits. At the second orbit, the two indicated singleton coordinates of Y also sum to 1/4. The verifier checks these equations. Consequently every balanced expression for T(b) has seven terms, and a vertex of the second kind would require yᵢ+yⱼ=7 for its singleton pair.

The balanced columns satisfy ∑ b⊗b = u⊗u over F₃. The diagonal entries of the sum are 10 and the off-diagonal entries are −2, both equal to one in the field. Applying T to the second factor gives a four-board formula ∑ b⊗T(b) = u⊗u³ with 10·7 = 70 terms. By the established classification, it is a 70-term star up to relabeling. [Four-board classification and its prerequisites](https://github.com/ebyrwa/pequalnp-proofs/blob/068c87ac658e2dc48b9651731ff57980bd790881/notes/data/pfaffian-number/five-board-balanced-184-and-raw73/README.md)

For every possible marked star and every i≠j, the tensor T(eᵢ−eⱼ) needs at least nine signed product terms. To see this, contract one output axis against each of the fifteen ordinary covectors having entries −1 on a pair of matching coordinates and +1 elsewhere. A single product contributes a matrix of rank at most one to each slice and occurs in at most six of the fifteen slices. For the canonical star, the verifier obtains a sum of matrix ranks of 50 or 55 on each of the four choices of marked axis and fifteen choices of i,j. Either sum requires at least nine terms. Independent matching permutations and a change of projective orientations preserve this bound. The calculation uses the signed representative from the earlier marked-join certificate.

Since sᵢ−sⱼ = −2(eᵢ−eⱼ), concatenating the two singleton expressions would give a formula with yᵢ+yⱼ terms. Therefore no vertex of the second kind can occur in an equality decomposition for a genuine join. Only the uniform vertex remains. Any extra source count must lie on a label with an empty output expression. All balanced labels have exactly seven source terms each. At most one singleton can have an empty expression, by the same difference bound. Summing the six marked input coordinates kills u and every balanced label and has value four on that singleton. Its entire group therefore has zero tail tensor and can be removed from the source. The remaining 70-term input is again a star. Its pair projections are simple, as are those of the output star. Thus its 490 joined terms have distinct six-board sites.

## Extension to characteristic three

Over a nonzero commutative unital F₃-algebra, the marked span of any selected constant columns is a direct summand. An F₃-basis of their span extends to a basis of the ambient space, and that basis change remains invertible in the algebra. This permits the same extension of T at unused labels. For any finite three-board representation, apply an F₃-linear functional on the coefficient span that sends one to one. It gives an F₃ representation with no more terms, so the lower bound of 28 and the packing argument remain valid.

The same functional sends any 70-term four-board expression to an optimal F₃ star on the same sites. Dropping a site would give a shorter formula. Its columns are independent over F₃, since a dependence could remove a coefficient from a minimum formula. A nonsingular prime-field minor remains invertible in the algebra. It therefore forces the original 70 coefficients to equal the star coefficients. This proves the equality classification there as well. The slice-rank obstruction extends by applying the same coefficient functional to any proposed shorter formula for the prime-field star difference.

## Replay

The included Python check uses the standard library. It rebuilds the cut and representation families, verifies the exact rational packings on all archived rays, checks the stabilizer equations, and computes the sixty star rank sums.

~~~sh
python -B verify.py
~~~

With Normaliz installed, the following command also reconstructs all rays directly from the 112 inequalities and the homogenizing-coordinate bound. Version 3.10.2 was used for the archive. If necessary, replace the executable name with its absolute path.

~~~sh
python -B verify.py --normaliz normaliz
~~~

The direct reconstruction is the completeness check for the vertex enumeration. The default replay checks its archived output.
