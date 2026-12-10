# The sharp leading constant for all joint cut bounds at sublinear precision

A detecting cut is a linear functional on all matching coordinates whose value on the permanent target is nonzero in R=Z/3^t. The fractional covering problem assigns nonnegative real weights to signing tuples. Each detecting cut must hit tuples of total weight at least one. Let τ(n,t) denote the least total weight. Any signed-determinant formula is a feasible integral cover. Put r=t−1. If r>0 and r=o(n), put k=6r−1 or k=6r. Then

$$
\tau(n,r+1)=(1+O(r/n))\,
 (5/2)^n {n\choose r}\,
 \frac{(2/5)^r}{{k\choose r}(5/6)^{k-r}}.
$$

The two choices of k give the same expression. This equivalence also holds as the precision grows with the number of boards, as long as r/n tends to zero. Thus the ordinary product design cuts give the correct leading constant even among all joint linear cuts. Modulo nine this is

$$
 \tau(n,2)\sim \tfrac1{15}(6/5)^5\,n(5/2)^n.
$$

Over F₃ the exact value is (5/2)^n for every n. These are bounds on the fractional relaxation. The actual minimum number of signed determinants may be larger. [Earlier joint-cut theorem and signing design](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md)

## Exact product-design calculation

There are ten balanced one-board labels B and six singleton labels S. Each of the fifteen ordinary covectors hits four B and two S. The all-ones covector hits all S and no B. An ordinary covector evaluates to two on the target; the all-ones covector evaluates to six. An ordinary cut contains each balanced label six times across the design and each singleton label five times. All nonzero evaluations on signing labels are units.

Sum the inequalities for all product cuts with exactly r all-ones factors. There are binom(n,r)15^(n−r) of them. A tuple with k singleton labels lies on exactly binom(k,r)5^(k−r)6^(n−k) of these cuts if k≥r, and on none if k<r. The maximum occurs at k=6r−1 or 6r whenever both are available, by the ratio of consecutive terms. Dividing the number of constraints by this maximum gives the displayed expression without its error factor. Denote that lower bound by P.

For n≥3k, uniform weights of total P on the tuples with exactly k singletons satisfy **all product design cuts**. Equality holds on cuts with exactly r all-ones factors. For the uniform distribution on this set of tuples, the probability of hitting a specified product row with j such factors is proportional to binom(n−j,k−j)6^j 2^(k−j)4^(n−k). Its successive ratio is 3(k−j)/(n−j), at most one. Hence the smaller values of j are covered. This gives an exact finite optimum for the product design problem.

## A lower bound on the support of a joint cut

Let H be spanned by the balanced signing columns inside R⁶. It is the sum-zero submodule. Five balanced columns and z=(1,1,1,1,1,−1) form a basis over R. The checker verifies this by computing the determinant. Each singleton is a unit multiple of z modulo H because its coordinate sum is ±4 and z has sum four. The target u satisfies u=h+(3/2)z with h in H.

First count the supports of functionals that are nonzero on the all-balanced tuples. Put D(0,0)=1 and D(m,l)=0 outside 0≤l≤m. Set

$$
 D(m,l)=\min\{4D(m-1,l)+2D(m-1,l-1),\;10D(m-1,l)+D(m-1,l-1)\}.
$$

Any m-board functional nonzero on the all-balanced tuples hits at least D(m,l) tuples with exactly l singleton labels. To see this, fix remaining balanced labels witnessing a nonzero restriction to H on the first board. This one-board functional hits at least four balanced labels and at least one singleton. If it hits only one singleton, it hits all ten balanced labels. Each hit leaves a functional nonzero on the remaining all-balanced tuples, proving the recurrence by induction.

For the local claim, remove any common power of three from the coefficients, lowering the modulus accordingly. If the primitive reduction is nonzero on H modulo three, its numbers of unit balanced and singleton evaluations dominate either (4,2) or (10,1). The checker tests all 728 nonzero ternary functionals. If the reduction vanishes on H, it is a nonzero multiple of the all-ones covector and hits all six singleton labels by units. Its restriction to H over R is still nonzero by hypothesis. Divide out any common power of three in the coordinates of this restriction in the balanced basis. The resulting nonzero functional on H modulo three extends to R⁶ modulo three and hits at least four balanced labels. Those labels gave nonzero evaluations in the original ring.

Now consider any detecting joint cut F. Choose a smallest set A of positions such that F restricted to z on A and H on the complement is nonzero; write s=|A|. The expansion of F(u^⊗n) using u=h+(3/2)z shows s≤r. Put any actual singleton labels on A. Modulo H each is a unit multiple of z. After expanding the multilinear expression on the remaining all-balanced tuples, all terms involving fewer than s copies of z vanish by minimality. Thus every one of the 6^s choices leaves a nonzero restriction on the remaining all-balanced tuples. For k≥r the support on the sphere of k singleton positions is consequently at least

$$
    \min_{0\le s\le r}6^s D(n-s,k-s).
$$

Uniform weights with total binom(n,k)6^k10^(n−k) divided by this last quantity therefore cover **every** detecting joint cut. These lower and upper bounds are computable with integers for each finite n.

## A finite bound uniform in the precision

Write d(m,l)=D(m,l)/(4^(m−l)2^l). For m>0 and 0≤l≤m we have

$$
 d(m,l)\ge {m\choose l} \max(0,1-4l/m)^2 .
$$

Here are the details of the induction. The cases l=0 and 4l≥m are immediate. In all other cases put p=l/m and a=m−4l, a positive integer. After dividing the two branches by binom(m,l), the first branch averages the preceding bounds with probabilities 1−p and p. The two remaining singleton fractions are l/(m−1) and (l−1)/(m−1); their mean is p. Convexity of the function x ↦ max(0,1−4x)² therefore proves the bound for that branch. For the second branch it is enough to check

$$
 \tfrac52(1-p)(a-1)^2+\tfrac12p(a+3)^2\ge a^2,
$$

because the left uses denominator (m−1)² and the desired bound uses m². After subtracting a² the result is affine in p. For a≥3 its values at p=0 and p=1/4 are respectively (3a²−10a+5)/2 and a²−3a+3, both nonnegative. At a=1 and a=2 the expressions are −1+8p and −3/2+10p. Here l≥1 gives p≥1/6. This proves the induction for both branches.

For k=6r−1 or 6r and n>4k, apply the estimate with m=n−s and l=k−s. Its penalty factor is at least (1−4k/n)². The remaining support factors are proportional to 3^s binom(n−s,k−s). Their successive ratio is 3(k−s)/(n−s), at most one. Thus s=r gives the weakest bound. The resulting all-joint cover of total weight at most P/(1−4k/n)² proves the asserted uniform asymptotic for every r=o(n). The finite recurrence often gives a better numerical bound.

For growing r=o(n), Stirling's formula yields a second form,

$$
 \tau(n,r+1)\sim (5/2)^n {n\choose r}15^{-r}\sqrt{5\pi r/3}.
$$

Indeed the probability that a binomial random variable with 6r trials and success probability 1/6 equals r is asymptotic to 1/√(5πr/3).

## A constant-factor bound up to precision slope 1/16

For every integer 1≤r≤n/16, the total of the best joint fractional cover is between P and √(6/5)P. Here P is the explicit one-layer lower bound above, which remains valid for all of this range. To check the upper bound, let b(N,p) denote the probability of exactly r successes in N independent trials of success probability p. Put A=(5/2)^n binom(n,r)15^(−r). The lower bound is P=A/b(6r,1/6). The exponential weighting of the earlier joint-cut theorem, evaluated at v=15r/(n−r), gives the upper bound A/b(n,r/n).

For N>r the logarithm of b(N,r/N) divided by its Poisson limit e^(−r)r^r/r! is the left Riemann sum of log(1−x/N) on [0,r] with mesh one, minus its integral. The error is nonnegative by monotonicity. Concavity bounds it above by half the difference of the endpoint values, namely log(N/(N−r))/2. Thus the denominator b(n,r/n) is at least the Poisson probability, while the numerator b(6r,1/6) is at most √(6/5) times that probability. [Exponential weighting valid on all joint cuts](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md)

## Replay

Use Python 3.10 or later to run the local classification and the finite bounds.

~~~text
python cuts.py
~~~
