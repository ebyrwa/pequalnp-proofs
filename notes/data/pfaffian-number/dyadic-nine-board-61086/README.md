# A 61,086-term formula on nine independent boards

The product of the permanents on nine independent copies of K₃,₃ has a formula with **61,086 signed determinant products**, with common denominator **1,024**. The previously supplied eight-board formula times a four-term one-board formula gives 76,664 terms. The new formula holds in every commutative ring where two is invertible. [Seven- and eight-board formulas and donor credits](https://github.com/ebyrwa/pequalnp-proofs/blob/405bc3229c0cfe73ffd4d2ef28f54ddf833ad62e/notes/data/pfaffian-number/dyadic-seven6016-eight19166/README.md)

The construction uses the same finite Walsh expansion. On nine boards the binary character parameter has eight bits. The first eight character low bits are the parameter bits. The ninth is the parity of the first five. The eighteen high-bit linear forms are fixed by `maps9.json`. Each of the 3⁹ occupied high-bit choices admits exactly two low-bit solutions to the sampling equations. This gives 39,366 sample terms.

Of the 255 nonzero character tuples, 76 have no zero coordinate, 87 have one, 84 have two, and eight have three. The pairs and triples of target factors use the normalized 13-term formula of Priyanshu Pant and Ranveer Singh and the project's 45-term three-board witness. The generator enumerates 21,720 correction terms. The separate edge-mask checker verified all **10,077,696** matching coefficients. [Pant and Singh, Section 3](https://arxiv.org/html/2609.22928v2#S3) · [Three-board witness](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/formula45.txt)

## Verification

Python 3.10 or later is required. Run `python build.py` to generate the witness and verify it. To generate only the witness, run `python build.py --generate-only`. The generated file has SHA-256 `138880769f3816927804ec9310e420e94e78ea7b0e733b2098a3f9eaf78ddf52`.

For a faster independent check, compile `audit_large.cpp` with a C++20 compiler. The command below uses GNU C++ with OpenMP.

~~~sh
g++ -O3 -march=native -std=c++20 -fopenmp audit_large.cpp -o audit_large
OMP_NUM_THREADS=4 ./audit_large 9 61086 1024 witness-9-61086-1024.txt
~~~

The checker reconstructs the sixteen normalized signing columns from all 512 edge masks and verifies every matching tuple.
