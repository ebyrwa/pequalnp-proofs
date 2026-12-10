# Every minimum order-four support consists of two orthogonal symplectic simplices

Consider a scalar of additive order four and a formula for its product of n independently weighted K₃,₃ permanents, where n≥1. Whenever formulas exist, the shortest ones have m=2n+2 distinct signing sites. Fix the three repeated matching coordinates on each board. For these fixed choices we give a coefficient-free test for a shortest support, and classify all such supports under the binary symplectic group.

On each board use the repeated matching pattern as the positive reference. The term signings then have one or three negative signs on the three other matching coordinates. Encode the triple-negative signing as 0 in the binary plane F₂². Encode the three singleton signings as the three nonzero points so that the negative indicator functions on the three matchings are 1+x, 1+y, and 1+x+y. A signing site is now a point of the binary symplectic space V=(F₂²)ⁿ. This representation uses the [rigidity theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/7d38e7e634c889ea2054b963bc735d3ddf3f5858/notes/data/pfaffian-number/order-four-minimum-coefficients-and-signings/README.md).

**The classification.** Each shortest support splits uniquely, up to exchange, into two sets of odd sizes a,b with a+b=m. Points in different sets have symplectic product zero. Two different points in the same set have symplectic product one. Each set sums to zero, and this is its sole binary dependence. Its span is nondegenerate of dimension one less than its size. A singleton consists of the zero vector. Conversely, every such union in V is a shortest support.

The group Sp(2n,2) acts transitively on supports with each fixed unordered pair of sizes. This group can mix different boards. Relabeling the boards and the matching coordinates can split one such orbit into several smaller ones.

## Testing the signing sites without solving for coefficients

Use the points as columns of a 2n-by-m binary matrix A. Let J be the all-ones column of length m, and let S be the block diagonal matrix with one two-by-two exchange matrix on each board. The support test is

    AJ=0,    AAᵀ=S.

For necessity and sufficiency we may work at target two modulo eight. The rigidity theorem gives the same signing supports for any admissible order-four target. In one direction project any shortest formula to its reduced modulo-eight formula. For the reverse direction, if 4s=2r then s has additive order eight and r−2s is killed by two. Multiply the modulo-eight coefficients by s and correct one coefficient by r−2s. The matching identities are preserved.

Write E for the even-weight space in F₂ᵐ. At a shortest modulo-eight formula every coefficient uⱼ is odd. On E define q(v)=Σuⱼvⱼ/2 modulo two, using zero or one to represent each bit in the integer sum. Its polar form is the dot product and q(J)=1. If a,b are the two matrix rows of one board, its four negative masks are 0,J+a,J+b,J+a+b. All have even weight and q=0. Hence q(a)=q(b)=q(a+b)=1, which gives a·b=1. Negative masks from different boards have zero dot product by the two-board difference equation. This proves both matrix identities.

Conversely, the matrix identities say its 2n rows span a nondegenerate subspace U of E. The radical of E is the line spanned by J, so the rows with J form a basis of E. An odd coefficient vector may be written uⱼ=1+2kⱼ modulo four. Its quadratic function on E is the half-weight function plus k·v. Any linear function on E arises this way. Choose k so q=1 on J and all 2n rows. The matrix identities then give q=0 on every local negative mask, and on every total mask by orthogonality between boards. Since q(J)=1, adding four to one coefficient if necessary gives Σuⱼ=2 modulo eight without changing q. The signed coefficient sum is two at every matching tuple. The exact lower bound m gives minimality. [Exact order-four theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/8f29468d3830a0e0738cd0b9343e8960011d67b5/notes/data/pfaffian-number/order-four-all-rings-exact-linear/README.md)

## The two simplices and their sizes

All orthogonality in the term-index space F₂ᵐ uses the dot product. The orthogonal complement of U has dimension two and contains J. Its restriction is nondegenerate. Choose v there with J·v=1, so v has odd weight and v·v=1. The complementary choice is v+J. The orthogonal projection onto U is both

    AᵀSA  =  I + Jvᵀ + vJᵀ + JJᵀ.

Indeed the left side is the identity on U and vanishes on its orthogonal complement. The right side also has these two properties, as direct multiplication on J and v shows. Off the diagonal its entries are 1+vᵢ+vⱼ. Thus the symplectic products of the site columns split them into cliques on the two odd parts selected by v. The kernel of A is spanned by their two indicators v and v+J. This gives the unique dependence on each part and proves that their spans form a direct sum. Each span is nondegenerate because the two spans are orthogonal and together fill V.

To realize any two prescribed odd sizes, take the even-weight space of F₂ᵃ, with the a vectors Jₐ+eᵢ, and do the same in F₂ᵇ. Each space is nondegenerate with the alternating dot product. Their orthogonal sum is a symplectic space of dimension 2n, hence isometric to V. Conversely, in a union of simplices as stated, the two part indicators span the kernel of its column matrix by the dependence and dimension claims. In particular AJ=0. Its Gram matrix AᵀSA has the displayed clique entries and equals the orthogonal projection onto the complement of the two indicators. It follows that AᵀSAAᵀ=Aᵀ. The injectivity of Aᵀ gives SAAᵀ=I, proving the support test.

For fixed part sizes, any bijection of the points that respects the parts extends uniquely to a symplectic isometry. It preserves both the listed dependencies and every symplectic product. Thus there is one orbit for each unordered odd partition. Its size is

    |Sp(2n,2)| / (a! b! t),   where t=2 if a=b, and t=1 otherwise.

The sum over all odd partitions gives 2^(m−2)|Sp(2n,2)|/m! fixed-menu supports. Precisely |Sp(2n,2)|/(m−1)! contain the zero site, since this is exactly the case with a singleton part. The fraction containing a term triple-negative on every board is therefore **m/2^(m−2)**. For example, on three boards the two orbit sizes are 288 and 2,016. This recovers the [earlier total support count](https://github.com/ebyrwa/pequalnp-proofs/blob/d6c730a6ac5343dffb326ab384aa6c4772162db0/notes/data/pfaffian-number/enumeration-of-minimum-formulas-mod-eight/README.md) and refines it by clique sizes.

Run `python3 -B verify.py` with Python 3.10 or later. For one through three boards it constructs the simplex representatives, generates their orbits by symplectic transvections, and checks an explicit coefficient assignment at each matching tuple for every support. On two boards it also tests every six-element subset of the sixteen possible signing sites against the matrix identities.
