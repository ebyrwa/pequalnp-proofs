# Expanding a side board lowers the characteristic-three growth rate

Let h(n) be the fewest products of signed determinants needed for the permanent on n disjoint, independently weighted copies of K₃,₃ over F₃. Then

    lim h(n)^(1/n) ≤ (784324170/2330221)^(1/6) < 2.637443.

The earlier upper bound was about 2.6374563153. The construction below uses the published 184-term witness by ebyrwa. Pant and Singh introduced the independent-board problem. [184-term witness and previous rate](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Pant and Singh](https://arxiv.org/abs/2609.22928)

## Construction

Write u for the six-entry all-ones matching vector and B₀,…,B₉ for the ten balanced projective signing vectors. Fix the sign of each Bᵢ by requiring that its first entry is one. For each source axis a, group the 184 signed words by their label i on that axis. The remaining four signing factors give a tensor Tₐ(Bᵢ). The source checker proves that these assignments extend linearly on the balanced span, contain u in their domain, and send u to u^⊗4. Permuting the six matching coordinates fixes u and permutes the ten signing labels up to signs.

Apply T₀ to the marked board. Of its four outputs, reserve original source board 1 as the next marked board. Permute the matching coordinates on original source board 2, then apply T₁ to that board. Leave the four outputs of T₁ in the formula as finished boards. Permute the matching coordinates of the reserved board before the next iteration. The two permutations, in zero-based lexicographic order among the permutations of six positions, have indices 72 and 120, respectively. The result is a linear map that sends u to u^⊗7. Each use adds six boards.

For a marked label i, let Mᵢⱼ count the resulting signed words with next marked label j, including multiplicity. The verifier builds each row from the edge masks. Its row sums are 400, 328, 328, 328, 336, 336, 336, 328, 328, 328. Multiplicity gives an upper bound on the number of terms after equal words are combined.

The positive integer vector w in the verifier satisfies Mw ≤ qw coordinatewise, with q = 784324170/2330221. Hence M^k w ≤ q^k w. Since every entry of w is positive, M^k counts at most a constant times q^k terms per starting label. Begin with any balanced formula for u on the marked board. Such a formula exists because u lies in the balanced span. For each of the six possible board-count residues, add at most five copies of that formula before starting. This proves the claimed exponential upper bound. The limit exists by tensoring formulas and submultiplicativity.

## Replay

Run the command in this directory with Python 3. It uses the standard library.

    python verify.py

The program verifies the two input maps on all 1,296 matching coordinates of their outputs. It then verifies the matrix bound and the strict comparison with the previous rate using exact fractions. The edge masks and the rank check come from the [original certificate](https://github.com/ebyrwa/pequalnp-proofs/tree/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution).
