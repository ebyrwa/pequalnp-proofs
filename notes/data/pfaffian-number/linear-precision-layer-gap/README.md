# More than a factor of two at the critical precision slope

For n independent K₃,₃ boards over Z/3ᵗ, let h(n,t) be the minimum signed-determinant formula length. Let τ(n,t) be the best fractional covering bound using all detecting linear cuts. For **every** sequence with liminf t/n ≥ 1/16,

$$
\liminf_{n\to\infty}h(n,t)/\tau(n,t)
\ \ge\sqrt{8/9}\;(41046)(3/8)^{10}>2.12817.
$$

The conclusion includes sequences approaching 1/16 from below. If liminf t/n ≥ 49/800, the ratio is at least 1.13351 in the limit inferior. At exactly t=n/16, finite examples give a ratio greater than 1.32167 on 16,384 boards, 1.87653 on 65,536 boards, and 1.95432 on 100,000 boards. [Fractional covering model](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md) · [Earlier central-limit comparison](https://github.com/ebyrwa/pequalnp-proofs/blob/14c0e24a54065bd79a73652855429617f942a931/notes/data/pfaffian-number/critical-precision-formula-cut-gap/README.md)

## Counting one layer of contractions

Suppose that on b boards a target scalar of additive order at least 3ˢ needs at least A terms in any Z/3ᵗ where that order is possible. Put m=n−b. Contract exactly j≤t−s of the first m boards with the all-ones covector, and the others with ordinary design covectors. There are C(m,j)15^(m−j) such sequences. Each leaves the scalar 2ᵐ3ʲ on the remaining b boards, so at least A terms survive.

A term whose first m labels include k singletons occurs in C(k,j)5^(k−j)6^(m−k) such sequences if k≥j. For j≥1 and m≥6j this multiplicity is largest at k=6j−1 or 6j. This follows by taking the ratio at adjacent k. Write P(m,j) for the number of sequences divided by this largest multiplicity. Double counting gives h(n,t)≥A·P(m,j). The argument applies without changing the original coefficients or dividing them by three. [One-layer count and the fractional upper bound](https://github.com/ebyrwa/pequalnp-proofs/blob/41d22b2b7027b21fb8851406afe0ae1520529907/notes/data/pfaffian-number/joint-cuts-sharp-sublinear-precision/README.md)

## Comparison at linear precision

Write B(N,p,r)=C(N,r)pʳ(1−p)^(N−r) and V(N,r)=(5/2)ᴺ C(N,r)15^(−r). Then P(m,j)=V(m,j)/B(6j,1/6,j). Put q=min(t−1,⌊n/16⌋) and assume q/n tends to a>0. Set d=s−1 and j=q−d. For sufficiently large n, the layer exists and m≥6j. The earlier exponential weighting bounds τ(n,t) above by (1+o(1))V(n,q)/B(n,q/n,q). For t−1≤n/16 this bound holds with factor one. Above that slope the universal bound is (8/3)ⁿ. With q=⌊n/16⌋, the ratio of V(n,q)/B(n,q/n,q) to (8/3)ⁿ tends to one. Indeed its logarithm is −n times the binary relative entropy of q/n with respect to 1/16, and the rounding changes q/n by at most 1/n.

For fixed b and d the ratio C(n−b,q−d)/C(n,q) tends to aᵈ(1−a)^(b−d), by factorial cancellation. This formula also holds when d>b. Stirling's formula gives

$$
\frac{B(n,q/n,q)}{B(6j,1/6,j)}
\ \longrightarrow\ \sqrt{\frac{5}{6(1-a)}} .
$$

Consequently the limit inferior of h/τ is bounded below by

$$
 A\left(\frac{2(1-a)}5\right)^b
 \left(\frac{15a}{1-a}\right)^{s-1}
 \sqrt{\frac{5}{6(1-a)}} .
$$

At a=1/16 the precision penalty disappears for every fixed seed. The ten-board seed (b,A,s)=(10,41046,36) gives the first headline bound. More generally, for every fixed b there exists a finite s for which A can be taken equal to the real b-board minimum. Thus if the real exponential rate is strictly greater than 8/3, then h/τ tends to infinity whenever liminf t/n≥1/16. The numerical comparisons here hold unconditionally. [Transfer of each fixed real seed and the ten-board data](https://github.com/ebyrwa/pequalnp-proofs/blob/14c0e24a54065bd79a73652855429617f942a931/notes/data/pfaffian-number/critical-precision-formula-cut-gap/README.md)

For the four-board seed (4,113,30) the displayed expression increases throughout 0<a≤1/16. Its dependence on a is proportional to a²⁹(1−a)^(−51/2). At a=49/800 its value exceeds 1.13351. Applying the result along convergent subsequences of q/n proves the lower bound under the stated limit inferior condition. [Four-board scalar theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/README.md)

## Conditional polynomial growth

Write H for the real exponential rate and B=8/3. If H>B, the gap grows at least polynomially when t≥n/16−C√n for any fixed C. Specifically,

$$
\liminf_{n\to\infty}\frac{\log(h(n,t)/\tau(n,t))}{\log n}
\ \ge\ \tfrac12\bigl(1-\log B/\log H\bigr).
$$

If t≥n/16+c $n^\gamma$ for some fixed c>0 and 1/2<γ≤1, the same lower estimate holds with γ in place of 1/2.

To see this, choose ε>0 and put b=⌊ρ log n/log(H+ε)⌋. Take 0<ρ<1/2 in the first case and 0<ρ<γ in the second. Let A be the real minimum on b boards. By submultiplicativity and the definition of H, for large n we have $H^b\le A\le(H+\varepsilon)^b\le n^\rho$. Each nonzero target minor needed to transfer this count has size at most A and absolute determinant at most A^(A/2) by Hadamard's inequality. Therefore a precision s of order O(A log A) suffices for the scalar transfer. In the first case s=o(√n). In the second case s=o($n^\gamma$).

Use the finite binomial inequality from the preceding central-limit proof on m=n−b boards. When t≥n/16−C√n the probability of at most t−s exceptional cuts is bounded below by a positive constant, by the binomial central limit theorem. Under the stronger assumption it tends to one, since the displacement above the mean dominates √n. In either case h/τ is at least a positive constant times A/Bᵇ, hence times (H/B)ᵇ. Taking logarithms, letting ρ increase to 1/2 or γ and then letting ε decrease to zero gives the exponents above. [Finite binomial inequality and scalar transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/14c0e24a54065bd79a73652855429617f942a931/notes/data/pfaffian-number/critical-precision-formula-cut-gap/README.md)

## Replay

Run `python check.py` with Python 3.10 or later. It checks each finite comparison with exact integers and compares the squares of the limiting constants as rational numbers.
