# The critical precision window has a limiting fractional bound

Let τ(n,t) be the optimum fractional cover against all detecting linear tests for n independently weighted K₃,₃ boards over Z/3ᵗ. Write r=t−1 and suppose
$$r=n/16+z\sqrt{15n}/16+o(\sqrt n).$$
Then **τ(n,t)/(8/3)ⁿ has a limit V(z)**. It is a one-dimensional Gaussian optimization problem specified below. At the central precision,
$$\boxed{0.9523788215118<V(0)<0.9523788215121.}$$
For example, this limit applies to t=⌊n/16⌋. At any fixed finite standardized precision z the limit is strictly below one. These are bounds on fractional covers, independent of any conjecture about optimal integer formulas. [Earlier linear-precision rate](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md) · [Exact reduction to product rows near this window](https://github.com/ebyrwa/pequalnp-proofs/blob/673c8d8949d7a14f1cadeed70f9e86acbd58b283/notes/data/pfaffian-number/sparse-joint-cut-equivalence/README.md)

## A finite binomial model

Write b(k,p,j) for the probability of j successes in k independent trials with success probability p. It is zero off the integer range 0,…,k. Normalize all layer masses by (8/3)ⁿ. The exact linear program in this window minimizes Σμₖ subject to
$$ \sum_k \mu_k b(k,1/6,j)\ge b(n,1/16,j)\quad (0\le j\le r),\qquad\mu_k\ge0.$$
Indeed the number of j-type design rows through a tuple with k singletons is 6ⁿb(k,1/6,j), and the number of such rows is 16ⁿb(n,1/16,j). Near the window n≥12r−2 eventually, so the product-row reduction applies. Full uniform tuple weights correspond to K∼Bin(n,3/8). If J conditional on K has distribution Bin(K,1/6), then J∼Bin(n,1/16), so every row is tight. Conditional on J=r, K has the law of r+Bin(n−r,1/3), from the probabilities of the three outcomes at each position.

A finite improvement to the uniform bound comes from setting L=6r−1 and moving the mass from each k>L to L, multiplied by b(k,1/6,r)/b(L,1/6,r). The ratio of those two binomial atoms increases with j in place of r, so every row j≤r retains at least its former weight. If n≥12r−2 this gives the upper bound
$$ \Pr[K\le L]+\frac{\Pr[J=r]}{b(L,1/6,r)}\Pr[K>L\mid J=r]. $$
Here and below we use r≥1 when applying this formula. In the limiting window let σ=√(8/9) and Φ be the standard normal distribution function. The central and local binomial limit theorems give
$$V(z)\ \le\ \Phi(3z)+\sigma e^{-z^2/2}[1-\Phi(2\sqrt2\,z)].$$
This is strictly less than one for each finite z. One direct check uses the limiting uniform mixing distribution: moving means above the mean whose conditional mode is z strictly reduces a positive mass, since the conditional density at z decreases strictly beyond that mode. Equivalently, for y>3z in standardized K coordinates the replacement multiplier is exp(−(z−y/3)²/(2σ²))<1. Testing the single row r also gives V(z)≥σ exp(−z²/2). In particular V(z) is asymptotic to that expression as z tends to minus infinity. Integration of all required rows gives V(z)≥Φ(z), so V(z) tends to one as z tends to plus infinity.

## Passage to a Gaussian problem

Let φ be the standard normal density and let φσ be its centered version with standard deviation σ. Then V(z) is the infimum of ν(ℝ) over finite nonnegative measures satisfying
$$\int \phi_\sigma(x-m)\,d\nu(m)\ge\phi(x)\quad\text{for every }x\le z.$$
The centered Gaussian mixing distribution of variance 1−σ²=1/9 is feasible with mass one. The finite and limiting problems both use nonnegative real weights.

For details of the limit put sₙ=√(15n)/16, x=(j−n/16)/sₙ and m=(k/6−n/16)/sₙ. For x,m in compact intervals, Stirling's formula gives sₙ b(n,1/16,j)→φ(x) and sₙ b(k,1/6,j)→φσ(x−m) uniformly, meaning that the errors at the corresponding lattice points go to zero. In the second expression k(1/6)(5/6)/sₙ² tends uniformly to 8/9. For x in a fixed compact interval the scaled conditional atoms are uniformly small at large |m|. For each j they increase up to k=6j−1 and decrease from k=6j. Outside a fixed wider window their supremum is therefore bounded by the values at its endpoints, whose Gaussian limits tend to zero as the window widens.

For the lower limit, place optimal finite masses at their standardized means m. Their total is at most one. Along any subsequence approaching the lower limit choose a vaguely convergent subsequence, using compactness of measures of bounded mass on compact sets and a diagonal selection. The limiting measure has mass at most that lower limit. For each fixed x<z test the nearest lattice row. Uniform convergence on bounded mean intervals and the preceding tail bound pass the constraint to the limit. The convolution is continuous, so the inequality extends to z. This proves the lower bound by the infimum.

For the upper limit, take a feasible ν and a fixed A with −A<z. Multiply the measure by 1+δ with δ>0. The target density has a positive minimum on [−A,z], giving a strict uniform margin. Truncate ν to a sufficiently large compact interval of means; the removed Gaussian convolutions are uniformly small on this x-interval. The margin persists on a slightly larger interval by continuity. Round the remaining means to the nearest allowed k lattice. Uniform continuity and the compact local limits give all product rows from standardized −A to the moving upper endpoint, for all sufficiently large n.

To cover the lower rows put q=⌊n/16−Asₙ⌋. Positive q occurs eventually. The geometric layer weighting with parameter v=15q/(n−q) covers rows j≤q at cost ((15+v)/6)ⁿv⁻ᑫ. Its normalized cost is exp(−n D(q/n‖1/16)), with D the binary relative entropy, and tends to exp(−A²/2) by Taylor expansion. If necessary choose A large and positive so v≤1. Combining the two product weightings and applying the finite exact reduction covers all joint cuts. Let A increase, then δ decrease to zero, and finally take the infimum over feasible ν. This proves the asserted limit for every sequence in the window. It also implies continuity of V: for a sequence zᵢ→z, choose a sufficiently large board count for each zᵢ to approximate V(zᵢ) within 1/i. The same selected sequence falls in the window at z.

## Numerical certificates

The central interval uses two explicitly listed primal masses and two dual row weights. Every comparison is certified by rational interval arithmetic, including the continuum between grid points. The details are in [the central certificate](GAUSSIAN.md). The finite checker also gives 0.94835446 and 0.97123023 as rounded lower and upper estimates on the normalized value at n=4096, t=257. These finite bounds and the much narrower limiting interval concern different quantities.

Run `python check.py` for the finite rational comparisons. Run `python sharp.py` for the limiting interval. The checkers use only the Python standard library.
