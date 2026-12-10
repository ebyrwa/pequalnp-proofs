# A gap between formula length and all fractional linear cuts at the critical precision

Let h(n,t) be the minimum number of signed determinant products for n independent K₃,₃ boards over Z/3ᵗ. Let τ(n,t) be the fractional covering bound using **every** linear functional on the matching coordinates that detects the target. A fractional cover gives a nonnegative weight to each signing tuple, with total weight at least one on every detecting cut. At the central precision t=⌊n/16⌋ the formula length satisfies

$$
\liminf_{n\to\infty}\frac{h(n,t)}{\tau(n,t)}
\ \ge\ \frac{1211862627}{1073741824}>1.1286.
$$

There is also a finite example. At 1,024 boards over Z/3¹⁰⁵ the minimum formula length is **more than 2.0243 times** the fractional bound. Both estimates compare actual formulas with the full fractional covering problem. [Definition of the fractional bound and its universal upper estimate](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md)

## Transfer from a fixed number of real boards

Let hℝ(b) denote the real minimum at b boards. For any fixed real z, take positive integer precisions satisfying t=n/16+z√(15n)/16+o(√n). Write Φ for the standard normal cumulative distribution function. Then

$$
\liminf_{n\to\infty}\frac{h(n,t)}{(8/3)^n}
\ \ge\ \Phi(z)\sup_{b\ge1}\frac{h_{\mathbb R}(b)}{(8/3)^b}.
$$

The same right-hand side bounds the limit inferior of h/τ from below because τ(n,t)≤(8/3)ⁿ. In particular, if the real exponential rate is strictly greater than 8/3, then the ratio of formula length to the fractional bound tends to infinity throughout this precision window. The numerical lower bound at its center is unconditional.

Fix b. Every support with fewer than hℝ(b) signing tuples misses the target in its rational column span. If its integer column matrix has rank r, select r independent columns and r+1 rows on which the minor formed with the target is a nonzero integer Δ. For any representation of a scalar multiple a of the target on that support over Z/3ᵗ, multilinearity gives aΔ=0 in the ring. Indeed, substitute the representation into the last column. Every resulting minor of r+1 support columns vanishes over the integers. There are finitely many candidate supports. Choose dᵦ greater than all the exponents of three in these selected nonzero minors. A target scalar with additive order at least 3^dᵦ therefore requires hℝ(b) terms or more. This argument also covers an empty support by a one-row target minor. [Support and precision argument](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/README.md)

Contract the other m=n−b boards, using the sixteen design cuts on each. Fifteen cuts have target value two and one has target value six. Every signing label occurs in exactly six cuts, and its nonzero evaluations are units ±4. A sequence using the all-ones cut j times leaves the target scalar 2ᵐ3ʲ with additive order 3^(t−j) when j<t. If j≤t−dᵦ, at least hℝ(b) terms must survive. Each term of the original formula occurs in exactly 6ᵐ cut sequences before combining terms. Summing the inequalities gives

$$
h(n,t)\ \ge\ h_{\mathbb R}(b)(8/3)^m\Pr[J\le t-d_b],
\qquad J\sim\operatorname{Binomial}(m,1/16).
$$

For fixed b and dᵦ the standardized endpoint tends to z. The binomial central limit theorem gives the stated bound for this b. Taking the supremum over fixed b proves the transfer theorem.

## Explicit constants

The same finite argument works with any proved lower count A for a b-board scalar of additive order at least 3ˢ. Replace hℝ(b) by A and dᵦ by s. Six boards allow A=811 and s=32. Four further design contractions give A=41,046 at ten boards and s=36. At each contraction the additive order loses at most one factor of three. The incidence inequalities for the sixteen size-six blocks and the test that every triple of labels misses some cut give the successive counts 2,164, 5,772, 15,392 and 41,046. Their proof applies to these scalar targets because it counts surviving terms without dividing their coefficients by three. [Six-board scalar theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/README.md) · [Ten-board cut verification](https://github.com/ebyrwa/pequalnp-proofs/blob/7896472f65c2a207a68b73dd1c9046b581a39b90/notes/data/pfaffian-number/dyadic-ten-board-195745/README.md)

At the center, Φ(0)=1/2 and the ten-board bound gives (41046/2)(3/8)¹⁰. For the finite example take b=6, m=1018 and t−s=73. The exact binomial sum, multiplied by 811(3/8)⁶, lies between 2.0243 and 2.0244. Since τ≤(8/3)ⁿ, its lower endpoint is also a strict lower bound for h/τ.

## Replay

Run `python check.py` in this directory with Python 3.10 or later. The checker verifies the cut incidence counts and both numerical claims with integer and rational arithmetic.
