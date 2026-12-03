# Independent signed-neighbor audit

Exactly 16,384 transformations of the 72-term reference produce at least 36 shared positions with opposite coefficients. They give 64 distinct signed supports. This optional C++20 checker reconstructs the supports from the signed coordinate actions and compares all 72 entries of each support with the main replay.

## Run the audit

First run the five-board replay and locate its work directory. It must contain `even/even-distance.in` and `obstruction/neighbors.txt`. Use a C++20 compiler with assertions enabled.

1. Open a shell in this directory.
2. Compile the verifier.

   ```sh
   c++ -O3 -std=c++20 verify.cpp -o verify
   ```

3. Replace `/path/to/work` with the replay work directory and run the verifier.

   ```sh
   ./verify /path/to/work/even/even-distance.in /path/to/work/obstruction/neighbors.txt
   ```

4. Check for the final message `All 64 sorted lists match.`

## Enumeration

The reference has a simple projection on boards 3 and 2, using zero-based board indices. Each occupied pair identifies one reference term uniquely. The checker uses target coordinate order $(3,2,0,1)$.

First it enumerates the signed symmetries that fix the board order. It tries every action on the first two target coordinates. When the projected support is preserved, the matching terms force the two remaining label maps. The checker tests those maps and all 72 signs. This yields a group of 32 symmetries. Postcomposition by this group acts freely on the first two actions, since each such pair determines at most one reference symmetry. The checker explicitly partitions all $720^2$ first-pair choices into 16,200 disjoint groups of 32.

For each of the 24 board orders and each first-pair representative, the checker tries every third-coordinate action that could give 36 matches. Each matching triple casts one vote for a fourth-coordinate image and its required sign. An action's score is the sum of its ten selected vote counts. The threshold test therefore counts opposite coefficients directly. The two preliminary upper bounds relax the shared action constraint by allowing each source label to choose its best image independently.

The search finds 512 qualifying representatives. It expands each by all 32 signed symmetries and checks its opposite signs term by term. It encodes each transformed term as twice the decimal four-label word, plus one for a negative sign. The 16,384 transformations yield 64 distinct sorted lists. The comparison reads the signed support from each row of the main replay and requires the two complete sets to agree.
