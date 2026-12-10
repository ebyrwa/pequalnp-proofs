# When one layer gives the exact joint-cut bound

Let τ(n,r+1) denote the least total fractional weight meeting all detecting linear cuts for n independently weighted K₃,₃ boards over Z/3ʳ⁺¹. Suppose r≥1 and n≥12r−2. Write k=6r−1 and
$$P=\frac{{n\choose r}15^{n-r}}{{k\choose r}5^{k-r}6^{n-k}}.$$
Then **τ equals P if and only if**
$$ {n\choose r}\ \ge\ 3^r{6r-1\choose r}. $$
For example, the checker computes the first board count at each of nine precisions. At every fixed limiting ratio r/n→a with 0<a<1/16, the same P gives the sharp asymptotic bound. The relative error is at most exponentially small in n, including slopes where the finite values are unequal. At r=o(n) with r positive, equality holds for all sufficiently large n. [Exact sparse-layer reduction for all joint cuts](https://github.com/ebyrwa/pequalnp-proofs/blob/673c8d8949d7a14f1cadeed70f9e86acbd58b283/notes/data/pfaffian-number/sparse-joint-cut-equivalence/README.md) · [Earlier sublinear asymptotic](https://github.com/ebyrwa/pequalnp-proofs/blob/41d22b2b7027b21fb8851406afe0ae1520529907/notes/data/pfaffian-number/joint-cuts-sharp-sublinear-precision/README.md)

## The finite threshold

A signing tuple with l singleton labels occurs in eⱼ(l)=binom(l,j)5ˡ⁻ʲ6ⁿ⁻ˡ product design cuts with j special factors. Put eⱼ(l)=0 for l<j and Nⱼ=binom(n,j)15ⁿ⁻ʲ. Such product cuts detect the target when j≤r. Therefore the fractional bound is at least Nᵣ/maxₗeᵣ(l)=P. The two maximizers are k and k+1. The inequality n≥12r−2 ensures that k is in the sparse range 2k≤n.

Put total weight P uniformly on layer k. A row of type j receives weight mⱼ=P eⱼ(k)/Nⱼ and mᵣ=1. The ratios mⱼ₊₁/mⱼ=3(k−j)/(n−j) decrease in j. Hence the minimum is at an endpoint. The condition m₀≥1 is precisely the binomial inequality above, by multiplying these ratios. If it holds, the sparse-layer theorem gives feasibility for every detecting joint cut.

For necessity, average a putative optimum of weight P over matching and board permutations. Equality in the r-row count forces every positive layer to maximize eᵣ, so only k and k+1 can occur. For fixed total weight, row zero gets its largest weight on the smaller of those two layers, since e₀(l)=5ˡ6ⁿ⁻ˡ decreases. If m₀<1 no such optimum is possible. The finite linear program attains its minimum. This proves strict inequality in all the other cases of the stated range.

## The exponentially small error below the critical slope

Consider any sequence with r/n→a in (0,1/16). The layer-k weighting covers every row j≥J through r, where J=max(0,⌈(3k−n)/2⌉). Indeed, the consecutive ratios there are at most one. If there are uncovered rows, let q be their largest index, so q<J. For q=0 an additional weight (5/2)ⁿ on the all-balanced tuples covers row zero. For q>0 use v=15q/(n−q) and y=2v/(3−v). Give a tuple with l singleton labels weight proportional to yˡ and normalize its q-row to one. The consecutive row ratio is 6y/(4+2y)=v, so the extra weighting covers all j≤q. Its cost is ((15+v)/6)ⁿv⁻ᑫ. The geometric weights can be combined with the sparse core without any assumption on their sum's successive ratios: for any joint cut, fix its least number s of distinguished positions as in the sparse-layer proof. The core contributes at least its own s-row and the geometric weighting contributes at least its own s-row by the neighboring-weight argument. The combined s-row is at least one. Equivalently, in the small linear program any mass above k can be moved down to k before applying the sparse-layer theorem.

Put f(x)=−x log x−(1−x)log(1−x)+(1−x)log15−log6, with the usual endpoint convention. The logarithm of P divided by n tends to f(a). To see this, eᵣ(k)/6ⁿ is the probability at a mode of Binomial(k,1/6), between 1/(k+1) and one. The numerator has the stated entropy estimate by Stirling's formula. For q>0 the logarithm of the supplementary cost is exactly n f(q/n). For q=0 the same expression holds. The limit superior of q/n is at most b=max(0,(18a−1)/2)<a. Since f′(x)=log((1−x)/(15x)) is positive for 0<x<1/16, the supplementary cost divided by P is at most exp(−c n) for some c>0 depending on a, for all sufficiently large n. Finally n≥3k makes every consecutive row ratio at most one and already gives exact equality whenever r=o(n).

Run `python check.py` to reproduce the first exact thresholds, the endpoint test and the finite rational bounds.
