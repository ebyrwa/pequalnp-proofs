# Explicit signed-determinant formulas modulo powers of three

Let $h_R(n)$ be the fewest signed determinant products for the product of the permanents on $n$ independently weighted copies of $K_{3,3}$ over $R$. For every integer $t\ge1$,

$$
 h_{\mathbb Z/3^t}(n)<h_{\mathbb R}(n)
 \quad\text{whenever}\quad n\ge\max\{6,1005(t-1)\}.
$$

For **modulo nine**, a count specific to the construction gives the strict inequality for **every $n\ge800$**. The thresholds are sufficient. For fixed $t$, the construction uses $O_t(n^{t-1}(\sqrt7)^n)$ terms. It outputs actual edge signings and coefficients. The earlier block-lifting proof established an asymptotic gap for $t\le1+n/49152$. [Previous bounds and the meaning of the model](https://github.com/ebyrwa/pequalnp-proofs/blob/867928a73d60277fd1fbbf59efa3e44c414480ef/notes/data/pfaffian-number/board-coefficient-growth/README.md)

There is a bound in the opposite direction at higher precision. If $\liminf t(n)/n\ge1/28$, the limit inferior of the $n$-th roots of the term counts is **strictly greater than $\sqrt7$**, the available upper rate over the three-element field. At $\liminf t(n)/n\ge1/16$ it is at least $8/3$. These comparisons leave an interval of precision slopes open.

## An exact substitution on one marked board

Use the six matching coordinates of one board and the all-ones target $u$. Normalizing each signing by its first coordinate gives sixteen possible columns $C_a$. Ten have three positive and three negative entries. We use their signed orientations $w_e$ indexed by the ten edges of $K_5$, in lexicographic edge order. Write $z=(1,1,1,1,1,-1)$. All the signs and their edge masks are reconstructed in the verifier. [Certificate and formula generator](star_lift.py)

Let $T_e$ be the sum of seven triple products from the known star construction. Include $(e,e,e)$. For each odd permutation $(v,a,b,c,d)$ of the five vertices with $va=e$, include $(vb,vc,vd)$. The seven terms have coefficient one in the oriented balanced labels. [Original star construction and orientations](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

Over the dyadic rationals, the six vectors $(u,w_0,w_1,w_2,w_4,z)$ form a basis. Define a linear map $L$ on them by

$$
 u\longmapsto u^{\otimes3},\qquad
 w_i\longmapsto T_i\ (i=0,1,2,4),\qquad z\longmapsto0.
$$

The explicit inverse basis matrix has denominator four. Thus the same map is defined modulo every power of three. Applying $L$ to the last board of a formula adds two boards and preserves the target. The new last board becomes the marked one. An occurrence of $z$ contributes to the answer if this was the final substitution and vanishes at the next substitution.

For six of the ten balanced labels, $L(w_e)=T_e$ exactly. For the other four, indexed by the edges incident to vertex 4,

$$
 L(w_e)=T_e+3D+\tfrac32\,u\otimes u\otimes z .
$$

Here $D$ uses only balanced columns on its last board. It has an explicit expansion with 70 terms. Of the coefficients in this expansion, 35 are units modulo three and 35 are divisible by three exactly once. In each set of 35, the last label is one of the four exceptional balanced labels in 14 terms and one of the other six labels in 21 terms. The certificate generates the expansion from signed orbits under symmetries of a pentagon. It checks the exact linear identity on **all 216 output matching triples**, on every permitted input label. It checks a 13-term dyadic two-board identity for the terminal $u\otimes u$ as well. [Two-board result of Pant and Singh](https://arxiv.org/abs/2609.22928)

## Counting the terms that survive modulo $3^t$

For a nonzero dyadic coefficient, let its order be the exponent of three in its numerator after removing common factors. Give a term of order $j$ the weight $x^j$, with $0<x<1$. Multiplication by another coefficient adds the orders. We may count contributions before collecting equal terms. Cancellation or collection cannot increase the number of surviving terms. Each surviving contribution of order at most $t-1$ has weight at least $x^{t-1}$.

Count the six ordinary and four exceptional balanced labels separately on the marked board. A star on an ordinary input sends five terms to ordinary and two to exceptional labels. On an exceptional input these numbers are three and four. The error $3D$ adds 21 ordinary and 14 exceptional outputs at both orders one and two. Thus successive balanced counts are bounded by powers of the following matrix, with columns specifying the input type:

$$
 M(x)=\begin{pmatrix}5&3+21x+21x^2\\2&4+14x+14x^2\end{pmatrix},
 \qquad M(x)\binom32=P(x)\binom32,\quad P(x)=7+14x+14x^2 .
$$

The terminal $z$ terms add weight at most $13x$ per exceptional input. For an odd number of boards start on one board. The identity $u=(w_0-w_1-w_4)/2+w_9+3z/2$ has three ordinary and one exceptional balanced term. For an even number of boards start from

$$
 u^{\otimes2}=\tfrac38\sum_{a\text{ singleton}} C_a^{\otimes2}
              -\tfrac18\sum_{e\text{ balanced}} w_e^{\otimes2}.
$$

Expand each singleton on the marked board in the dyadic basis $(w_0,w_1,w_2,w_4,w_9,z)$. The resulting balanced count vector is $(6+8x,4+4x)$. The verifier checks these coefficients. The initial $z$ terms vanish under the first substitution.

Put $n=2k+p$, where $p=1$ or $2$ and $k\ge1$. The starting vector is bounded componentwise by $B_p(3,2)$, with $B_1=1$ and $B_2=2+8x/3$. After $k$ substitutions the weighted sum, including the terminal $z$ terms, is at most

$$
 B_p(5+26x/P)P^k.
$$

This bound also holds coefficient by coefficient when written as $B_p(5P^k+26xP^{k-1})$, because all transition bounds have nonnegative coefficients. It gives $O_t(k^{t-1}7^k)$ after summing orders $0$ through $t-1$. For the finite comparison take $x=1/1024$. For both parities the prefactor $B_p(5+26x/P)/P^{p/2}$ is smaller than two. Hence

$$
 h_{\mathbb Z/3^t}(n)<2\cdot 1024^{t-1}P(1/1024)^{n/2}.
$$

The real six-board bound is 796. Summing its sixteen cuts on each subsequent board gives $h_{\mathbb R}(n)\ge796(8/3)^{n-6}>2(8/3)^n$ for $n\ge6$. The integer comparison $1024^2P(1/1024)^{1005}<(8/3)^{2010}$ proves the stated finite threshold. It also bounds the exponential rate strictly below $8/3$ for every sequence $t(n)\le1+n/1005$. [Exact comparisons](finite.py) · [Real cut bound](https://github.com/open-goat/pequalnp-proofs/discussions/156264#discussioncomment-20278845)

## The exact support size of this construction modulo nine

Collect terms with the same passive signing labels after each substitution. For each such prefix, the coefficients of its ten possible balanced final labels give a state vector modulo nine. An overall unit factor preserves all support counts. A vector divisible by three can be divided by three and tracked modulo three. Terminal singleton terms add to the current support count and have no children.

Starting from the one-board and two-board formulas produces only **35 reachable nonzero states** after these identifications. Let $A$ count their transitions, including how many distinct passive label pairs give each destination. Let $v$ count the terms emitted by the last step from each state, including singleton terms. The integer replay checks

$$
 A^3v=16A^2v-77Av+98v .
$$

It follows that the exact support count for $k\ge1$ satisfies the recurrence with characteristic polynomial $(X-7)^2(X-2)$. Direct small cases fix the constants. For the two parities the counts are

$$
 N_{2k+1}=\big((97+280k)7^{k-1}+3\cdot2^{k-1}\big)/5,\qquad
 N_{2k+2}=(206+140k)7^{k-1}.
$$

These are counts of the displayed construction. At $n=800$ and $n=801$ they are already below the real lower bound. For each parity, their growth over two more boards is at most $7(1+1/k)$, at most $64/9$ once $k\ge63$. The real lower bound grows by $64/9$ every two boards. This proves the comparison for all $n\ge800$. [State-count replay](count.py) · [Recurrence and threshold checks](finite.py)

## A lower bound at growing precision

On every board choose one of the fifteen two-negative cuts or the all-ones cut. A sequence with $j$ all-ones cuts contracts the target to $2^n3^j$, which is nonzero modulo $3^t$ whenever $j<t$. Therefore at least one term must meet each such sequence. Every signing lies on six of the sixteen cuts on each board. A single term can meet at most $6^n$ sequences, so

$$
 h_{\mathbb Z/3^t}(n)\ \ge\ 6^{-n}\sum_{j=0}^{\min(n,t-1)}\binom{n}{j}15^{n-j}.
$$

Put $\alpha=\min\{1/16,\liminf t(n)/n\}$. Retaining just the term with $j=\min(t(n)-1,\lfloor\alpha n\rfloor)$ and taking $n$-th roots gives the lower bound

$$
 \frac{15^{1-\alpha}}{6\,\alpha^\alpha(1-\alpha)^{1-\alpha}} .
$$

Here the factor $\alpha^\alpha$ has limiting value one at zero. The expression increases up to $\alpha=1/16$, where it equals $8/3$. At $\alpha=1/28$, raising to the 28th power reduces comparison with $\sqrt7$ to $15^{27}28^{28}>7^{14}6^{28}27^{27}$. The finite verifier checks this integer inequality. Thus linear growth in the precision can force strictly faster growth than fixed precision, even though all these rings have the same residue field.

## Replay

Use Python 3.10 or later in this directory. The checks use the standard library.

~~~text
python star_lift.py
python finite.py
~~~

To write a small explicit witness, specify the number of boards, the exponent of three, and an output file. The final column of each row contains the coefficient.

~~~text
python star_lift.py --boards 5 --power 2 --out five-mod-nine.txt
~~~
