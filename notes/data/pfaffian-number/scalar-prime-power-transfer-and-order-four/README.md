# A scalar test transfers each fixed support to a prime-power ring

Let R be a commutative ring and r an element of R. Fix a prime p and 1≤d≤t. The following statements are equivalent.

1. The element pᵈ⁻¹r does not belong to pᵗR.
2. For every integer matrix A and integer column b, solvability of Ax=rb over R implies solvability of Ay=pᵗ⁻ᵈb over Z/pᵗ.

No ring map from R to Z/pᵗ is required. For a candidate signed-determinant support, A is the matrix of its signed matching columns. The implication therefore preserves the same support and all restrictions on which signing sites can be used. It does not require a correspondence between the two coefficient lists.

## Proof

Put A into Smith normal form using invertible integer row and column operations, and apply the same row operations to b. It suffices to test one diagonal equation ax=mr, including a=0 for a zero row. In the prime-power ring a failure would mean

    v_p(m) + t − d < min(v_p(a), t),

where the valuation of zero is infinite. In particular v=v_p(m) is finite and smaller than d. Multiply the original equation by pᵈ⁻¹⁻ᵛ. The left side belongs to pᵗR, because v_p(a)≥v+t−d+1. The right side is (m/pᵛ)pᵈ⁻¹r. Its integer factor m/pᵛ is invertible modulo pᵗ, so it cannot belong to pᵗR under the first condition. This contradiction proves the implication.

Conversely, if pᵈ⁻¹r belongs to pᵗR, take the one-row matrix A=[pᵗ] and b=[pᵈ⁻¹]. The equation over R has a solution by hypothesis, whereas over Z/pᵗ the right side is pᵗ⁻¹ and the left side is zero. Thus the condition is also necessary for transfer of all integer systems.

## An exact count for scalar targets of order four

Suppose r has additive order four and **2r does not belong to 8R**. If 2r belongs to 4R, the minimum for r on n independent K₃,₃ boards is **exactly 2n+2 for every n≥1**. If 2r does not belong to 4R, no positive-board formula exists. This includes the scalar 6 in Z/24 as well as the scalar 2 in Z/8.

For the lower bound use the theorem with p=2, d=2 and t=3. Any support for r must also work for the scalar 2 modulo eight, where the minimum is 2n+2. For necessity of 2r∈4R, apply the sum of all six matching coordinates minus four times the first matching on one board and evaluate first matchings on the others. Each normalized signing gives a multiple of four, and the target gives 2r.

For attainment, write 2r=4s, so r=2s+a with 2a=0. The order-four condition gives 8s=0. Multiply the integer representatives of the modulo-eight formula by s. This represents 2s times the permanent tensor over R, because every matching-coordinate error was divisible by eight. Add a to one existing coefficient. The signs at that site all act as +1 on a. This proves the upper bound without adding a term. [Exact modulo-eight witness and lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/ca053b27492538a681e80e02a587e751d8f8f96b/notes/data/pfaffian-number/mod-eight-twice-permanent-exact-linear/README.md)

For a second application, putting p=3, d=t=2 transfers every unrestricted unit lower bound modulo nine to any scalar r such that 3r does not belong to 9R. The proof works on each candidate support separately. [Four-board lower bound of 102](https://github.com/ebyrwa/pequalnp-proofs/blob/044e9c28409f9681ce4d14c0bd3d4a87e6cd11a4/notes/data/pfaffian-number/four-board-unit-mod-nine-102/README.md)

Run `python3 -B verify.py` for finite diagonal checks at primes two, three and five, including all boundary cases through exponent eight. The general equivalence is proved above.
