# Exactly 22 terms complete each of the 640 signed grids

Fix one board and a distinguished balanced signing. Suppose the 162 terms on the other nine balanced signings form one of the normalized nine-cut grids in the earlier five-board classification. Over F₃, the smallest completion using the distinguished signing has **22 terms**. Thus this family has minimum **184**. The general five-board minimum remains between 182 and 184.

The two JSON seeds include a full 22-term completion. The checker reconstructs all 640 signed arrays from the 64 neighbors of a fixed four-board slice. The 64-neighbor input and the proof of its completeness come from the [earlier five-board classification by ebyrwa](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md). This package checks each stored neighbor against its signed permutation. Each of the 640 arrays has a signed transporter from one of the two seeds. Exactly 512 arrays come from the first seed and 128 come from the second.

## The lower bound

Subtract the 162 fixed summands from the five-board target. The remainder factors as the distinguished one-board signing times a four-board tensor R. For each split of four boards into two pairs, write R as a 36 by 36 matrix. A k-term completion expresses that matrix as X D Yᵀ, where the diagonal of D has k nonzero entries. The columns of X and Y belong to the dictionary of all 256 pairs of projective signings. If X and Y have ranks a and b, Sylvester's rank inequality gives k ≥ a + b − rank(R).

On the first seed, each split has rank 18. On either side, fewer than 18 dictionary vectors lie in the target column space. Extending this space by one dimension still gives fewer than 19 dictionary vectors. The checker tests all such extensions by grouping the projective images of the dictionary vectors modulo the target space. Thus both ranks are at least 20, and k ≥ 22.

On the second seed, each split has rank 19. Only ten dictionary vectors lie in the target space on either side. If k ≤ 21, both sides must therefore have rank 20. In each of the six side tests only one projective quotient class yields enough dictionary columns. Intersect the resulting pair restrictions on full four-board signings. Exactly 22 full signing tuples remain, and their vectors are linearly independent. Their unique solution uses every tuple. Hence k ≥ 22 here as well.

The checker also verifies each 22-term upper bound on all 1,296 coefficients of its residual and checks the full five-board factorization. The computation allows balanced and unbalanced labels on all four remaining boards.

## Replay

Python 3 and NumPy are required. Run the command in this directory.

~~~sh
python verify.py
~~~

The last line reports that 22 extra terms are needed in each orbit. The manifest records SHA-256 hashes of the replay inputs, code, and output.
