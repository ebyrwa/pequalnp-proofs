# Exact support of independent characteristic-three cuts

For any number of independent K₃,₃ boards, one finite minimum gives the least combined support of any number of independent joint cuts. It also gives the least support when all cuts vanish on the permanent. If at least one cut must detect the permanent, the ordinary minimum still applies. These results hold over every field of characteristic three.

Use the sixteen normalized determinant signing columns in six matching coordinates. Each column starts with +1 and has an odd number of −1 entries. The permanent target is u = (1,1,1,1,1,1). A cut is a multilinear form. Its support consists of the signing tuples where it gives a nonzero value. The combined support of a space is the union of the supports of its members. Its minimum at dimension r is called a *generalized Hamming weight*. The usual product-code weight hierarchy is classical. The calculation here identifies the local flag for the signing model and keeps track of the permanent evaluation during compression. [Product-code weight hierarchies](https://www.sciencedirect.com/science/article/pii/S0166218X02004493) · [Project cut model](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md)

## The formula

Let Δ = (6,4,2,2,1,1). A diagram is a subset L of {1,…,6}ⁿ that contains every element coordinatewise below each of its elements. Give cell (i₁,…,iₙ) weight Δᵢ₁⋯Δᵢₙ. Minimize the sum of the cell weights under the applicable condition.

| Condition on the space of cuts | Condition on the diagram |
| --- | --- |
| Any r-dimensional space | size(L) ≥ r |
| At least one cut detects the target, r ≥ 1 | size(L) ≥ r |
| Every cut vanishes on the target | size(L) − 1{(2,…,2) belongs to L} ≥ r |

Both kinds of minima have explicit witnesses over F₃. On one board the six ordinary weights are 6, 10, 12, 14, 15 and 16. Removing 10 gives the five weights of the target-zero subcode. On two boards the 36 ordinary weights are

    36 60 72 84 90 96 120 132 144 150 156 160
    172 178 180 186 190 192 204 210 216 220 222 224
    225 231 235 237 239 240 246 250 252 254 255 256.

Removing **160** gives all 35 two-board target-zero weights. On three boards removing **2520**, the 67th entry, gives all 215 target-zero weights from the 216 ordinary weights. The file `verified.txt` contains both complete three-board tables.

## Two local flags

Write C for the dimension-six code of evaluations of linear forms on the sixteen columns, and G for its target-zero hyperplane. For each subset S of the labels, the dimension of the space of forms that vanish on S is six minus the rank of its columns. Requiring the form to vanish on u adds u to those columns. The verifier checks the 65,536 subsets by exact row reduction. It finds

    d(C) = (6,10,12,14,15,16),     d(G) = (6,12,14,15,16).

The local supports have nested witnesses. Number the columns in the order used by the verifier, starting at zero. Let q = (1,1,1,1,1,1), p = (−1,−1,1,1,1,1). The zero sets with the following descriptions have respective ranks 0 through 6 and form a nested chain:

    empty; {9}; {9,10}; {9,10,13,14}; common zeros of p,q;
    all zeros of q; all columns.

Their sizes are 0,1,2,4,6,10,16. One can replace the zeros of q with the zeros of p. Taking annihilators gives a minimum-support flag of local cut spaces in reverse order. With the first choice, take c₁=q and c₂=p. Choose later basis elements c₃,…,c₆ to vanish on u by subtracting multiples of p. Thus only c₂ detects. With the second choice, a minimum-support flag starts with p, which detects.

For either flag, order the sixteen labels so that the support of its j-dimensional space is the prefix of length dⱼ. Then cⱼ vanishes beyond dⱼ and is nonzero at position dⱼ. These six positions form an information set: their evaluations determine all six coefficients by a triangular system.

## Compression that preserves the target condition

Write f(a) for the largest dimension of a local subcode supported on at most a labels. It is the largest j with dⱼ ≤ a, taking d₀ = 0. For a subcode of G the corresponding number is f(a) − 1{f(a) ≥ 2}, directly from the two local tables.

Take any support S on n boards and an r-dimensional space W supported there. To compress along one board, fix a tuple y of physical labels on the other boards. Let its fiber in S have aᵧ labels. Let Uᵧ be the local code shortened to that fiber, meaning the space of local forms that vanish off that fiber. Replace the fiber by the first aᵧ labels in the ordering for the flag starting with q. We prove that the new support can still carry at least r independent cuts, including the condition that every cut vanishes on the target when this is required.

Choose six linear coefficient functionals ℓ₁,…,ℓ₆ on C. Fix ℓ₂ to be evaluation at u, divided by p(u). Choose the others so that the first f(aᵧ) functionals, restricted to Uᵧ, are injective together for every y. Such choices exist over an infinite extension field. Indeed, if Uᵧ is contained in G, at most one row is fixed to zero there and its dimension is at most f(aᵧ) − 1{f(aᵧ) ≥ 2}. If Uᵧ detects and the second row is used, that row contributes one independent functional. If it is omitted, all available rows are free. In each case a minor of the needed rank can be nonzero. The corresponding finitely many nonzero polynomials and a full-basis determinant are simultaneously nonzero somewhere over an infinite field. Extending the ground field preserves ranks of the shortening equations, including evaluation at the target. It suffices to prove the lower bounds after this extension.

Filter W by requiring its first j−1 coefficient functions to vanish identically. Let Vⱼ be the image of the jth coefficient function on that filtered space. Each Vⱼ is a space of cuts on the other boards. The kernel of this projection is the next filtered space, so Σ dim Vⱼ = r. Every b in Vⱼ vanishes on each y with f(aᵧ) < j: the preceding functionals are already injective on Uᵧ.

Now take the direct sum of cⱼ ⊗ Vⱼ over j. At any y where b∈Vⱼ is nonzero, one has dⱼ ≤ aᵧ, so the summand is supported in the compressed fiber. When W vanishes on the joint target, each b∈V₂ vanishes on the remaining target, because ℓ₂ is local evaluation at u up to scale. Every other cⱼ already vanishes at u. The new direct sum therefore also vanishes on the joint target.

Apply this compression once along each board. Prefix compression along a later board preserves downward closure in every earlier board: nested fibers have nested prefixes because their sizes are ordered. The final support S is downward closed in the physical grid {1,…,16}ⁿ and has the original size.

## Read the dimensions from the compressed support

Use the indicator diagram L of tuples (i₁,…,iₙ) whose pivot point (dᵢ₁,…,dᵢₙ) lies in the compressed physical support S. The full pivot grid is an information set for the tensor code. Hence the space supported on S has dimension at most |L|. It contains the independent basis products cᵢ₁ ⊗ ⋯ ⊗ cᵢₙ for all cells of L, since each product is supported on the prefix box ending at its pivot point. These products therefore form a basis for the whole shortened space. Only c₂ ⊗ ⋯ ⊗ c₂ detects the target. This proves the dimension correction in the table.

The union of the prefix boxes for cells of L contains exactly Σ_{i∈L} ∏ⱼ Δᵢⱼ physical positions. To see this, divide each local prefix into its six successive blocks of lengths Δⱼ. Downward closure partitions the union into the corresponding disjoint block products. This union is contained in S. Conversely the same boxes for any prescribed diagram support the indicated cut space, over F₃ itself. For the detecting case use the other local flag, starting with p. Every nonempty diagram includes (1,…,1), so its shortened space includes the detecting product p⊗⋯⊗p. A smaller r-dimensional subspace can retain that product whenever r≥1.

## Stable ranges when a new board is added

For all n≥1 the first six ordinary weights are the one-board weights times 6ⁿ⁻¹. For all n≥2 the first 36 are the two-board weights times 6ⁿ⁻². For all n≥3 the first 43 are the three-board weights times 6ⁿ⁻³. The same formulas hold for spaces that contain a detecting cut. A target-zero minimum also shares each applicable formula after at least one extra board, by adjoining the target-zero six-hit factor q.

Here is a short bound which verifies the induction without enumerating higher-dimensional diagrams. Give each first-board label i its slice dimension sᵢ for a space W. Its combined support is at least Σᵢ e_{sᵢ}, where eⱼ are the true tail weights. Put Iⱼ = {i : sᵢ ≥ j} and let kⱼ be the dimension of the local code shortened to Iⱼ. An information set chosen greedily in order of increasing sᵢ contains exactly kⱼ members of Iⱼ. Indeed it first selects a maximal independent set of evaluations outside Iⱼ. On that information set the slices determine W, which gives Σ kⱼ ≥ dim W. Also |Iⱼ| ≥ d_{kⱼ}. Consequently the support is at least

    min Σⱼ (eⱼ − eⱼ₋₁) d_{kⱼ},

over decreasing kⱼ between 0 and 6 summing to dim W. An excess in the sum can be removed one cell at a time because the weights increase. For a fixed dim W = r one only needs e₁,…,eᵣ. The verifier computes this minimum using the one-, two- and three-board tables through the three stated ranks. In each range it gives six times the previous table. A six-hit product factor attains that bound, so induction applies.

## Replay

Run `python verify.py` with Python 3.10 or later. It uses the standard library. The program checks the local ranks, both flags, all 924 two-dimensional diagrams and the three-board tables. The three-board calculation uses six nested two-dimensional diagrams. A dynamic program minimizes the cost for each last diagram and covered dimension. It subtracts one from the second slice's dimension if that slice contains (2,2), as required for the target-zero table.
