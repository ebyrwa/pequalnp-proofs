# Four-, five-, and six-board lower bounds in prime characteristics of at least 13

The lower bounds of **113, 303, and 811** for four, five, and six independent boards also hold over every field of prime characteristic at least 13. This addendum extends the characteristic-zero proof. It uses the two final 42-term histograms in that proof. The remaining prime characteristics outside two and three are 5, 7, and 11. The first histogram is also ruled out in characteristics 7 and 11.

## Lifting the singleton contractions

Write `W=8c/3` for a normalized weight on a term with a singleton label, and orient each singleton to have coordinate sum four. On a singleton contraction, `W` equals four times the normalized projected two-board coefficient. The preceding proof reconstructs the nine or eight all-singleton weights over large characteristics. The following count extends the reconstruction to every prime `p≥5`. The support fixtures and rational elimination checks are included here. [Earlier field-independent classification](https://github.com/ebyrwa/pequalnp-proofs/tree/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone)

In the 13,13,13 histogram the eight oriented all-singleton weights are seven ones and one two. In the 14,14,14 histogram the nine oriented all-singleton weights must all be one. To see the latter, call a term fixed when it projects to a unique pair on at least one singleton contraction. Its weight then equals one or two. On each axis there is at most one unique pair with weight two. Thus at most three fixed terms can have weight two. Any term that is not fixed must be in all three duplicated pairs. Its three distinct partners are fixed. Subtracting its partner weight from the combined weight shows it is positive one or negative one, since zero is impossible. There is at most one such term. All scaled weights on the nine terms have sum nine in the field. If `h` of the nine have weight two and `d` have weight negative one, then `h−2d=0` in the field. The integer `h−2d` lies between −2 and 3, so it is zero over the integers. If `d=1`, all three partners must have weight two. This contradicts `h=2`. Thus `h=d=0`. Any repeated pair in a 14-term contraction must split its predecessor's weight-two term into two terms of weight one. The other twelve singleton-bearing terms in each histogram have weights of absolute value one.

## A scalar test with no all-balanced terms

For two matching coordinates `i,j`, take the average of those coordinates. The target maps to one. An oriented singleton maps to zero or one. A balanced column maps to zero, one, or minus one. Each balanced column survives six of the fifteen averages. Any list of at most three balanced columns has an average which kills all of them. The checker verifies this on all unordered lists, including repetitions.

Choose averages on two boards. The number of surviving all-balanced terms, summed over the 225 choices, is `36b`, where `b` is 22 or 21. Since `36b < 4·225`, some choice leaves at most three. An average on the remaining board kills them all. For any such triple, let `H` be the signed sum of the normalized weights on the surviving singleton-bearing terms. The original identity requires `8−3H=0` in the field.

## Possible values of H

The checker takes each full two-board singleton contraction in turn, including the split weight-two entry when required. It applies every pair of coordinate averages to the two projected boards, including both orders of the boards. Permuting the six matching coordinates only permutes these choices. Reorienting a balanced column changes its coefficient sign at the same time.

For each contraction the checker records three pieces of information.

- On the all-singleton terms it records a two-by-two table of surviving and missing labels on the two projected boards. It keeps weights one and two separate.
- For each of the two projected mismatches it records whether its singleton survives and the signed value on its balanced coordinate.
- For the three projected balanced-balanced pairs it counts positive and negative surviving contributions.

Three contraction records must have compatible pair counts on all-singleton terms. The elementary bounds for a two-by-two-by-two table give the range of the number that survive on all three boards. Each global term with two singletons occurs in two records. Its balanced value must agree between them, and the two records give both singleton survival bits. For each term with one singleton, its balanced values are known in the contraction on that singleton axis. Allow every choice of whether its source singleton survives. This is a relaxation.

The resulting integer range for `H` is −1 through 8 in the 13,13,13 case, and −3 through 8 in the 14,14,14 case. Thus `8−3H` is nonzero and lies between −16 and 17. This excludes all primes of at least 19.

## Two further characteristics

For a fixed source contraction, mark every pair of opposite-board averages for which an all-balanced-free triple can have `8−3H=0` in the field. Each unmarked pair requires at least four surviving all-balanced terms, since any three can be killed by a source-axis average. In characteristic 17, there are at most six marked pairs in any support orbit. Four times the number of unmarked pairs exceeds the available `36b` incidences. This also settles the 13,13,13 type in characteristics 11 and 13.

For the other characteristic-13 test, give nonnegative integer weights to unmarked pairs. The weighted demand is four times their total weight. Each all-balanced term contributes at most the maximum, over its two opposite labels, of the sum of weights on pairs selecting both labels. The weights in `cover.json` make the demand greater than `b` times this maximum on all fifteen 14-term raw support orbits. One additional certificate excludes the 13-term case in characteristic seven. The replay verifies the integer inequalities directly.

## Replay

The checker requires Python 3.10 or later.

1. Open a shell in this directory.
2. Run the following command.

```sh
python3 -B verify.py
```

The last line states the bounds in characteristic zero and every prime characteristic of at least 13.
