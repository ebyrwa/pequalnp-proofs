# Exact limit for separate estimates of the eight-point Walsh corrections

The eight-point construction gives the dyadic signed-determinant rate bound $x=(3+\sqrt{489})/8$. Its estimates have an exact limitation. For **every** binary linear code, every affine shift, and every positive block length $n$, the sample count plus the separate prices of the nonzero Walsh terms is at least $x^n$. A random code attains at most $3x^n$ with these prices. Thus the minimum estimated cost has limiting $n$-th root exactly $x$.

This result concerns one specified way to estimate a formula. A proof using cancellations between corrections, different local data, or a cheaper independent expansion for a group of factors can give a smaller actual formula. [Original construction and pricing argument](https://github.com/ebyrwa/pequalnp-proofs/blob/bb113ba2eb8543da9f61e8c35a746cbbe8ba02d8/notes/data/pfaffian-number/walsh-singleton-upper/README.md) · [Finite code examples](https://github.com/ebyrwa/pequalnp-proofs/blob/d1a9edd303505f5757ab9f378c3111db2d405680/notes/data/pfaffian-number/finite-walsh-154-534-1810/README.md)

## Samples and corrections

Index the local Walsh characters by $h\in\mathbb F_2^3$, written as binary integers. The local price $w(h)$ is $x$ at zero, one at the four odd characters, and two at the three nonzero even characters. The zero character represents another target factor. The other prices count terms in their stated expansions.

Let $D\subseteq (\mathbb F_2^3)^n$ have dimension $e$. Pick any affine coset $b+D^\perp$ for sampling. Its cost $S$ counts the tuples whose coordinates all belong to $\{0,1,2,3,4,5\}$. Let $P=\sum_{h\in D}\prod_i w(h_i)$ and $R=(P-x^n)/x^n$. The normalized separate estimate is $q+R$, where $q=S/x^n$. Define $c=6/x$ and $M=c^n/2^e$. The mean of $q$ over all shifts is $M$.

## Two lower bounds for the corrections

First consider how much a shift can save. The unnormalized Walsh transform of the six-point indicator has value 6 at zero, value zero at odd characters, and absolute value 2 at the three nonzero even characters. Orthogonality therefore gives

$$
1-q/M\;\le\sum_{h\in D\setminus\{0\}\,:\,\text{all coordinates even}}3^{-s(h)},
$$

where $s(h)$ counts the nonzero coordinates. Each term on the right corresponds to a correction of normalized price $(2/x)^{s(h)}\ge c\,3^{-s(h)}$. Hence $R\ge c(1-q/M)$ for every shift.

A second bound follows by counting dimensions. At each coordinate the local price equals $1+\mathbf1_{h\text{ even}}+(x-2)\mathbf1_{h=0}$. Expand the product. For disjoint coordinate sets $T,U$ of sizes $t,u$, take the zero-character indicator on $T$ and the even-character indicator on $U$. These choices impose at most $3t+u$ binary equations on $D$. They leave at least $\max(0,2^{e-3t-u}-1)$ nonzero words. It follows that $R\ge C$, with

$$
C=x^{-n}\sum_{t+u\le n}\binom n{t,u,n-t-u}(x-2)^t\max(0,2^{e-3t-u}-1).
$$

Removing the maximum gives $R\ge 1/M-1$. Here $1+1/2+(x-2)/8=(x+10)/8=x^2/6$. A stronger estimate uses $\max(0,A-1)\ge A-\sqrt A$ for $A\ge0$. Applying the multinomial theorem gives

$$
C\ge 1/M-\kappa^n/\sqrt M,\qquad
\kappa=\sqrt{6/x}\,(1/x+1/\sqrt8)<0.93 .
$$

## All block lengths

We prove $q+R\ge1$. For $M\le1/2$, the bound $R\ge 1/M-1$ suffices. For $M\ge1$, either $q\ge1$ or $R\ge c(1-q/M)\ge1-q$.

Now take $1/2<M<1$. If $q+R<1$, the shift bound forces

$$q>q_0=\frac{(c-1)M}{c-M}.$$

For $M\le3/4$, one has $(1-M)/\sqrt M\ge1/4$. For $M\ge3/4$, use $19/10<c<2$ to obtain $\sqrt M\,q_0>(4/5)(9/10)(3/4)/2>1/4$. Thus throughout this interval

$$\sqrt M\,(q_0+1/M-1)\ge1/4.$$

For $n\ge20$, $\kappa^n<1/4$. The stronger estimate for $C$ now gives $q_0+C\ge1$, a contradiction. For $1\le n<20$ the exact multinomial sum gives $q_0+C>1.229$ whenever $1/2<M<1$. The supplied verifier checks every relevant integer $e$ using rational enclosures for the quadratic number $x$.

For the matching exponential upper estimate choose $e=\lceil n\log_2 c\rceil$, a uniformly random $e$-dimensional subspace, and a uniform shift. The expected sample count is at most $x^n$. Every nonzero character tuple belongs to $D$ with probability $(2^e-1)/(8^n-1)\le 2^e/8^n$. The expected correction price is therefore at most $2^e((x+10)/8)^n=x^n/M\le 2x^n$. Some code and shift have total estimated cost at most $3x^n$.

## Verification

Run `python check.py` with Python 3.8 or later. The standard-library checker verifies the rational bounds on $\kappa$ and all 19 small block lengths.
