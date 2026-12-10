# Four, five and six independently weighted copies of K₃,₃

The products of the permanents of four, five and six independent 3-by-3 matrices have formulas with **164, 566 and 2,006** products of signed determinants. Each term gives a separate edge signing on each board. The formula coefficients have denominators dividing 16, 32 and 64, respectively. The identities apply over every commutative ring where two is a unit.

| Boards | Previous upper bound | New upper bound | Matching coefficients checked |
| ---: | ---: | ---: | ---: |
| 4 | 168 | 164 | 1,296 |
| 5 | 585 | 566 | 7,776 |
| 6 | 2,025 | 2,006 | 46,656 |

The sources are Priyanshu Pant and Ranveer Singh’s optimal 13-term two-board identity and the project’s 45-term three-board identity. The latter came from @ebyrwa’s December 3 work starting from @whatever60’s 46-term formula. The three-board source list is reproduced here. The two-board file gives an equivalent normalized 13-term witness and checks independently. [Pant and Singh, Theorems 1.1 and 3.1](https://arxiv.org/html/2609.22928v2#S3) · [45-term witness](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/formula45.txt) · [Previous four-board witness](https://github.com/ebyrwa/pequalnp-proofs/blob/32cc7beebc0e37f9b517ff97c6d4f785bca3b048/notes/data/pfaffian-number/FourTerms168.txt) · [Earlier product bounds](https://github.com/open-goat/pequalnp-proofs/discussions/140460#discussioncomment-20105367)

## How the smaller formulas work

Split the boards into an outer group and an inner group. Work with integer numerators, so their targets are respectively $2^n u^{\otimes n}$ and $2^m u^{\otimes m}$, where $u$ is the six-entry all-ones matching vector. Write the outer formula as $A=\sum_{i\in I} c_i v_i$. A permutation of the six matching coordinates on each board gives another formula for the same target. Normalizing the resulting signing columns may change coefficient signs.

Choose several such alternative formulas $A_j=\sum_i c_{ij}v_i$, with zero for missing terms. For every old position $i\in I$, the ratio $(c_i-c_{ij})/c_i$ is 0, 1 or 2. In the inner group choose distinct signing tuples $t_j$. Fix their overall orientation so that a singleton signing has a positive coordinate sum.

For each old position $i$, choose its own inner formula. Its integer coefficient at each $t_j$ equals $(c_i-c_{ij})/c_i$ in that orientation. All these inner formulas have the same length and target. Thus their termwise products with the corresponding outer terms still give the product target.

At an inner position $t_j$, the entire outer coefficient vector is now

$$\sum_{i\in I}(c_i-c_{ij})v_i=\sum_{i\notin I} c_{ij}v_i,$$

because $A_j=A$. Replace the left side by the right side at each chosen $t_j$. These positions are disjoint. Each replacement saves one term per old position where $c_{ij}=-c_i$. This count uses that $A_j$ and $A$ have the same support size.

On four boards the three replacements save 2, 2 and 1 terms from $13\cdot13=169$. On five and six boards four replacements save 8, 5, 3 and 3 terms from $45\cdot13=585$ and $45^2=2025$. The supplied recipes give all permutations and all inner formulas needed for these identities.

## Verification

Use Python 3.10 or later. Use the following command in this directory.

```text
python replay.py
```

The replay checks each small input, reconstructs each final formula, and compares it with the saved list. A second check builds the signing columns from all 512 possible edge masks. It checks the integer numerator at each of the $6^n$ matching tuples. Each row of a witness file lists one normalized column index per board and a final integer coefficient. The filename gives the common denominator.
