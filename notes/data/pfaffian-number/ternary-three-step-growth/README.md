# A three-step lower bound for ternary signed determinants

Let hₘ be the least number of signed determinant products for the permanents of m independent K₃,₃ boards over F₃. For every integer u≥0 and m≥1,

    hₘ ≥ 16u+6  implies  hₘ₊₃ ≥ 250u+107  and  hₘ₊₄ ≥ 625u+269.

On five boards, take u=11 to recover the eight- and nine-board bounds 2,857 and 7,144. The rule also works for even u. That case requires simultaneous consistency of the restrictions on three boards. One configuration passes every individual two-cut comparison but fails the simultaneous test. The only inputs are the ordinary cut bounds and the previous two-step equality theorem. [Two-step equality theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/fd917144d6c578cb79acd6e77e531e9394922571/notes/data/pfaffian-number/two-step-equality-all-balanced-profiles/README.md) · [Earlier eight-board obstruction](https://github.com/ebyrwa/pequalnp-proofs/blob/9920f9c8c9cb49fce702fbba948f0ab334abcf2b/notes/data/pfaffian-number/ternary-eight-2857-three-axis-obstruction/README.md)

## Translation to two fixed problems

The first two bounds are q₁=40u+16 and q₂=100u+42. The ordinary one-board inequality gives q₃=250u+106. Suppose equality holds at q₃. Choose a representation with the smallest total number of singleton signings. On each marked board, either every signing is balanced or at least five distinct singleton labels occur. The normalization used in the two-step theorem works on each board separately.

Let δ=(5u−7)/2 for odd u and δ=(5u−6)/2 for even u. Subtract 10δ from each balanced axial degree. Subtract δ from each balanced-by-balanced entry of a two-board count table. Denote the reference total, tight single-cut size and two-cut lower bound by K, T and D.

| Parity | K = q₃−100δ | T = q₂−40δ | D = q₁−16δ | Subtract from the balanced degrees at the 1,142 reference |
|---|---:|---:|---:|---:|
| Even | 406 | 162 | 64 | 98 |
| Odd | 456 | 182 | 72 | 96 |

The fifteen ordinary cuts each contain four balanced labels and two singleton labels. A balanced label occurs in six cuts. The sum of the sizes of these six cuts is four times that label's degree plus twice the total number of terms. In particular a balanced degree before translation lies between 25u+10 and 25u+11. The upper bound follows from the nine other cuts and their total capacity. Thus the translated degrees are nonnegative. The axial parity and inverse identities from the two-step theorem enumerate exactly three possible axial orbits in each reference problem. Two survive singleton normalization. One is pure, with twelve tight cuts and three cuts of size T+2. The other has six singleton occurrences and all cuts tight.

Every actual single cut has size at most q₂+2. Within a single-cut projection, a balanced degree is at least ceil((6q₁−2(q₂+2))/4)=10u+2. For a balanced column of degree d≤25u+11, sum its entries over the six cuts through a fixed balanced row. The sum is 4Mᵢⱼ+2d, giving Mᵢⱼ ≥ ceil((5u−5)/2) ≥ δ+1. Hence the translated pair table is nonnegative for both parities and all u.

## Exact tests on two and three boards

In a tight child of actual length q₂, the earlier equality theorem gives two pure degree types after normalization. Every normalization choice on one board must give the same type as the other boards. The raw degree calculation at the 1,142 reference therefore leaves six possible axial orbits, including four with singleton occurrences. The same six suffice for every u. To see this, subtract 10(u−11) from the raw balanced degrees at q₂. The cut capacities translate to the 456 demand, all balanced entries are nonnegative by the six-cut bound, and the choice of replacement for a singleton commutes with this shift. Summing a translated parent table over one cut subtracts 4δ from each balanced degree. The net change from the 1,142 reference is consequently −98 or −96 as shown above.

The verifier generates row and column candidates by the inverse design equations. It imposes the full six-orbit degree condition at each tight row or column cut, and the two-cut floor D at every pair of loose cuts. A loose child's balanced degree at translated size n lies between ceil((6D−2n)/4) and n−ceil(9D/4). These inequalities are unchanged by adding δ back to each cell. Exact enumeration eliminates both kinds of mixed pair. The pure pair count is 288 for even u and 336 for odd u, with both margins in canonical order.

Take three distinct boards. Their three pair tables determine the two labeled margins for each tight cut. All surviving axes are pure, so the two-step equality theorem supplies all candidate pair tables on the other two boards of this child. The replay rebuilds both families of 720 and 16 tables. The actual child tables are recovered by adding u−11 to their balanced-by-balanced entries. A second ordinary cut adds the same constant 4(u−11) to each of the ten output degrees, so those ten-entry vectors can be compared directly at the reference.

Choose one candidate child table for each tight cut on each of the three boards. For cuts on different boards, projecting the first table through the second cut must give the same labeled degree vector as projecting the second table through the first. The verifier compares both vectors exactly. It computes all triples modulo independent matching-coordinate permutations preserving the labeled margins, then enforces the constraints on the candidate lists. Whenever two lists have no matching vector, the triple fails. Otherwise the replay removes options without a partner and branches on a remaining list as needed.

| Parity | Triple orbits | Pass every pair comparison separately | Admit simultaneous choices |
|---|---:|---:|---:|
| Even | 446 | 1 | 0 |
| Odd | 500 | 0 | 0 |

Thus q₃ is impossible. Applying the ordinary one-step bound to q₃+1 in either parity gives 625u+269 on the next board. The result extends to every characteristic-three field by an F₃-linear functional on the coefficient span taking one to one.

## Replay

Run `python3 -B verify.py` on Linux with Python 3.10 or later, NumPy and a C++17 compiler. The replay reconstructs the degree orbits and every numbered table in temporary storage.
