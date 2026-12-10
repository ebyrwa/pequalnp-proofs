# Matrix coefficients cannot approach the fractional cut bound

For a field K and d≥1, represent the six matching coefficients of a permanent by the same identity matrix I_d. Allow one d×d coefficient matrix Aᵢ on each of the sixteen projective signed determinants. Thus in every matching coordinate j the expression must satisfy ΣᵢcᵢⱼAᵢ=I_d. Measure cost by R=Σᵢrank Aᵢ. Equivalently, R is the minimum number of rank-one coefficient matrices after splitting terms. At d=1 this is the usual one-board formula length. The lower bounds below hold for all d, regardless of the matrices' commutation properties.

| Coefficient field | Lower bound for R/d | Ordinary scalar fractional cut optimum |
|---|---:|---:|
| Characteristic three | 20/7 | 5/2 |
| Characteristic other than two or three | 32/11 | 8/3 |

Thus even with arbitrary matrix size the normalized cost is strictly greater than the fractional cut optimum. Over F₃ we also verify that the exact cost at d=2 is eight. There is a strict separation from the usual tensor-power growth rate in characteristic three: the latter is already below 2.637443, whereas 20/7 exceeds 2.85. Here matrix size repeats the same input-output identity. Board count in a tensor power forms a product of independent permanents. [Fractional optima over fields](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md) · [Certified ternary tensor growth rate](https://github.com/ebyrwa/pequalnp-proofs/blob/c42b89988487aadfdc787523e464b179379bf4a0/notes/data/pfaffian-number/ternary-branch-substitution-rate/README.md)

## Three cuts give a matrix rank inequality

For a covector f detecting the target u, let S_f be its support on the signing labels and put δ_f=Σᵢ∈S_f rank Aᵢ−d. Applying f to the matching identities and dividing by f(u) gives an identity decomposition with matrices Aᵢ multiplied by nonzero field scalars. Hence δ_f≥0.

Suppose a label c belongs to both S_f and S_g, and another detecting cut h has S_h⊆(S_f∪S_g)∖{c}. Then
$$\operatorname{rank} A_c\le\delta_f+\delta_g.$$
To see this, factor Aᵢ=UᵢVᵢ with Uᵢ of full column rank and Vᵢ of full row rank rᵢ. For cut f assemble the scaled Uᵢ as block columns U and the corresponding Vᵢ as block rows V. They satisfy UV=I_d. The operator I−VU is a projection of rank δ_f. Its block row c restricted to all columns except c contains the matrices V_cUᵢ up to nonzero scalars and signs. Their combined column space has dimension at most δ_f. Applying the same argument to g gives a second space of dimension at most δ_g. Left multiplying the identity decomposition from h by V_c puts the entire image of V_c in the sum of these two spaces. This proves the inequality.

The proof uses only ranks and the displayed cut configuration. A related qualitative argument for exact projectors on edges of K₅ appears in the quantum perfect matching literature. The rank inequality here allows nonzero slack, general matrices, and the actual signing labels. [Cui, Mančinska, Nezhadi and Roberson, *Quantum Perfect Matchings*, Lemma 6.5](https://arxiv.org/abs/2502.05136)

## The local configurations

An ordinary design covector has two negative entries and four positive entries. It detects u with value two, and hits four balanced labels and two singleton labels. Its hit values are ±4. The special all-ones design covector hits the six singleton labels, has the same hit magnitudes, and has target value six. A balanced signing has three positive entries and three negative entries.

For the balanced signing c=(1,1,1,−1,−1,−1) use
$$f=(1,1,1,1,-1,-1),\quad g=(1,-1,-1,1,1,1),\quad h=(1,0,0,1,0,0).$$
Both f and g are ordinary, and h has target value two. For the singleton c=(1,1,1,1,1,−1) use
$$f=(1,1,1,1,1,1),\quad g=(1,1,1,1,-1,-1),\quad h=(0,0,0,0,1,1).$$
Here f is special and g ordinary. Direct evaluation, included in the checker, gives the required support containments in both cases. Any signing in the same class follows by a permutation of the matching positions and an overall sign. All required nonzero evaluations are powers of two up to sign, apart from f(u)=6 in the singleton configuration.

Take the direct sum of a feasible family over all matching-coordinate permutations. Normalize projective signs afterward. This multiplies its dimension and cost by the same factor and gives a common rank b on each balanced label and s on each singleton label. In the following calculation denote the enlarged dimension by d. An ordinary cut has slack 4b+2s−d. The balanced-label inequality gives
$$7b+4s\ge2d.$$
Since R=10b+6s≥(10/7)(7b+4s), this gives the characteristic-three bound and applies in all odd characteristics. When the special cut detects as well, its slack is 6s−d and the singleton-label inequality gives
$$4b+7s\ge2d.$$
Multiply the first inequality by 46/33 and the second by 2/33. The sum gives R≥32d/11, as claimed. The same proof works in characteristic zero. In characteristic two all signings equal the target and the exact cost is d by the rank triangle inequality.

## An exact two-dimensional check over F₃

Cost at most seven requires at most seven nonzero signing labels. Fewer than four cannot support the scalar target: taking any diagonal entry would give such a scalar formula, contrary to the one-board minimum. Enumerate supports of sizes four through seven up to the action of all 720 matching permutations. For each support, row reduction solves the scalar target system, including its homogeneous kernel. Every matrix solution is obtained by replacing the particular scalar solution with that scalar times I₂ and its kernel parameters with arbitrary two-by-two ternary matrices. There are 81 choices per free matrix. The verifier checks every resulting rank sum, ignoring zero matrices already covered by smaller supports. No solution costs less than eight. A four-term scalar formula tensored with I₂ attains eight.

Run `python verify.py` for the cut inequalities and witnesses. Run `python two.py` for the two-dimensional exhaustive check.
