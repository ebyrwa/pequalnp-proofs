# At least 83 of the 84 tight children at seven-board equality need other six-board optima

Suppose a seven-board signed determinant formula of length 1,152 over the field of three elements exists. Choose a minimum representative with the fewest singleton occurrences. **Across the entire formula, at most one of its 84 tight ordinary cuts can belong to either of the two published 460-term six-board orbits.** Each of the seven axes has twelve tight cuts and three loose cuts. Attainment of 1,152 remains open.

Two tight children on the same axis cannot both be known. The signed-overlap calculations proving this exclude disjoint edges and edges with a common endpoint. For two children on different axes, this packet proves that their common five-board formula would impose incompatible counts on a 4-by-4 table. [Same-axis proof](same-axis.md) · [Disjoint-edge proof](disjoint.md)

The two 460-term witnesses, the five-board words obtained by cutting them, and the seven-board equality margins are earlier project contributions by ebyrwa. The comparisons here use signed physical equivalence, which permits independent permutations of the six matching coordinates on each board and permutations of the boards. [Six-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Seven-board equality margins](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md)

## When the two cuts lie on different axes

Let F be a tight cut on A and G a tight cut on B. Apply the B cut to F and the A cut to G. The two orders give the same signed five-board word. Its 184 sites are distinct since the five-board minimum equals 184.

Each term of F in this common word has a unique label on B. The terms therefore partition the 184 sites into four classes of size 46. Similarly, G partitions the same sites by their A label. The intersections of the four classes in each partition give the 4-by-4 table of the A and B labels selected by both cuts. No other parent terms have those label pairs.

The seven-board equality classification gives count 12 at pairs of labels of the same degree and 11 otherwise. Each tight cut retains two labels of degree 114 and two of degree 116. Thus the table has exactly eight cells of each size, and its largest and smallest cells differ by one.

## All alignments of the common five-board word

For each potential six-board child, the selected B or A cut may be on any of its six boards at any of the fifteen physical edges. The 180 cuts of the two witnesses have five signed five-board symmetry classes. The program checks the supplied transformations into the five reference words. It distinguishes the classes by their integer matching-coefficient histograms. Unequal classes cannot represent the same signed double cut.

Within a class, bring both five-board children into the reference coordinates. Each gives a partition of the 184 reference sites into four classes. Relabeling the classes preserves the largest and smallest cells. The remaining relative freedom is precisely a signed self-map of the reference word. Thus it suffices to fix any starting partition on the first side and enumerate all symmetry images of the starting partitions on the second.

The verifier enumerates all 120 board orders. On every board it tests all 720 physical permutations against local label degrees. At each prefix it tests the already determined pair counts and the projected supports on three or four boards. A signed self-map must preserve all these data. It then compares complete sites and coefficients at every surviving transformation. The independent replay performs all full-word comparisons directly on the supplied edge-mask data.

| Five-board class | Signed self-maps | Starting partitions | Partitions after all self-maps | Smallest possible table spread |
|---|---:|---:|---:|---:|
| Orbit 12 | 720 | 7 | 46 | 14 |
| Witness 1, edge {0,3} on board 0 | 240 | 7 | 16 | 30 |
| Witness 1, edge {3,4} on board 0 | 11,520 | 10 | 256 | 14 |
| Witness 45, edge {0,3} on board 0 | 16 | 2 | 2 | 14 |
| Witness 45, edge {3,4} on board 0 | 48 | 2 | 2 | 14 |

Every possible table has spread at least 14. The required spread is one. This excludes two known six-board children on different axes. The same-axis result then gives the stated bound of one across all 84 cuts.

## Double cuts in the original five-board orbits

There is a further consequence for the two original 184-term five-board orbits, labeled 0 and 12. Earlier work proves that any 460-term optimum with three cuts from these two orbits on one board is one of the two published six-board words. For any pair of parent axes, at least one axis has twelve tight children outside both known six-board orbits. When each of these twelve children is cut on the other axis, at most two of its cuts belong to orbit 0 or 12. Consequently at least **120 of the 144 tight double cuts** for that axis pair lie outside both original five-board orbits. This gives at least 2,520 such double cuts over the 21 unordered pairs of axes. The count is of occurrences and allows different cuts to produce equivalent words. [Three original children classify the six-board parent](https://github.com/ebyrwa/pequalnp-proofs/tree/main/notes/data/pfaffian-number/six-board-three-original-cuts)

## Replay

Use Python 3.10 or later, NumPy, and a C++17 compiler. Use WSL on Windows. Run these commands in the packet directory.

~~~sh
python -B peaks.py
python -B verify.py --work work
python -B adjacent.py --work work
python -B cross.py --work work
~~~

The masks and earlier child transports are preserved in the packet. The cross-axis test independently enumerates every signed automorphism of each reference child. Its only input data are these masks and the checked transports.
