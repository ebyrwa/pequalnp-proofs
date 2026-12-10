# A sharp local obstruction at the two known 184-term formulas

Fix either published 184-term formula for five independent K₃,₃ boards over F₃. Count its projective signing tuples after equal terms are combined. **Every different formula that introduces at most three signing tuples outside this fixed support has at least 186 terms.** The bound is sharp for each witness: replacing one signing along a single board by three others gives a 186-term formula. Thus a 182- or 183-term formula must use at least four new signing tuples relative to each known support. The global minimum remains between 182 and 184. [The two 184-term witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Five-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

## Localizing a change

Write b₀,…,b₉ for the ten original balanced signing columns in six matching coordinates. The allowed replacement dictionary contains all sixteen projective signing columns, including six singletons. Label the original 184 products Xᵢ and their signs cᵢ. The verifier expands each witness on all 7,776 matching tuples, checks that its products are linearly independent and checks that any two original products differ on at least three boards.

Suppose a signed combination of at most three outside products equals D=Σ cᵢhᵢXᵢ. A coefficient hᵢ≠0 marks a changed old position. Fix one board. Let U be the span of the outside labels on that board, extended if necessary to a span of three signing columns. We claim that every changed original position uses a label in U.

Let l(i) be the original label at this board, and Yᵢ the original four-board product on the other boards. The relation space of the Yᵢ has dimension five: their row rank is 179 at each of the five choices of board for each witness. The five independent relations have the following form:

    coefficients cᵢ k_{l(i)},   where Σₗ kₗ bₗ = 0.

The rank and the relations are verified directly. All ten labels occur, so the five-dimensional local relation space does give five independent tail relations.

For any covector q vanishing on U, contraction sends D to zero. Hence hᵢ q(b_{l(i)}) must be constant on each old label fiber after canceling cᵢ. For each label bₗ outside U choose a q nonzero on it. Then hᵢ has one common value hₗ on that whole fiber. Moreover for every q vanishing on U,

    Σ_{l outside U} hₗ q(bₗ) bₗ = 0.

There are 380 distinct spans of three local signing columns. For each such U the checker builds this linear system in its exterior unknowns hₗ, using every projective covector that vanishes on U. Each system has full column rank. Thus all hₗ outside U vanish, proving the claim. Repeating on every board shows that the labels of the changed old positions span at most three dimensions separately on each board.

## Testing the possible old subsets

Enumerate nonempty subsets of the 184 old positions in increasing index order. As soon as the labels on a board span three dimensions, every further candidate must lie in that local span. Removing it otherwise loses no qualifying subset. For every surviving subset J of size k≥4, split the five boards into a pair and a triple. Let L and R be the matrices whose columns are the left and right products at the positions of J. For any nonzero coefficients at these k positions the resulting tensor has matrix flattening L diag(α) Rᵀ and therefore has rank at least rank(L)+rank(R)−k.

The search tries all ten splits. In every case some split gives a lower bound of at least four. All 36 left matching coordinates are used. On the right the test already succeeds using 64 of the 216 matching coordinates; deleting coordinates can only decrease the certified lower rank. The computation uses exact ternary row reduction. A sum of at most three outside products has rank at most three on every split. Consequently at most three old coefficients can change.

| Source witness | Old subsets of size ≥4 meeting the local span conditions | Subsets not excluded by a flattening |
| --- | ---: | ---: |
| 0 | 2,433,360 | 0 |
| 12 | 3,056,028 | 0 |

## Finishing with six or fewer distinct terms

Any nonzero signed relation on at most six distinct product signings varies on at most two boards. Here is a proof. Any three distinct local signing columns are independent, as are any three distinct product signings: each product gives a normalized vector with entries ±1, and three distinct such projective vectors cannot have a full-support ternary relation. Indeed three nonzero values sum to zero only when they are all equal. The local checker also shows that any five different one-board columns have rank at least four and that no five support a relation whose coefficients are all nonzero.

Choose a varying board and group the relation by its labels there. Two or three groups are impossible. Independent labels force each group to be a relation itself, which needs at least four distinct tails per group. If there are six groups, their left columns have rank at least four. The six right tails then span at most two dimensions by the matrix rank inequality. There are at most two distinct projective tails. If both occur, independence again requires at least four terms of each kind. Therefore all tails coincide, and only the chosen board varies.

With five groups, their left columns have rank at least four. All groups are nonzero, as they contain one or two distinct tails. The zero sum would therefore require a left relation with all five coordinates nonzero: if the kernel is a line, every coordinate of a generator must occur, and if the kernel is zero no such sum exists.

With four groups, the four grouped tail vectors are all proportional, since the left columns have rank at least three. Every group has at most three distinct terms, so none vanishes. Some groups consist of one tail. A group of two distinct tails cannot equal a multiple of one projective tail. Hence either all four groups are singletons, or the sizes are 3,1,1,1. In the first case only the chosen coordinate varies. In the second case the three one-term groups all use a common tail, and the other three tails sum to a multiple of it. These four tails are distinct and form a four-term relation. Applying the four-group, all-singleton case to that relation shows that it varies at only one additional board. This proves the assertion.

The difference of the two expressions now has at most six distinct terms, including at most three old ones. If two old positions changed, they would differ on at least three boards, which has just been ruled out. Thus at most one old position changes. A nonzero difference must contain at least four distinct terms. It therefore changes exactly one old position and introduces exactly three outside positions. Even if the old term disappears, the resulting length is at least 184−1+3=186. The checker constructs a 186-term neighbor for each witness and verifies the full tensor identity.

## Replay

The inputs are the two published edge-mask witnesses. Run `python -B verify.py` with Python 3, NumPy and a C++20 compiler. The program builds its helper in a temporary directory. On Windows it uses WSL for the compilation. The file `verified.txt` gives the completed output.
