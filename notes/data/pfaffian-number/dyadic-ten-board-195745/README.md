# A 195,745-term formula on ten independent boards

For the product of the permanents on ten independently weighted copies of K₃,₃, the supplied list has **195,745 distinct signed determinant products** with common denominator **2,048**. It improves the 244,344-term product of the nine-board formula and a four-term one-board formula. The direct integer checker evaluated all **60,466,176** matching coefficients. The identity is valid in every commutative coefficient ring in which two is invertible. [Previous nine-board witness](https://github.com/ebyrwa/pequalnp-proofs/blob/53ad337f2589d1d9093e932400a90b2d8a72ba86/notes/data/pfaffian-number/dyadic-nine-board-61086/README.md)

## Construction

Use the six occupied points of the eight-point Walsh construction on each board. The ten-board binary dual code has nine parameter bits. The first nine low-bit linear forms are the individual parameter bits. The last is the parity of the first five. The twenty high-bit forms are specified by integer masks in maps10.json.

The low-bit forms span all nine parameter coordinates. Therefore each of the 3^10 choices of occupied high bits has exactly two low-bit solutions to the sample's nine linear equations, giving 118,098 sample terms. Of the 511 nonzero dual words, respectively 143, 153, 174, 35 and 6 have zero on exactly 0, 1, 2, 3 and 4 board characters. For two, three or four zero characters the correction uses the 13-, 45- or 154-term dyadic target formula on those boards. The generator emits 77,647 correction terms. After collecting equal words the final list has 195,745 entries. [Eight-point expansion, four-board correction and prior credits](https://github.com/ebyrwa/pequalnp-proofs/blob/d1a9edd303505f5757ab9f378c3111db2d405680/notes/data/pfaffian-number/finite-walsh-154-534-1810/README.md)

The independent checker reconstructs each possible local signing from the 512 edge masks. It checks the full signed list on every matching word. The sum of absolute integer numerators is 279,916. The text witness has SHA-256 1153f6867bc0fbaf100211b1013effb74ab4a08eacffb090165ebfe96e6131e0.

## Finite lower bounds

Over the reals and every field except characteristics two and three, the ten-board minimum lies between **41,046 and 195,745**. Here are the corresponding intermediate bounds.

| Boards | Lower | Upper |
|---:|---:|---:|
| 7 | 2,164 | 6,016 |
| 8 | 5,772 | 19,166 |
| 9 | 15,392 | 61,086 |
| 10 | 41,046 | 195,745 |

To verify the lower column, start from the published six-board bound 811. If each one-board design contraction needs at least a terms and the full formula has length k, the design gives 6k≥16a and each label has multiplicity at least m=max(0,ceil((6a−2k)/4)). This follows because the sum of the six cut masses containing label i equals 4x_i+2k. If k<16m the margins are impossible. If 0≤k−16m≤3 and a>6m, the extra units of multiplicity lie on at most three labels. Some design cut avoids all of them, giving only 6m terms. The checker verifies that property on every triple of labels and applies these tests four times. Since each design contraction loses at most one ternary digit, the same lower column applies over Z/3^t at t≥33,34,35,36 respectively. [Six-board field certificate](https://github.com/ebyrwa/pequalnp-proofs/blob/38d9225e65fbb9ff7d554894ec2107c1b94158ec/notes/data/pfaffian-number/all-fields-113-303-811/README.md) · [Six-board precision transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/README.md)

## Replay

Use Python 3.10 or later to regenerate the coefficient list and check the cut counts.

~~~text
python build.py --generate-only
python field_bounds.py
~~~

For the direct check, use a C++20 compiler with OpenMP. Run these commands in this directory with GNU C++.

~~~sh
g++ -std=c++20 -O3 -march=native -fopenmp audit_large.cpp -o audit_ten
OMP_NUM_THREADS=8 ./audit_ten 10 195745 2048 witness-10-195745-2048.txt
~~~
