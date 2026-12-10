# The exact fractional cut bound modulo 27 on every board count

Consider the product of the permanents of n independently weighted K₃,₃ boards over Z/27. Let τ(n,3) be the least total nonnegative fractional weight on signing tuples meeting every detecting linear cut. The following three formulas give its exact value. Write B=(5/2)ⁿ and a=6/5.

- For 1≤n≤28, set k=⌊(n+2)/3⌋, h=(n+2)/3−k, u=n(1−h)/(3k), and v=nh/[3(k+1)]. Then τ/B=1−u−v+u aᵏ+v aᵏ⁺¹.
- For 29≤n≤31, set v=(binom(n,2)/9−45)/10. Then τ/B=(1−v)a¹⁰+v a¹¹.
- For n≥32, τ=binom(n,2)15ⁿ⁻²/[55·5⁹·6ⁿ⁻¹¹].

For example, the five-board value is 116375/864. The formulas describe the fractional relaxation. They do not determine the shortest actual signed-determinant formula. [Joint-cut model and the sparse-layer certificate](https://github.com/ebyrwa/pequalnp-proofs/blob/673c8d8949d7a14f1cadeed70f9e86acbd58b283/notes/data/pfaffian-number/sparse-joint-cut-equivalence/README.md) · [Exact threshold for the highest row](https://github.com/ebyrwa/pequalnp-proofs/blob/ab68ab16160d2c205ca0b32d1c8decf3dab426c5/notes/data/pfaffian-number/joint-cut-single-layer-threshold/README.md)

## A moment problem for every precision

At modulus 3ʳ⁺¹, put total weight B aˡyₗ uniformly on signing tuples with l singleton labels. Other labels are balanced. A product design row with j special factors hits weight
$$\frac{3^j}{{n\choose j}}\sum_l {l\choose j}y_l.$$
This follows by dividing its layer incidence counts by the number of rows of its type. The product-design problem is thus to minimize BΣaˡyₗ subject to yₗ≥0 and Σbinom(l,j)yₗ≥binom(n,j)/3ʲ for 0≤j≤min(r,n). A dual certificate is a polynomial p(l)=Σdⱼbinom(l,j) with dⱼ≥0 and p(l)≤aˡ on all integers 0≤l≤n. It gives the lower bound BΣdⱼbinom(n,j)/3ʲ on every joint-cut cover.

The program solves this dual by the rational simplex method. It also recovers primal weights from the reduced costs of the slack variables. It then checks both sets of inequalities and equality of costs directly with fractions. Correctness of each certificate depends only on the final inequalities. The program checks all layer indices through n, including any omitted from the calculation because they were dominated.

## Joint feasibility modulo 27

For n≥32 the exact single-layer criterion applies since binom(32,2)≥9 binom(11,2). For the finite range 1≤n≤31 the verifier reconstructs and checks certificates for the first two formulas. Except at n=5, the optimal per-word weights either have support only on layers 2l≤n or satisfy wₗ₊₁≤6wₗ. In both cases the earlier joint-cut theorem proves feasibility for every detecting functional.

At n=5 multiply the per-word weights by 27648. Their values from zero through five singleton labels are (7,0,6,4,0,0). For a detecting joint cut, take the least s≤2 distinguished positions as in the sparse-layer proof. Each assignment of singleton labels on those positions leaves a functional nonzero on the all-balanced tuples of the other boards. When s=1 or s=2, all used residual layers have 2(l−s)≤5−s. The sparse-layer count proves the required product-row lower bound.

For s=0 the layer-zero contribution is at least 7·4⁵ by the all-balanced bound. To count the other layers, split the five positions into two pairs and a single position. On each pair require exactly one singleton. The mixed-pair theorem gives at least 16 hits per pair when later balanced witnesses are fixed. On the remaining position use weight 15 for a balanced label and 10 for a singleton label. The possible one-board profiles (4,2) and (10,1) both give weight at least 4·15+2·10=80. Hence each partition contributes weight at least 16²·80. Average over all permutations. The coefficients of the polynomial (2x)²(15+10x) are 60 and 40 on degrees two and three. Equivalently, exactly four singleton-position subsets of each such size meet the paired requirements, out of ten possible subsets. The averaged per-word weights on layers two and three are therefore six and four. The total lower bound is 7·4⁵+16²·80=27648, as required.

Run `python verify.py` to check the exact optima and the five-board calculation. The accompanying moment solver uses only the Python standard library and also accepts other values of r.
