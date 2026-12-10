# A one-board formula gives an exponential upper bound below 3.14

For $n$ independently weighted copies of $K_{3,3}$, let $h_n$ be the fewest products of signed determinants that express the permanent product with dyadic coefficients. Then

$$\boxed{\displaystyle \lim_{n\to\infty}h_n^{1/n}\le\frac{3+\sqrt{489}}8<3.139169.}$$

The upper bound also holds with rational or real coefficients and in every commutative ring where two is invertible. The calculation uses six one-board signings and binary character orthogonality. It builds on Pant and Singh’s description of the local signings. [Pant and Singh, §2.2](https://arxiv.org/html/2609.22928v2#S2.SS2)

## The one-board calculation

Let $u=(1,1,1,1,1,1)$. For $i=0,\ldots,5$, the signing $s_i=u-2e_i$ is positive at every matching except $i$. All sign vectors with an odd number of negative entries occur as signed determinants. Their negatives are also available.

Index the eight points of $V=\mathbb F_2^3$ by binary integers $0,\ldots,7$. Put $F(g)=8s_g$ on points 0 through 5 and $F(g)=0$ on 6 and 7. A uniform sample therefore has mean term count $a=6/8$. Its mean matching vector is $W=4u$.

Write the Walsh expansion as $F(g)=W+\sum_{h\ne0}(-1)^{h\cdot g}E_h$. The coefficient $E_h$ equals $\sum_{g<6}(-1)^{h\cdot g}s_g$. Four of the seven nonconstant characters have opposite signs at the two empty points. On the six occupied points they have three signs of each kind. Hence $E_h$ is twice a balanced signing, up to its overall sign, and costs one term.

The three remaining characters split the occupied points four to two. If $i,j$ are the two minority positions, then $E_h=\pm4(e_i+e_j)$. Two legal signings can be chosen equal on those two coordinates and opposite on the other four, with an odd number of negatives on each. Their sum is $\pm2(e_i+e_j)$. Thus these three coefficients each cost at most two terms, giving a total error cost $B=4+6=10$. [Exact verifier](check.py)

## The affine average

Let $H_k$ denote the number of terms required for $W^{\otimes k}$ and put $H_0=1$. Dyadic scaling by $4^k$ is reversible, so $H_k=h_k$. Submultiplicativity gives $\gamma=\lim H_k^{1/k}=\inf H_k^{1/k}$. For each $\rho>\gamma$, there is a $K_\rho$ such that $H_j\le K_\rho\rho^j$ for all $j$. This follows by choosing $m$ with $H_m<\rho^m$ and bounding the remainders modulo $m$.

Choose a uniformly random binary matrix $G$ with $d$ rows and $3k$ columns, and an independent uniform shift $b\in V^k$. Average $\bigotimes_i F((b+zG)_i)$ over $z\in\mathbb F_2^d$. Each point $b+zG$ is uniform in $V^k$ because of the shift. For each fixed $z$, its contribution costs one term if all coordinates are occupied, and costs zero otherwise. The expected cost of the average is at most $2^d a^k$.

A character tuple $h\in V^k$ contributes a tensor of Walsh coefficients to that average exactly when $Gh=0$. The shift only multiplies it by the sign $(-1)^{b\cdot h}$. This follows by summing $(-1)^{zGh}$ over $z$. Every fixed nonzero $h$ survives with probability $2^{-d}$ because the rows of $G$ are independent. The zero tuple always gives $W^{\otimes k}$. Subtract all surviving nonzero tuples. A tuple with $j$ nonconstant characters costs at most $H_{k-j}$ times the product of the costs of those $j$ Walsh coefficients.

Linearity of expectation gives a choice of $G,b$ with

$$H_k\le 2^d a^k+2^{-d}\sum_{j=1}^k\binom{k}{j} B^j H_{k-j}
\le 2^d a^k+2^{-d}K_\rho(\rho+B)^k.$$

No independence between the two cost estimates is required. Take $d=\lceil\tfrac{k}{2}\log_2((\rho+B)/a)\rceil$, then take $k$th roots and let $\rho$ decrease to $\gamma$. This yields $\gamma^2\le a(\gamma+B)=\tfrac34(\gamma+10)$. The positive root is the stated bound. Each finite construction uses dyadic coefficients. The averaging denominator is $2^d$, the error terms have integer coefficients, and converting $W^{\otimes k}$ back to $u^{\otimes k}$ divides by $4^k$.

## Replay

Run `python check.py` with Python 3.10 or later. The checker constructs signing columns directly from all 512 edge signings and verifies the eight-point Fourier expansion over the integers.
