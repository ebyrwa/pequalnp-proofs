# Exactly when the sum of the detecting design cuts is sharp

Let τ(n,t) be the fractional minimum for all linear cuts that detect the permanent product on n positive, independently weighted K₃,₃ boards over Z/3ᵗ. There are fifteen ordinary local design cuts and one special cut. A product design cut detects the target when its number of special factors is below t. Summing those cut inequalities gives the bound
$$ L(n,t)=6^{-n}\sum_{j=0}^{\min(t-1,n)}{n\choose j}15^{n-j}. $$
For all n,t≥1, **τ(n,t)=L(n,t) exactly when t=1 or t≥n−1.** In particular,
$$\tau(n,n)=\frac{16^n-1}{6^n},\qquad
\tau(n,n-1)=\frac{16^n-1-15n}{6^n}\quad(n\ge2).$$
The full value (8/3)ⁿ is reached exactly when t≥n+1. These are exact values of the fractional bound. The integer length of a signed-determinant formula can be larger. [Definition and the earlier full-precision bound](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md) · [Mixed-pair and neighboring-weight tests](https://github.com/ebyrwa/pequalnp-proofs/blob/673c8d8949d7a14f1cadeed70f9e86acbd58b283/notes/data/pfaffian-number/sparse-joint-cut-equivalence/README.md)

## The only possible weighting at equality

Let A be the 16×16 incidence matrix of design rows against signing labels. Each row and column has six ones. Different rows meet in two labels, so AAᵀ=4I+2J, where J is the all-ones matrix. Thus A⁻¹=(Aᵀ−J/3)/4 over the reals. Every signing tuple occurs in exactly 6ⁿ rows of the full product design. Equality in the sum of the detecting rows requires all detecting design rows to have weight one. Every tuple of positive weight must have all its incident design rows detecting. Thus every omitted design row has weight zero. Inverting A on each axis gives a unique candidate for equality on the original, unsymmetrized problem.

Put r=min(t−1,n). Multiply each candidate tuple weight by 6ⁿ and write gᵦ for the resulting value on a tuple with b balanced and k=n−b singleton labels. In six times the local inverse, a singleton label gives coefficient one for the special row and coefficient sum zero for the ordinary rows. For a balanced label these coefficients are −1/2 and 3/2. It follows that
$$g_b=\sum_{h=0}^{\min(b,r-k)}{b\choose h}(-1/2)^h(3/2)^{b-h},$$
with an empty sum equal to zero. When 2≤t≤n−2, choose k=r−1. Then b=n−r+1≥4 and gᵦ=(3/2)ᵇ(1−b/3)<0. A nonnegative optimum cannot attain L. The finite covering problem has an attained minimum because it has finitely many variables and constraints and a feasible uniform weighting.

At t=1, only the all-balanced tuples get positive weight, 4⁻ⁿ on each. The balanced support estimate proves feasibility. At t≥n+1 all rows detect and the uniform tuple weight 6⁻ⁿ is feasible. At t=n the omitted row has all special factors, giving gᵦ=1−(−1/2)ᵇ. These weights satisfy 0≤gᵦ≤6gᵦ₊₁. For b=0 this is immediate, and subsequent values lie between 3/4 and 3/2. The neighboring-weight test therefore proves feasibility. Monotonicity in t now gives the full-value threshold: lifting a row from Z/3ᵗ to Z/3ᵗ⁺¹ and multiplying it by three preserves its support and its detection of the target.

## Two missing row types

It remains to prove feasibility for t=n−1, n≥2. Now the omitted design rows have zero or one ordinary factor. Substitution into the inverse gives
$$g_b=1-(-1/2)^b(1-3b).$$
For b=0,…,5 the values are 0, 0, 9/4, 0, 27/16, 9/16. For b≥5 the amplitude (3b−1)/2ᵇ decreases, so the values stay between 9/16 and 23/16. In particular the weights are nonnegative and gᵦ≤6gᵦ₊₁ for b≥3. The identity
$$16g_{b+2}+16g_{b+1}+4g_b=36$$
holds for every b. It follows either by substitution or by applying the operator 4 times the forward shift plus 2 times the identity twice.

Fix any two-board functional nonzero on the balanced square, and let b count balanced labels on already chosen positions. The weight sum on its hits, using the corresponding g-values, is at least 36. There are four cases.

- If b=0, its at least 16 balanced-balanced hits each contribute 9/4.
- If b=1, the mixed-pair theorem gives at least 16 hits with one balanced and one singleton label. Each contributes 9/4.
- If b≥3, the neighboring-weight inequality applies on the two remaining boards. It gives the lower bound 16gᵦ₊₂+16gᵦ₊₁+4gᵦ=36.
- If b=2, let A and C count balanced-balanced and singleton-singleton hits. The sum is (27/16)A+(9/4)C. We know A≥16, so C≥4 suffices. If C≤3, then A≥40 by the argument below.

Orient the six singleton signings as columns of J−2I in the six matching coordinates. This matrix is invertible modulo any power of three. Every balanced column c has singleton-basis coordinates −c/2, all units. The singleton-singleton evaluation table is a nonzero matrix, so when C≤3 its bipartite support graph has at least one vertex of degree one. Interchange the axes if necessary to make this a row. Every balanced input on the opposite axis leaves that row nonzero, since it multiplies the entry by a unit. The resulting first-axis functional is supported on at most three singleton basis labels. If it vanished on the balanced span H, its values on the six aligned singleton labels would be identical, since they have equal coordinate sums and H is the sum-zero submodule. This contradicts its being nonzero with at most three such hits. It therefore has at least four balanced hits for each of the ten opposite balanced inputs. This proves A≥40.

Finally fix any detecting n-board functional. As in the sparse-layer proof, there is a smallest set of s≤t−1=n−2 distinguished positions on which all 6ˢ choices of singleton labels leave a nonzero restriction on the all-balanced tuples of the other m=n−s boards. On each of the first m−2 remaining boards, choose balanced witnesses further ahead. At least six local signings then leave a nonzero all-balanced restriction on the later boards. For every resulting choice, the last two boards contribute normalized weight at least 36, whatever the earlier count b. The total unnormalized weight is at least 6ˢ6ᵐ⁻²·36=6ⁿ. Division by 6ⁿ proves feasibility and finishes the equality classification.

Run `python verify.py` to check the inverse matrix, the change of basis, the exceptional pair bounds and all candidate row equations through sixteen boards.
