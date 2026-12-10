# Exact formulas for every scalar of additive order four

Let `R` be a commutative ring with identity. On `n≥1` independent K₃,₃ boards, consider formulas that represent `r` times the product of their permanents as a linear combination over `R` of products of signed determinants. For a scalar `r` of additive order four, a formula exists **exactly when `2r∈4R`**. Whenever it exists, its minimum number of terms is **2n+2**. In particular, the minimum is 2n+2 for all order-four scalars in `ℤ/2ᵗ` at every height `t≥3`. The odd order-four scalars in `ℤ/4` admit no formula.

The lower bound also applies to other scalars. If `2r≠0`, every formula has at least **2n+1 coefficients `c` with `2c≠0`**. This improves to **2n+2 such coefficients** if `2r` has infinite additive order or finite even additive order. At equality in the first bound, an odd determinant of a binary `(2n+1)×(2n+1)` matrix must annihilate `2r`.

The upper bound uses the earlier project construction for [twice the permanent modulo eight](https://github.com/ebyrwa/pequalnp-proofs/blob/ca053b27492538a681e80e02a587e751d8f8f96b/notes/data/pfaffian-number/mod-eight-twice-permanent-exact-linear/README.md). The proof below includes the construction and the linear-algebra argument for the new lower bounds.

## Two complementary tuples of matchings

The six matching coefficients of a signed determinant are signs with an odd number of negatives. Normalize the first to `+1` and absorb the overall sign into the term coefficient. Each of the sixteen resulting sign words is admissible. Indeed, changing one edge sign toggles the two matchings that contain that edge. These pairs give a connected bipartite graph between the three even permutations and the three odd ones. Its edge toggles span all even changes from the unsigned determinant's odd sign pattern.

Let `k` count the terms with `2c_j≠0`. Terms with `2c_j=0` give a constant matching coefficient, since both possible signs give the same element of `R`. Call the sum of these constant terms `b`, so `2b=0`.

Use binary masks of length `k`. For each board, each of its six masks identifies terms whose sign at that matching is negative. The first mask is zero. The binary sum (XOR) of the six masks is the all-ones vector `J` because each admissible sign word has odd weight. In particular `J` belongs to the span of every individual board. The assumption `2r≠0` ensures `k>0`.

**The vector `J` cannot be a sum of at most two masks per board.** If it were, place the two masks from each board in separate matching tuples. Fill missing entries with that board's zero mask. The two tuples have opposite product signs at each of the `k` retained terms. Both full matching coefficients equal `r`, so `r−b=−(r−b)` and `2r=0`, a contradiction.

## The binary rank bound

For a nonempty set of `m` boards the span of its masks has dimension at least `2m+1`. Otherwise choose an inclusion-minimal counterexample with rank `d≤2m`. Each nonempty proper subfamily of `a` boards has rank at least `2a+1`.

Make two copies of the set of actual masks of each of the `m` boards and call the resulting `2m` sets slots. For any collection of slots `I`, write `a` for the number of different boards represented there. If `0<a<m`, its rank is at least `2a+1`, so its rank plus the number of omitted slots is at least `(2a+1)+(2m−2a)≥d`. If `a=m`, its rank already equals `d`. For the empty collection the inequality is `2m≥d`. The spanning criterion below now selects a basis of `d` actual masks using at most one from each slot. Because `J` belongs to the span, it is the sum of a subset of this basis over `F₂`. The selection uses at most two masks per board, which contradicts the complementary-tuple argument.

This proves `k≥2n+1`. If `k=2n+1`, the masks have full binary rank. Choose `k` actual mask rows independent modulo two. Their binary-entry integer matrix `A` has odd determinant `D`. Comparing one matching with the reference matching gives `Σ_j 2c_j x_j=0` in `R` for each mask `x`. Multiplication of `A(2c_j)_j=0` by the integer adjugate gives `D·2c_j=0` for every retained position and hence `D·2r=0` by the constant matching equation. An element of infinite additive order or finite even additive order cannot be annihilated by an odd integer. This gives the stated stronger bound.

### Spanning criterion with limited choices

Suppose `M` finite sets of vectors together span dimension `d≤M`. A basis can be chosen from distinct sets if, for each subcollection `I`, its rank plus `M−|I|` is at least `d`.

First recall the independent-representative criterion for actual sets of vectors. If each subcollection has rank at least its size, one can choose a linearly independent actual vector from every set. Induct on the number of sets. A tight nonempty proper subcollection has independent representatives by induction. They span its vector sum. In the quotient by that sum, every subcollection of the remaining sets still satisfies the criterion, by applying the original inequality to its union with the tight subcollection. Apply induction in this quotient and lift the actual choices. If there is no tight nonempty proper subcollection, pick a nonzero vector from the last set. All nonempty subcollections of the other sets had at least one spare dimension, so the induction applies after taking the quotient by this vector. The one-set case is immediate.

For the spanning criterion, take an auxiliary space of dimension `M−d`. To each original set adjoin the same auxiliary basis as additional options in the direct sum of the original and auxiliary spaces. Each nonempty subcollection now has rank at least its size by hypothesis. Choose independent representatives from all `M` enlarged sets. At most `M−d` representatives are auxiliary, so the actual original choices include a basis of size `d`. Applying this result with two copies of each board proves the required two-slot version.

## Which scalars of order four admit a formula?

Necessity holds for any scalar and any positive number of boards. For one board, the matching differences give `2Σ_j c_j x_j=0` for every mask. Use all original coefficients here. Sum over the six matching masks. If term `j` has `d_j` negative signs, this gives `2Σ_j c_j d_j=0`, with every `d_j` odd. Since `Σ_j c_j=r`, it follows that `2r=−4Σ_j c_j(d_j−1)/2∈4R`.

For sufficiency assume `r` has order four and choose `a∈R` with `4a=2r`. Then `8a=4r=0` and `b=r−2a` satisfies `2b=0`. Take the integer signing pattern below for the target two modulo eight. Replace each coefficient `+1` or `−1` by `+a` or `−a`. Every matching sum becomes `2a` in `R` because `8a=0`. Add `b` to any one coefficient. This adds `b` at every matching tuple since `−b=b`. The resulting formula represents `r` with at most 2n+2 terms. The lower bound applies because `2r` has additive order two.

## The signing pattern and its replay

Put `m=2n+2`. Choose `m` integers `u_j`, with `n+2` equal to `+1` and `n` equal to `−1`. For an even-weight binary vector `v` on these positions put `q(v)=Σ_j u_j v_j/2 mod 2`. Then `q(v+w)=q(v)+q(w)+v·w`. The ordinary dot product on the even-weight space has radical generated by `J`, and `q(J)=1`. Its quotient is a symplectic binary space of dimension `2n`, and every class has a unique lift with `q=0`.

Take `n` mutually orthogonal symplectic pairs in this quotient. For each pair choose the zero lifts `x,y` of its two basis vectors. Use six masks `(0,x,y,x+y+J,0,0)` for that board. The third nonzero mask also has `q=0`. The masks XOR to `J`, so each term is an admissible signing at that board. Between boards every pair of masks has even intersection. In the expansion of the products of signs `1−2v_j`, the constant sum is two, the weighted unary contributions vanish modulo eight by `q=0`, and the pair contributions vanish modulo eight by orthogonality. Every higher contribution contains a factor eight. This proves the pattern gives two modulo eight.

Run `python3 -B verify.py`. The script builds the sixteen matching words from edge signs. It checks the construction on every matching tuple through five boards and checks the two-slot rank obstruction exhaustively on small mask families.
