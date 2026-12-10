# Neighbor counts across all menus on three boards

The 18,432,000 shortest normalized three-board signing supports for twice the permanent modulo eight have **2,691,072,000 unordered pairs differing by at most four sites**. This counts distinct pairs. Here a change of `d` sites replaces `d` of the eight original sites by `d` different sites. Equivalently, the binary support indicators differ in `2d` positions. Across all menus there are 55,296,000 pairs at distance two, 11,520,000 at distance three, and 2,624,256,000 at distance four. There are none at distance one.

The table gives neighbors of one representative in each [published signing-support class](https://github.com/ebyrwa/pequalnp-proofs/blob/9b2f3054eec1228104897ce62c0f7630109f3f44/notes/data/pfaffian-number/three-board-minimum-support-orbits-mod-eight/README.md). Matching and board labels are fixed when counting different neighbors. The class equivalence permits matching-coordinate permutations and board swaps. Each degree applies to every support in that class.

| Class | Per-menu class size | One site | Two sites | Three sites | Four sites | Total degree |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 54 | 0 | 6 | 4 | 300 | 310 |
| 2 | 108 | 0 | 9 | 4 | 333 | 346 |
| 3 | 162 | 0 | 12 | 6 | 472 | 490 |
| 4 | 162 | 0 | 15 | 6 | 589 | 610 |
| 5 | 648 | 0 | 6 | 0 | 286 | 292 |
| 6 | 324 | 0 | 3 | 0 | 187 | 190 |
| 7 | 162 | 0 | 3 | 0 | 223 | 226 |
| 8 | 162 | 0 | 0 | 0 | 106 | 106 |
| 9 | 216 | 0 | 9 | 0 | 403 | 412 |
| 10 | 162 | 0 | 3 | 0 | 151 | 154 |
| 11 | 54 | 0 | 0 | 0 | 106 | 106 |
| 12 | 54 | 0 | 6 | 4 | 204 | 214 |
| 13 | 18 | 0 | 3 | 2 | 149 | 154 |
| 14 | 18 | 0 | 0 | 2 | 104 | 106 |

Every support has exactly 70 neighbors in its own menu. All 70 replace four sites. The [full incidence data](neighbors.json) give the counts by number of changed sites and destination class. Each `by_new_sites_and_target_class` matrix has four rows for distances 1–4 and fourteen columns for destination classes 1–14.

## Enumeration and checks

A menu specifies the three repeated matching positions on each board. There are 20 choices per board. Eight-term minimum supports have unique menus. The [representative list](representatives.json) is the published certificate file. The program enumerates its 2,304 fixed-menu images and indexes them by every four-site subset they contain. All menu entries are converted to normalized six-matching sign words, with the first matching positive. This convention lets the program compare sites directly across different menus.

For each representative, select four of its eight sites. On each board find all repeated triples compatible with the four retained local sign words. For each combination of compatible menus, convert the retained sites to the four labels of that menu and look up all containing supports in the subset index. Convert each result back to normalized physical signing sites, and retain each full support once. Every neighbor differing in at most four sites shares at least four and must be found by this procedure.

The checker verifies that each neighbor differing in `d` sites appeared exactly `binom(8−d,4)` times, and that its class and menu agree at every occurrence. It independently checks the fixed-menu count of 70 on every representative. For each pair of classes `i,j` and each distance `d`, the class size times the directed neighbor count agrees in both directions. For the global unordered totals, multiply each class's per-menu size by 8,000 and divide the weighted degree sum by two.

Run `python3 -B verify.py`. The program regenerates the full incidence data and checks them against the supplied JSON file.
