# Four balanced boards are necessary at length 182

If a length-182 signed determinant formula exists for the product of five independently weighted K₃,₃ permanents over F₃, **at least four boards use only balanced signings in a length-182 representative**. This holds for any representative minimizing the total number of singleton occurrences. The open interval for the unrestricted minimum remains 182 through 184.

Two earlier results reduce the problem to excluding two mixed boards. Then all three balanced boards have sorted degree profile (18,…,18,20) or (18,…,18,19,19). Call their one or two exceptional labels heavy. Every four-board formula of raw length 72 has pair multiplicity at most four. The replay includes both reductions. [Earlier degree reduction](https://github.com/ebyrwa/pequalnp-proofs/blob/939c10a0238ccdab2c7ae2f87a64a5db5f1da229/notes/data/pfaffian-number/five182-two-mixed-uniform-margins/README.md) · [Length-72 pair bound](https://github.com/ebyrwa/pequalnp-proofs/blob/0df08f3dc134a6a206a2fee01497ca4941f6441f/notes/data/pfaffian-number/near29-and73-balanced-normalization/README.md)

## Where five occurrences can coincide

Suppose five raw terms agree on all three balanced boards. Every ordinary label on one of those boards is selected by at least one size-72 cut. That cut would give five occurrences at one pair on the remaining two boards. Hence all three agreeing labels are heavy.

The replay excludes a heavy pair of multiplicity ≥5 for the one-heavy/two-heavy and two-heavy/two-heavy combinations. For two one-heavy boards the joint count at their heavy pair is at most five. It follows that a triple of multiplicity five or more can exist only when all three boards are one-heavy, and only at their unique heavy triple. Its multiplicity must then be exactly five.

To check the pair counts, let M be the 10×10 pair table of two balanced boards. Each cell is at most six by the earlier two-mixed proof. For each row, enumerate the vectors of its prescribed total, with entries from zero to six. If an ordinary block on the other board has size n, the row's sum z on that block satisfies 4z+2n≥168 and z≤n−63. Apply the same test to columns. The resulting block-sum vectors must be balanced four-board degree patterns of lengths 72, 73 or 74. The degree enumerator reconstructs their complete lists up to matching permutations. Impose equality of row and column entries, and equality of every calculated block sum with the corresponding degree entry. The search repeatedly removes unsupported values from the finite lists and branches on the shortest remaining row or column list. It exhausts the two cases in 100 and 6 search nodes. Independent symmetry on each board identifies its heavy labels. The 20-term row lists alone give the upper bound five in the one-heavy/one-heavy case.

## A gap for the sum of three optima

Fix the 70-term four-board optimum in its all-positive star orientation. Its signed orbit has exactly fifteen members overlapping the reference in 32 positions. Every other distinct intersection contains at most 28 positions, by the project's existing exhaustive histogram. The checker reconstructs a 32-intersection neighbor by four independent matching permutations and conjugates it by the star's 60 simultaneous signed stabilizers. This gives fifteen distinct members, hence the full list. **Every two different neighbors have 16 positions in common**, in all 105 tests. [Star, orbit and signed histogram](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md)

For three different optima, if two intersections are maximal, the third has size 16. In every case the sum of the three pair intersection sizes is at most 88. At least 210−2·88=34 positions belong to a single support, so the ternary sum has weight at least 34. If just two optima are identical, their sum with the third is a difference between distinct optima, of weight at least 84. Thus three optimum vectors can sum to a vector of weight below 34 only when all three are equal and their sum is zero.

For a single-axis degree candidate, take any three size-70 or size-71 normalized restrictions. Each gives an optimum after combining equal terms. Their sum has weight at most the raw size of the sum of the three covectors. If that size is below 34, the three optima must be equal. A pair of restrictions with more than 2(L₁+L₂−140) opposite raw matches has different optimum vectors, since each length-71 split affects at most two raw terms. The checker uses this test to exclude all three distance-one mixed profiles whose unique usable label is balanced.

## Localizing singleton terms

Let B and D be the two mixed boards. For each triple q of balanced labels, form a vector Wq on the possible D-labels. Its entry is the signed coordinate sum of the B-vectors at the corresponding four-label tail. The earlier minimum-singleton argument shows that a site is nonzero exactly when the tail has singleton B-terms. Every Wq is in the short code Kᴅ derived from the size-72 restrictions. Write d for its minimum nonzero weight. Let h count the singleton B-terms. An occupied triple uses at least d raw terms, and the sum of the evaluated products q⊗PᴅWq vanishes.

Any dependent set of at most five distinct three-board products of balanced signing vectors contains a four-label circuit in one line. Here a line fixes two projective labels and varies the third. This follows successively from the one- and two-board version proved in the preceding packet. For clarity, group a minimal dependence by first label. If that coordinate uses two or three labels, their independence breaks it into smaller relations. For four first labels, any relation among their vectors has dimension one. With four terms the second factors must all be proportional. With five terms the three one-term groups must be proportional, while the remaining two-term group cannot have the required value because any three distinct second-factor products are independent. If five first labels occur, the one-board kernel is either zero or generated by a four-site word, so all five cannot occur in a minimal relation. A single first label reduces the number of boards. This gives the stated line circuit also for three-board products.

Suppose d≥2 and there are at most five occupied triples. A four-label circuit in one line would put at least 4d≥8 terms at one pair of the balanced boards. The pair capacity is at most six. The occupied three-board products are therefore independent. The tensor identity forces PᴅWq=0 separately at every occupied triple.

At such a triple the signed sum of the D-vectors of singleton B-terms vanishes. If those terms use at most four different B-singleton labels, the shear from the preceding proof replaces them all by balanced labels in that triple. This would decrease the total number of singleton occurrences at the same length. Thus every occupied triple needs at least five different singleton B-labels. The triple bound shows that there can be only one such triple, it has exactly five terms, and all five B-singleton labels are different.

## All mixed profiles fail

Of 110 screened margins with nonzero short code, 98 are mixed. Their maximum singleton count is 22. The source checks each of the following cases.

- **Distance four, 76 margins.** If D has this distance, at most floor(22/4)=5 triples carry singleton B-terms. Localization forces exactly five terms on the unique heavy triple. Its Wq belongs to the actual one-board kernel. No five distinct projective signings among all 16 support a relation with all five coefficients nonzero, as the checker verifies. Thus Wq has weight four, and the five D-labels have multiplicities 2,1,1,1 on its support. Every raw length-72 slice has an even total number of B-singleton terms. The degree lists give 0,1,2,4,6,8,12 and one occurrence cannot have zero coordinate-sum contraction. For every possible four-site actual kernel word and every choice of doubled label, at least one size-72 D-cut selects an odd number. This excludes all 76 margins.
- **Distance one, 12 margins.** Exactly one label is usable for singleton terms on the other board. If it is balanced, the three-optimum gap excludes the margin. Otherwise every singleton B-term must also be a singleton D-term. Every B-singleton label used must then be usable in its own short code because it carries a D-singleton term. In every remaining distance-one or distance-two B-profile, some used B-singleton label is unusable. This excludes a distance-one board.
- **Distance two with independent usable signing columns, four margins.** The short code uses just two proportional coordinate functionals. Both occur in every occupied triple, and one has raw capacity at most four. Hence there are at most four occupied triples. Localization forces every Wq to evaluate to zero. The two actual signing columns are independent, so all Wq must be zero, contradicting the mixed board.
- **Distance two with actual kernel, six margins.** Both mixed boards must now come from these six margins, each with at most nine singleton occurrences. In each direction there are at most floor(9/2)=4 occupied triples. Localization forces five different singleton labels from each mixed board to occur at the same unique heavy triple of capacity five. The five singleton D-vectors are distinct. They are linearly independent, since the six oriented singleton columns u+eⱼ form an invertible matrix I+uuᵀ over F₃. Their signed sum cannot be zero, contradicting local evaluation.

## Replay

Python 3, NumPy and a C++20 compiler are required. The checker uses WSL on Windows.

~~~sh
python verify.py --work work
~~~

The checker rebuilds the degree lists, pair domains, short-layer results and every final case. The supplied signed-overlap histogram comes from the earlier exhaustive star computation. The previous margin filter uses its full list of attainable signed overlaps. The new star check uses its high-overlap counts. The earlier mathematical reductions and their credits are in preceding.md and short-layers.md.

