# Three-board singleton counts strengthen unit lower bounds through twelve boards

For the unit target on five independent K₃,₃ boards, a signed-determinant formula over ℤ/9 needs at least **274 terms**. At twelve boards the same argument gives **226,267 terms**. The bounds hold for every ring ℤ/3ᵗ with t≥2 by reduction modulo nine. They apply to all signing choices and coefficient residues. The four-board input is the verified lower bound of 104. [Four-board proof and short three-board singleton counts](https://github.com/ebyrwa/pequalnp-proofs/blob/ea398f2565df6f71db89be7bcd1a2904352f68eb/notes/data/pfaffian-number/four-board-unit-mod-nine-104/README.md)

| Boards | With the four-board bound of 104 | With three-board singleton counts as well |
| ---: | ---: | ---: |
| 5 | 272 | **274** |
| 6 | 712 | **716** |
| 7 | 1,859 | **1,869** |
| 8 | 4,849 | **4,875** |
| 9 | 12,663 | **12,741** |
| 10 | 33,063 | **33,278** |
| 11 | 86,267 | **86,823** |
| 12 | 224,872 | **226,267** |

The earlier calculation gave 268 on five boards and 222,577 on twelve. Both new columns use its symmetrized cuts and integer rounding, with 104 as the new seed. The last column adds one kind of information about a projected formula, then uses each improved lower bound at the next step. [Earlier cut inequalities, one-board prices, order-three inputs and integer rounding](https://github.com/ebyrwa/pequalnp-proofs/blob/cba14c6abbf1c8ed476de1b4377d0ba09dd08e94/notes/data/pfaffian-number/prime-power-unit-and-lift-bounds-through-twelve/README.md)

## Count singleton occurrences in each three-board projection

A singleton signing has one matching sign different from the other five. Let z count the surviving terms after unit cuts leave exactly three boards. Let h count singleton occurrences on the three surviving boards, including all three occurrences of a term that is singleton on each. The four-board proof cited above gives z≥38. At z=38, 39 and 40 it gives h≥53, 42 and 33, respectively. For z≥41, an all-ones cut on each board leaves a two-board target of additive order three. Each such target requires ten terms, so h≥30. If any terms coincide after projection, they can be kept separately. Combining them can only reduce both counts, and the stated floor does not increase with z.

These four cases imply three simultaneous inequalities.

    h + 11z ≥ 471
    h +  9z ≥ 393
    h +  3z ≥ 153

On each cut board independently choose a random matching-coordinate permutation. The standard A cut has survival probabilities (1/6,1) on singleton and balanced signings, and the B cut has (1/3,2/5). Both send the unit target to a unit and all surviving signs have unit pairing. On the three intact boards count each surviving term once for z. For h count it once at each intact board where its label is singleton. Equivalently, mark one of these three boards uniformly, count surviving terms with a singleton at that board, and multiply the expectation by three. This mark reads the signing type on the intact board. The resulting three-board target still has unit coefficient.

A row denoted `BBIII@9`, for example, uses two independent B cuts on five boards. Its demand is 393. A surviving term with j singletons on the intact boards has charge 9+j. The five-board certificate uses this row and the corresponding slope-three row. Other rows keep the established unit and order-three projections and one-board costs.

## Exact calculation

After averaging over the board order, the charge of any term depends only on its number of singleton positions. For a row with ordinary site prices (sᵢ,bᵢ), its expected charge on a term with j singleton positions is the coefficient of Xʲ in ∏(bᵢ+sᵢX), divided by binom(n,j). To add the marked part, give one intact board prices (1,0), leave the other two at (1,1), and multiply this charge by three.

For each length the certificate supplies positive integer weights on rows. Sum the weighted demands, divide by the largest weighted expected charge of any single term, and round up. The verifier then checks the sixteen integer one-axis design inequalities. The latter step raises the first column at six boards from 711 to 712. All other displayed entries follow directly from the weighted charges and bounds from preceding lengths.

Run `python3 -B verify.py` to verify both columns with exact rational arithmetic. Run `python3 -B crosscheck.py` to calculate every active charge independently by assigning all singleton positions directly. Both programs use only Python's standard library. The numerical search that selected the weights is unnecessary for either check.
