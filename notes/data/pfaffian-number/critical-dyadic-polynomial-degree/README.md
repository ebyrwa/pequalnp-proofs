# The exact polynomial growth degree for two families of dyadic targets

Let d≥1 be fixed and let n grow. The minimum number of signed determinant products for the product of n independent K₃,₃ permanents has growth **Θ(nᵈ)** in both cases below.

| Ring | Target scalar |
| --- | ---: |
| Z/2²ᵈ⁺¹ | 2ᵈ |
| Z/2²ᵈ⁺² | 2ᵈ⁺¹ |

For example, four times the permanent product modulo 32 and eight times the product modulo 64 both require quadratically many terms. Eight times the product modulo 128 requires cubically many. Thus all positive integer growth degrees occur for fixed rings and scalars in this problem.

For n≥d split the boards into d disjoint groups of positive sizes m₁,…,m_d. Write N for their product. The first case needs at least ⌈N/2ᵈ⌉ **odd coefficients**. The second needs at least ⌈N/4ᵈ⌉ **coefficients nonzero modulo four**. These restrictions allow additional coefficients of arbitrary valuations. Groups as equal as possible maximize N. In both cases the known finite upper bound is Σⱼ₌₀ᵈ binom(n,j)3ʲ, taking the binomial coefficient to be zero for j>n. The comparison proves the asserted degree. [Integer signing lattice](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/SMITH.md) · [Polynomial upper formula](https://github.com/ebyrwa/pequalnp-proofs/blob/bffab244580e348e4c8a60d535ef89d64175b46b/notes/data/pfaffian-number/scaled-two-power-polynomial-formulas/README.md)

## Local bit functions

Normalize the sign at the first matching to +1, absorbing an overall sign into the term coefficient. For the five remaining matchings let b₁,…,b₅ be the bits for a negative sign. Their integer sum w is 1, 3 or 5. Viewed as matching functionals, each bₐ is half the difference between the first and the indicated matching. Thus bₐ takes value zero at the all-ones target u. The constant function 1 evaluates the first matching.

For the first case use the integral-valued function g=1+(w−1)/2 on the labels. Its value at u is 1/2. Its parity is one on singleton labels and zero on balanced labels. It has a binary bilinear representation on the first four bits x₁,…,x₄. Put

    H(x,y) = (x₁+x₃+x₄)(y₂+y₃+y₄) + (1+x₃)(1+y₄).

Then H(x,x)=g modulo two. To see this, b₅=1+Σxᵢ modulo two by odd parity. The parity of (w−1)/2 is binom(w,2) modulo two, which equals Σᵢ<ⱼxᵢxⱼ on the four free bits. Expanding H adds one to this quadratic. The two displayed products bound the matrix rank of H by two on any list of labels. For distinct boards use the displayed expression with the two arguments on the two different boards. Use integer additions and products to lift it.

For the second case take g=(w−1)/2, of value −1/2 at u. On the three possible w it equals −binom(w,2) modulo four. Use the kernel

    H(b,c) = −Σ₁≤ₐ<ᵦ≤₅ bₐcᵦ.

Its diagonal equals g modulo four. Grouping by the four possible first indices writes it as four products of linear forms. It evaluates to zero when both arguments are the target on distinct boards.

## An identity matrix from the matching equations

Write ℓ=1 in the first case and ℓ=2 in the second. The original scalar is 2ˢ with s=d+ℓ−1, and the original precision is 2²ᵈ⁺ℓ. Index rows and columns by a choice of one board in each group. For one signing tuple take the product over groups of H evaluated on the row board and the column board. Sum these products with the formula coefficients and work modulo 2ˡ. This defines an N-by-N matrix.

To evaluate an entry, replace each same-board kernel H(x,x) by g. These substitutions preserve the termwise values modulo 2ˡ. At distinct boards use the integer lifts of H. In one group, multiplying the chosen evaluation by four makes it an integer linear combination of matching evaluations: g uses at most denominator four, and the two arguments of H on distinct boards each use at most denominator two. The groups are disjoint, so multiplying the full product by 4ᵈ gives an integer functional on matching tuples. Apply it to the original identity and divide the resulting integer congruence by 4ᵈ. The remaining congruence has exactly the required modulus 2ˡ.

If the row and column choices agree everywhere, the target value is 2ˢ(±1/2)ᵈ, equal to 2ˡ⁻¹ modulo 2ˡ. At a mismatch the integral lift of H has integral value on the two targets. There are then at most d−1 half-integer factors, so the target value vanishes modulo 2ˡ. The matrix is therefore **2ˡ⁻¹ times the identity**.

## Counting the terms

Each single signing tuple gives a sum of at most 2ᵈ outer products in the first case or 4ᵈ in the second. This follows by multiplying the local separated expressions over the d groups. A coefficient zero modulo 2ˡ contributes nothing. In the binary case the identity has rank N. In the modulus-four case, if 2I_N factors through r columns over Z/4, its image has N generators, while any submodule of (Z/4)ʳ has at most r generators by Smith normal form. More explicitly, write the product as AB. The module im(B) is generated by at most r elements, and its image under A is (2Z/4)ᴺ. That last module needs N generators. Hence r≥N in both cases. This proves the two counting bounds.

Run `python3 -B verify.py` to check the two local identities, both matrix factorizations on concrete signing tuples, and full examples using constructed modular formulas.
