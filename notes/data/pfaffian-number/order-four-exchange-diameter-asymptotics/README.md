# The four-site exchange graph has diameter of order n²/log n

Fix the repeated matching triples on n independent K₃,₃ boards. Consider shortest signing supports for any admissible target of additive order four. Two supports are adjacent when a move replaces four sites. The greatest shortest-path distance between two supports is **Θ(n²/log n)** as n tends to infinity.

The earlier [exchange theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/7651f2399128844e6b985d8788f6efa411161d87/notes/data/pfaffian-number/order-four-four-site-exchange-connectivity/README.md) gave connectivity and diameter at most n². Its binary representation uses m=2n+2 term positions. The binary orthogonal group O(m,2), defined using the dot product, sends any ordered support frame to any other by right multiplication. Permuting term positions costs zero on unordered supports. The matrix I+wwᵀ for a four-position indicator w performs one four-site exchange. Thus a factorization of any orthogonal matrix into permutations and such four-position transformations gives an exchange path.

The four-position binary operation is the T₄ gate in the work of Aaronson, Grier and Schaeffer. Patel, Markov and Hayes give asymptotically efficient block elimination for circuits of controlled-NOT gates. The construction below uses four-position orthogonal operations throughout, so every operation corresponds to a permitted support exchange and uses only the existing term positions. [Reversible bit operations](https://arxiv.org/abs/1504.05155) · [Synthesis of linear reversible circuits](https://arxiv.org/abs/quant-ph/0302002)

## Lower bound by counting supports

For n≥2 the graph degree is Δ=binom(m,4). If the diameter is D, there are at most (Δ+1)ᴰ vertices, since a walk may stay at its current vertex. The [support count](https://github.com/ebyrwa/pequalnp-proofs/blob/d6c730a6ac5343dffb326ab384aa6c4772162db0/notes/data/pfaffian-number/enumeration-of-minimum-formulas-mod-eight/README.md) for these fixed menus is N=2^(m−2)|Sp(2n,2)|/m!. The group order is 2^(n²) times the product of 4ʲ−1 for j=1,…,n. Hence log₂ N=2n²−O(n log n), while log₂(Δ+1)=4 log₂ n+O(1). This proves D≥(1/2−o(1))n²/log₂ n.

## Reducing several columns together

We count four-row operations in an orthogonal matrix. Such an operation adds the sum of four chosen rows to each of those same rows. It is involutory, and row permutations are free. Once an initial set of columns has become consecutive unit vectors, its corresponding rows have no other ones by orthogonality. We can continue within the remaining square r-by-r orthogonal block.

Take k=max(1,floor(log₂(m)/2)). Start a full step when r>2^(k+1)+k. Let B be the r-by-k matrix of the next k columns. A row pattern is the word formed by those k entries. The step has three parts.

1. **Obtain one zero pattern.** There is a binary vector x with Bᵀx=0 and J·x=1, since any remaining orthogonal column outside B supplies a solution. There is also a solution using at most k+1 coordinates. In the linear system with k+1 rows, express the right side using a basis of the columns. Such an x is odd and has a zero coordinate since r>k+1. While x has at least three ones, choose three ones and a zero and apply the four-position transformation to x and to the rows of the matrix. Its weight decreases by two, and its orthogonality to the transformed B is preserved. In O(k) steps x becomes a unit vector and its corresponding row has the zero pattern.

2. **Concentrate the nonzero patterns.** When a nonzero pattern p occurs at least three times, apply an operation on patterns p,p,p,0. The result is 0,0,0,p. This reduces the number of active rows by two and leaves more zero rows available. After at most r/2 operations every nonzero pattern occurs at most twice. Thus only s≤2(2ᵏ−1) active rows remain. Permute them to the start of the block.

3. **Reduce the k columns.** Reserve k fresh zero-pattern rows immediately after the active rows. The threshold on r ensures they exist. On column j, include the first j of these reserved rows in the working area, with j counted from one. The newly included row has a zero in the column. Earlier unit columns and their rows stay fixed. In the working area use three ones and a zero repeatedly until the current odd column has just one entry. That entry can be permuted into its final position. Each operation removes two ones, and produces zero entries that can be reused on the same column. No row outside the working area is touched. Every column costs O(s+k) operations, for O(k2ᵏ+k²) operations over this part.

The cost per full step is O(r+k2ᵏ+k²). There are at most m/k steps. On the last block of size at most 2^(k+1)+k, use the one-column reduction throughout. An odd nonunit column in any remaining orthogonal square block has a zero coordinate: if it were all ones it would have odd dot product with each of the other unit-norm columns. The tail therefore costs O((2ᵏ+k)²).

Since k grows like one half of log₂ m and 2ᵏ≤√m for large m, the total cost

    O(m²/k + m 2ᵏ + mk + (2ᵏ+k)²)

is O(m²/log m). Reading the factorization in reverse takes an ordered support to the desired support with at most this many exchanges, which matches the lower bound in order of growth.

Run `python3 -B verify.py` with Python 3.10 or later. The verifier performs the row reductions on orthogonal matrices through 256 term coordinates. It tests the odd sparse-vector solve, the compression of equal row patterns, and the final identity matrix. It also checks all elementary four-row examples in dimension six. The proof gives the bound for every n.
