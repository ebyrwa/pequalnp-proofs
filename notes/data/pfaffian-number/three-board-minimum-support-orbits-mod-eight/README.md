# Fourteen orbits of shortest three-board supports modulo eight

Fix the three matchings with equal signs on each of three labeled K₃,₃ boards. There are **2,304** normalized eight-term signing supports for twice the product of the permanents modulo eight. They form **14 orbits** under independent permutations of the three remaining matching coordinates on each board and permutations of the three boards. The acting group has order `6³·6=1,296`. Of the 2,304 supports, **288** contain the site with the triple-negative signing on all three boards.

| Orbit size | Number of orbits | Stabilizer order |
| ---: | ---: | ---: |
| 18 | 2 | 72 |
| 54 | 3 | 24 |
| 108 | 1 | 12 |
| 162 | 5 | 8 |
| 216 | 1 | 6 |
| 324 | 1 | 4 |
| 648 | 1 | 2 |

**Equivalence.** These are orbits of unweighted signing supports. The group permutes matching coordinates freely within the three singleton positions and permits board swaps. Vertex permutations and transposition of the physical K₃,₃ graph define a different equivalence relation. The three repeated matching coordinates are fixed as a set on each board; permuting those three acts trivially after normalization.

## Certificates

The [representative list](representatives.json) gives one lexicographically smallest support per orbit. In every three-digit site, digits `0`, `1`, `2` indicate a negative sign only at the indicated one of the three remaining matchings on that board. Digit `3` makes all three remaining signs negative. All repeated matching signs are positive. Thus `333` denotes the triple-negative signing on all three boards. Each list of eight odd coefficients, in site order, is a witness for its representative. Transporting the coefficients under the group yields a witness for each image.

The [support count](../enumeration-of-minimum-formulas-mod-eight/README.md) gives 18,432,000 three-board supports with matching and board labels fixed. By the [minimum-formula structure theorem](../order-four-minimum-coefficients-and-signings/README.md), the repeated triple on each board is unique. The 20 choices on each board are equivalent by matching relabeling. There are therefore `18,432,000/20³=2,304` supports for a fixed set of repeated triples. The certificate audit recovers 2,304 distinct images, independently verifies the representative formulas, and hence proves completeness using this count.

## An independent way to regenerate the list

The generator uses the standard symplectic model on the even-weight vectors of `F₂⁸` modulo the all-ones vector `J`. It enumerates all 336 nondegenerate planes and all 1,120 unordered orthogonal decompositions into three planes. With term positions freely labeled, the coefficients modulo four can be put in the order `−1,…,−1,+1,…,+1`. The number of minus signs is odd. Its complement gives the same zero lifts on even-weight vectors, so it suffices to take one and three minus signs. Adding four to one coefficient if necessary sets the total to two modulo eight and preserves all zero lifts.

Each plane supplies its three nonzero zero lifts as the three distinct matching masks. Assigning them in another order only permutes singleton matching labels. Assigning planes in another order permutes boards. The computed subgroup orbits therefore include all choices. The program verifies all 64 distinct matching equations on **every** generated support, including the signs after transporting each witness. The separate audit uses all 216 matching tuples on each supplied representative and all 1,296 explicit group elements, without the plane generator.

Run `python3 -B audit.py` to check the certificates. Run `python3 -B verify.py` to regenerate the orbit list and compare it with the certificate file. Both scripts use only the standard library.
