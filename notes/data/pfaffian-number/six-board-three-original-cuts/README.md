# Two six-board optima exhaust the three-original-cut case over F₃

Fix the two previously published five-board 184-term optima, called orbit 0 and orbit 12. A six-board formula of minimum length 460 with three cuts from those original orbits on one marked board is equivalent to one of the two published 460-term witnesses. The three cuts must all be from orbit 12 and their edges must form a triangle. Each board of a 460-term formula therefore has at least twelve cuts outside both original five-board orbits. Both six-board witnesses attain this bound on every board. These claims allow every signed determinant word over the field of three elements.

Physical symmetry permits permutations of the boards and independent permutations of the six matching coordinates on each board. The six-board minimum, the original five-board words, and the maximum signed overlaps of distinct original words are prior results. [Exact six-board formulas and lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Five-board starting words](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Sharp signed overlaps](https://github.com/ebyrwa/pequalnp-proofs/blob/fd9a2b69a1087916ce55eb6445ae5f6f58801c76/notes/data/pfaffian-number/five-board-184-sharp-signed-overlaps/README.md)

## What the cuts force

In a 460-term optimum every board consists entirely of balanced labels. Each of its fifteen ordinary cuts has exactly 184 terms. If n copies of one label occur on the marked board, the sum of the six cuts containing that label is 6n+2(460−n)=6·184. Thus n=46. The projection onto the other five boards has 460 distinct sites. Indeed, any two different balanced labels occur together in two cuts. Repeated projected sites would give repeated terms in a minimum 184-term child, which can be shortened. The same applies to two copies of one label.

Two cuts indexed by disjoint physical edges have exactly 92 opposite common sites. The original signed overlap maxima are 88, 84 and 76 for orbit pairs (0,0), (0,12) and (12,12). Consequently any three original cuts have pairwise intersecting physical edges. Such edges form a three-edge star or a triangle.

Two cuts whose edges share one physical matching position have exactly 46 common sites with equal signs. The only labels retained by both cuts put all three physical matching positions in the same triple of the balanced partition. For a star of three edges the two 46-site subsets seen within one child must be disjoint. For a triangle the two subsets must coincide. In both cases the other two complete words must have exactly 46 common sites with equal signs as well. These are necessary tests on the full, signed children.

## Finite signed search

Fix a source word. The replay lists every signed word in each original orbit with precisely 46 common sites and equal signs on every common site. The result counts full words and distinct overlap subsets separately.

| Fixed word | Other orbit | Distinct full words | Distinct 46-subsets |
|---|---:|---:|---:|
| 0 | 0 | 420 | 420 |
| 0 | 12 | 108 | 108 |
| 12 | 0 | 1,080 | 1,080 |
| 12 | 12 | 272 | 226 |

Every triple projection of either starting word is simple. After mapping three boards, each common projected triple specifies at most one possible full match. Mapping either remaining board can only remove matches. The native search drops a prefix with fewer than 46 matches and tests all remaining permutations of the five boards and all six matching-coordinate permutations on each board through symmetry representatives. The pair-table shortcut applies only when detecting full 184-site self-maps. It is absent from the 46-site comparison.

Concretely, the replay constructs signed self-map subgroups of sizes 72 and 720. Independent source and target self-maps reduce the relative board orders to double-coset representatives. For each order, self-maps fixing all board indices reduce the first local matching permutation to its double-coset representatives. Every retained map is inverted to place its full target word in the fixed source coordinates. Applying the complete constructed source subgroup restores all signed neighbors. No assumption that the subgroups are the entire stabilizers is needed for this reduction.

There are no compatible stars. With orbit 12 fixed there are 46 unordered compatible triangles, all within orbit 12. Each of their shared 46-site subsets determines its two other full neighbors uniquely. The fixed source's signed symmetry subgroup partitions these 46 triangles into two classes, of sizes 1 and 45.

## Why the completion is unique

Three cuts of a physical triangle cover every balanced signing on the marked board. They cover the 46 common sites three times and each of the 414 exclusive sites once. The locations and signs of all three five-board words therefore fix the entire projected support and the sign at each site.

Orient the new board so that the active pair has positive sign at every exclusive site. The three marked coordinates then have two plus signs and one negative sign. The other three coordinates must have one plus sign and two negative signs. A common site has (+++---), with the known common coefficient. There are precisely three choices per exclusive site, according to the location of the remaining plus sign.

Write K for the signed sum of the 46 common five-board columns and u for the all-one target on five boards. All exclusive signed columns together sum to zero in F₃, since their sum is three copies of the target. The signed columns assigned to each of the three remaining colors must sum to (u+K)/2. The companion checker reconstructs the two marked triangles from the 460-term witnesses and verifies the membership of their three children. In each case the 414 exclusive columns have rank 410. Exactly three of the 81 solutions to the color equation are zero-one vectors. Each contains 138 sites, and they form a partition. Thus each marked triangle yields exactly one completion up to a physical permutation of the colors. The two completed words are inequivalent by their integer matching-coefficient histograms.

## Replay

Use Python 3.10 or later, NumPy and a C++17 compiler. Windows replay uses WSL.

~~~sh
python -B verify.py --work work
~~~
