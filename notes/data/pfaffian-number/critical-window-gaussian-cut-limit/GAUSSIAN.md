# A rational certificate for the central limiting constant

Let σ²=8/9 and use the density ratio R(x,m)=exp(x²/2−(x−m)²/(2σ²))/σ. A nonnegative measure in m whose integral of R is at least one for every x≤0 gives a primal upper bound by its total mass. Conversely, any finite list of nonnegative row weights dᵢ at xᵢ≤0 with ΣdᵢR(xᵢ,m)≤1 for all real m gives a lower bound Σdᵢ. This is weak duality by integration against any feasible primal measure.

Use the following exact terminating decimals.

| Use | Position | Weight |
|---|---:|---:|
| Primal mean | −0.108398247964 | 0.948899958196 |
| Primal mean | −2.339400731672 | 0.003478863317 |
| Dual row | 0 | 0.907032962120 |
| Dual row | −2.447798979636 | 0.045345859392 |

The raw primal sum is tested on [−8,0]. Its logarithm has second derivative at most 2. Indeed, writing it as a Gaussian factor times a sum of exponentials, the derivative is 1−1/σ² plus the tilted variance of the two slopes m/σ². A variable taking values in [a,b] has variance at most (b−a)²/4. The checker verifies the resulting rational inequality. At grid spacing h=1/1000 the log-sum is at least the smaller endpoint log-sum minus 2h²/8 on every cell. This follows by subtracting a quadratic to obtain a concave function. Rescale the primal masses by the reciprocal of this certified global minimum of the ratio. Cover x≤−8 by adding a Gaussian mixing measure of mean −8 and variance 1−σ² with total mass exp(−32). Its convolution with φσ equals exp(−32)φ(x+8)≥φ(x) there.

For the dual sum, its logarithm as a function of m has second derivative at least −1/σ². This time the tilted variance is nonnegative. Thus the maximum log-sum on a grid cell is at most its larger endpoint plus h²/(8σ²). Both terms are increasing below the smaller of the two row positions and decreasing above the larger. It suffices to check m from −2.448 to zero. Rescale the dual masses by the reciprocal of this upper bound for their maximum.

The checker computes exponentials using fixed-point integer intervals with scale 10⁴⁰. For |z|≤64, it evaluates the exponential series at |z|/64 through degree 32. The remaining tail is at most twice the first omitted term. Six squarings and, for negative z, a reciprocal give the final bounds. Every division rounds outward. Comparisons involving σ use its exact square. The scaled primal plus its far-left tail is below 0.952380; the scaled dual is above 0.952378. The decimal choices only locate the certificate. Its validity follows from the inequalities and the supplied replay.

## Adaptive endpoint certificate

The sharper replay uses means −0.108398247964451 and −2.339400731671894 with weights 0.948899958195179 and 0.003478863316731. The dual rows are 0 and −2.447798979636345 with weights 0.907032962119921 and 0.045345859391989. Set ε=10⁻¹³. The same curvature bounds apply to these rational decimals.

The program starts from unit intervals. It bisects any interval whose endpoint and curvature bounds do not yet certify the primal ratio at least 1−ε or the dual ratio at most 1+ε. It checks all primal intervals in [−12,0] and dual intervals in [−3,0]. The far-left primal supplement has cost exp(−72), by shifting the Gaussian mixing measure to mean −12. The certified lower bound is the sum of the two dual weights divided by 1+ε. The upper bound is the sum of the two primal weights divided by 1−ε, plus exp(−72). These give 0.9523788215118<V(0)<0.9523788215121. The exact comparison needs 107 distinct primal endpoints and 90 dual endpoints. All exponentials use the same outward-rounded integer intervals as the coarser check.
