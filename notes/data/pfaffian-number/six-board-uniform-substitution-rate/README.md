# A uniform 46-term substitution gives an exponential rate at most 2.604291

Either of the two exact 460-term formulas on six independent K₃,₃ boards supplies a linear map that replaces one balanced board by five boards. Each of the ten possible input signings uses exactly **46** output terms. Consequently the characteristic-three minimum on eight boards is at most **3,220** and on nine boards at most **8,464**. The exponential rate is at most the fourth root of 46, approximately **2.6042906872**. The earlier bound was below 2.637457. [460-term witnesses and matching lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Earlier substitution and rate](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md)

## The linear maps

Write u for the six-entry all-ones matching vector and B for the ten-by-six matrix whose rows are the projective balanced signings, oriented with first coordinate +1. On each possible marked board of either witness, group its 460 terms by their row b of B. Absorb all orientation signs in the coefficient. Let Yᵦ be the sum of the five-board terms in that group.

The matrix B has rank five over F₃. Appending all 7,776 columns of Y to B leaves the rank at five. Appending the further row (u,u⊗⁵) also leaves the rank at five. The first equality shows that every relation among the b also holds among the Yᵦ. The second gives T(u)=u⊗⁵ for the resulting linear map T on the balanced hyperplane. The verifier checks all twelve marked choices. Each b occurs 46 times, and all 460 projected five-board words are distinct across all groups. Thus a substitution in a reduced balanced formula keeps all the output words distinct. This also provides a direct enumeration of each larger witness from either seed.

## Optimal cost for one signing

For any of the twelve maps each of its ten image tensors has signed-determinant length exactly 46, even when all sixteen signings are allowed on every output board. If one image had a shorter expression, replacing its group in the six-board formula would contradict the exact lower bound 460.

More generally, among **all** linear substitutions on the balanced hyperplane over F₃ that send u to u⊗⁵, the least possible worst-case image length is 46. Each of the fifteen ordinary cuts gives a representation of u on its four balanced labels with nonzero coefficients. The corresponding four image lengths must sum to at least 184, the exact five-board minimum. Each of the ten labels occurs in six cuts, so the ten lengths sum to at least 460. The constructed maps attain equality in every one of these inequalities. [Exact five-board minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md)

## Counts beyond six boards

Let bₙ be the minimum when only balanced words are allowed. Then bₙ₊₄ ≤ 46bₙ. Balanced seeds on one through four boards have lengths 4, 10, 28 and 70. Consequently if n=4k+j with 1≤j≤4, the unrestricted minimum is bounded by 46ᵏ times the j-th seed length. [Three-board seeds](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Four-board seed](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

| Boards | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Upper bound | 1,288 | 3,220 | 8,464 | 21,160 | 59,248 | 148,120 |

The same constructions apply to additive orders three and six by transferring the final coefficients. The project's fixed-precision lifting theorem identifies the exponential rate for unit targets modulo every fixed power of three, and at sublinear precision, with the F₃ rate. These rates therefore also lie at most at 46^(1/4). The rate with the precision limit taken first is at least 8/3, giving a ratio of at least (8/3)/46^(1/4), greater than 1.02395. [Fixed and sublinear precision](https://github.com/ebyrwa/pequalnp-proofs/blob/867928a73d60277fd1fbbf59efa3e44c414480ef/notes/data/pfaffian-number/board-coefficient-growth/README.md) · [Precision-limit separation](https://github.com/ebyrwa/pequalnp-proofs/blob/8ae7a9db980ed0a27086b363c74685772c9c70c9/notes/data/pfaffian-number/localized-rates-and-precision-limits/README.md)

## Verification

Run `python3 -B verify.py` with NumPy and a C++20 compiler. The C++ checker expands both certificates directly from their edge masks. It verifies every one of the 46,656 matching coefficients of each witness and records the integer distributions before reduction. The Python checker separately groups the signed five-board outputs and tests the rank identities and numerical bounds.
