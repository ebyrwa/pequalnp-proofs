# Four unit boards require at least 103 terms modulo nine

Over ℤ/3ᵗ for every t≥2, a signed-determinant formula for four independent K₃,₃ unit boards needs **at least 103 terms**. The new input is a three-board restriction. Every raw unit formula of length 39 has at least **42 singleton occurrences** across its three axes. The same four-board lower bound holds over any commutative ring R for a scalar target r with 3r outside 9R. [Prior four-board bound and the 51-singleton theorem at length 38](https://github.com/ebyrwa/pequalnp-proofs/blob/044e9c28409f9681ce4d14c0bd3d4a87e6cd11a4/notes/data/pfaffian-number/four-board-unit-mod-nine-102/README.md)

## Enumerating the 39-term axial margins

The six singleton signings have one sign different from the other five among the matching coordinates. The ten balanced signings divide the coordinates into two triples of equal signs. A class-0 covector has unit pairing with the target u modulo nine. A class-1 covector has pairing equal to three or six. An axial count vector must have at least thirteen occurrences on each of the 96 minimal class-0 cuts and at least ten on each of the 127 minimal class-1 cuts. The all-ones covector is a class-1 cut on precisely the singleton labels, so each axis has at least ten singleton occurrences. [Two-board unit classification and order-three cut bound](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md)

Suppose the total on all three axes is at most 41. Each individual total s then lies between 10 and 21. Let sᵢ be the six singleton label degrees on one axis and sort them by permuting the six matching coordinates. Each sᵢ is at most six. The ten ordinary cuts missing that label each need thirteen terms and count every other label four times, giving 4(39−sᵢ)≥130.

Index the ordinary covectors by their two negative coordinates, the edges of the complete graph on six vertices. Give edge ij the nonnegative excess dᵢⱼ of its cut size above thirteen. Put s=∑sᵢ. The sixteen cuts including the all-ones cut have incidence matrix D with DᵀD=4I+2J. Summing ordinary excesses incident to vertex i gives

    ∑ⱼ dᵢⱼ = 4sᵢ+2·39−s−65.

For a balanced label, its detecting ordinary cuts are precisely the edges internal to its two complementary triples. Four times its degree is the sum of the corresponding six edge excesses, since 6·13−2·39=0. Thus it suffices to enumerate the sorted singleton counts, all nonnegative integer edge weights with the stated vertex sums, and the resulting integral balanced degrees. The checker additionally imposes all 223 cut inequalities.

## Singleton visits on an opposite axis

On a class-0 cut of length 13 the other two axes have nine singleton occurrences each. At length 14 each has at least six. At longer lengths each has at least four, since its all-ones cut leaves a one-board target of additive order three. In addition, a raw length-14 cut has **at least one term singleton on both remaining axes**. The checker repeats the earlier length-14 color enumeration and checks this last assertion directly on the 66 triples consistent with transposition. [Previous color enumeration and visit test](https://github.com/ebyrwa/pequalnp-proofs/blob/044e9c28409f9681ce4d14c0bd3d4a87e6cd11a4/notes/data/pfaffian-number/four-board-unit-mod-nine-102/README.md)

For a fixed source margin, choose nonnegative weights on its class-0 cuts and add their singleton demands. Every occurrence in the input has a known visit weight, the sum of the cut weights through its label. If the opposite axis has t singleton occurrences, their total visits cannot exceed the sum of the t largest visit weights. First use the eight weight choices from the earlier 38-term proof, on all class-0 cuts and on cuts with at most six labels. For source singleton totals from 10 through 21, this leaves only four possible sorted triples of total at most 41:

    (12,12,12), (13,13,13), (13,13,14), (13,14,14).

For the first triple, only two source margin orbits permit twelve opposite singletons. For the second triple, three source orbits with thirteen singletons permit thirteen opposite singletons. For the last two triples, one source orbit with fourteen singletons permits thirteen opposite singletons. Six small integer certificates in the package sharpen these comparisons.

| Source singletons | Opposite singletons | Additional hypothesis | Required weighted visits | Maximum available |
|---:|---:|---|---:|---:|
| 12 | 12 | First source orbit | 51 | 48 |
| 12 | 12 | Second source orbit, at least one shared singleton | 49 | 48 |
| 13 | 13 | First source orbit | 53 | 52 |
| 13 | 13 | Second source orbit | 55 | 52 |
| 13 | 13 | Third source orbit | 56 | 52 |
| 14 | 13 | Only source orbit | 40 | 39 |

The three triples containing thirteen are excluded. At (12,12,12), all three axes must have the second source type, and no two axes can share a singleton occurrence. That source type has a class-0 cut of size 14. Its two remaining axes must share at least one singleton occurrence, which gives the contradiction. Thus every length-39 three-board formula has total at least 42.

## The four-board bound

Suppose there are at most 102 terms and pad the count to 102. Every restriction by an ordinary cut on one axis gives a three-board unit formula. Let n be the raw cut size and H the count of singleton occurrences on the three remaining axes. We have n≥38 and

    2H ≥ 102−21(n−38).

At n=38 this uses the published lower bound of 51 occurrences. At n=39 the lower bound of 42 just proved suffices. At n≥40, the three all-ones cuts each need ten terms, so H≥30. These necessary tests also apply to padded lists. In particular, if a padded length-39 restriction has a dummy term, its underlying length-38 formula already gives the stronger bound of 51.

Let Sₐ count singletons on the source axis. A singleton signing belongs to five ordinary cuts and a balanced signing to six, so the cut lengths sum to 612−Sₐ. Hence Sₐ≤42. Summing the last displayed inequality over its fifteen cuts gives

    2∑H ≥ 648+21Sₐ.

Let S be the singleton count on all four axes. Across the four source choices, each singleton occurrence belongs to at most six cuts on each of the three other source axes. Therefore 36S≥2592+21S, or 15S≥2592. But S≤4·42=168, giving 15S≤2520. This rules out length 102.

Reduction modulo nine gives the result at higher precision. The earlier fixed-support diagonal argument gives the claim for scalar targets with 3r outside 9R. [Fixed-support transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md)

## Replay

Run `python3 -B verify.py` with Python 3 and a C++20 compiler named `g++`. The verifier uses standard libraries. It regenerates the 39-term margins and the two-board 14-term colors before checking the six integer certificates.
