# Signed determinant formulas on seven and eight independent boards

There are dyadic formulas with **6,016** terms on seven copies of K₃,₃ and **19,166** terms on eight. Pairing the earlier four-board formula with the three-board or four-board formula gives 6,930 and 23,716 terms, respectively. The new denominators divide 256 and 512. Both identities apply over every commutative ring in which two is invertible. [Earlier finite formulas](https://github.com/ebyrwa/pequalnp-proofs/blob/d1a9edd303505f5757ab9f378c3111db2d405680/notes/data/pfaffian-number/finite-walsh-154-534-1810/README.md)

| Boards | Character-space dimension | Sample terms | Correction terms | Matching coefficients checked |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 6 | 4,374 | 1,642 | 279,936 |
| 8 | 7 | 13,122 | 6,044 | 1,679,616 |

On n boards the character parameter z has n−1 bits. The low bits of the first n−1 local characters are the individual bits of z. The last low bit is the sum of the first four, taken modulo two. The other two bits at each site are binary linear forms with the masks in `maps7.json` or `maps8.json`.

Use the eight-point expansion and average over the orthogonal space of this character code. For each of the 3ⁿ choices of the high bits of the occupied sample points, the n−1 independent equations leave exactly two choices of the low bits. This gives the sample count in the table. Subtract the contributions of all nonzero character tuples as in the earlier finite formulas. The generator checks every correction against the supplied map. [Eight-point expansion and orthogonality proof](https://github.com/ebyrwa/pequalnp-proofs/blob/bb113ba2eb8543da9f61e8c35a746cbbe8ba02d8/notes/data/pfaffian-number/walsh-singleton-upper/README.md)

The two-board input is the normalized form of the 13-term formula of Priyanshu Pant and Ranveer Singh. The three-board input is @ebyrwa's 45-term witness, obtained from @whatever60's earlier 46-term formula. The generator verifies the supplied local inputs directly. [Pant and Singh, Section 3](https://arxiv.org/html/2609.22928v2#S3) · [Three-board witness](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/formula45.txt)

## Verification

Each row in a witness lists the normalized signing indices followed by its coefficient numerator. The filename gives the common denominator. The separate checker reconstructs the signing columns from the 512 edge masks and checks every matching tuple.

Python 3.10 or later is required. Run `python build.py` in this directory. The last line confirms 1,679,616 matching checks on eight boards.
