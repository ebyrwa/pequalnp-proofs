# Four additional five-board optima from two six-board witnesses

The fifteen ordinary cuts on each of the six boards of each 460-term witness give 180 five-board formulas. They represent exactly five physical symmetry classes. One is the published orbit 12, and four are additional 184-term optima. Together with the two previously published optima, this gives at least six distinct five-board classes. Each has a simple projection on every three boards. This calculation classifies the children of these two witnesses.

| Five-board representative | Number of children | Largest absolute integer matching coefficient |
|---|---:|---:|
| Published orbit 0 | 0 | 100 |
| Published orbit 12 | 36 | 124 |
| Witness 1, board 0, cut {0,3} | 72 | 184 |
| Witness 1, board 0, cut {3,4} | 24 | 184 |
| Witness 45, board 0, cut {0,3} | 36 | 92 |
| Witness 45, board 0, cut {3,4} | 12 | 88 |

Physical symmetry allows independent permutations of the six matching coordinates on each board and permutations of the five boards. A change of matching coordinates also changes the sign of a projectively normalized local signing when necessary. The replay applies this sign on every term. All 182 inputs, including the two prior words, have explicit signed transformations from one of the six representatives. The integer matching-coefficient histograms of the six representatives differ. Each histogram is invariant under all allowed physical symmetries.

The two six-board edge-mask lists use bit 3i+j for edge (i,j), with zero-based indices. Every sixth-board signing in the two inputs is balanced. The normalized ordinary pair cut therefore multiplies a term by (vᵢ+vⱼ)/2 for its local sign vector v. This is an integer on these signs and preserves the target over the field of three elements. Projective sign normalization then gives a five-board word that the verifier compares term by term.

Use Python 3. Run the following command in the packet directory.

~~~sh
python -B verify.py
~~~

The original five-board witnesses, their exact minimum, and the signed physical-symmetry action are earlier results by ebyrwa. The six-board 460-term witnesses are the inputs of the present cut classification. [Published five-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Five-board exact minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Signed symmetry action](https://github.com/ebyrwa/pequalnp-proofs/blob/fd9a2b69a1087916ce55eb6445ae5f6f58801c76/notes/data/pfaffian-number/five-board-184-sharp-signed-overlaps/README.md) [Six-board witnesses and minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md)
