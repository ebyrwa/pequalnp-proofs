# Small contractions transfer real lower bounds to powers of three

For the unscaled target on independent K₃,₃ boards the following lower bounds hold. The precision exponent t is the exponent in the coefficient ring Z/3^t.

| Boards | Required terms | Sufficient t |
|---:|---:|---:|
| 4 | 113 | 30 |
| 5 | 303 | 31 |
| 6 | 811 | 32 |

These thresholds also hold in any commutative ring in which two is invertible, for a target scalar whose finite additive order is divisible by the indicated power of three. An infinite-order scalar satisfies all three lower bounds. Each extra board costs only one additional ternary digit here because the proof passes through short contracted formulas. Applying the unsigned size estimate to the whole candidate supports previously gave the sufficient exponents 173, 598 and 1,962. [Field incidence proof and cold replay](https://github.com/ebyrwa/pequalnp-proofs/blob/37a31a7d97be7752246fe4bc062309a2672be3e3/notes/data/pfaffian-number/field-lower-113-303-811/README.md) · [General high-precision stabilization](https://github.com/ebyrwa/pequalnp-proofs/blob/8ae7a9db980ed0a27086b363c74685772c9c70c9/notes/data/pfaffian-number/localized-rates-and-precision-limits/README.md)

## A support test that allows zero divisors

Let A be an integer matrix of signing columns and let the integer target vector be u. If u is outside the rational column span, then for r=rank_Q(A) there is a nonzero (r+1)-row minor Δ of [A | u] using the target. Given an equality A c=a u in any commutative ring, multilinearity of the determinant gives Δa=0: substituting Ac into the last column yields only zero (r+1)-row minors of A. Thus every power of three dividing the additive order of a divides Δ. If a has infinite order, such a nonzero Δ is impossible. This argument allows arbitrary ring coefficients c and never divides them by three.

## Extra powers of two in all the minors

On the six matching coordinates apply this integer row transformation. Keep row zero, replace rows one through four by their differences with row zero, and replace the last row by the sum of all six rows minus four times row zero. The transformation is unimodular. On a signing column the six outputs are divisible respectively by powers of two with exponents 0,1,1,1,1,2. On the all-ones target the outputs are (1,0,0,0,0,2).

Take the tensor power of this transformation over n boards. Its row exponents on signing columns form the multiset of sums of n choices from (0,1,1,1,1,2). In the target column, a row can be nonzero only if all its choices were first or last; with h last rows it has value 2^h and its signing-column row exponent is 2h. For a target minor of size s, remove one occurrence of 2h from the multiset and sum the smallest s−1 remaining exponents. Add h, then minimize over 0≤h≤n. Call the resulting integer e(n,s). Expanding the minor along the target column shows divisibility by 2^e(n,s) after transformation. Cauchy–Binet applied to the integral inverse row transformation gives the same divisibility before transformation. Hadamard's bound there uses the original entries ±1, giving |Δ|≤s^(s/2).

The replay compares 3^(2d) 4^e(n,s) and s^s for every relevant s. On three boards d=29 suffices for every support of at most 42 labels. The largest tested minor has size 43 and e(3,43)=71. On two boards d=6 suffices for every support of size at most 12. Hence a contracted target whose order contains the specified power of three, represented on such a short support, is also representable over the rationals on a subset of that same support. Projected coefficients and even their number need not be preserved.

## Reusing the field incidence proof

The sixteen design cuts and all 127 masks in the four- through six-board replay can be realized by integer covectors whose target value is nonzero and is divisible by three at most once. The certificate checks the actual matching columns and every one of the 127 masks. Of those cuts, 96 preserve the full exponent and 31 can lose one digit. The larger weighted mask 27030 used in the uniformity test is included. Some surviving summands may cancel, so a cut mass always bounds the number of terms remaining from above. [Uniformity and incidence details](https://github.com/ebyrwa/pequalnp-proofs/blob/10df56d005a59b5f84735a944c3897fa77649b4d/notes/data/pfaffian-number/field-four112-five302/UNIFORM.md)

On four boards start with exponent 30. Every first-axis contraction has exponent at least 29. A contraction with at most 42 raw terms therefore admits a rational formula on those raw positions. It follows that every such three-board slice has at least 41 terms, and at mass 41 each opposite axis must have at least 22 singletons. The known rational lower bound is 41, so there cannot be any loss of support in the 41-term case. For a cut of larger mass, the weaker demand of 13 singletons on each opposite axis follows by an additional all-ones contraction. A violation would give a two-board formula on at most 12 raw positions with remaining exponent at least 28, more than the six required by the minor test.

These are the local demands used by the field proof that lengths below 112 are impossible and that length 112 would require seven copies of every label on every axis. In the latter case all sixteen design cuts have mass 42. One has at most 47 singleton occurrences across its three other axes, and no label of multiplicity greater than seven. A rational lift using fewer than 42 terms is impossible: it would have to use exactly 41, with at least 22 singletons per axis. A rational lift using all 42 terms is excluded by the published histogram and signed-line proof on precisely these margins. The rational coefficients can be chosen independently in the different short slices.

On five boards start with exponent 31. Each design slice needs at least 113 terms by the preceding argument. The incidence test therefore requires at least 303 terms. At length 303 it forces the marginal with one 18 and fifteen 19s on every axis. This equality statement uses only integer cut masses.

On six boards start with exponent 32. Each one-axis slice must have at least 303 terms. Slices attaining 303 have the stated marginal. Each double cut used in the last compatibility test leaves target exponent at least 30, so it must contain at least 113 terms. The previous integer replay rules out lengths through 810 from exactly these demands. Thus the sixth board requires at least 811 terms.

## Replay

Use Python 3.10 or later. The checker reads the 127 covectors and recomputes every minor-size bound with integers.

~~~text
python check.py
~~~

The heavy integer enumeration is in the field proof linked above.

The same row transformation determines the full Smith normal form of the signing dictionary, with and without the permanent target. It gives an integrality test for every matching tensor and improves the full stabilization thresholds on four, five and six boards. [Integer lattice and exact determinantal divisors](SMITH.md)
