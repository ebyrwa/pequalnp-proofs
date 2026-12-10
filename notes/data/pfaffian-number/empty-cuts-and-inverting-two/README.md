# Exactly when a linear cut can rule out every formula

Fix n≥1 independent K₃,₃ boards over a nonzero commutative ring R with identity. A detecting linear cut is a linear functional on the matching coordinates with nonzero value on the permanent target. Its support is the set of signing tuples on which its value is nonzero.

**An empty detecting cut exists if and only if the additive group of R has an element of order four.** This criterion holds at every positive board count. If it holds there is no feasible fractional cover, and the target has no signed-determinant formula. When it fails, all detecting cuts have nonempty support, so assigning weight one to every signing tuple gives a finite cover.

There is a complete reduction for the fractional counting problem when no element has additive order four. Put S=R[1/2]. If S is nonzero, R and S have exactly the same feasible fractional weightings on the signing tuples. If S is zero, R has characteristic two and the fractional optimum is one. Combined with the known classification for rings in which two is invertible, this determines which fractional covering problem to use for every R. [Definition and classification after inverting two](https://github.com/ebyrwa/pequalnp-proofs/blob/aeeed0d50dca58702503651fa6630f946f9d0da3/notes/data/pfaffian-number/universal-finite-formula-cover-gap/README.md)

## The obstruction

Let u be the six-entry one-board target. Suppose q has additive order four. Multiply the one-board coordinate-sum functional by q. It vanishes on every signing, whose coordinate sum is zero or ±4. Its target value is 6q=2q≠0. On each of the other boards use evaluation at a single matching coordinate. Their target values are one. The resulting product functional detects the target and has empty support.

Conversely, suppose F has empty support and detects the target U on n boards. The four-term integral one-board identity for 2u gives an integral signed formula for 2ⁿU. Consequently 2ⁿF(U)=0. Every signing tuple v agrees with U entry by entry modulo two. Write U−v=2w over the integers. Since F(v)=0, its nonzero target value equals 2F(w). Thus F(w) has finite power-of-two order at least four. A multiple of F(w) has order exactly four.

## Localization preserves all fractional constraints

Assume the additive group has no element of order four. The kernel T of R→S consists exactly of the elements killed by two. Indeed, an element of order 2ᵏ with k≥2 would give an element of order four. Also T∩2R={0}, because 2x∈T implies 4x=0 and hence 2x=0.

Suppose S≠0. Take an R-valued detecting functional F. If F(U) survives in S, its localized functional detects the target and has support contained in the original support. If F(U) is in T and nonzero, the original support contains every signing tuple. Otherwise F(v)=0 at some tuple and F(U)=2F(w) would belong to T∩2R. The full-support constraint already occurs over S by evaluating at any single matching coordinate. Consequently a feasible weighting over S is feasible over R.

Conversely, clear a common power-of-two denominator from a detecting functional over S and lift its finitely many coefficients to R. Multiplying the lifts by two kills exactly the evaluations that vanished in S: they belong to T. Evaluations that survive in S still survive multiplication by two. This produces an R-valued detecting functional with exactly the same support. Hence a feasible weighting over R is feasible over S. If S=0 the identity of R belongs to T, so R has characteristic two. In that case every signing tuple equals U and every detecting cut has full support.

## Formula length

For the unscaled target a formula exists exactly when 2∈4R. In fact any n-board formula gives a one-board formula by evaluation at a matching coordinate on every other board. Applying the coordinate sum to a one-board formula forces 6∈4R and hence 2∈4R. If 2=4x, the idempotent e=2x splits R into eR, where two is invertible, and (1−e)R, where two is zero. A formula on eR extends to R by putting coefficient one in the characteristic-two component on any one of its terms and zero there on every other term. Projecting back gives the opposite inequality. Thus if eR≠0, the minimum length over R is **exactly** the minimum over eR≅R[1/2] at every board count. If eR=0 one term suffices. [Earlier existence criterion and ring decomposition](https://github.com/open-goat/pequalnp-proofs/discussions/156264)

For example, over the integers the fractional optimum is (8/3)ⁿ even though the target has no formula. Over Z×Z/4 an empty cut proves impossibility. Both rings have characteristic zero. Over Z/6 the formula length and fractional optimum equal the respective quantities over the field with three elements. The fractional optimum is (5/2)ⁿ there, by the fifteen ordinary product cuts and the matching product weighting.

## Replay

Run `python check.py` with Python 3.10 or later. It checks all detecting one-board support sets modulo 2, 3, 4 and 6, the explicit empty-cut witnesses and the denominator-cleared identity.
