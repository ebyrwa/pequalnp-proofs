# The integer lattice of all signing columns

On n independently weighted boards the dictionary is the tensor power C^⊗n of the one-board six-by-sixteen matrix C. Its integral column span is a sublattice of Z^(6^n). The Smith normal form measures its index in each independent integer direction.

For 0≤j≤2n let m_j be the coefficient of X^j in (1+4X+X²)^n. The Smith diagonal of the complete signing matrix has m_j entries equal to 2^j. **Adjoining the all-ones permanent target changes exactly n invariant factors.** For each h=1,…,n replace one entry 2^(2h) by 2^(2h−1), and leave the remaining multiset as before. In particular the complete index is 2^(n·6^n), and the target has order 2^n in the quotient lattice.

## One board and arbitrary matching tensors

Let U be the row transformation in the [precision proof](README.md). Its determinant is a unit in Z. After applying U, divide the six rows by the respective diagonal entries of D=diag(1,2,2,2,2,4). All sixteen columns are integral. Six of the resulting columns have determinant ±1, as the short verifier checks. Thus U C has exactly the same integral column span as D. More explicitly, unimodular column operations on the selected six columns turn them into D, and column subtraction then eliminates every other column. Tensoring these equivalences gives the asserted Smith diagonal.

This also tests **any** desired matching-coordinate tensor y over any commutative coefficient ring R. Compute U^⊗n y. For each coordinate α, with w_α the sum of its n local row exponents, its entry must lie in 2^(w_α) R. These conditions are necessary and sufficient because the row and column operations are invertible over R. Over Z/2^t, the number of distinct tensors representable by some signed formula is consequently

$$
   2^{\sum_j m_j\max(t-j,0)}.
$$

For the scaled all-ones target a u^⊗n, the nonzero tested entries are 2^h a in rows with exponent 2h. This recovers the project's criterion 2^h a ∈ 4^h R for all h=0,…,n. [Earlier scaled-target criterion](https://github.com/open-goat/pequalnp-proofs/discussions/156264)

## Adjoining the target

In transformed coordinates the target has value 2^h at each of the binom(n,h) coordinate positions using only the first and last local rows, h of them last. It vanishes elsewhere. In the quotient there is no contribution in the first (unit) diagonal coordinate. For each h>0, the affected cyclic summands all have order 2^(2h). Unimodular subtraction among these identical summands puts the target in just one of them with coordinate 2^h.

It remains to quotient the group with diagonal moduli 2²,2⁴,…,2^(2n) by the element with entries 2,2²,…,2^n. For minor size a, the diagonal-only minors have exponent at least a(a+1). A target minor selecting the target at position h and a−1 other diagonal entries has exponent at least h+a(a−1) when h≥a, and at least a(a+1)−h when h≤a. Nonzero minors using that target column have just one nonzero term in their determinant expansion. The minimum is a² and it occurs at h=a. Therefore the successive Smith exponents are a²−(a−1)²=2a−1. This proves the stated replacement rule.

## Stronger finite precision thresholds

List all original row exponents in nondecreasing order. Denote the s-th one by w_s and the sum of the first s by E_s. The common power of two dividing all target minors of size s has exponent exactly

$$
     E_s-\lfloor w_s/2\rfloor.
$$

For the lower bound, expanding on a target row with h last coordinates gives h plus the sum of the smallest s−1 exponents after excluding one occurrence of 2h. This is E_s+h−min(2h,w_s). Minimizing over h gives the formula. The same value is attained by a minor after unimodular signing-column and row operations, using the requisite diagonal columns and a target entry. Such operations preserve the ideal of minors containing the target when they act only on the signing columns or on the rows. For pure signing minors the common exponent is E_s.

Use these exponents with the original sign-entry Hadamard bound. Including the prime-integral repair on a nonsingular pure-signing minor from the earlier support lemma now gives sharper sufficient thresholds for **full stabilization** at the prime three.

| Boards | Dyadic upper used | h_(Z/3^t) equals h_(Z_(3)) whenever t is at least |
|---:|---:|---:|
| 4 | 154 | 148 |
| 5 | 534 | 648 |
| 6 | 1,810 | 2,855 |

The smaller thresholds 30, 31 and 32 in the precision proof transfer the real lower bounds; they do not determine the full minimum. [Previous finite support stabilization theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/8ae7a9db980ed0a27086b363c74685772c9c70c9/notes/data/pfaffian-number/localized-rates-and-precision-limits/README.md)

Use Python 3.10 or later for both checks.

~~~text
python spectrum.py
python thresholds.py
~~~
