# The three balanced margins when exactly two boards are mixed

If five independently weighted K₃,₃ boards have a 182-term signed determinant formula over F₃, there is such a formula in which **at least three boards use exclusively balanced signings**. The code calculation below leaves 3,837 possibilities with three mixed boards. A further restriction on pairs of balanced labels excludes them all. In that representative, if exactly two boards are mixed, every balanced board has sorted degrees (18,…,18,20) or (18,…,18,19,19). The five-board minimum remains between 182 and 184.

## A formula with the fewest singleton occurrences

Write u=(1,1,1,1,1,1) and H={v : Σvᵢ = 0}. A normalized signing is a six-entry sign vector with an odd number of minus signs, considered up to an overall sign. Ten signings are balanced and six are singleton signings. The target tensor is u⊗⁵ over F₃. The existing five-board lower bound is 182. Among length-182 formulas choose one with the fewest singleton occurrences across all boards. [Five-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

Fix a board B. A tail is the ordered list of the four labels on the other boards. Add up the signed B-vectors at each fixed tail. Replacing one group with another expansion of the same vector changes no other term. A shorter expansion would contradict 182. At equal length, decreasing the number of singleton B-labels decreases the total number of singleton occurrences, because all other labels in the group stay fixed. For every one of the 729 vectors the checker first minimizes the number of terms and then the number of singleton steps. Vectors in H take zero singleton steps. Each other vector takes one or two.

Orient the singleton label at matching position j as sⱼ=u+eⱼ. Contracting B by coordinate sum shows that the signed sum of the actual singleton tails is zero. Each sⱼ has coordinate sum one in F₃, and each balanced label has sum zero. If at most four singleton labels occur on B, choose two unused positions. Let v have minus signs at these two positions and plus signs elsewhere. Each v+eⱼ used by the formula is balanced. Replacing sⱼ by v+eⱼ changes the tensor by (v−u) times the zero sum of singleton tails. Thus a board with singletons in the chosen formula uses at least five distinct singleton labels.

## A linear code on each of the other boards

Keep B fixed. Form an array D on the four remaining raw tail labels. Its entry at a tail is the coordinate sum of the grouped B-vector. The full tensor evaluation of D on matching positions is zero. The support of D consists exactly of tails where singleton B-terms occur. If their total count is h>0, then ceil(h/2) ≤ wt(D) ≤ h. Here wt is the number of nonzero entries.

For each other board A, let xₗ be the multiplicity of signing label l and let P have the 16 signing vectors as columns. A normalized covector f satisfies f(u)=1. The corresponding restriction has raw length L(f)=Σ_{f(Pₗ)≠0}xₗ. Four-board length 70 is optimal and uses only balanced signings. Every length-71 formula splits one term of an optimum. At raw length 72 all grouped coefficients belong to H on each remaining board. These results apply before any reduction of repeated projection terms. [Four-board length 70 and 71](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md) · [Four-board length 72](https://github.com/ebyrwa/pequalnp-proofs/blob/7a990679ebea85c8fc6cb18e79f1ce640ce1560e/notes/data/pfaffian-number/four-board-72-balanced-groups/README.md)

Let I contain the used A-labels invisible to every cut of size at most 71. Every singleton B-term uses an A-label in I. Each A-line of D, with the other three labels fixed, is annihilated by fP for every f of raw size 72. This follows by taking the coordinate sum of the grouped B-vector in that restriction. Define K as the right kernel of these rows on I. Extend its words by zero outside I. In particular D lies in the tensor product of the four codes K. This follows by choosing on each board a basis extending a basis of K. If two or more boards have singletons, all five boards have nonzero K by taking a different mixed board for B.

Let d be the minimum nonzero word weight of K, and t that of ker(P restricted to I), with infinity for the zero code. The second kernel is contained in K. A tensor in a product of codes has minimum nonzero weight at least the product of their distances. To see this, first apply a coordinate functional on one factor that leaves a nonzero tensor. Each nonzero entry in the contracted tensor needs a whole nonzero line in that factor.

The additional condition that the evaluated tensor vanishes improves the bound. For a nonzero D, its weight is at least the minimum, over the four positions i, of tᵢ times the product of the three other dⱼ. Apply the evaluation map on the first factor. If it annihilates D, its lines lie in the first true kernel and the product bound applies. Otherwise apply a linear functional to its output that leaves a nonzero tensor. This tensor evaluates to zero on the remaining factors. Use induction and count at least d₁ entries for each surviving entry. This also proves the assertion when some true kernels are zero.

## Coordinate and incidence bounds

In a basis matrix of K, a zero column marks a label that D never uses. Group proportional nonzero columns into classes C. Entries of D in one such class are equal up to fixed signs, at every choice of its other indices. Thus its support is a union of Cartesian products of classes. For each factor let g=gcd{|C|}. The product of the four g values divides wt(D). At each factor wt(D) ≤ Σ_C |C| min_{l∈C} xₗ, since each of those labels occurs at least once per occupied class fiber.

The number of nonzero lines along A is at least the product of the other three d values. Contract A by any linear functional that leaves D nonzero. Each nonzero entry on the other boards requires a nonzero A-line. Conversely a basis of coordinate functionals on K meets every nonzero line. The sum of xₗ over such a basis is therefore an upper bound on the number of lines. The checker chooses a minimum-weight basis by ordering labels by xₗ and adding independent columns.

Write Sₐ for the set of raw term positions using a singleton on board A. For A let cₛ and cᵦ be the total singleton and balanced capacities among its usable code labels. Every other Sᵦ lies inside those usable A-labels. Consequently |Sₐ∩Sᵦ| lies between max(0,|Sₐ|−cᵦ(B),|Sᵦ|−cᵦ(A)) and min(|Sₐ|,|Sᵦ|,cₛ(A),cₛ(B)). If cₛ(A)=0, then Sₐ is disjoint from all other singleton sets. On a fixed board the sizes of all such disjoint other sets therefore sum to at most its usable balanced capacity. Adding the largest remaining other singleton set gives a lower bound on the total usable capacity required there.

## Exhaustion and attribution

Margins.cpp enumerates one-board degrees with every normalized cut of size at least 70. It uses the project's 15 ordinary cuts and their parity inversion. For total n, singleton count s and block degrees bₑ, the inverse formula is 4xₗ = s·1ₗ₍singleton₎ − 2n + Σ_{e containing l} bₑ. The excesses bₑ−70 have parity equal to a cut of the complete graph on the six matching coordinates or its complement. Write each excess as pₑ+2rₑ+4zₑ with pₑ,rₑ binary and zₑ≥0. The checker enumerates all residues and distributions having the required sum 6n−15·70−s, and removes symmetry duplicates. This reproduces 151,759 degree orbits. [Cut geometry and parity inversion](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

The five-singleton-label condition and nonzero K leave 1,787 possible margins when two or more boards are mixed. The project's existing signed-optimum overlap test gives 110 survivors. In this test two restrictions of size 70 or 71 must reduce to optima with a permitted signed overlap. A size-71 split can disrupt at most two compulsory matches. The archived histogram is included as signed-overlap.txt. Its original replay enumerates all 4,478,976,000 labeled optima. All later code distances and five-board conclusions are rebuilt locally. [Signed-overlap source and verification](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md)

| Mixed boards | Surviving multisets of numerical signatures | Mixed degree orbits appearing | Balanced degree orbits appearing |
|---:|---:|---:|---:|
| 2 | 15,693 | 89 | 12 |
| 3 | 3,837 | 65 | 2 |
| 4 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 |

A signature stores singleton count, the two code distances, the two usable capacities, line capacity, class divisor, and site capacity. Different degree orbits can have the same signature. The checker tests all five-axis multisets of signatures. The surviving counts do not assert existence of any formula.

## Excluding the three-mixed-board cases

In every surviving three-mixed signature, both balanced boards A and C have sorted degrees either (18,…,18,20) or (18,…,18,19,19). Thus every ordinary four-label block on A and C selects between 72 and 74 raw terms. Each row and column of their pair table totals between 18 and 20.

On the four-board slice defined by one such block, every label of the other balanced board occurs at least 5 and at most 11 times. Indeed, let n be the size of the slice and x the number of occurrences of one label. Each of six blocks through that label and nine blocks missing it selects at least 28 terms. Each other label occurs twice in the first six blocks and four times in the last nine blocks. This gives 4x+2n≥168 and 4(n−x)≥252. Use 72≤n≤74. In particular, a four-label block disjoint from a given set of row labels still supplies at least five terms in every column.

Each cell of the A,C pair table contains at most seven terms. For a fixed C-label of degree y≥18, let z be its count at a specified A-label. Sum the six A-block counts through that label. The result is 4z+2y≤6·11. The same statement holds after interchanging A and C.

For each of the 3,837 signatures the checker chooses one of the mixed boards B. Let d₁,d₂ be the short-code distances of the other two mixed boards, with true kernel distances t₁,t₂. Let h count the singleton occurrences on B. Each occupied A,C cell of its defect D requires at least d₁d₂ distinct tail sites. A cell holds at most seven terms. The first rejection is d₁d₂>7.

In the remaining signatures the chosen board satisfies d₁d₂≥4, min(t₁d₂,d₁t₂)>7 and h<5d₁d₂. Thus at most four A,C cells are occupied. If their evaluated two-board signing products were linearly independent, every occupied cell would give a nonzero two-board code tensor that evaluates to zero on the other two mixed boards. The kernel distance argument above would require more than seven terms in that cell. Hence the occupied A,C products are linearly dependent.

Any three distinct projective balanced signings on one board are independent. A dependence among at most four distinct two-board products must therefore be a single row or a single column on precisely four active labels. To prove this, take a minimal dependent support. If one coordinate uses two or three distinct labels, group by those independent labels. Each group then gives a dependence among at most three different labels of the other board, which is impossible. If it uses four distinct labels, they must form a circuit, with a one-dimensional relation and no zero coefficients. Contraction with every functional on the second coordinate forces all four second-coordinate vectors to be proportional. The remaining case has a single label on the first board and is already one row.

There are 15 four-label circuits in the ten balanced labels. Each has three disjoint ordinary blocks. The checker verifies these facts directly from the six matching signs. The four occupied cells require at least 4·4=16 terms in their common row or column. A block disjoint from those four labels requires five further terms there. This exceeds the row or column total of at most 20. Consequently all 3,837 cases fail.

## The case of exactly two mixed boards

Suppose the marked mixed board is B, the other mixed board is D and E is any one of the three balanced boards. Call the other two balanced boards A and C. Each of the twelve possible balanced degree profiles has maximum multiplicity 20. The signed incidence vector of any four-label circuit on such a board has at least 66 raw occurrences in its support. The checker verifies this last count for all fifteen circuits and twelve profiles.

For an A-label of degree xᵢ and a C-label of degree yⱼ, write m for their joint count. Each A-block f of size L gives on C a degree of at most L−63 for that label, by summing the nine C-blocks that avoid it. Sum this bound over the six f through i. Then 4m+2yⱼ ≤ (4xᵢ+2·182)−6·63 = 4xᵢ−14. Interchange A and C to obtain 4m ≤ min(4xᵢ−2yⱼ,4yⱼ−2xᵢ)−14 ≤ 26. Every pair cell has at most six terms.

Fix four circuit labels S on A and a single C-label j. The three ordinary A-blocks disjoint from S cover each label outside S twice. For one such block of raw size L, the six C-blocks through j give 4m(f,j)+2L≥168. Summing these inequalities gives 2m(outside S,j)≥126−(182−x(S)) = x(S)−56. Since x(S)≥66, at least five entries of column j lie outside S. Thus column j cannot have four cells on S with at least four terms in each. Its total would be at least 21. The same holds with rows and columns interchanged.

A dependent set of at most five distinct A,C products must contain a four-label circuit in one row or one column. The four-point argument above covers dependent sets of size four. Consider a minimal five-point dependence. If a coordinate uses two or three labels, independence splits the relation into smaller ones. If it uses four distinct labels, its four vectors either are independent or have a single circuit relation. In the latter case the three groups of size one all have proportional second factors. The remaining two second factors would have to combine to a multiple of that same factor. Three distinct one-board labels are independent, so this is impossible for a minimal five-point dependence with distinct pairs. If the first coordinate uses five distinct labels, the checker verifies from the dictionary that its kernel is either zero or generated by a vector supported on just four labels. It consequently cannot support a relation with all five distinct first labels active. If only one first label is used, the same five-label check applies on the second board.

Let r=dᴅ dᴇ and T=min(tᴅ dᴇ,dᴅ tᴇ). Every occupied A,C cell of the defect D for B needs at least r terms. If r>6 we have a contradiction. If r≥4, T>6, and B has fewer than 6r singleton occurrences, at most five A,C cells can be occupied. If their evaluated products were independent, the kernel bound would give at least T>6 terms in each occupied cell. Otherwise their products include four circuit cells in one line, each with ≥4 terms. The disjoint-block inequality just proved excludes this case.

The checker applies those two tests when at least one balanced board has a degree profile other than the two specified in the statement. If both tests fail, each mixed board has just one usable label for singleton terms on the opposite board, and that usable label is balanced. For a normalized restriction hitting the usable label, the whole singleton degree profile of the other board survives. The degree enumerator generates all four-board profiles at lengths 70 through 74. It rejects a pair if any such restriction has an impossible six-entry singleton degree profile.

Only one exceptional pair requires another argument. On both boards all six singleton labels have degree three, the single usable balanced label has degree 20, and each other balanced label has degree 16. Let a,b be these two usable labels. Every singleton of B lies at a on D, and every singleton of D lies at b on B. Each of the six ordinary D-blocks through a selects 74 terms and contains exactly two D-singleton labels. All 18 B-singleton terms survive those restrictions. At length 74, the only possible B-profile with all six singleton labels of degree three has balanced degrees 5 or 6. The two D-singleton labels already supply six copies of b. No additional D-balanced term in the restriction can therefore use b. The six blocks cover every D-balanced label, so b can receive only the 18 D-singleton terms in the full formula. This contradicts degree 20.

The original 15,693 two-mixed signature multisets split into 9,052 with only the two specified balanced margins and 6,641 tested for a different balanced margin. The checker rejects every choice of a different balanced margin. The 9,052 count measures the limits of these tests.

## Replay

Python 3, NumPy and a C++20 compiler are required. On Windows the checker uses WSL to compile and run the degree enumerator.

~~~sh
python verify.py --work work
~~~

The final line gives the two possible balanced degree profiles.


