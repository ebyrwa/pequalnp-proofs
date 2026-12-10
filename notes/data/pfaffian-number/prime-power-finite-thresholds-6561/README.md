# Finite separation from real formulas through modulus 6,561

For each row, every board count at or above the threshold admits a strictly shorter signed-determinant formula over the indicated coefficient ring than over the real numbers. The target is the product of the permanents on independent copies of K₃,₃ with separate variables on every board.

| Coefficient ring | Sufficient board count |
| --- | ---: |
| Z/9 | 544 |
| Z/27 | 1,204 |
| Z/81 | 1,873 |
| Z/243 | 2,551 |
| Z/729 | 3,232 |
| Z/2,187 | 3,913 |
| Z/6,561 | 4,597 |

The first two thresholds reproduce the earlier bounds. At modulus 81 the threshold moves from 1,876 to 1,873. For the four larger moduli the earlier general bound gives 2,768, 3,460, 4,152 and 4,844 boards, respectively. The actual first separation can occur earlier. [Prior substitution, seeds and general bound](https://github.com/ebyrwa/pequalnp-proofs/blob/68477c9e7215bb15cb84c45edbcd2d6340d8a7e1/notes/data/pfaffian-number/four-board-prime-power-transfer/README.md)

## Proof

The ten-board real lower bound is 41,046. On each additional board, the sixteen design cuts each retain at least the preceding minimum number of terms. Each term survives exactly six of the cuts. Summing gives a factor of at least 8/3. Thus at n ≥ 10 the real minimum is at least 41046·(8/3)^(n−10). [Ten-board lower bound and design counts](https://github.com/ebyrwa/pequalnp-proofs/blob/7896472f65c2a207a68b73dd1c9046b581a39b90/notes/data/pfaffian-number/dyadic-ten-board-195745/README.md)

For a fixed precision t, count surviving paths in the earlier one-to-four signed substitution. Each step adds three boards. Keep the marked signing label and remaining precision as the state. A child whose coefficient is divisible by exactly 3^e moves from precision p to p−e and survives when e<p. All denominators are powers of two. The resulting matrix K has nonnegative integer entries. Starting with v₀ equal to one on each state, vₖ=Kᵏv₀ counts the surviving continuations. Each starter on one through four boards gives an upper bound by summing these counts with the multiplicities in that starter.

For t=2 through 8, the checker verifies 27vₖ₊₁ ≤ 512vₖ componentwise at k=30, 61, 92, 122, 153, 183 and 214, respectively. Applying K gives the same inequality at every later step. From that point, extending a starter by three boards increases its upper bound by at most 512/27, which is exactly the factor by which the real lower bound increases. At each threshold the exact integer comparison passes on three consecutive board counts. For each of those counts the selected starter is already past the verified step. This covers every larger board count in all three residue classes.

The second checker sends the four starting distributions forward through the signing labels and accumulates the total exponent of three. It checks the comparisons at each threshold, the next two integers, and the preceding integer. At the preceding integer the upper and lower bounds still overlap.

## Replay

Python 3.10 or later is sufficient. Run the two checks in this directory.

~~~sh
python precision.py
python forward.py
~~~

The substitution files and the four starting formulas are reproduced from the linked construction. Both programs rebuild the signed substitution. All comparisons use integer arithmetic.
