# Explicit finite Walsh formulas on four, five and six boards

The products of permanents on four, five and six independent copies of K₃,₃ have formulas with **154, 534 and 1,810** signed determinant products, respectively. Every coefficient has a power of two as its denominator. The identities hold over the real numbers, over the dyadic rationals, and in every commutative ring where two is invertible.

| Boards | Previous upper | New upper | Sample terms | Correction terms | Common denominator |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 164 | 154 | 81 | 73 | 16 |
| 5 | 566 | 534 | 243 | 291 | 32 |
| 6 | 2,006 | 1,810 | 729 | 1,081 | 64 |

The construction uses the eight-point Walsh expansion from the earlier asymptotic bound. The six-board correction also uses the 13-term identity for two boards of Priyanshu Pant and Ranveer Singh. The file `base-2.txt` contains the normalized version from the earlier finite package. [Eight-point expansion](https://github.com/ebyrwa/pequalnp-proofs/blob/bb113ba2eb8543da9f61e8c35a746cbbe8ba02d8/notes/data/pfaffian-number/walsh-singleton-upper/README.md) · [Pant and Singh, Section 3](https://arxiv.org/html/2609.22928v2#S3) · [Previous finite bounds and normalized two-board input](https://github.com/ebyrwa/pequalnp-proofs/blob/cb8db7095f63f2d1fe8778cc6c2c2f3e6ef224c2/notes/data/pfaffian-number/splice-164-566-2006/README.md)

## The code

In matching coordinates put $u=(1,1,1,1,1,1)$ and $s_j=u-2e_j$. Define $F(g)=8s_g$ for the binary integers $0\le g<6$, and set $F(6)=F(7)=0$. Write $E_h=\sum_{g<6}(-1)^{h\cdot g}s_g$ for its Walsh coefficients. Here $E_0=4u$. Each odd $h$ gives twice a balanced signing, with a choice of overall sign. Each nonzero even $h$ gives a signed multiple of an indicator on two matching coordinates and has a two-signing expansion.

For $n$ boards use an $n$-dimensional space of characters. Its parameter is $z\in\mathbb F_2^n$. On board $i$ the three bits of its character $h_i(z)$ are binary dot products with three masks listed in `build.py`. The first mask selects bit $z_i$, so the map $z\mapsto (h_i(z))_i$ is injective. Write $D$ for its image.

Average $\bigotimes_i F(g_i)$ over $g\in D^\perp$. This space has $2^{2n}$ elements. Each tuple in it with $g_i<6$ for all $i$ contributes one product of singleton signings with integer multiplier $2^n$. There are exactly $3^n$ such samples. To see this, fix the top two bits of every $g_i$ to one of the three allowed values. The $n$ orthogonality equations determine the $n$ low bits uniquely.

Orthogonality makes this average equal to $\sum_{z\in\mathbb F_2^n}\bigotimes_i E_{h_i(z)}$. The summand at zero is $4^n u^{\otimes n}$. Subtract all the other summands and divide by $4^n$. If one coordinate has $h_i(z)=0$, use a four-term expansion of $4u$. If two coordinates have zero character, use the 13-term formula for $(4u)^{\otimes 2}$. The listed maps give at most two zero coordinates for each nonzero $z$.

On four boards the last two masks at site $i$ check equality of the other three bits of $z$. Exactly one nonzero word gives $h_i(z)=0$. It has ones on the other three sites. Charging two terms for each even character gives $3^4-2^4=65$ correction terms before accounting for zero characters. Each of these four exceptional words then costs four terms in place of two, giving $65+8=73$. The code enumerates all 31 and 63 nonzero words for the five-board and six-board counts.

## Verification

Each witness row gives one normalized signing index for each board, followed by its integer coefficient numerator. The filename gives the common denominator. The independent checker reconstructs all sixteen normalized columns from the 512 edge signings of K₃,₃. It verifies the coefficient of every matching tuple.

Python 3.10 or later is required. Run `python build.py` in this directory. The final line confirms 46,656 matching coefficients for the six-board formula. To check a stored witness directly, run `python check_witness.py witness-4-154-16.txt`, using the corresponding filename for the other cases.
