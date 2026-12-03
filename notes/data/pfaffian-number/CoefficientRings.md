# Which coefficient rings admit signed-determinant formulas?

Let $R$ be a commutative ring with identity. Give each edge of each copy of $K_{3,3}$ its own weight. For any positive number of copies, a signed-determinant formula for the product of their permanents exists over $R$ **if and only if $2\in4R$**. The same condition works for any number of copies. For instance, the ordinary permanent has no such formula with integer coefficients, and no formula over $\mathbb Z/4\mathbb Z$, however many terms are allowed.

More generally, for $r\in R$ and $n\ge0$, the scalar multiple $r$ times the product of $n$ permanents has a formula exactly when
$$2^k r\in4^kR\qquad\text{for every }0\le k\le n.$$
Over $\mathbb Z$ this reduces to $2^n\mid r$. Over $\mathbb Z/m\mathbb Z$ it reduces to divisibility of $r$ by $2^{\min(n,\lfloor v_2(m)/2\rfloor)}$. Here $m\ge2$ and divisibility by this power of two is well-defined on residues mod $m$.

The minimum term counts for the unscaled target over any nonzero ring satisfying $2\in4R$ obey the following table. All entries refer to elements of $R$, so $6=0$ includes characteristic six.

| Condition in the ring | One copy | Two copies | Three copies |
| --- | ---: | ---: | ---: |
| $2=0$ | 1 | 1 | 1 |
| $2\ne0$, $6=0$ | 4 | 10 | 28 |
| $6\ne0$ | 4 | 13 | 40–46 |

For example, the two-copy count is 10 over $\mathbb Z/6\mathbb Z$ and 13 over $\mathbb Z/9\mathbb Z$ and $\mathbb Z/18\mathbb Z$. In the latter two rings every residue field has characteristic two or three, so reduction to residue fields alone gives a weaker lower bound.

## Existence and denominators

Write $u=(1,1,1,1,1,1)$ for the target and $a_i$ for the sixteen odd-parity sign vectors with first coordinate positive. These are precisely the signed-determinant coefficient vectors up to an overall sign. This holds first over the integers, then over any ring by change of coefficients. The six coordinates are separate perfect matching monomials, each isolatable with zero and one as edge weights.

The integer covector $\ell=(-3,1,1,1,1,1)$ takes value 2 on $u$ and a multiple of four on each $a_i$. Indeed each column has sum zero or $\pm4$ and first coordinate one. Contract $k$ boards of an $n$-board identity by $\ell$ and evaluate the first matching on all other boards. Every term is divisible by $4^k$ and the target becomes $2^k r$. This proves necessity without division in the ring.

For sufficiency take the singleton $a=u-2e$, where $e$ is the last standard coordinate vector. The vector $4e$ is an integer combination of signing columns. In fact three singleton columns minus their corresponding three-negative column give $2u$, and $4e=2u-2a$. Expand $r(a+2e)^{\otimes n}$ by subsets. For a subset of cardinality $k$, choose $x_k\in R$ with $2^kr=4^kx_k$. Its term is $x_k$ times a tensor of copies of $4e$ and $a$, hence is representable over $R$. This proves the scalar criterion. Over $\mathbb Z/2^t\mathbb Z$, the $k$th condition requires divisibility by $2^{\max(0,\min(k,t-k))}$. Maximizing over $0\le k\le n$ gives the formula above. The odd part of the modulus has two invertible.

For the unscaled target, the $k=1$ condition is $4x=2$ for some $x\in R$. Conversely this already gives a one-board formula. On the three singleton columns and corresponding three-negative column just used, give coefficients $1-x,x,x,-x$, choosing the first singleton to be $a$. The resulting vector equals $2xu+(1-2x)a=u$. Tensoring gives every positive number of boards.

## Two and three copies with zero divisors

First suppose $2$ is invertible. If $r\ne0$ and $3r=0$, the characteristic-three 10- and 28-term formulas multiplied by $r$ give upper bounds on two and three copies. The unscaled classification in the table will only need this when $3=0$, where the matching lower bounds follow by reduction to a residue field. For $3r\ne0$, the two-copy minimum is 13, every 13-term support is in the same signing orbit, and three copies require at least 40 terms even if $9r=0$. The denominators in the known 13- and 46-term formulas are powers of two, so both upper bounds transfer. [Two-copy count of Pant and Singh](https://arxiv.org/abs/2609.22928) · [Three-copy upper bound of whatever60](https://github.com/open-goat/pequalnp-proofs/pull/155653)

For any three distinct signing columns, adjoining $u$ gives a six-by-four integer matrix whose four-row minors have greatest common divisor eight. The replay verifies this for all 560 triples. If a nonzero scalar multiple $bu$ lay in their span, every such minor multiplied by $b$ would vanish by multilinearity of the determinant. This would give $8b=0$, impossible since two is a unit. Thus any nonzero scaled one-board target needs at least four labels.

Use the 127 integer covector supports from the field argument. Of these, 96 admit witnesses with value $\pm2$ on the target, and the remaining 31 have witnesses of value $\pm6$. A contraction on either kind of cut leaves a nonzero multiple of $u$ when $3r\ne0$. For cuts on two different axes we require the support to meet every product of cuts for which **at least one target value is $\pm2$**. This ensures the contracted target is nonzero despite possible zero divisors.

The replay enumerates the marginal degree vectors on either board. Length eleven has none, and length twelve has five classes. In a cut with four terms, the surviving opposite labels must be four distinct labels. If the first cut has value $\pm2$, the opposite labels must meet all 127 cuts, allowing 20 choices of a four-label set. If its value is $\pm6$, the opposite labels must meet the 96 cuts with unit target value, allowing 35. Imposing these tests and all permitted cut pairs leaves **zero** 12-term supports and a **single** 13-term orbit. The 13 columns in its representative have a square minor of determinant $-2^{21}$, a unit in $R$. Hence its coefficients are uniquely the rational quarter and half coefficients scaled by $r$. This establishes uniqueness even with zero divisors.

For fourteen terms with $3r\ne0$, the weaker ring tests leave the same 52 normalized simple support orbits as over the reals. To exclude the twelve orbits with forbidden color signatures, the replay constructs integer covectors vanishing on the fourteen columns. The greatest common divisor of their target values has odd part one or three. If the scaled target lay in the span, a power of two times $r$ or $3r$ would vanish. Both contradict the assumptions. The remaining singleton-count signatures are the four from the [field proof](https://github.com/ebyrwa/pequalnp-proofs/blob/56494bcd5a6975264f72859c576908a3b6f85eaa/notes/data/pfaffian-number/Forty.md).

For a three-copy formula, pad to 39 terms. A first cut with target value two must retain at least 13 terms. A cut with value six must retain at least ten, since a nonzero two-board scalar target needs at least ten terms by double counting its fifteen pair contractions. Each such contraction retains at least four terms and one signing occurs at most six times. If a six-valued cut retains $L\le12$ terms, the same count gives at most $6(L-10)$ singleton occurrences on either remaining board.

On the sixteen size-six design cuts, only the all-singleton cut needs a witness with target value six. Use baseline demand 10 there and 13 on the other fifteen. For a margin $x$ of total 39 and excesses $y_C$ above those demands,
$$\sum_C y_C=29,\qquad \sum_{C\ni i}y_C=4x_i+3\,1_{i\text{ singleton}}.$$
The degree enumeration leaves 12,808 classes. The pairwise tests leave 73 classes and the same 7,933 candidate triples as in the field proof. The minimum number of terms on any six-valued cut of those 73 classes is 18, so the subsequent 13- and 14-term constraints all come from unit-valued cuts. Testing the eight color counts leaves four triples, each with exactly 20 terms having three singleton labels.

Every tight covector used in the final step has target value two and nonzero signing values $\pm4$. On its 13-term formula the unit minor gives the unique coefficients. Any covered three-board term has coefficient $wr/8$ for a signed integer $w\in\{-2,-1,1,2\}$. The four values remain distinct because two is invertible and $3r\ne0$. The integer lifting argument in the field proof now applies verbatim to these numerators. Each tight contraction of the lifted residual vanishes over the rationals by the verified rational 13-term identity. The residual lies on a product of three balanced kernel lines and has coordinate sum zero. At most six of the 20 three-singleton terms can have a doubled coefficient. The coordinate sum would require $27\le20+6$, an impossibility in the integers.

Finally suppose only that $4x=2$. Then $e=2x$ is idempotent, and $R$ is the product of $eR$ and $(1-e)R$. In $eR$ the element two is a unit, with inverse $ex$. In $(1-e)R$ two is zero. If $2\ne0$, then $eR$ is nonzero. If $6=0$ it has characteristic three, and if $6\ne0$ its element three is nonzero. Any signing formula restricts to either component. Conversely a nonempty formula on $eR$ extends over the characteristic-two component with the same support by putting coefficient one on one signing and zero on the others in that component. This proves the table. [Characteristic-three minima and Lean proof](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

## Replay

`CoefficientRings.lean` proves the existence criteria over arbitrary commutative rings, the exact integer denominator criterion and the classification of all 512 one-board signings at the integer level. It uses the project's Lean 4.36.0 mathlib environment. The two low-term searches use exact integer and rational arithmetic. Keep their sources together.

```sh
lake env lean -j 1 -M 5000 CoefficientRings.lean
g++ -std=c++20 -O3 RingCounts.cpp -o ringcounts
./ringcounts
g++ -std=c++20 -O3 RingForty.cpp -o ringforty
python3 ring_forty_verify.py ./ringforty
```