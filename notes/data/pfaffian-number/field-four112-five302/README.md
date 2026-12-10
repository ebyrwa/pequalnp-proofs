# Four independent boards need at least 112 signed determinants

Let each board be an independently weighted copy of `K₃,₃`. A formula writes the product of its four permanents as a linear combination of products of four signed determinants. Over the reals, or any field of characteristic other than two or three, every such formula has at least **112** terms.

The equality case on four boards forces seven copies of every label on each axis. Five boards require at least **302** terms. The extension uses the same color enumeration. [Equality case and five-board proof](UNIFORM.md)

The argument uses the three-board lower bound of 41, the earlier four-board lower bound of 111, and the published two-board cut profiles. Pant and Singh established the two-board minimum of 13 over the reals. The previous three-board certificate also checks the two-board input over every field in the statement. [Three-board lower bound and two-board data](https://github.com/ebyrwa/pequalnp-proofs/tree/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone) · [Fifteen-term color profiles](https://github.com/ebyrwa/pequalnp-proofs/tree/602e9ecc8a74d0913598a7849d44a57cf181521a/notes/data/pfaffian-number/fifteen)

## Colors of a 41-term formula

Each board has sixteen allowed columns of matching coefficients. Six columns have one sign different from the other five. Call them singleton columns. The ten remaining columns have three positive and three negative entries. Count one singleton occurrence for each choice of a singleton column in one term on one board. One term on three boards can contribute zero, one, two, or three occurrences.

The finite check shows that **any 41-term formula on three boards has at least 55 singleton occurrences**. It applies the two-board profiles to contractions on each of the three axes. The eight color counts are the numbers of terms with labels BBB, BBS, BSB, BSS, SBB, SBS, SSB and SSS. Here S denotes singleton and B denotes balanced.

1. Enumerate the one-axis margins of total 41 whose cuts contain at least 13 terms. The 291,130 representatives use permutations of the six matching coordinates.
2. Assign a binary color to the entries of each margin. Keep margins whose possible opposite-axis singleton totals agree in both directions. The 13- and 14-term tests leave 146,281 margins. Adding the 15-term test leaves 103,673.
3. For each retained margin, enumerate five binary counts on the two remaining axes. The counts select SS, BB, one ordered mismatch, one singleton axis, and both mismatch types. Apply the published cut bounds at lengths 13 through 16.
4. Assemble the eight color counts. Keep a histogram only when its five projections pass on every axis. This leaves 5,927 possible histograms. Weighting each color by its number of singleton coordinates gives a minimum total of 55.

These conditions are necessary for a formula. The replay accepts a histogram when the separate projection counts are possible. This relaxation can retain additional histograms. At a raw cut size of 13 or 14, the tests include projected terms which merge. At sizes 15 and 16, the earlier proofs supply the stated necessary counts.

## Excluding four-board length 111

Fix one axis. Write `xᵢ` for the number of terms using label `i`, and `rᵦ` for the raw number in cut `b`. Use the all-ones covector and the fifteen covectors with two minus signs. Each of their sixteen supports has six labels. Each label belongs to six cuts, and each pair of distinct labels belongs to two common cuts. The cut targets are nonzero in the stated fields.

Suppose the formula has length 111. Every cut leaves at least 41 terms. The sum of the six cut sizes through label `i` equals `4xᵢ + 222`. Thus each multiplicity is at least six. Some label `p` has multiplicity exactly six, since sixteen sevens exceed 111. All six cuts through `p` then have size exactly 41.

View these six cuts as the vertices of a complete graph. The other fifteen labels are its edges. The edge for label `j` joins its two cuts through `p`. Give that edge weight `xⱼ`. Every vertex has weighted degree 35. Each of the ten remaining cut supports consists of the edges of two complementary triangles. The replay checks this incidence property for every choice of `p`.

The two triangles have equal internal weight. Indeed, the three vertex degrees on either side sum to 105, and the crossing-edge contribution is the same. Each remaining cut has even weight, hence at least 42. All sixteen cut masses sum to 666. Since `6·41 + 10·42 = 666`, the ten cuts each have size 42. Every other label belongs to two 41-cuts and four 42-cuts. The same incidence identity gives its multiplicity as seven. This applies on each axis. Hence each axis contains at most 42 singleton terms.

Now sum the singleton occurrences on the three other boards over the six cuts through `p`. Each of these is a minimum-length three-board formula. Merging or cancelling any of its raw terms would contradict the three-board minimum. Thus they require at least `6·55 = 330` singleton occurrences in total.

Each term appears twice in these cuts, with four additional appearances when it uses `p`. On one opposite axis, this accounts for at most `2·42 + 4·6 = 108` singleton occurrences. All three opposite axes account for at most 324. This contradicts the requirement of 330.

## Replay

The replay requires Python 3.10 or later and a C++20 compiler on Linux or WSL.

1. Open a shell in this directory.
2. Run the following command.

```sh
python3 replay.py --work ./replay-output
```

The last line reads `Four-board lower bound: 112.`

3. Run the equality and five-board checks.

```sh
python3 extension.py --first-output ./replay-output --work ./extension-output
```

The last line reads `Five-board lower bound: 302.`
