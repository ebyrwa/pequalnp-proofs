# The 310 vertex-symmetry types of minimum three-board signing supports

The 18,432,000 labeled minimum supports for twice the product of three K₃,₃ permanents modulo eight form **310 orbits** under independent graph vertex relabelings and exchange of boards. A support records the eight signing tuples with nonzero coefficient. The count identifies each signing with its overall negative. The same support classes occur for every feasible scalar of additive order four. [Minimum-support enumeration](https://github.com/ebyrwa/pequalnp-proofs/blob/d6c730a6ac5343dffb326ab384aa6c4772162db0/notes/data/pfaffian-number/enumeration-of-minimum-formulas-mod-eight/README.md) · [Order-four support transfer and the one- and two-board classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/2cc8ac52aba2656a62d81853b38afa9f3bcff591/notes/data/pfaffian-number/order-four-two-board-support-stars/README.md)

Three matching rows of each board have the same signs on every term, and the other three matching rows are distinct. The repeated triple is unique. Call the triple *mixed* when it contains matchings of both permutation parities. Its complementary triple then also has mixed parity.

| Boards with a mixed triple | Labeled choices of triples | Size of group acting on each fixed menu | Support orbits | Labeled supports |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | 1,296 | 14 | 18,432 |
| 1 | 216 | 144 | 66 | 497,664 |
| 2 | 1,944 | 48 | 134 | 4,478,976 |
| 3 | 5,832 | 48 | 96 | 13,436,928 |
| **Total** | **8,000** | | **310** | **18,432,000** |

## How the vertex action works

A perfect matching of K₃,₃ is a permutation in S₃. Independent vertex relabelings in the two parts act by left and right multiplication. Exchanging the parts gives inversion. These operations induce all 72 permutations of the matching coordinates that preserve the unordered partition into three even and three odd matchings. On one board they give two possible kinds of triples. The pure-parity triple has two labeled choices. There are eighteen mixed triples.

Normalize the signings to be positive on the repeated triple. The four possible signing labels then correspond to a single negative at one of the other three matching coordinates, or negatives at all three. With a pure-parity triple fixed, the graph operations permute all three singleton labels freely. With a mixed triple fixed, they only interchange the two singleton labels in the majority parity class. The three-negative signing stays fixed. Permutations of the repeated coordinates have no further effect on the labels.

Fix k mixed boards in the first k positions. The effective subgroup on signs has local factors S₂ on each mixed board and S₃ on each pure board. The boards of each type can also be permuted independently. Conversely all these operations come from graph vertex relabelings and board permutations. Every labeled choice of triples with k mixed boards can be moved to the same reference choice. Its orbit contains binom(3,k)·18ᵏ·2³⁻ᵏ such choices. A support orbit of size m for fixed triples thus contains m times this many fully labeled supports.

## Exact enumeration and representatives

The input is the published list of fourteen support representatives for unrestricted matching-coordinate permutations on fixed triples. The verifier checks their coefficients at all 64 distinct matching rows and expands their orbits. It recovers exactly 2,304 different supports for one fixed set of three triples. Completeness follows from the prior support count and its unique repeated triples. [Fourteen representatives and completeness proof](https://github.com/ebyrwa/pequalnp-proofs/blob/9b2f3054eec1228104897ce62c0f7630109f3f44/notes/data/pfaffian-number/three-board-minimum-support-orbits-mod-eight/README.md)

For each k, the verifier calculates the induced operations directly from permutations of graph vertices. It partitions the 2,304 supports into orbits under those operations. A second count sums the number of supports fixed by each operation and divides by the group size, using Burnside's lemma. Both calculations give the orbit count in each row of the table.

The file `physical-orbits.json` lists a representative for every physical orbit. The field `split` is k. The first k boards are mixed. Digits 0 and 1 denote their majority-parity coordinates, and digit 2 the minority coordinate. On pure boards the singleton labels appear in any fixed order. On every board digit 3 denotes the three-negative signing. The fields `fixed_size` and `labeled_size` count the orbit with the three triples fixed and with all matching labels restored, respectively.

Run `python3 -B verify.py` with Python 3. The replay uses only the standard library and checks the entire representative file.

