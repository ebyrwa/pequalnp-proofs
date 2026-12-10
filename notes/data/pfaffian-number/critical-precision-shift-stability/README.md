# Fixed precision shifts and the gap between formula length and fractional cuts

Let h(n,t) be the shortest signed-determinant formula for the product of n independently weighted K₃,₃ permanents over Z/3ᵗ. Let τ(n,t) be the optimum fractional cover against all detecting linear cuts. Put B=8/3. If liminf t/n≥1/16, then
$$\liminf\frac{h(n,t)}{\tau(n,t)}\ \ge\ \sup_{b\ge1}\frac{h_{\mathbb R}(b)}{B^b}\ \ge\ 41064(3/8)^{10}>2.258.$$
The conclusion includes sequences approaching the critical precision slope from below at any speed. The earlier contraction estimate had an extra factor √(8/9). The proof below recovers that factor by transferring the full product-row linear program. [Previous layer contraction estimate](https://github.com/ebyrwa/pequalnp-proofs/blob/035de150617dd78fe59648db0825c2deaf91cef1/notes/data/pfaffian-number/linear-precision-layer-gap/README.md) · [New ten-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/808f3ca6b7022e8d1625a2970a04674dba7557d3/notes/data/pfaffian-number/joint-margins-5774-15398-41064/README.md)

There is a useful stability statement for the fractional optimum itself. At t/n→1/16, changing the number of boards and the precision by fixed integers b,d gives
$$\frac{\tau(n-b,t-d)}{\tau(n,t)}\ \longrightarrow\ B^{-b}.$$
This also applies outside the central square-root window, where the normalized optimum may tend to zero. [Critical-window limit](https://github.com/ebyrwa/pequalnp-proofs/blob/4e80ad1b00820d9c724bb8e1b64c129739927452/notes/data/pfaffian-number/critical-window-gaussian-cut-limit/README.md)

## A shift argument for the finite dual

Use p(k,u,j)=binom(k,j)uʲ(1−u)ᵏ⁻ʲ for 0≤j≤k and zero otherwise. Put r=t−1. Near the critical slope the normalized value T(n,r)=τ(n,t)/Bⁿ equals the optimum of
$$\max_{a_j\ge0}\ \sum_{j\le r} a_j p(n,1/16,j),\qquad
 \sum_{j\le r}a_jp(k,1/6,j)\le1\quad (k=0,\ldots,n),$$
where all row indices are nonnegative. This is the dual of the exact product-row problem in the stated range. Each aⱼ is at most n+1, since the constraint k=6j is available for all j≤r and the probability at a binomial mode is at least 1/(n+1). We also have T(n,r)≥exp(−o(n)): use the single row j=min(r,⌊n/16⌋) and its target probability, since every conditional probability is at most one. Stirling's formula gives its logarithmic rate zero. [Finite binomial linear program](https://github.com/ebyrwa/pequalnp-proofs/blob/673c8d8949d7a14f1cadeed70f9e86acbd58b283/notes/data/pfaffian-number/sparse-joint-cut-equivalence/README.md)

Take an optimal dual vector. Fix a sufficiently small ε>0 and discard entries with |j−n/16|>εn. Their objective contribution is at most (n+1) times a binomial tail exponentially small in n. This is negligible relative to T(n,r). Translate the remaining entries from j to j−d for the problem with m=n−b boards. All retained indices lie in [0,r−d] for large n.

For |k−3n/8|≤12εn, the ratio p(k,1/6,j−d)/p(k,1/6,j) lies between 1−O(ε)−o(1) and 1+O(ε)+o(1), uniformly in retained j. Indeed a shift down by one multiplies the atom by 5j/(k−j+1), and only a fixed number of factors or their reciprocals occur. For k outside that band, |j−d−k/6|≥εn−|d|. The binomial concentration bound makes each term exponentially small, and even the sum of (n+1)² such terms tends to zero. Thus dividing the translated dual by 1+O(ε)+o(1) restores feasibility. If m>n, the added k constraints are in this outer region as well.

For retained j the ratio p(n−b,1/16,j−d)/p(n,1/16,j) has the same uniform 1+O(ε)+o(1) estimate. Moving j by one uses the same one-step formula with odds 15. Removing one trial while keeping j fixed multiplies the atom by (n−j)/[(15/16)n]. Each factor tends uniformly to one as ε goes to zero. We have therefore proved liminf T(n−b,r−d)/T(n,r)≥1 after letting ε decrease. Interchanging the two problems gives the reverse inequality. All concentration estimates for fixed ε can also be obtained from the binomial exponential moment bound. No rate of convergence of r/n to 1/16 was required.

## From fixed scalar seeds to actual formula length

Suppose that a scalar target of additive order at least 3ˢ needs at least A terms on b boards over any Z/3ᵗ where this order is possible. In a formula on n boards, contract the first m=n−b boards by product design cuts. A cut with j special factors leaves the target multiplied by 2ᵐ3ʲ. For j≤t−s it has sufficiently high additive order. Every zero evaluation of a design cut on a signing is exactly zero over the integers, and the surviving signing evaluations are units ±4. Therefore at least A raw terms lie in each such product row. Project the original term counts to their first m labels and divide by A. This gives a feasible fractional weighting for the product rows of precision t−s+1.

At t/n→1/16, the product-row optimum equals the all-cut optimum and the shift theorem gives liminf h/τ≥A/Bᵇ. If t/n is bounded above the critical slope, summing just the detecting product rows on m boards gives Bᵐ times Pr[Bin(m,1/16)≤t−s]=(1−o(1))Bᵐ. On n boards τ≤Bⁿ. Applying these two arguments to subsequences proves the assertion under the limit-inferior hypothesis.

For each fixed b one can take A=hℝ(b) for some finite s. For a support with fewer than hℝ(b) terms, its integer columns miss the target over the rationals. Select a nonzero minor of rank one greater after adjoining the target, using a maximal independent set of support columns. If a scalar multiple of the target lies in the ring span of the support, multilinearity shows that its scalar times this minor vanishes in the ring. Every minor of that larger size taken solely from the support is zero over the integers. Take s larger than the largest exponent of three in the selected nonzero minors for the finitely many candidate supports. A scalar of order at least 3ˢ rules out all of them. [Earlier finite scalar transfer proof](https://github.com/ebyrwa/pequalnp-proofs/blob/14c0e24a54065bd79a73652855429617f942a931/notes/data/pfaffian-number/critical-precision-formula-cut-gap/README.md)

Below the critical slope the same argument gives another explicit bound. For t/n→a with 0<a<1/16 and a fixed seed (b,A,s),
$$\liminf h/\tau\ \ge\ A[2(1-a)/5]^b[15a/(1-a)]^{s-1}.$$
Indeed the exact product optimum there is asymptotic to the one-layer bound P(n,r) for all joint cuts. Write P(n,r)=(5/2)ⁿbinom(n,r)15⁻ʳ/p(6r,1/6,r). In the ratio P(n−b,r−s+1)/P(n,r), the ratio of modal atoms tends to one by Stirling's formula. The binomial coefficient ratio tends to aˢ⁻¹(1−a)ᵇ⁻ˢ⁺¹ by factorial cancellation. This proves the displayed formula. [Sharp subcritical theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/ab68ab16160d2c205ca0b32d1c8decf3dab426c5/notes/data/pfaffian-number/joint-cut-single-layer-threshold/README.md)

Run `python check.py` to check the exact ten-board constant and the binomial shifts used in the argument.
