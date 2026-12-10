# Binary parity forces at least 2,882 terms on eight boards

Let hₘ be the least number of signed determinant products for m independent K₃,₃ boards over F₃. Suppose m≥1, u≥0 and hₘ≥16u+8. Then

| Parameter | Lower bound for hₘ₊₃ | Lower bound for hₘ₊₄ |
|---|---:|---:|
| u odd | 250u+132 | 625u+331 |
| u even | 250u+133 | 625u+334 |

Taking u=11 and h₅=184 gives **h₈≥2,882 and h₉≥7,206**. Each inequality also holds over every characteristic-three field. The binary arithmetic below applies to counts of terms in an F₃ formula. [Five-board minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Two-step equality table and first three-step obstruction](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md)

## Every raw list at the two-step bound is pure

Use the fifteen ordinary cuts indexed by edges on the six matching positions. Each selects four balanced and two singleton labels. Write Q=16u+8, q=40u+20, K=100u+52, and d=25u+13. The preceding result gives hₘ₊₁≥q, hₘ₊₂≥K and hₘ₊₃≥250u+131. At raw length q on m+1 boards every axis is pure. In fact 6q=15Q, and each singleton reduces by one the sum of the fifteen cut sizes on its axis.

Here is why the two-step equality table applies directly to *raw* length-K lists, including children in a larger formula. At this minimum, replacing all singleton occurrences on an axis with at most four distinct singleton labels preserves its length. Any cost reduction would contradict minimality. The operation leaves all labels on other axes in place. Normalize each axis where possible. The published pair test applies whenever each remaining mixed axis has at least five different singleton labels. It shows that all axes of such a representative are pure. Consequently every mixed axis of the raw list can be normalized independently.

Hold an arbitrary axis A unchanged and normalize a different axis B. The B margin is the one it has in an entirely normalized representative. Its ten labels consist of four light labels of degree 10u+4 and six heavy labels of degree 10u+6. Twelve cuts have size q and three have size q+4. Each balanced label lies on six cuts, so the twelve tight cuts cover every term. Every such child is pure on A by the first paragraph. Hence the original list was pure on A, and A was arbitrary. On any two axes of the raw list the entry at labels b,c is u+1 when both belong to the same degree class, and u otherwise.

## One extra term forces a binary grid

At total 250u+131, a balanced degree is at least ⌈(6K−2(250u+131))/4⌉=d. The ten balanced labels account for all but one term. A lone singleton cannot occur on an axis since its coordinate sum would survive while the target and all balanced terms vanish. Thus every axis has nine labels of degree d and one distinguished label of degree d+1. An ordinary cut is tight, of size K, exactly when it misses that distinguished label.

Fix an axis A. Its distinguished label divides the six matching positions into two triples. The nine edges across the division form a 3×3 grid of tight cuts. The other nine balanced labels are indexed by swapping one position in each triple. The incidence matrix R of cuts against these labels is the adjacency matrix of the 3×3 rook graph. An entry is one when the grid sites share exactly one coordinate. R is symmetric and has row and column sums four. The distinguished label is absent from the grid.

For a companion board B and one of its labels b, let xᵦ be the binary vector on the nine grid cuts that records when b is light in the corresponding child. Choose a reference label b₀. For each companion board put Dᴮ=span₂{xᵦ+xᵦ₀}. Put C=im₂(R).

For two distinct companions B and D, fix their labels b,c. The integer vector of pair counts across the nine children is

    zᵦ𝒸 = u + 1{xᵦ=x𝒸},

with equality of bits taken componentwise. It is R times the vector of the nine triple-cell counts at the ordinary labels of A. Over F₂ it becomes (u+1)1+xᵦ+x𝒸. Subtracting two choices of b shows that Dᴮ lies in C. Also every zᵦ𝒸 has coordinate sum divisible by four. Take the alternating difference for b,b′ and c,c′, and use 1{x=y}=1−x−y+2xy on bits. Dividing by two shows that Dᴮ and Dᴰ are orthogonal under the binary dot product.

The code C is the direct sum of the two-dimensional even-parity row patterns and the two-dimensional even-parity column patterns. Indeed, each column of R is the sum modulo two of a row indicator and a column indicator, and adding the all-ones pattern to both indicators gives two even patterns on three positions. These columns span both summands by taking differences within a fixed row or column. The binary dot product restricts nondegenerately to each summand, and the summands are orthogonal. Thus C has dimension four and contains only even-weight vectors.

Because there are at least three companion boards, adding the three pair-count parity conditions for one label from each shows that (u+1)1 belongs to C. The all-ones vector on nine sites has odd weight. This excludes even u at once.

## For odd u each companion needs at least three dimensions

Suppose dim Dᴮ≤2. At every grid site the differences xᵦ+xᵦ₀ across all ten labels cannot all vanish because exactly four labels are light. In the direct sum description of C, evaluation at a site is a vector (pᵢ,qⱼ) of its dual space, where the three pᵢ and three qⱼ run over the nonzero elements of their respective binary planes. The annihilator of Dᴮ has dimension at least two and contains none of these nine vectors. It must equal one of the two coordinate planes. Indeed, any subspace avoiding the nine sites has each nonzero vector in one plane or the other. If it contained vectors in both planes their sum would meet the grid. Thus the complete difference pattern depends only on the row or only on the column. At a site the differences determine the light set itself because it has size four and its complement has size six.

Let Wᵦ be the number of tight A cuts on which b is light. Since the same light set repeats in each row or each column, Wᵦ is a multiple of three. The total number of occurrences of b on the grid cuts is 9(10u+6)−2Wᵦ. Each nondistinguished A label is selected four times. Thus the total is divisible by four, and Wᵦ is even for odd u. It is either zero or six.

The joint entry of b with the distinguished label on A is its degree on B minus one quarter of that grid total. Write δᵦ=1 if b is the distinguished label on B, and zero otherwise. The entry is

    (5u−1)/2 + δᵦ + 3·1{Wᵦ=6}.

Every tight cut on B selects four nondistinguished labels. Summing the expression over them yields either 10u+4 or 10u+6, since it is a balanced degree in a tight child. The sum has the form 10u−2+3k, so exactly k=2 selected labels have Wᵦ=6. On the grid of B this would give a binary vector y with Ry=2·1 over the integers. The unique rational solution is y=1/2 on each site. Indeed, the kernel of R is zero over the rationals. Summing Rx=0 globally gives total zero, summing by rows and columns then gives all row and column sums zero, and the individual equations give 2xᵢⱼ=0. This rules out dim Dᴮ≤2.

Two companion spaces of dimension at least three cannot be orthogonal inside the nondegenerate four-dimensional code C. This excludes 250u+131 for odd u too.

## Two extra terms when u is even

At total 250u+132 normalize the parent axes. For an arbitrary marked axis A, let T be its set of tight cuts, and let Cᴬ be the binary span of the restricted incidence columns for its occupied signing labels. The argument with three companion boards works for this Cᴬ as well. Choose any balanced label on each companion. The raw purity result gives the same equality-bit formula on all tight cuts. It follows that the all-ones vector on T must belong to Cᴬ if u is even.

Exactly 18 ordinary margin orbits occur before normalization. The bundled verifier regenerates them from the inverse cut equations. To use the same computation for arbitrary u, subtract 25(u−3) from each balanced degree. The total changes by 250(u−3) and all ordinary cut lengths by 100(u−3). The original balanced degrees are at least 25u+12, so every balanced label stays positive at the reference u=3. The singleton counts and tight set are preserved.

There are five pure normalized orbits. For each, the all-ones vector on its tight cuts lies outside Cᴬ. The other three normalized orbits are mixed. For each of these the tight cuts cover every occupied label. A mixed A would therefore expose every term on another board inside a length-K raw list, forcing every other board to be pure. Those pure boards have already been excluded. The list of orbits and these two membership tests complete the proof. Applying the ordinary one-step inequality gives the displayed four-step bounds.

## Replay

Run `python3 -B verify.py` with Python 3.10 or later and a C++20 compiler. The checker rebuilds the nine-cut grid, verifies its binary linear algebra, and enumerates the margin orbits for the even-parameter assertion. The previous linked proof supplies the two-step equality table.
