# Unrestricted unit bounds and the cost of lifting a balanced formula

For the unit target on n independent K₃,₃ boards over Z/3ᵗ, t≥2, the first numeric column below is an unrestricted lower bound. The last two columns assume that every unit-coefficient term in the reduction modulo nine uses balanced signings on every board. In this case a second group of terms must have coefficients divisible by three and nonzero modulo nine. The middle column counts just this group. Reduction to the ternary field supplies the other terms in the last column.

| Boards | All unit formulas | Additional terms for a balanced reduction | Total for a balanced reduction |
| ---: | ---: | ---: | ---: |
| 3 | 38 | 15 | 43 |
| 4 | 102 | 43 | 113 |
| 5 | 268 | 123 | 307 |
| 6 | 702 | 351 | 811 |
| 7 | 1,834 | 1,004 | 2,156 |
| 8 | 4,788 | 2,861 | 5,744 |
| 9 | 12,513 | 8,107 | 15,316 |
| 10 | 32,691 | 22,782 | 40,805 |
| 11 | 85,343 | 63,282 | 108,340 |
| 12 | 222,577 | 174,024 | 286,669 |

In particular neither of the new 460-term six-board formulas lifts to precision nine with fewer than 351 added terms. Unit coefficients may change freely within their prescribed ternary residues. [Six-board minimum and its witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md)

## Projecting a formula

Work modulo nine. Normalize a signing to first matching coordinate +1. Its other five signs give odd total negative parity. The two coordinate-permutation orbits are six singleton labels and ten balanced labels. A randomly permuted matching covector gives a survival price (probability at a singleton, probability at a balanced label). Use A=(1/6,1), obtained from (1,1,1,1,1,6), and B=(1/3,2/5), obtained from (1,1,1,1,−1,−1). Both have unit target sum. Every surviving dot product for these two covectors is also a unit. The coordinate-sum trace gives T=(1,0) and changes the unit target to an element of additive order three. Write I=(1,1) for a board left intact.

Use independently permuted ordinary covectors on several boards and optionally one trace. If r boards remain, the surviving count is at least the unit lower bound on r boards without the trace, or the unrestricted order-three lower bound with the trace. The constraints that use the trace alone apply to the extra terms in a balanced lift, because the trace kills every fully balanced signing. After division by three the surviving additional terms then give a ternary formula. The order-three inputs are 1,4,10,28,70,184,460,1,152,2,883,7,209 on zero through nine boards. Beyond nine the fifteen ordinary design cuts each need the preceding length and count each signing at most six times, giving the ceiling of five halves times the preceding bound. [Eight- and nine-board lower bounds](https://github.com/ebyrwa/pequalnp-proofs/blob/595908249414cc5005147799b1ac4c4b056901fa/notes/data/pfaffian-number/eight-board-2883-by-loose-triples/README.md)

With one board left, one can instead measure its singleton and balanced occurrences separately. For an order-three target the pairs must dominate one of (0,4),(2,3),(3,1),(6,0). For a unit target they must dominate one of (1,4),(2,3),(3,1),(6,0). Each positive linear price in the verifier charges at least one to every applicable pair. The one-board facts and the initial two-board unit minimum of 13 follow from the published modulo-nine cuts. The independently proved three-board bound of 38 seeds the higher-board calculation. [Two-board exact proof and one-board profiles](https://github.com/ebyrwa/pequalnp-proofs/blob/f935288be626bc5844260dfb95b1bb564635d998/notes/data/pfaffian-number/two-board-unit-mod-nine-exact-thirteen/README.md) · [Three-board certificate](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md)

## Integer rounding on one axis

Write K for a candidate length, Q for the unrestricted unit demand on one fewer board and R for its order-three demand. In the sixteen six-label design cuts, fifteen ordinary cuts demand Q and the trace demands R. For a fixed label i, its six incident cuts have total mass 2K+4xᵢ and the ten cuts avoiding i have total 4(K−xᵢ). For a singleton the six incident cuts include the trace. For a balanced label they are all ordinary. These two sums give integer lower and upper bounds on each xᵢ. If S is the sum on the six singletons, the trace needs S≥R and the ordinary cuts need 6K−S≥15Q. Enforcing all these intervals excludes one more integer at five boards and one at six. The function in margins.py tests the integers exactly.

## Exact certificates

A certificate row specifies a list of board prices and a lower charge. Shuffle the boards uniformly at random. For a signing tuple with k singleton positions, its expected charge is the coefficient of Xᵏ in the product of the factors (balanced price + singleton price times X), divided by binom(n,k).

Multiply each row by its supplied positive integer weight. The sum of the weighted lower charges is a lower bound on the total charge. Each term pays at most the largest of the n+1 possible weighted charges for one word. Dividing and rounding up gives the certified word count. The published checker uses rational arithmetic and reads only the few positive weights. No optimization software is required. The initial three- and four-board entries use the separate structural bounds of 38 and 102. [Four-board proof](https://github.com/ebyrwa/pequalnp-proofs/blob/044e9c28409f9681ce4d14c0bd3d4a87e6cd11a4/notes/data/pfaffian-number/four-board-unit-mod-nine-102/README.md) The five-board additional bound reproduces the earlier 123. [Earlier balanced-lift and explicit two- and three-board constructions](https://github.com/ebyrwa/pequalnp-proofs/blob/7c085cfe25a00d004817da4797576a6962cf96fa/notes/data/pfaffian-number/balanced-ternary-prime-power-lifts/README.md)

Run `python3 -B verify.py` to check the cut prices and every entry in the table.


## Changing the 45-term three-board upper formula

Every three-board formula shorter than the published dyadic 45-term witness modulo nine must use at least three signing tuples outside that witness's support. The claim also holds at every higher power of three by reduction. The other 45 coefficients may change arbitrarily.

The checker reduces the 216-by-4,096 signing matrix over Z/9, choosing 45 unit pivots on the old support. No nonzero coefficient on a single outside column gives a zero residual in the last 171 rows. With two new sites the projected columns, multiplied by their nonzero coefficients, must be negatives of one another. Grouping equal residuals finds 336 such assignments on distinct sites. For each assignment the first 45 pivot rows uniquely determine the remaining old coefficients. Every assignment still uses at least 45 terms. The verifier also checks the input formula at every matching triple. [Published dyadic seed](https://github.com/ebyrwa/pequalnp-proofs/blob/fe92ff09f1a7b9df40d4b1aa386c7dfbea3d2317/notes/data/pfaffian-number/six-board-transfer-prime-power-237/starts/formula45.txt)

Run `python3 -B stability.py` with NumPy for the upper-support check.
