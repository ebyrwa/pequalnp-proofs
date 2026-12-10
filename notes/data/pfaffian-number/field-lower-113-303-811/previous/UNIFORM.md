# Equality on four boards and the five-board lower bound

Over every field of characteristic other than two or three, a four-board formula of length 112 uses each of the sixteen labels exactly seven times on each board. Five boards require at least **302** terms.

## A sharper property of length 41

Each axis of a 41-term three-board formula contains at least **22** singleton terms. The eight cell counts from the four-board proof leave 98 histograms with at most 21 singleton terms on some axis. The following integer checks exclude them.

For a fixed axis, group cuts of mass 13, 14, or 15 into families. The known two-board profiles bound every weighted sum of the four remaining color counts in each cut. The source code checks the weights in `prepare_dirs`. To bound their total from above, assign the largest weights to terms in the most cuts of the family. Sort these term counts separately for the two colors on the chosen axis. The first set of cut families leaves 28 histograms. Separating cuts by whether they contain a specified label leaves 17.

In each of the 17 cases, one axis has a single remaining marginal. The 17 tests require only eleven distinct signed coefficient tests. On a strong cut, contraction scales a term by either plus two or minus two relative to the target. A 13-term slice has eight two-singleton terms. Their oriented quarter-weights consist of seven ones and one two. The 14-term test includes the possibility of one projected pair splitting into two terms. At mass 15, the checker uses the published exact weights for the cases with three or six two-singleton terms. Where the weight is free, the search leaves it undetermined.

The checker enumerates compatible positions of the heavy terms and cut weights. It tests the resulting six integer equations after contracting the two opposite boards by their coordinate sums. An integer residual must vanish in characteristic zero. In positive characteristic, the characteristic must divide every residual. The test keeps all permitted prime divisors. All eleven searches finish without a solution. [Earlier signed-moment argument](https://github.com/ebyrwa/pequalnp-proofs/tree/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone) · [Verified 15-term coefficient profiles](https://github.com/ebyrwa/pequalnp-proofs/tree/36c8f58540f87066149be6d1b6d680d94ab5b60f/notes/data/pfaffian-number/fifteen)

## Four-board equality

There are 87 possible one-axis marginal classes at length 112 after the 41-term cut inequalities. Fix one class and one other board. Each 41-term cut must contain at least 22 singletons from the other board. Each larger cut must contain at least 13. The latter count follows by contracting the other board with the all-ones covector and applying the two-board lower bound.

For a family of cuts, add these demands. Each term can contribute only its number of appearances in the family. Sort these numbers in descending order using the known source multiplicities. Take the shortest prefix that meets the demand. This is a lower bound on the number of singleton terms on the other board.

The replay checks all 65,535 nonempty families of the sixteen design cuts. One additional family weights eight tight cuts by one and the larger cut with mask 27030 by two. Its total demand is 202. Each term occurs with total weight at most four, so at least 51 singleton terms are necessary for this marginal.

Two marginal classes can appear together only if each supplies the other's minimum. Repeatedly remove classes having no remaining partner. The only class left has multiplicity seven at every label. This proves the equality case. Existence of a 112-term formula remains open.

## Five boards

Let the five-board length be `k`. Each design cut leaves at least 112 terms. Summing all cuts gives `6k ≥ 16·112`, so `k ≥ 299`. The sum of the six cut sizes through a given label `i` is `4xᵢ + 2k`. At length 299, every `xᵢ` is at least 19, requiring at least 304 terms.

At length 300, every label occurs at least 18 times. Some label `i` occurs exactly 18 times. Its six cuts have total mass `4·18 + 2·300 = 6·112`, so all six reach equality.

Fix a label `j` on a second board. Write `yⱼ` for its multiplicity and `Nᵢⱼ` for the joint multiplicity of the two labels. Each of the six cuts has exactly seven copies of `j` by four-board equality. Their sum is `42 = 4Nᵢⱼ + 2yⱼ`. Consequently every `yⱼ` is odd. Each is at least 18, so all sixteen are at least 19. This again requires at least 304 terms.

### Excluding length 301

The sixteen design cuts leave just 29 possible one-axis marginal classes at length 301. The replay takes one pair of axes at a time. It tests all 435 unordered pairs of these classes, including equal pairs.

Fix the first margin `x` and a label of multiplicity `y` on the opposite axis. Let `zᵢ` be its joint count with first-axis label `i`. For each design cut `b` on the first axis, let `kᵦ` be its mass, and let `7+dᵦ` be the number of times the opposite label occurs in it. Four-board equality gives `dᵦ = 0` when `kᵦ = 112`. At every larger mass, the four-board incidence identity gives

```text
ceil((246 − 2kᵦ)/4) ≤ 7+dᵦ ≤ kᵦ−103.
```

The lower inequality sums the six three-board demands through the chosen label. For the upper inequality, the total excess of the sixteen cuts above 41 is `6kᵦ−656`. The excess through any single label cannot exceed that total.

The design gives two more equalities.

```text
sum dᵦ = 6y − 112
4zᵢ = 42 − 2y + sum of dᵦ over cuts b containing i
```

The integer checker enumerates the allowed deviations. It joins the two halves by their sum and the sixteen residues modulo four. It keeps each resulting nonnegative vector that fits its source margin. It does this for every label on both axes. Rows and columns of a joint table must agree in every cell. Every double cut leaves three boards and must have mass at least 41. The search removes options that violate either condition. It branches on remaining row or column choices when necessary. A search that reaches its budget keeps the candidate pair. No pairs remain.

## Replay

First complete the replay in the main README. Use the same working directory.

1. Run the extension.

```sh
python3 extension.py --first-output ./replay-output --work ./extension-output
```

The last line reads `Five-board lower bound: 302.`
