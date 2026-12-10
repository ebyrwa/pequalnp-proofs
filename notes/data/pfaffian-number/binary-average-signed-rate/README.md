# A dyadic exponential upper bound for independently weighted copies of K₃,₃

Let $h_n$ be the minimum number of signed-determinant products needed to express the product of the permanents of $n$ independent boards, with coefficients in $\mathbb Z[1/2]$. Then

$$\lim_{n\to\infty}h_n^{1/n}\ \le\ \left(\frac{37+\sqrt{2553}}2\right)^{1/3}<3.524015.$$

The same upper bound holds for real coefficients and for every commutative ring in which two is invertible. The starting point is the previously published 45-term identity, obtained from @whatever60’s 46-term construction. [45-term source](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/formula45.txt) · [Three-board project discussion](https://github.com/open-goat/pequalnp-proofs/discussions/140460#discussioncomment-20105367)

## Two sparse perturbations

On three boards let $W=8u^{\otimes3}$, where $u$ is the all-ones matching vector. The factor eight removes the denominator of the existing 45-term identity. Permuting the matching coordinates gives a second 45-term representation of $W$. On eight common signing tuples its coefficients are the negatives of those in the original. Let $E$ be the signed sum of those eight terms with their original coefficients. Removing them from the original and removing their negatives from the second formula expresses $W-E$ and $W+E$ in 37 terms each. The supplied checker verifies these two identities on all 216 matching triples.

## Averaging over binary signs

More generally suppose that each $W\pm E$ costs at most $a$ terms, and $E$ costs at most $b$. Write $H_k$ for the dyadic cost of $W^{\otimes k}$ and set $H_0=1$. Multiplication gives $H_{k+l}\le H_kH_l$, so $\Gamma=\lim H_k^{1/k}=\inf H_k^{1/k}$. For each $\rho>\Gamma$ there is a constant $K_\rho$ with $H_j\le K_\rho\rho^j$ for every $j$. To see this, take a block size $m$ with $H_m<\rho^m$, and bound the finitely many remainders modulo $m$.

Fix $k$ and take a $d$-by-$k$ binary matrix $G$. Average these products over the $2^d$ vectors $z\in\mathbb F_2^d$:

$$2^{-d}\sum_z\bigotimes_{i=1}^k (W+(-1)^{(zG)_i}E).$$

The average uses at most $2^d a^k$ terms. On expanding, an error with $E$ on a subset $J$ has coefficient one if $G1_J=0$ and zero otherwise. Indeed, if $G1_J\ne0$, flipping a coordinate of $z$ pairs summands of opposite sign. The empty subset gives the desired tensor. Subtract every surviving nonempty error. An error on $j$ blocks costs at most $b^j H_{k-j}$, since the other blocks still carry $W$.

When the rows of $G$ are independent uniform binary vectors, a fixed nonempty $J$ survives with probability $2^{-d}$. No full-rank condition on $G$ is needed. Taking the expected cost gives a matrix with

$$H_k\le 2^d a^k+2^{-d}\sum_{j=1}^{k}\binom{k}{j}b^j H_{k-j}
\le 2^d a^k+2^{-d}K_\rho(\rho+b)^k.$$

If $\Gamma\le a-b$, the claimed positive quadratic root is already an upper bound. Otherwise take $d=\lceil(k/2)\log_2((\rho+b)/a)\rceil$. Both terms now have exponential rate $\sqrt{a(\rho+b)}$ as $k$ grows. Letting $\rho$ decrease to $\Gamma$ gives $\Gamma^2\le a(\Gamma+b)$. All finite expressions use only dyadic coefficients. The averaging introduces a power-of-two denominator, and tensor products and sums preserve this property.

Here $a=37$ and $b=8$, hence $\Gamma\le(37+\sqrt{2553})/2$. Multiplication by eight preserves dyadic term count, so $H_k=h_{3k}$. Taking a cube root gives the asserted bound per board. The same submultiplicativity for $h_n$ gives the limit for all board counts.

## Verification

Use Python 3.10 or later. Run `python check.py` in this directory. The program reconstructs the second orientation from the first and verifies the two perturbations with exact integer arithmetic.
