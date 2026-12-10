# An exact small linear program for all joint cuts at low precision

For n independently weighted K₃,₃ boards over Z/3ᵗ, let τ(n,t) be the least total of nonnegative weights on signing tuples such that every linear functional detecting the permanent target hits weight at least one. Write r=t−1. If r≥1 and **n≥12r−2**, the full optimum equals that of the product design cuts. It can be computed with at most 6r variables and r+1 rows. At precision nine there is an explicit value for every positive board count.

A local signing has six matching coefficients, up to an overall sign. Ten balanced signings have coordinate sum zero, and six singleton signings have coordinate sum ±4. A tuple is in layer l when it has l singleton labels. Let wₗ be the weight of each tuple on that layer. Local matching permutations act transitively on each signing class, and board permutations act transitively on choices of singleton positions. Averaging an arbitrary weighting over these symmetries preserves feasibility and total cost. Normalizing the induced projective signs does not change cut supports. [Earlier joint-cut model, design and one-board facts](https://github.com/ebyrwa/pequalnp-proofs/blob/41d22b2b7027b21fb8851406afe0ae1520529907/notes/data/pfaffian-number/joint-cuts-sharp-sublinear-precision/README.md)

## A joint functional on a sparse layer

Write B and S for the balanced and singleton labels. Their counts in a one-board functional nonzero on the span H of B dominate (4,2) or (10,1). In particular, if the counts are b and s, then b≥4 and b+6s≥16. The latter inequality is essential when a functional hits just one singleton. The one-board proof is given below.

First consider a bilinear functional nonzero on B×B. Let A be the number of its nonzero balanced pairs. Iterating the one-board bound gives 16≤A≤100. Let p and q be its numbers of nonempty rows and columns on the balanced square. Then pq≥A. Apply b+6s≥16 to every nonempty row and column. If T counts all hits on (B×S)∪(S×B), this gives
$$6T\ge16(p+q)-2A\ge32\sqrt A-2A\ge96.$$
The last step is equivalent to (√A−4)(12−√A)≥0. Thus **at least 16 mixed pairs are hit**.

Now take a functional nonzero on the all-balanced tuples of m boards. If 2l≤m, partition 2l positions into l disjoint pairs. Require one singleton on each pair and a balanced label at every unpaired position. There are at least 16ˡ4ᵐ⁻²ˡ hits obeying those conditions. To see this, fix balanced witnesses on the other groups and apply the pair or single-position lemma. Every hit leaves a functional nonzero on the all-balanced tuples of the remaining groups. Iterate. Under a random permutation of the partition, a particular l-subset of singleton positions satisfies the conditions with probability 2ˡ/binom(m,l). Hence the layer has at least
$$ {m\choose l}4^{m-l}2^l $$
hits. A product of ordinary design cuts attains the count.

## Two ways to certify a weighting

The ordinary cuts use covectors with two negative entries and four positive entries. There are fifteen of them. Each hits four balanced and two singleton labels. The special cut is the all-ones covector and hits the six singleton labels. The target values are two and six, and every nonzero evaluation on a signing is ±4. A product cut with j special factors detects exactly when j<t. Its row weight and the total cost are
$$
M_j(w)=\sum_{l=j}^n {n-j\choose l-j}6^j 4^{n-l}2^{l-j}w_l,\qquad
C(w)=\sum_{l=0}^n {n\choose l}10^{n-l}6^l w_l.
$$

**Sparse layers.** If wₗ=0 for 2l>n, it suffices to check Mⱼ(w)≥1 for 0≤j≤min(r,n). For the proof, choose a singleton z of coordinate sum four. The balanced labels span the sum-zero submodule H, and the target u equals h+(3/2)z for some h∈H. For any joint cut F detecting u⊗⋯⊗u, choose a smallest position set on which inserting z leaves a nonzero restriction to H in the other positions. Its size s satisfies s≤r by expansion of the target and 3ᵗ=0. Any of the 6ˢ singleton choices on those positions still leaves a nonzero restriction on all-balanced tuples. Indeed, each singleton equals a unit multiple of z modulo H, and all the expansion terms with fewer than s copies of z vanish. For each l≥s with 2l≤n the sparse-layer result applies to l−s singleton labels on the remaining n−s boards. Summing gives at least Mₛ(w) weight. This argument also covers the case s>⌊n/2⌋, in which the sparse product-row test is infeasible.

**Neighboring weights.** There is a separate sufficient test that permits dense layers. If wₗ₊₁≤6wₗ for each l, the same product rows certify all cuts. For a functional nonzero on all-balanced tuples, induction gives at least
$$D_m(w)=\sum_{l=0}^m {m\choose l}4^{m-l}2^l w_l.$$
Choose balanced witnesses on the last m−1 boards. At the first board the two possible lower profiles give 4X+2Y or 10X+Y, where X=Dₘ₋₁(w₀,…,wₘ₋₁) and Y=Dₘ₋₁(w₁,…,wₘ). Both are at least 4X+2Y because Y≤6X. The value on zero remaining boards is the sole weight. Fixing the s singleton positions as above gives the assertion.

For the local facts, five balanced columns and z have determinant prime to three. Their basis identifies the balanced span with H. Remove common powers of three from a one-board functional. If its primitive ternary reduction is nonzero on H, its counts of unit evaluations dominate one of the two profiles. The verifier checks every ternary covector. Otherwise the reduction is a nonzero constant covector and hits all six singleton labels by units. The original functional is nonzero on H, so divide its restriction in the balanced basis by its common power of three. This gives a nonzero ternary functional on H. Extend it to the full space. It hits at least four balanced labels, which were therefore nonzero in the original ring.

## The small linear program

A tuple with l singleton labels occurs in eⱼ(l)=binom(l,j)5ˡ⁻ʲ6ⁿ⁻ˡ design rows of type j, with eⱼ(l)=0 for l<j. There are Nⱼ=binom(n,j)15ⁿ⁻ʲ such rows. For a uniform distribution on layer l, the probability of hitting a specified row is eⱼ(l)/Nⱼ. For j>0 its maximum in l is at 6j−1 and 6j when both are available, by consecutive ratios. For j=0 it decreases. Moving any mass above layer 6r−1 down to that layer can only improve every row j≤r, since the two largest values for j=r coincide. Thus the product problem has a solution using only layers 0,…,6r−1 whenever they are available. If n≥12r−2 those layers are sparse. Minimize Σxₗ over those 6r nonnegative layer masses, subject to
$$\sum_{l=0}^{6r-1}e_j(l)x_l\ge N_j\quad (0\le j\le r).$$
The sparse-layer test turns an optimum of this linear program into an optimum for every joint cut.

## Exact answer modulo nine

Let B=(5/2)ⁿ. For 1≤n≤15 put k=⌊n/3⌋ and h=n/3−k. Then
$$ \tau(n,2)=B\big[(1-h)(6/5)^k+h(6/5)^{k+1}\big]. $$
For every n≥15 the formula is
$$ \tau(n,2)= B\,\frac{n}{15}(6/5)^5. $$
The two answers agree at n=15. In particular τ(2,2)=85/12, τ(3,2)=75/4, and the previous large-n equivalence modulo nine is an equality from fifteen boards onward.

To prove the first formula, put a=6/5 and express layer masses as B aˡ yₗ. The two row requirements become Σyₗ≥1 and Σl yₗ≥n/3. The line through (k,aᵏ) and (k+1,aᵏ⁺¹) has slope aᵏ/5 and intercept aᵏ(1−k/5), both nonnegative for k≤5. Its value at every integer l is at most aˡ by convexity. Multiplying the constraints by this intercept and slope proves the bound. Equality is reached by yₖ=1−h and yₖ₊₁=h. For n≥2 every layer of positive mass is sparse. At n=1 the induced per-word weights are both 1/6 and the neighboring-weight test applies. For n≥15, layer five alone, with y₅=n/15, meets both row constraints. The inequality aˡ≥l a⁵/5 holds on all nonnegative integers by the same secant at k=5. It gives the matching lower bound. Layer five is sparse throughout this range.

Run `python verify.py` for an exact arithmetic replay of the local profiles, the mixed-pair bound, the row formulas and the modulo-nine primal and dual certificates.
