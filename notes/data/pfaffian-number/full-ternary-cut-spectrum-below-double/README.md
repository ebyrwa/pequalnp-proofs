# Every small characteristic-three cut on the sixteen signing labels

Let D = 6ⁿ for n independently weighted K₃,₃ boards. Over F₃, the nonzero joint cuts with fewer than 2D active signing tuples have exactly the following support sizes:

    D,   11D/6,   2D − cD/3ᵏ  for c = 1 or 2 and 1 ≤ k ≤ n.

Every size occurs with target value zero and with target value one. The same support list holds over every field of characteristic three. On two boards the sizes are **36, 48, 60, 64, 66 and 68**.

A small scalar cut is either a product, a signed sum of two minimum products, or a two-board cut of support 68 times minimum factors on all other boards. The last alternative includes cuts that cannot be expressed as a sum of two minimum products. The full alphabet has sixteen normalized signing columns in six matching coordinates. The six-entry all-ones vector u is the permanent target. A cut is a multilinear form on the matching spaces, and detects the target when its value at (u,…,u) is nonzero. [Independent-board cut model and minimum-support bound](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md)

## Local data

Up to nonzero scalar, there are sixteen minimum covectors, each with six hits. They are represented by the coefficient vectors with zero or two minus signs. The all-positive one has target value zero in characteristic three. The other fifteen detect. Two distinct minimum covectors have two common labels, with a constant relative sign on those labels. The table counts local projective covectors.

| Support below 12 | Target zero | Detecting |
| ---: | ---: | ---: |
| 6 | 1 | 15 |
| 8 | 15 | 15 |
| 10 | 45 | 75 |
| 11 | 30 | 66 |

A two-dimensional space of local covectors with combined support below 12 has support ten. The projected labels have three active projective directions, with multiplicities 4, 4 and 2. There are 120 such spaces, each spanned by a unique pair of projective minimum covectors. Equivalently the four directions of scalar forms in the plane have weights 6, 6, 8 and 10. There is no local space of dimension at least three with support below 12. Indeed, five distinct inactive signing columns always have rank at least four.

The verifier checks every one of the 364 projective local forms, all 11,011 two-dimensional spaces and every five-column subset. These data refine the one-board minimum-support calculation.

## Classification over F₃

A nonzero word on m boards has support at least d = 6ᵐ. Its minimum words are products of minimum covectors. The next size is 4d/3 and is a product with one eight-hit factor. Every larger word has support at least 5d/3. Here and below, a word means the values of a cut on all signing tuples. For these preliminary bounds, on adding a board consider the rank of the map from its matching space to the functions on the remaining boards. A rank-one cut factors, and the claims follow by induction from the local table. At rank at least two there are at least ten nonzero first-label slices, each of size at least 6ᵐ⁻¹.

Take a cut F on m+1 boards with support below 12d. If it has rank one across the first board, remove that local factor. A factor of size six leaves a cut below twice its own minimum. A factor of size eight permits only a minimum tail or a tail with one eight-hit factor. A factor of size ten or eleven permits only a minimum tail. Consequently the possible pure products have minimum factors except for one local factor of size 8, 10 or 11, or two of size 8.

At rank at least three there are at least twelve active slices. At rank two the local table leaves only the multiplicities 4, 4 and 2. Write their respective tail supports as a, b and c. The condition is 4a+4b+2c < 12d.

If a = b = d, choose their two minimum tail products as a basis. The two corresponding local coefficient forms each hit six labels: four on its own direction and two on the third. Thus F is a signed sum of two minimum products. If the two products differ projectively in k sites, their supports meet in D/3ᵏ and have a constant relative sign on that intersection, where here D = 6d. Their sum or difference has size 2D−D/3ᵏ or 2D−2D/3ᵏ. Proportional products also give the minimum when their sum is nonzero.

Otherwise exactly one of a and b equals d. The other must be 4d/3, since 5d/3 would already cross the threshold. Then c must equal d. Choose the minimum directions of multiplicities four and two as the tail basis. Their nontrivial combination in the remaining direction has size 4d/3. The intersection calculation forces these two minimum products to differ on exactly one tail board, with cancellation on their common labels. All other tail factors can be removed. The resulting two-board cut has size 4·6+4·8+2·6 = 68. This proves the classification by induction. The pure two-eight size and the exceptional size are already entries of the stated list at k = 2.

An explicit exceptional core takes q = (1,1,1,1,1,1) and p = (−1,−1,1,1,1,1):

    F = q⊗q + p⊗(p−q) = (q−p)⊗q + p⊗p.

It has 68 hits and target value one. Both mode spaces are spanned by q,p, and these are their only projective minimum directions. In the displayed basis on either side one coefficient form has weight eight. A rank-two representation using two minimum products would have to use q,p on both sides, which the displayed coefficients rule out.

## Target values and extension fields

For k = 1 the one-board table gives both target strata directly. For k ≥ 2 choose two distinct minimum factors on each of k sites. The product supports meet in D/3ᵏ. The two signs give the two sizes at index k. To get a detecting example, give one product a target-zero factor and use detecting factors throughout the other. To get target zero, give the two products target-zero factors at different sites. Common minimum factors at any further sites can detect. Scaling gives any prescribed nonzero target value. The pure minimum and size 11D/6 also occur in both strata by the local table.

For completeness the first two generalized support weights of this tensor code are D and 5D/3. The second is the minimum combined support of two independent words. To prove it inductively, take any two-dimensional subspace. If all its first-side coefficient vectors span a single line, it factors there and one applies the induction bound to the tail. Otherwise their local support has at least ten labels, each carrying at least the tail minimum. Equality is realized by a ten-label local plane and minimum tail factors.

A cut with coefficients in a characteristic-three extension field can be viewed on the F₃ matching vectors as a vector-valued cut. Its coefficient span over F₃ has finite dimension. Any vector-valued minimum word is a constant vector times a scalar minimum product, by the second generalized weight. A word of size less than 5d/3 is scalar-valued up to one constant vector, so the same gaps d, 4d/3, 5d/3 apply on each tail. Apply the preceding rank-one and rank-two argument to the vector-valued slices. In the case a = b = d the result has the form vP+wQ for scalar minimum products P,Q. Independent vector coefficients give the whole union of their supports, of size 2D−D/3ᵏ. With proportional coefficients the scalar cases apply. In the exceptional case the two minimum tail directions must have proportional coefficient vectors. With independent coefficients the support of their linear combination would be d for identical scalar factors, or at least 5d/3 for distinct ones, and cannot be 4d/3. On one board a vector-valued cut of rank two and support below 12 uses a ten-label plane with its two minimum basis words. This starts the induction and gives the same list over all field extensions.

## Two-board counts

These counts are projective. A detecting cut can equivalently be normalized to target value one. Each projective target-zero cut has two nonzero scalar representatives.

| Support | Target zero | Detecting | Products | Nonproducts that sum two minimum products | Exceptional nonproducts |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 36 | 31 | 225 | 256 | 0 | 0 |
| 48 | 510 | 450 | 960 | 0 | 0 |
| 60 | 1,590 | 2,250 | 3,840 | 0 | 0 |
| 64 | 12,150 | 17,550 | 900 | 28,800 | 0 |
| 66 | 1,092 | 1,980 | 3,072 | 0 | 0 |
| 68 | 22,950 | 63,450 | 0 | 28,800 | 57,600 |

Every rank-two cut in this range has one of the 120 ten-label planes on each side. The second program enumerates their 24 projectively distinct invertible pairings. Rank one is counted directly from the local projective forms.

## Replay

Run both commands in this directory with Python 3. They use the standard library.

    python verify.py
    python two_boards.py

The programs check the finite local data, the exceptional witness and the two-board table. The induction proves the claim for arbitrary n.
