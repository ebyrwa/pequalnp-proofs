# Independent nine-cut check

The nine-cut check gives an additional finite obstruction to a 181-term formula on five boards over the field of three elements. It uses the preceding four-board classification, the five allowed two-board tables and the exhaustive neighbor enumeration in the main replay. It independently reconstructs the cut grid and tests a different necessary condition on its marginals.

After running the package replay, execute this command from the package directory.

```sh
python3 -u audit/independent_grid.py --work-dir ./checked
```

The checker reads three generated files: `even/even-distance.in`, `obstruction/neighbors.txt` and `margins/pair-tables.json`. It regenerates the 720 signed coordinate actions and checks every one of the 64 supplied signed orbit placements. Completeness of the neighbor list comes from the main C++ enumeration. That enumeration visits all 24 orders of the four boards and all independent matching permutations. Its early bounds count potential unsigned matches, so they also bound the eventual opposite-sign matches.

## From 181 terms to a labeled grid

Normalize each first-board cut to take value one on the target. There are nine such normalized cut profiles with support of size four avoiding the 19-fold label. Their negatives scale the target by minus one. Every term coefficient of either sign is allowed in the decoding. The unique signed four-board orbit includes the sign changes from normalizing each transformed matching column. A single common relabeling of the four remaining boards fixes the top-left slice at the reference formula.

Each cut takes 72 raw terms and has even counts at all labels on each remaining board. The four-board classification applies to these raw terms: its tight cuts select 28 terms, the known minimum for three boards. Repetition on a tight cut would allow reduction below 28. Every label of a four-board cut belongs to a tight cut, so its 72 four-tuples are distinct. On the original first board, every ordinary label appears on four of the nine cuts, and every pair of ordinary labels appears together on at least one cut. Thus no two of the 162 terms at ordinary labels project to the same four-tuple. This includes two terms at the same first-board label.

The nine signed cut profiles form six zero-sum triples, the rows and columns of a three-by-three grid. Two cuts on a line share two first-board labels, with opposite signs on both, giving 36 common terms of opposite sign. Two cuts outside a common line share one label, with matching signs, giving 18 common terms of equal sign. At each projected word, the coefficient on the third cut in a line is the negative of the sum of the first two. Shared terms cancel, and a term present only once changes sign.

Fix the top-left cut at the representative P. Choose each ordered pair of right and lower neighbors from its complete list Q. The two line endpoints are forced by the zero-sum rule. If the right neighbor equals gP, its complete neighbor list is gQ, independent of which transporter g was chosen. Enumerate the center from this list. Check its required overlaps and construct the remaining grid entries from the same zero-sum rule. The code checks every pair of grid entries and decodes each signed word against both orientations of the nine first-board label profiles. All 18 profiles are distinct. This produces 1,536 possible anchors and 640 completely decoded grids.

## Marginal invariant

For an axis of any decoded grid, count its ten possible labels at each of the nine ordinary first-board labels. Record how many entries of this nine-by-ten table have each value. The resulting histogram is invariant under all row and column permutations. The allowed histograms come directly from each of the five pair tables in both orientations after deleting its unique row of sum 19.

| Origin | Entries equal to 0 | 1 | 2 | 3 | 4 | Axis comparisons |
|---|---:|---:|---:|---:|---:|---:|
| Allowed | 9 | 0 | 81 | 0 | 0 | |
| Allowed | 0 | 27 | 54 | 9 | 0 | |
| Observed | 6 | 27 | 36 | 21 | 0 | 1,536 |
| Observed | 0 | 36 | 45 | 0 | 9 | 1,024 |

All four axis comparisons fail for every one of the 640 grids. See the accompanying verification log for the checked counts.
