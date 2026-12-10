# Which scaled permanents have polynomial-size formulas at powers of two?

Fix R=Z/2ᵗ and a nonzero target scalar r of 2-adic valuation s. Thus r is an odd multiple of 2ˢ, with 0≤s<t. On n≥1 independent K₃,₃ boards a signed-determinant formula exists exactly when

    s ≥ min(n, floor(t/2)).

If this holds, put D=min(n,t−s−1). A formula exists with at most Σⱼ₌₀ᴰ binom(n,j)3ʲ terms. In particular, when s≥floor(t/2) there are formulas for every n, of polynomial size for fixed t,s. Their exponential rate is one. When s<floor(t/2), the last possible board count is exactly s.

If 2r≠0, every formula with k terms also satisfies **n≤(t−1)(k−1)**. Thus the minimum for a fixed surviving target of additive order at least four grows at least linearly. For an order-four target and t≥3, it grows linearly above and below. The upper bound 2n+2 follows by scaling the exact modulo-eight construction by 2ᵗ⁻³. [Exact modulo-eight result](https://github.com/ebyrwa/pequalnp-proofs/blob/ca053b27492538a681e80e02a587e751d8f8f96b/notes/data/pfaffian-number/mod-eight-twice-permanent-exact-linear/README.md)

## Existence and the explicit formula

Multiplication by an odd unit reduces the problem to r=2ˢ. Normalize a signing to have first matching coordinate +1. Its six entries have an odd number of negative signs. The sum of the coordinates minus four times the first coordinate is divisible by four on every signing, and equals two on the all-ones target u. Apply this functional on j boards and evaluate the first matching on the others. Necessarily 2ʲr belongs to 2²ʲR for every 1≤j≤n. This is equivalent to s≥min(j,t−j) for every such j, hence to the displayed threshold. This is the scalar specialization of the full signing lattice criterion. [Integer lattice of the signing columns](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/SMITH.md)

Choose three different matchings. Let a,b,c have exactly one negative sign at the first, second and third of these matchings, respectively. Let d have negative signs at all three. Then a+b+c−d=2u and 2(u−a)=−a+b+c−d. These are actual signing labels up to a harmless overall sign.

Expand 2ˢ times the tensor power of u=a+(u−a). Each term with j marked differences vanishes for j≥t−s because each difference has only even entries. When the threshold holds, D≤s. For j≤D use the integer coefficient 2ˢ⁻ʲ and replace each marked difference by its doubled, four-signing expansion. The collected terms use at most D coordinates different from a, with three alternative labels at each. This proves the stated polynomial count. A nonzero target has at least one term, which gives the fixed-modulus rate after taking n-th roots.

## A linear lower bound from the partial products

The following argument uses the coefficients of any candidate formula. At each of its k positions normalize the sign on the first matching of every board to +1. Treat the six matching choices on board i as sign vectors in Rᵏ. Their coordinatewise product is the negative all-ones vector, since each signing has odd parity.

Let Wⱼ be the R-submodule of Rᵏ spanned by the coordinatewise products of one matching vector from each of the first j boards. W₀ is the line of constant vectors. Choosing the first matching makes Wⱼ₋₁ a submodule of Wⱼ. The linear functional L defined by the formula coefficients gives r on every generating product by evaluating the first matching on all later boards.

If Wⱼ=Wⱼ₋₁, multiplying coordinatewise by any matching vector a of board j preserves Wⱼ₋₁. Also L(wa)=L(w) for every w in this module, by checking its generators and extending linearly. Apply this identity for all six matching vectors in succession, starting with the all-ones vector. Their product is minus one, so r=−r. When 2r≠0, all n inclusions are therefore strict.

Each generating sign vector has pairwise coordinate differences in 2R. Subtract the first coordinate from each of the remaining k−1 coordinates. This embeds Wₙ/W₀ in (2R)ᵏ⁻¹, of size 2^((t−1)(k−1)). The n strict inclusions imply |Wₙ/W₀|≥2ⁿ, proving the lower bound. The strict-growth argument itself applies in any commutative coefficient ring.

The verifier constructs the truncated formulas, checks every matching coefficient through four boards and modulus 256, and checks the threshold arithmetic through thirty boards and exponent thirty. Run `python3 -B verify.py`.
