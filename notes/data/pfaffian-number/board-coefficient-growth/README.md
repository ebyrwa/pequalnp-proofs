# Coefficient rings and the number of signed determinants on independent boards

Consider the product of the permanents of $n$ independently weighted $K_{3,3}$ boards. Each term chooses one edge signing per board and multiplies the resulting determinants by one scalar. Write $h_R(n)$ for the minimum number of terms with coefficients in $R$, with target scalar one.

* On six boards, the lower bounds are **746, 794 and 796** when two is invertible and $3r$, $9r$ and $27r$, respectively, are nonzero. Here $r$ may be an arbitrary target scalar. Both integer checkers attain each number as a one-board marginal.
* For every fixed odd prime $p$, the exponential growth rate of $h_{\mathbb Z/p^t}(n)$ equals the rate over $\mathbb F_p$. This remains true when $t=t(n)$ grows sublinearly with the number of boards.
* In particular, the growth rate over powers of three is at most $\sqrt 7$ under that precision condition. Over the reals it is at least $8/3$. The exact rates remain open.

## Six boards

Let $C$ be the six-by-sixteen matrix of normalized signing columns. Its coordinates are the six matchings on one board. The sixteen columns have entries $+1,-1$, positive first coordinate, and an odd number of negative entries. Each is realized by a determinant edge signing. The target vector $u$ has six entries equal to one. The fifteen covectors with two negative entries give target value two. The all-ones covector gives target value six. Use these sixteen covectors as the rows of a binary matrix $A$, recording which dot products with the signing columns are nonzero over the integers.

Each row and column of $A$ has six ones, and distinct columns meet in two rows. Six signing labels have just one exceptional sign up to overall sign. The all-ones cut contains exactly those six labels. Each ordinary cut contains two of them and four of the ten balanced labels. For the multiplicities $x$ on a chosen board of a formula, $Ax$ records the number of terms selected on each cut before combining any equal terms. Each contraction gives a formula on one fewer board with target $2r$ or $6r$. These counts therefore obey the respective lower bounds on that smaller problem. [Five-board lower bounds and incidence proof](https://github.com/ebyrwa/pequalnp-proofs/blob/161a1140a092a9fb28b7c87afbb819b27a8f8922/notes/data/pfaffian-number/five-ring-bounds/README.md)

| Nonzero scalar | Lower bound for the 15 ordinary cuts | Lower bound for the last cut | Six-board lower bound |
| --- | ---: | ---: | ---: |
| $3r$ | 286 | 180 | **746** |
| $9r$ | 298 | 286 | **794** |
| $27r$ | 298 | 298 | **796** |

For example, when $9r\ne0$, the ordinary target satisfies $9(2r)\ne0$, and the last satisfies $3(6r)\ne0$. In the first row, $6r\ne0$ and two is a unit, so the universal five-board bound of 180 applies. In the third row both contracted targets survive multiplication by nine. Over the reals the third row applies for every nonzero $r$. Over the integers modulo 9, 27 and 81 the respective rows apply to $r=1$. [Universal five-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/6c1d4358eb518a674d0e5ec28c3b4602795561ff/notes/data/pfaffian-number/universal/README.md)

## An exact table for the integer cut calculation

Let $F(a,b)$ be the least sum of sixteen **integer** entries $x_i$ with $Ax\ge(a,\ldots,a,b)$. Allowing negative entries makes the translation below exact for every pair of demands. Since formula counts are nonnegative, $F$ is always a lower bound. For all three six-board rows, both checkers also find nonnegative minimizers. The numbers are therefore the best possible using just these sixteen count inequalities on one board.

Put $q=\lfloor b/6\rfloor,\ s=b-6q,\ d=\lfloor(a-2q)/4\rfloor,\ t=a-2q-4d$. Then

$$
  F(a,b)=6q+10d+F(t,s).
$$

Indeed, translating by one copy of each singleton label adds two to each ordinary cut and six to the last. Translating by one copy of each balanced label adds four to each ordinary cut and zero to the last. These translations are bijections on integer vectors.

| Residues $t, s$ | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 1 | 2 | 2 | 2 | 2 |
| 1 | 4 | 4 | 4 | 4 | 5 | 5 |
| 2 | 6 | 6 | 6 | 6 | 6 | 6 |
| 3 | 9 | 10 | 10 | 10 | 10 | 10 |

For a candidate sum $k$, let $D=(a,\ldots,a,b)$. The nonnegative slack vector $e=Ax-D$ has sum $6k-15a-b$. The identity $A^\mathsf TA=4I+2J$ gives $4x=A^\mathsf T(D+e)-2k\mathbf 1$. The first checker splits a multiset of slack units in two, matches its sixteen residues modulo four, and checks the recovered vector. The second generates the cuts from all 512 edge signings, bounds each $x_i$ from below using the same identity, and branches directly on the remaining multiplicities. Run either checker with Python 3.10 or later. [Slack enumeration](check.py) · [Independent multiplicity enumeration](cover_direct.py)

For real coefficients every cut gives an equivalent nonzero scalar target. Thus $h_{\mathbb R}(n+1)\ge F(h_{\mathbb R}(n),h_{\mathbb R}(n))$. From the five-board lower bound of 298 this gives **796, 2124, 5664 and 15104** on six through nine boards. For comparison, the published five-board upper construction uses 585 terms, from the 45-term and 13-term formulas. [Five-board product upper bound](https://github.com/open-goat/pequalnp-proofs/discussions/140460#discussioncomment-20105367)

## Lifting from a prime field to powers of that prime

For a fixed ring $R$ in which two is invertible, the term counts satisfy $h_R(m+n)\le h_R(m)h_R(n)$ by multiplying formulas on disjoint boards. They are positive and finite. Thus $H_R=\lim_n h_R(n)^{1/n}=\inf_m h_R(m)^{1/m}$.

**Theorem.** Fix an odd prime $p$. For every sequence of positive integers $t(n)=o(n)$,

$$
 \lim_{n\to\infty} h_{\mathbb Z/p^{t(n)}}(n)^{1/n}=H_{\mathbb F_p}.
$$

Reduction modulo $p$ gives the lower bound for each individual $n$. For the reverse bound, fix a block size $m$, and let $h=h_{\mathbb F_p}(m)$. Lift the coefficients of a minimum formula to integers. Its matching tensor $V$ satisfies $u^{\otimes m}=V+pE$ for an integer tensor $E$.

Every entry of $CC^\mathsf T$ on the diagonal is 16. Its other entries vanish: flipping one of the two coordinates in the dot product and a third coordinate pairs the unnormalized signing columns with opposite products. Normalizing the first sign preserves every coordinate product. Thus $CC^\mathsf T=16I$. Tensoring this identity $m$ times gives a signed-product expansion for $E$ with denominator $16^m$ and at most $L=16^m$ terms. This one expansion works modulo every $p^t$, since its denominator is invertible there.

Write $n=mk+s$, $0\le s<m$. In $(V+pE)^{\otimes k}$, a term using $j$ error blocks contains a factor $p^j$, so the terms with $j\ge t(n)$ vanish. Expand the remaining $s$ boards by the same frame identity. This gives the explicit upper bound

$$
 h_{\mathbb Z/p^{t(n)}}(n)
 \ \le\ 16^s\!\!\sum_{j=0}^{\min(k,t(n)-1)}
       {k\choose j}h^{\,k-j}L^j .
$$

For fixed $t$ the extra factor over $h^k$ is polynomial in $k$. For $t(n)=o(n)$, put $J=\min(k,t(n)-1)$. Since $m$ is fixed, $J=o(k)$. For $1\le J\le k/2$, the extra factor is at most $16^s(J+1)(ek/J)^J\max(1,L/h)^J$. Its logarithm is $o(k)$, since $x\log(1/x)\to0$ as $x\to0^+$. The case $J=0$ is immediate. Taking $n$-th roots gives a limit superior of at most $h^{1/m}$. Taking the infimum over $m$ proves the theorem.

This proof concerns the fixed dictionary of signed determinants. The use of a truncated error expansion is related to nil-invariance results for ordinary asymptotic tensor rank and relative cost. [Sheshadri, *Coefficient-space computation and arithmetic tensor complexity*, Theorem 4.4](https://arxiv.org/abs/2612.00999)

## A strict gap between powers of three and the reals

In characteristic three the published seven-term substitution adds two boards to a balanced formula. It gives $H_{\mathbb F_3}\le\sqrt7$. Over the reals all sixteen cuts survive, and every term occurs on exactly six cuts. Thus $6h_{\mathbb R}(n+1)\ge16h_{\mathbb R}(n)$, giving $H_{\mathbb R}\ge8/3$. The same lower bound holds over $\mathbb F_p$ for $p\ge5$, since two and six are both invertible. As $7<64/9$, the two bounds are strictly separated. For example, even the modulus $3^{\lfloor\sqrt n\rfloor}$ gives a strictly smaller exponential rate than real coefficients. [Seven-term substitution and the balanced starters](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

**A linear precision bound.** The strict gap persists for every positive sequence $t(n)\le 1+n/49152$. Use the ten-term two-board identity followed by 47 seven-term substitutions. This gives $h\le 10\cdot7^{47}$ on $m=96$ boards. In the finite lifting bound, put $z=2^{-256}$. Since $0<z<1$ and $j\le t(n)-1$, the truncated sum is at most $z^{-(t(n)-1)}(h+zL)^k$. Here $L=16^{96}$ and $zL=2^{128}$. The limit superior of the $n$-th roots is at most

$$
 2^{1/192}\big(10\cdot7^{47}+2^{128}\big)^{1/96}<8/3.
$$

The last strict inequality is equivalent to the integer comparison $2(10\cdot7^{47}+2^{128})^2\,3^{192}<8^{192}$. The verifier checks this comparison and the frame identity directly. The bound gives an explicit admissible slope for the precision. Its optimal value is open. [Integer checks](check.py)
