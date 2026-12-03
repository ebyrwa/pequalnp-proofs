# Six independently weighted boards in characteristic three

Six copies of $K_{3,3}$ require between **456 and 490** signed determinants in characteristic three. This package gives the 490 edge-signing choices directly. Each of the 490 products of signed determinants has coefficient $+1$. Lean verifies the resulting matrix identity for six arbitrary $3\times3$ matrices over any commutative ring of characteristic three. The same file also verifies the corresponding 196-term five-matrix identity. The exact minimum remains open. [Published lower-bound argument](https://github.com/ebyrwa/pequalnp-proofs/blob/161a1140a092a9fb28b7c87afbb819b27a8f8922/notes/data/pfaffian-number/five-ring-bounds/README.md) · [490-term witness](six490.txt)

## Upper certificate

Use the ten oriented balanced signings of a single board. Write $w_d(i)$ for the coefficient of matching $i$ in signing $d$. The ten-term two-board identity gives $\sum_d w_d(i) w_d(j)=1$ for every matching pair. For each $d$, the star construction provides seven signed three-board terms with sum $T_d(I)$ at a matching triple $I$. The substitution gives $T_d(I)=\sum_i\lambda_I(i)w_d(i)$ and $\sum_i\lambda_I(i)=1$. Substituting on both sides of the ten-term identity gives

$$\sum_{d=1}^{10}T_d(I)T_d(J)=\sum_{i,j}\lambda_I(i)\lambda_J(j)\sum_d w_d(i)w_d(j)=1.$$

Expanding each product gives $10\cdot7\cdot7=490$ terms. Every label is realized by a concrete edge signing. The Lean file checks the masks, both finite identities, the six-board matching-coefficient theorem, and its transfer to every commutative ring of characteristic three. [Lean upper certificate](SixBoards490.lean) · [Determinant and permanent identities](MatrixSix.lean)

The first line in `six490.txt` describes its format. Each subsequent line contains six integers. In each integer, bit $3i+j$ negates edge $(i,j)$ of its board, for zero-based row and column indices. The Python replay reconstructs the 490 distinct mask tuples independently from the complete graph on five vertices. It evaluates their sum at every one of the 46,656 matching monomials. [Witness generator and verifier](six_witness.py)

## Lower certificate

The five-board lower bound is 182. Each of the fifteen ordinary cuts on an axis of a six-board expression therefore selects at least 182 raw terms. A list of length 455 would saturate all fifteen bounds and use no singleton labels. The sixteen integer design cuts have Gram matrix $4I+2J$. At a balanced label the incidence identity gives $4x_i=182$, which has no integer solution. The Lean design certificate derives the lower count from the fifteen cut demands for every integer marginal and checks the cut support table directly. A second Lean file proves the contraction step from the five-board lower bound to the six-board statement for weighted matching formulas, allowing zero weights and repeated terms. [Formal contraction step](MatchingBridge.lean) [Five-board proof](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md) · [Lean incidence certificate](CutDesign.lean)

## Replay

From the project’s Lake directory, `lake env python /absolute/path/to/replay.py --work-dir /absolute/path/to/checked` checks all four Lean files, regenerates the witness, and compares it with the exact signings in the Lean tables.

Run `python3 six_witness.py --output rebuilt.txt` to regenerate and verify the 490 signings. The Lean sources use the project's pinned Lean 4.36.0 Mathlib environment. From that Lake environment, run `lake env lean -j 1 /absolute/path/to/SixBoards490.lean` and `lake env lean -j 1 /absolute/path/to/CutDesign.lean`. To verify MatrixSix.lean and MatchingBridge.lean, compile their local imports first. The following POSIX shell commands assume the current directory contains the four Lean sources and has the pinned Mathlib environment on LEAN_PATH.

~~~sh
lean -j 1 -o SixBoards490.olean SixBoards490.lean
lean -j 1 -o CutDesign.olean CutDesign.lean
LEAN_PATH="$PWD:$LEAN_PATH" lean -j 1 MatrixSix.lean
LEAN_PATH="$PWD:$LEAN_PATH" lean -j 1 MatchingBridge.lean
~~~

The kernel reports only propext, Classical.choice and Quot.sound. [Upper kernel log](upper-kernel.log) · [Incidence kernel log](incidence-kernel.log)
