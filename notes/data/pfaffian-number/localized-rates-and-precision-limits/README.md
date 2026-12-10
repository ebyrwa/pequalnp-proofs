# The board-count and precision limits give different answers

Let h_R(n) be the signed determinant count for the unscaled product of the permanents on n independent K₃,₃ boards. Let H_R=lim h_R(n)^(1/n) for rings where two is invertible. This limit exists by submultiplicativity. Write Z_(p) for the rational numbers whose denominator is prime to p.

The two iterated limits at the prime three are strictly separated:

$$
\lim_{t\to\infty}\lim_{n\to\infty} h_{\mathbb Z/3^t}(n)^{1/n}
 =H_{\mathbb F_3}\le (75509293248/4115708239)^{1/3}<2.637457,
$$

$$
\lim_{n\to\infty}\lim_{t\to\infty} h_{\mathbb Z/3^t}(n)^{1/n}
 =H_{\mathbb Z_{(3)}}\ge H_{\mathbb Q}\ge 8/3 .
$$

The first equality is the project's lifting theorem. The second follows from finite support stabilization below. Every real-solvable rational linear system has a rational solution, so H_Q is also the real rate. Each fixed prime-power modulus has the low rate. Increasing the precision first at each fixed board count gives the higher rate. [Fixed and sublinear precision theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/867928a73d60277fd1fbbf59efa3e44c414480ef/notes/data/pfaffian-number/board-coefficient-growth/README.md) · [Characteristic-three upper bound](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md)

## What precision suffices for one support?

The matrix of a candidate support has one column per signing tuple, one row per matching tuple, and entries ±1. The target column u also has entries ±1. Put D_s=s^(s/2)/2^(s−1) for s≥1. These numbers are nondecreasing. Every nonsingular s by s submatrix of the augmented matrix has determinant whose odd part is at most D_s. Subtract the first row from the other rows to obtain the power 2^(s−1) dividing the determinant, then apply Hadamard's row-norm bound to its original sign matrix.

Suppose k columns represent the target modulo p^t for an odd prime p, with p^t>D_(k+1). Write A for their matrix and r for its rational rank. If its rational span missed u, some (r+1) by (r+1) minor of the augmented matrix would be a nonzero integer. Its determinant is zero modulo p^t, because the target is a linear combination of the columns there and all (r+1)-minors of A vanish over the integers. This contradicts the odd-part bound. Thus u is in the rational span.

Take any integer lift x of the modular coefficients. The residual u−Ax belongs to that same rational span and is divisible by p^t entrywise. Choose r independent columns and r rows forming a nonsingular square matrix B. On these rows solve Bδ=(u−Ax)_rows by the adjugate formula. Since the p-part of det B is smaller than p^t, every coordinate of δ belongs to Z_(p). The corrected column combination solves the equation on every row: restriction to the chosen rows is injective on the rational column space. This proves representability over Z_(p) on the very same support. Reduction modulo p^t gives the converse. The argument works with no a priori bound on the number of matching coordinates.

In particular h_(Z/p^t)(n) increases to h_(Z_(p))(n), becoming constant after finitely many t. If a dyadic formula with U terms is known, p^t>D_U suffices: any hypothetical smaller modular support has at most U−1 terms. If L is only a known real lower bound, p^t>D_L already gives the lower bound L modulo p^t. The table gives sufficient exponents for p=3. The stabilization column states when the localized and modular minima agree; its numerical value as a minimum can still be open.

| Boards | Real lower L | L transfers for t at least | Known dyadic upper U | Full stabilization for t at least |
|---:|---:|---:|---:|---:|
| 4 | 113 | 173 | 154 | 257 |
| 5 | 303 | 598 | 534 | 1,191 |
| 6 | 811 | 1,962 | 1,810 | 5,038 |

[Field lower certificates](https://github.com/ebyrwa/pequalnp-proofs/blob/37a31a7d97be7752246fe4bc062309a2672be3e3/notes/data/pfaffian-number/field-lower-113-303-811/README.md) · [Dyadic upper witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/d1a9edd303505f5757ab9f378c3111db2d405680/notes/data/pfaffian-number/finite-walsh-154-534-1810/README.md)

## A simultaneous limit at high precision

For every fixed odd prime p and positive integer sequence t(n),

$$
\liminf_n h_{\mathbb Z/p^{t(n)}}(n)^{1/n}
 \ \ge\ \min\left\{H_{\mathbb Z_{(p)}},\liminf_n t(n)^{1/n}\right\}.
$$

Indeed take any 1<c below both quantities. For k≤c^n and large n, log D_(k+1)=O(nc^n) while t(n)log p is eventually larger, by choosing an intermediate exponential base between c and the second quantity. A modular support that short would therefore work over Z_(p), contradicting h_(Z_(p))(n)≥H_(Z_(p))^n. The bound at values at most one follows from positivity. Reduction of arbitrarily good localized formulas gives the opposite upper bound H_(Z_(p)) on the limit superior. Consequently the high-precision limit exists and equals H_(Z_(p)) whenever liminf t(n)^(1/n)≥H_(Z_(p)).

For example t(n)=ceil(3.14^n) suffices for every odd prime, since dyadic rationals already have H≤(3+√489)/8<3.14. The estimate is a sufficient precision and leaves many intermediate growth regimes open. [Dyadic rate proof](https://github.com/ebyrwa/pequalnp-proofs/blob/bb113ba2eb8543da9f61e8c35a746cbbe8ba02d8/notes/data/pfaffian-number/walsh-singleton-upper/README.md)

## Local and dyadic rates

There are two further identities:

$$
 \lim_{p\to\infty} H_{\mathbb Z_{(p)}}=H_{\mathbb Q},\qquad
 H_{\mathbb Z[1/2]}=\sup_{p\ {\rm odd}}H_{\mathbb Z_{(p)}} .
$$

Choose a fixed rational m-board formula with h terms and common denominator d. At every prime p not dividing d this formula works over Z_(p), giving H_(Z_(p))≤h^(1/m). Every localized rate is at least H_Q. Taking good rational blocks proves the first identity.

For the second, fix the same rational block, let P be the finite set of odd primes dividing d, and consider mk boards. Clearing denominators in k tensor copies gives a dyadic expansion for d^k times the target with at most h^k terms. For each p in P take a shortest Z_(p) formula on mk boards and clear its denominators by an integer e_p prime to p. These scaled targets are multiples of the same target. The integers d^k and all e_p together have no common odd prime divisor. Bézout's identity in Z[1/2] therefore combines the formulas into an unscaled dyadic formula. Its length is at most h^k+Σ_(p in P) h_(Z_(p))(mk). The sum has fixed finite length, so its exponential rate is at most the maximum of h^(1/m) and the localized rates at those primes. Taking good rational blocks gives the desired upper bound; the inclusion Z[1/2] ⊆ Z_(p) gives the lower bound. If the dyadic rate strictly exceeds the rational one, the same argument with one rational block below the dyadic rate shows that at least one odd prime attains the dyadic rate.

## Replay

Run the checker with Python 3.10 or later. It verifies the three rows of the precision table with integers. It also checks the numerical separation and the small two-board example underlying the prime-three distinction.

~~~text
python bounds.py
~~~
