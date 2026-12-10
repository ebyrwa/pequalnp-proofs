# One correction for the whole signed-determinant formula

Over Z/3^t, the product of the permanents on n independently weighted copies of K₃,₃ has a shorter signed-determinant formula than over the reals for every **t ≥ 2 and n ≥ 685(t−1)−40**. For fixed small moduli the following sufficient thresholds are smaller.

| Modulus | Previous sufficient board count | New sufficient board count |
| ---: | ---: | ---: |
| 9 | 544 | **531** |
| 27 | 1,204 | **1,186** |
| 81 | 1,873 | **1,852** |
| 243 | 2,551 | **2,522** |
| 729 | 3,232 | **3,196** |
| 2,187 | 3,913 | **3,872** |
| 6,561 | 4,597 | **4,550** |

The earlier uniform threshold was 692(t−1). The construction uses ebyrwa’s 184-term characteristic-three formula and its dyadic lifting data. The underlying independent-board problem is due to Pant and Singh. [Original 184-term construction](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Dyadic transfer and initial formulas](https://github.com/ebyrwa/pequalnp-proofs/blob/68477c9e7215bb15cb84c45edbcd2d6340d8a7e1/notes/data/pfaffian-number/four-board-prime-power-transfer/README.md) · [Previous finite thresholds](https://github.com/ebyrwa/pequalnp-proofs/blob/608386e2b58e917df757a64f12e3d7750fe20aba/notes/data/pfaffian-number/prime-power-finite-thresholds-6561/README.md) · [Pant and Singh](https://arxiv.org/abs/2609.22928)

## The tensor identity

Let u be the six-entry all-ones matching vector. Let B₀,…,B₉ be the ten balanced signing labels, normalized with first entry one. The grouped 184-term witness gives ten four-board tensors Tᵢ. The verifier checks that Bᵢ ↦ Tᵢ defines a linear map on the balanced dyadic space. Extend it to all six coordinates by setting T(z) = 0 for the singleton signing z = (1,1,1,1,1,−1). The six basis vectors used by the verifier have an inverse with a power-of-two denominator.

Put C = u^⊗4 − T(u). For every n ≥ 4 there is an exact identity

    u^⊗n = (I^⊗(n−4) ⊗ T)(u^⊗(n−3)) + u^⊗(n−4) ⊗ C.

This identity pays for one correction to the whole tensor. It also allows the shorter formula for the independent factor u^⊗(n−4) to be chosen separately at each remaining precision. The ten balanced images of T use the raw signed words from the original formula. Every coefficient in the supplied expansion of C is divisible by three.

The first digit uses **178 words**, of which 150 have a balanced final label. To see how the other 28 arise, project the final coordinate onto the z direction along the balanced hyperplane. The projection of u is (3/2)z. All the raw Tᵢ have balanced final coordinates. Thus the z component of C is exactly (3/2)u^⊗3 ⊗ z. The known 28-term three-board formula supplies this part of the first digit. The verifier checks the full identity, including all signs and higher digits, in 1,296 basis coordinates.

## Counting terms

Write Qᵢⱼ for the number of raw outputs marked j from input i. Its extra row and column for z are zero. Let Dₑⱼ count correction words ending in label j whose coefficient has 3-adic valuation e. All denominators are powers of two. An output of valuation e uses the independent prefix only modulo 3^(t−e), and vanishes if e ≥ t. Therefore a feasible row of final-label counts for n boards and precision t has entries

    f(n,t)ⱼ = Σᵢ f(n−3,t)ᵢ Qᵢⱼ + Σ_{1≤e<t} h(n−4,t−e) Dₑⱼ.

Here h is the lowest total among the available constructed rows. Every row comes from applying the tensor identity to a particular marked formula. The separate h values may use different formulas. Paths that subsequently cancel can only reduce the term count.

The verifier checks four dyadic starting formulas on one through four boards. At precision one it also checks the 184-term and 490-term starting formulas directly on all matching coordinates before using their label counts. The 490-term edge witness uses the published seven-term star substitution. [Characteristic-three star discussion](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

## Uniform precision bound

For an exact dyadic formula assign a term of valuation e the weight x^e, with x = 1/695, before grouping identical words. Set z₀ = 2641312858/10⁹ and aⱼ = Σₑ Dₑⱼ x^e. The verifier supplies eleven positive integers Wⱼ with sum S satisfying

    z₀^(−3) Σᵢ Wᵢ Qᵢⱼ + z₀^(−4) S aⱼ ≤ Wⱼ.

For each of n = 28, 29, 30, 31 the verifier finds a row of weighted counts bounded coordinatewise by (153/100) z₀^n Wⱼ/S. The identity and the displayed inequality propagate these bounds to all larger n. The total weight is at most (153/100) z₀^n. Every term surviving modulo 3^t has weight at least 695^(−(t−1)).

For n ≥ 10 the published real lower bound is 41046·(8/3)^(n−10). The two exact inequalities checked in the program are 695·(z₀/(8/3))^685 < 1 and (153/100)·((8/3)/z₀)^40 < 41046/(8/3)^10. Together they imply the uniform threshold above. The finite checker covers every board count from each table entry through the point where the uniform estimate applies. [Real lower bound and its independent-board extension](https://github.com/ebyrwa/pequalnp-proofs/blob/7896472f65c2a207a68b73dd1c9046b581a39b90/notes/data/pfaffian-number/dyadic-ten-board-195745/README.md)

## Replay

Run both commands from this directory with Python 3.10 or later. They use the standard library.

    python uniform.py
    python thresholds.py

The first command checks the uniform bound. The second checks all seven finite thresholds and the characteristic-three comparison from six boards.
