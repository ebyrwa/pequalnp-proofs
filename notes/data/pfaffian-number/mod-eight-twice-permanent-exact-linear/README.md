# Twice the permanent on n boards takes exactly 2n+2 terms modulo eight

For n≥1 independent K₃,₃ boards over Z/8, the minimum number of signed-determinant products representing **twice** the product of the permanents is **2n+2**. Every such formula has at least 2n+2 odd coefficients, even if it also uses terms with even coefficients. The construction has n+2 coefficients +1 and n coefficients −1.

This completes the scalar cases over Z/8. The target 6 has the same minimum by negation. The target 4 takes one term because 4=−4. The zero target has the empty formula. Odd targets have no formula even on one board, as shown below.

## Lower bound from matching differences

A signed determinant selects a sign on each of six matching coordinates, with an odd number of negative entries. Normalize the first sign to +1, absorbing an overall sign into the ring coefficient. Suppose a formula has coefficients cⱼ. For board i and matching a write bᵢₐⱼ=1 for a negative sign and zero otherwise. The first matching has b=0. Evaluating at all first matchings gives Σcⱼ=2 modulo eight. Replacing one matching and taking the difference gives Σcⱼbᵢₐⱼ=0 modulo four. Taking the mixed difference across two distinct boards gives Σcⱼbᵢₐⱼbₖᵦⱼ=0 modulo two.

Let p be the number of odd coefficients and restrict matching bit vectors to their p positions. The constant equation gives p even. Over the binary field each bit vector lies in the even-weight subspace E of F₂ᵖ by the one-board equation. The mixed equation makes the spaces from different boards orthogonal under the ordinary binary dot product.

Fix a board. For each term j, let dⱼ be the number of its negative signs at this board, hence 1, 3 or 5. Summing the one-board equations over all matchings gives Σcⱼdⱼ=0 modulo four. Subtract Σcⱼ=2 and divide this integer congruence by two. Since (dⱼ−1)/2 and binom(dⱼ,2) have the same parity, the sum of the fifteen pairwise dot products of the six matching bit vectors is one in F₂. Some two vectors thus have dot product one. This also shows p>0.

For even p>0 the dot product on E has radical spanned by the all-ones vector. In the quotient by that line it is a nondegenerate alternating form of dimension p−2. Each board supplies a two-dimensional nondegenerate plane from its two vectors of dot product one. Different boards give mutually orthogonal planes, so their sum has dimension 2n. Thus p−2≥2n.

For an odd target, the constant equation instead makes Σcⱼ odd. The same one-board difference equations force Σcⱼdⱼ even. This contradicts every dⱼ being odd.

## A shortest construction for every n

Take p=2n+2 and choose n+2 coefficients +1 and n coefficients −1. Their sum is two. For each even-weight binary vector v set q(v)=Σcⱼvⱼ/2 modulo two. Then q(v+w)=q(v)+q(w)+v·w. The all-ones vector has q=1 and is orthogonal to E. Each class of E modulo that vector therefore has exactly one representative with q=0.

Split this 2n-dimensional symplectic quotient into n mutually orthogonal planes. On one plane choose classes with dot product one and call their q-zero lifts x and y. The q-zero representative of their sum is z=x+y+1, where 1 is the all-ones vector. Use the six matching bit vectors (0,x,y,z,0,0) on this board. Their binary sum is 1, so at each coefficient position the matching signs have odd parity. Every resulting label is an admissible normalized signed determinant. Different planes supply orthogonal bit vectors. Each matching vector also has signed weight zero modulo four because its q value is zero.

For any matching tuple, expand each term as a product of factors 1−2b. The constant sum is two modulo eight. All linear contributions are zero by the signed weights, and all quadratic contributions are zero by orthogonality. Terms of degree at least three are multiples of eight. This proves the identity for every choice of the matchings.

The standard-library verifier gives an explicit symplectic basis and returns the signings and coefficients for any positive n. It checks every matching coefficient through five boards and the defining identities on examples through 100 boards. Run `python3 -B verify.py`.
