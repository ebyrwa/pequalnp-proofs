# What joint linear cuts can prove for signed determinants

Allow a cut to be **any linear functional on all $6^n$ matching coordinates at once**. A cut detects the target if its value on the product of the permanents is nonzero. Each detecting cut must contain at least one term of every formula. Give the $16^n$ possible signing tuples nonnegative real weights, and require the weights on each detecting cut to sum to at least one. Let $\tau(n,t)$ be the minimum total weight for coefficients of the cuts in $\mathbb Z/3^t$. Every signed-determinant formula supplies a feasible weighting by its term multiplicities.

Put $r=\min(t-1,n)$. Then

$$
 L(n,r):=6^{-n}\sum_{j=0}^{r}\binom nj 15^{n-j}
 \ \le\ \tau(n,t)\
 \le\ \inf_{0<v\le1} \left(\frac{15+v}{6}\right)^n v^{-r}
 \ \le\ (n+1)L(n,r).
$$

The lower bound uses tensor products of one-board cuts. The upper bound applies to **all joint cuts**, including those that do not factor. Thus optimizing nonnegative weighted counts of joint cuts cannot improve the exponential rate of this product-cut bound. Information such as integer multiplicities and compatibility of signed coefficients can give stronger bounds for formulas.

For $t(n)=o(n)$ the fractional rate is exactly **$5/2$**. More generally if $(t(n)-1)/n\to a$, put $\alpha=\min(a,1/16)$. Its rate is exactly

$$
 \lim_{n\to\infty}\tau(n,t(n))^{1/n}
 =\frac{15^{\,1-\alpha}}{6\,\alpha^\alpha(1-\alpha)^{1-\alpha}},
$$

using $0^0=1$ at the endpoint. The rate equals **$8/3$** at every slope at least $1/16$. For fixed $t$, the finite inequalities also give $\tau(n,t)=\Theta_t(n^{t-1}(5/2)^n)$.

## Lower bound

On one board use the fifteen covectors with two minus signs and the all-ones covector. Their values on the target $u=(1,1,1,1,1,1)$ are two and six. Each has six signing labels in its support, and each label occurs in six supports. All nonzero evaluations on signing columns are $4$ or $-4$. A sequence with $j$ all-ones covectors detects the target when $j<t$. Summing these cut constraints gives the stated lower bound since each signing tuple occurs in at most $6^n$ of the sequences. [Cut design and finite separation](https://github.com/ebyrwa/pequalnp-proofs/blob/48be6eb23428af9513cfb0f2dca8040ec0ad2032/notes/data/pfaffian-number/prime-power-star-lift/README.md)

## A weighting valid for every joint cut

Six of the local signing columns have a single exceptional matching sign, up to overall sign. Call them singleton columns. The ten balanced columns have three signs of each kind. For $0<v\le1$ set $y=2v/(3-v)$, so that $6y=v(4+2y)$ and $(10+6y)/(4+2y)=(15+v)/6$. Give a singleton label weight $y$ and a balanced label weight one. Denote these one-board weights by $w_i$.

For a nonzero residue $s$ modulo $3^t$, let $D(s)=v^j$, where $j$ is its exponent of divisibility by three. Set $D(0)=0$, including when $v=1$. Every linear functional $g$ on one board obeys

$$
 \sum_i w_i D(g(C_i))\ \ge\ (4+2y)\,D(g(u)).
$$

If $g$ is zero this is immediate. Otherwise remove the largest common power of three in its six entries. This lowers the modulus exponent and scales both sides by the same power of $v$. For the resulting primitive functional, reduce its entries modulo three. Every nonzero ternary functional hits at least six signing labels. If it detects $u$ modulo three, it also hits at least four balanced labels. These two facts are checked on all 728 nonzero ternary functionals by the short verifier. [One-board check](cuts.py)

In the detecting case the left side is at least $(1-y)4+6y=4+2y$ using just the unit evaluations. In the other case the unit evaluations give at least $6y$ and $D(g(u))\le v$. This proves the local inequality in both cases.

For an arbitrary joint cut $F$, apply this inequality to one input at a time, fixing the others at $u$ or at a signing column. The product weights therefore satisfy

$$
 \sum_{i_1,\ldots,i_n} w_{i_1}\cdots w_{i_n}
 D\!\left(F(C_{i_1}\otimes\cdots\otimes C_{i_n})\right)
 \ \ge\ (4+2y)^n D(F(u^{\otimes n})).
$$

If $t-1\le n$, a detecting cut has $D(F(u^{\otimes n}))\ge v^{t-1}$. Since $D$ is bounded by the indicator of nonzero evaluations, divide the product weights by $(4+2y)^n v^{t-1}$ to obtain a feasible weighting. Its total is the claimed upper bound for each $v$. If $t-1>n$, take $v=1$. Its cost is $(8/3)^n$, and the lower bound already equals that number. In this case the infimum with $r=n$ also occurs at one.

## Optimizing the finite bound

When $0<r<n/16$ the minimum occurs at $v=15r/(n-r)$. The $r$-th summand in $(15+v)^n$ is a mode of its binomial expansion, so it is at least $(15+v)^n/(n+1)$. Undoing the factor $v^r$ gives the stated factor $n+1$. At $r=0$ take $v$ down to zero. For $r\ge n/16$ the minimum occurs at one, and the lower sum includes a mode of $(15+1)^n$. Taking $n$-th roots gives the displayed rate by the binomial coefficient estimate. For fixed positive $r$ the single $j=r$ summand and the optimized upper bound are both of order $n^r(5/2)^n$.

## Exact values over fields

Over $\mathbb F_3$ the value is exactly $(5/2)^n$. Put weight $4^{-n}$ on the all-balanced tuples and zero elsewhere. Since $u$ is in the ternary span of the balanced columns and the local detecting distance on those columns is four, iteration gives feasibility. Equality follows by summing the $15^n$ ordinary cuts. This optimal weighting is unique. A tuple with any singleton lies on strictly fewer than $6^n$ ordinary cuts, so equality forces its weight to be zero. On the balanced columns the incidence matrix $B$ of the fifteen cuts has $B^\mathsf TB=4I+2J$ over the real numbers. Consequently $B^{\otimes n}$ has full column rank, and equality on all ordinary cuts determines the weights.

Over **every field of characteristic zero or greater than three**, the fractional value is exactly $(8/3)^n$, and uniform weight $6^{-n}$ on the signing tuples is its unique optimum. Indeed any eleven one-board columns span the six matching coordinates over such a field. The verifier checks this using full minors whose absolute values are 64 or 128. Thus every nonzero local functional has support at least six. A nonzero joint functional has support at least $6^n$ by iteration: among partial evaluations leaving one input free, use a fixed nonzero evaluation to find at least six nonzero restrictions, and apply induction to each. The uniform weights are feasible. All sixteen product cut types detect the target, and their incidence matrix is the tensor power of a square matrix $A$ with $A^\mathsf TA=4I+2J$. Equality forces all $16^n$ constraints to be tight and determines the primal weights uniquely.

In these latter fields the **optimal cut weighting in the dual problem is unique as well**. Every cut with positive dual weight must have exactly $6^n$ supported tuples, by complementary slackness against the positive uniform primal weights. In one dimension exactly the sixteen design cuts have six supported labels, up to the support itself. The verifier checks the complements as the only nonspanning ten-sets. For the tensor power, equality in the distance bound leaves exactly six nonzero rows, each of minimum weight. On this six-row support the local evaluation code has dimension one: two independent words on it could be combined to eliminate a coordinate and contradict the minimum distance. Consequently the joint word factors into a minimum one-board word and a minimum word on the remaining boards. Induction leaves only the $16^n$ product supports. The invertible incidence matrix then determines their equal dual weights. Cuts with the same support are identified here.
