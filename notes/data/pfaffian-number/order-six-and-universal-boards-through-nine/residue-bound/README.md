# Ternary lower bounds of 1,152, 2,881 and 7,204 on seven, eight and nine boards

Write hₘ for the minimum number of signed determinant products representing the product of the permanents of m independent K₃,₃ boards over F₃. For m≥1 and u≥0, the assumption hₘ≥16u+r gives the following lower bounds on hₘ₊₂.

| r | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lower bound minus 100u | 28 | 37 | 42 | 50 | 52 | 62 | 68 | 75 | 79 | 88 |

For r=8 the same hypothesis gives **hₘ₊₃≥250u+131** and **hₘ₊₄≥625u+329**. Taking m=5 and u=11 gives h₇≥1,152, h₈≥2,881 and h₉≥7,204. The argument over F₃ applies to every characteristic-three field. Apply an F₃-linear functional to the finite span of the coefficients, taking the target scalar to one. [Five-board minimum of 184](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Earlier three-step bound at residue six](https://github.com/ebyrwa/pequalnp-proofs/blob/45fbdb61aa8f15ba0a5e73e92b03936a20a4dfdc/notes/data/pfaffian-number/ternary-three-step-growth/README.md)

## Projected counts on two boards

Let T(q)=10⌊q/4⌋+(0,4,6,9) indexed by q modulo four. This is the published ordinary one-board lower bound. Let Q=16u+r and p=T(r). The first projected demand is q₁=40u+p. The smallest candidate cost on the next board is 100u+T(p). Write 100u+k for any candidate cost under test.

An ordinary cut is indexed by an edge of the complete graph on the six matching coordinates. Its covector has two negative entries, at the ends of the edge. It selects four of the ten balanced projective signing labels and two of the six singleton labels. Each balanced label lies in six cuts and shares exactly two cuts with every other label. Thus if an axis has total n and a balanced label has degree d, the six cut sizes through it sum to 4d+2n. The sum of all fifteen cut sizes is 6n minus the singleton count. In a projected list with ordinary cut floor Q the degree of any balanced label consequently lies between ⌈(6Q−2n)/4⌉ and n−⌈9Q/4⌉. These are counts of occurrences before identical terms are combined. [Ordinary one-board bound and inverse incidence](https://github.com/ebyrwa/pequalnp-proofs/blob/6877c38a2ab5327896f8b7d62196945ac39b1d5f/notes/data/pfaffian-number/ternary-seven1142-two-step/README.md)

It suffices to inspect the first possible minimum in sequence. Choose a minimum formula with the smallest total number of singleton occurrences. Each of its mixed axes must contain at least five distinct singleton labels, by the singleton replacement identity. The computation applies this condition only to whole axes of the chosen formula. [Normalization proof](https://github.com/ebyrwa/pequalnp-proofs/blob/fd917144d6c578cb79acd6e77e531e9394922571/notes/data/pfaffian-number/two-step-equality-all-balanced-profiles/README.md)

For a pair of its axes, let Mᵢⱼ count the terms at a given pair of labels. Subtract u−8 from each balanced-by-balanced cell. Each balanced axial degree decreases by 10(u−8), each ordinary cut length by 40(u−8), each balanced degree within a cut by 4(u−8), and each two-cut size by 16(u−8). Thus all the stated equalities and inequalities translate to the single reference u=8.

Here is the nonnegativity check needed for this subtraction. Put e=6k−15p. The excesses of the fifteen cut sizes over q₁ are nonnegative and have total at most e. In a balanced column of degree d≤10u+k−⌈9p/4⌉, sum the projected balanced degree bounds over the six cuts through balanced row i. If their lengths are nₐ, this gives

    4Mᵢⱼ+2d ≥ Σₐ (6Q−2nₐ)/4 ≥ 9Q−3q₁−e/2.

The resulting bound is Mᵢⱼ≥u+⌈(18r−6p−e−4(k−⌈9p/4⌉))/8⌉. The verifier checks that the ceiling is at least −8 for every case it uses. Cells involving a singleton keep their original values.

## Finite enumeration

The program axes.cpp enumerates all nonnegative integer degree vectors with the fifteen ordinary cut floors, up to permutations of the six matching coordinates. To see why its loops are exhaustive, write each cut length as q₁ plus its nonnegative excess. Modulo two, the cut indicator on any balanced label records equality of its signs at the two edge endpoints. On a singleton label the indicator records incidence with its distinguished endpoint. Therefore the parity pattern of the fifteen excesses is a graph cut or its complement. The program enumerates its four possible vertex partition sizes (0 through 3), its complement choice, all bits at the next power of two and every remaining multiple of four. For a specified singleton total s, the inverse numerator for any label is the sum of incident cut lengths minus twice the total, plus s if the label is singleton. Division by four recovers the degree. The program checks integrality and positivity or zero.

For each pair of retained margins, fibers.cpp enumerates individual balanced columns and rows by the same inverse formula. Their cut sums obey the bounds for a child of length nₐ. Singleton rows use every distribution under the opposite margin. feasible.cpp matches row and column domains entry by entry and checks all two-cut floors. The extra check in children.py generates every raw margin for tight projected cuts by the same enumeration with floor Q, including vectors with fewer than five distinct singleton labels. Every such vector is relabeled by all 720 coordinate permutations. Its coordinates must agree with the column sums on its cut. At a pair of tight cuts, both orders must give the same total. joint.cpp eliminates incompatible options and exhausts any remaining branches.

For r=4,6,8,9,12, no pair of margins even has all its balanced rows and columns available at k=T(p) or T(p)+1. For r=5 and 13, the only surviving pair at k=T(p) has no table. The tight-cut check excludes k=T(p) for r=7,10,11, and k=T(p)+1 for r=10,13. For r=12, k=T(p)+2 permits only a pair with two different axial types, the same unordered pair for every choice of boards. Three boards cannot all form that pair. This gives the displayed two-step bounds.

## The equality table at residue eight

For r=8 and k=52, exactly one pair of normalized margins survives. Both axes are pure, with four light balanced labels of degree 10u+4 and six heavy labels of degree 10u+6. On any two canonically ordered axes, the reference table is unique. After translation it has entries

    Mᵢⱼ = u + 1{the two labels are both light or both heavy}.

The fifteen possible light sets correspond bijectively to the perfect matchings of the six matching coordinates. A light label divides the coordinates into two triples and separates the ends of every edge in its perfect matching. A cut at an edge in the matching selects four heavy labels. Every other edge selects two heavy and two light labels. The verifier enumerates all fifteen matchings and all six partitions of the fifteen edges into five perfect matchings.

## Three axes rule out one-step equality

Suppose a formula on m+3 boards had the one-step cost 250u+130. The target on any ordinary cut requires at least 100u+52. The sum of the fifteen cut sizes is at most 6(250u+130), exactly fifteen times this minimum. Hence every axis is pure, every balanced degree is d=25u+13, and every ordinary cut is an optimal child. Each child is already pure, so the preceding equality table applies to every pair of its remaining axes.

Fix three parent axes i, j and k. Between the fifteen edges of i and those of j, join e to f when f belongs to the child e's perfect matching on j. The double projection then has 40u+24 terms. Otherwise its size is 40u+20. Since the double projection is independent of the order, this relation is symmetric and has degree three on both sides. At a joined pair, projecting the child pair table selects four heavy labels on j. On k it leaves degree 4u at each light label and 4u+4 at each heavy label. Reversing the cuts must give the same light set, hence the same perfect matching on k.

It follows that one perfect matching on k is constant on each connected component of the bipartite graph. These matchings cover all fifteen edges on k, by the same symmetric degree-three relation between i and k. There are at least five components. Every component needs at least three vertices on each side, so there are exactly five. Each component is a complete bipartite graph with three vertices on each side. Its three edges of i form a perfect matching because they are exactly the neighbors of any one of its j vertices. The same holds on j. Thus i, j and k each have a partition into five perfect matchings, with component colors synchronized across all three axes.

A balanced label separates both endpoints on exactly two of the five colors, and has exactly two monochromatic edges in each remaining color. Indeed, the union of any two colors forms an alternating six-cycle. Its two color classes give the unique unordered split into two triples that separates all six edges. This accounts for all ten balanced labels, identified with the ten two-element subsets of the five colors. The verifier also checks this identification directly for every partition.

For labels a and b on two axes sum their child degrees over the six cuts through a. A cut in color h gives degree 10u+6−2·1{h∈b}. Each color outside a occurs twice in this sum. The inverse incidence formula gives

    Mₐᵦ = (5u+1)/2 + |a∩b|.

For a triple of labels a,b,c use the pair table of each child of the first axis. At color h it gives u+1{(h∈b)=(h∈c)}. Summing over the six cuts through a yields 4Xₐᵦ𝒸+2Mᵦ𝒸, where X counts the triple cell. Consequently

    4Xₐᵦ𝒸 = u−3 + 2(|b∩c| + |a∩(b△c)|).

Choosing b=c gives u+1. Taking disjoint b,c and letting a meet their union in exactly one element gives u−1. The two integers differ by two, so they cannot both be divisible by four. This excludes the assumed cost. The next-board inequality now gives hₘ₊₄≥T(250u+131)=625u+329.

## Replay

Run `python3 -B verify.py` with Python 3.10 or later and a C++20 compiler on Linux. The code uses only the standard library. It generates all tables from the signing columns and checks the three-axis identity on every ordered triple of colors and all four residues of u.
