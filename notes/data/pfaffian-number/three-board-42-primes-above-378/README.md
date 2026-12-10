# The three-board lower bound of 42 over prime characteristics above 378

For three independently weighted K₃,₃ boards, the minimum number of signed-determinant products is between **42 and 45** over every field of prime characteristic p>378. Coefficients may be arbitrary field elements. This supplement takes the preceding real lower bound of 42 as a theorem. A 45-term rational identity with power-of-two denominators gives the upper bound. The earlier lower bound of 41 still applies over the other fields of characteristic outside two and three. [Published real lower bound of 42 and its source replay](https://github.com/ebyrwa/pequalnp-proofs/blob/0f6188958a972c5fde4e4a8cb360008b64fed8d6/notes/data/pfaffian-number/real-three-board-lower-42/README.md) · [45-term identity and Lean check](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/Upper45.lean) · [Earlier field lower bound and short-slice classification](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

A hypothetical 41-term field identity would satisfy the same unsigned short-slice counts as the characteristic-zero identity. The source replay enumerates its unrestricted margins, retaining 5,927 candidate histograms and 126,604,949 rooted triples. The degree bound and signed contractions reduce this to 57 histograms and 587,980 triples. The modular replay confirms every one of the 9,167 scalar and 3,951 joint exclusions for every p>31.

On those triples, use the 13- and 14-term contractions to lift known weights and form a graph on at most eleven remaining occurrences. Its edge equations determine weights or leave a one-parameter family. After these equations have been lifted, characteristic zero excludes a rational solution on the original support. Some integer pairing must then be nonzero while vanishing in the field. Sharper bounds on the graph components and their possible residual directions bound the magnitude of this pairing by 378. The first appendix gives the lifting proof. The second gives the modular reductions and sharpens the final estimate. [Integer lift and residual tensor directions](lift/README.md) · [Modular reductions and bound of 378](modular/README.md)

## Replay

Use Python 3.10 or later and a C++20 compiler. All programs use the standard libraries. The full run uses one processor for the unrestricted enumeration.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check that the last line starts with `PASS`.

Use `python -B replay.py --work PATH` to retain the unrestricted intermediate files. If the same unrestricted bridge already passed, use `python -B replay.py --verified-bridge PATH` to replay the finite-characteristic checks. Here PATH is the unrestricted bridge's output directory.

## Source and prior results

The included bridge is copied byte for byte from the real three-board proof whose release archive has SHA-256 `d19427db59303935e931e159523780c49a52ae1e778d1b4e279df44cd2d2717d`. The top-level replay checks that the finite and real stages use identical margin and hint sources. Its default mode rebuilds the unrestricted stage from the signing dictionary, with no network access or external files. The earlier two-board classification, color projections and signed 15-term profiles supply the short-slice results. The two-board lower bound originates with Priyanshu Pant and Ranveer Singh. [Earlier color projection replay](https://github.com/ebyrwa/pequalnp-proofs/blob/37a31a7d97be7752246fe4bc062309a2672be3e3/notes/data/pfaffian-number/field-lower-113-303-811/previous/README.md) · [15-term weighted profiles](https://github.com/ebyrwa/pequalnp-proofs/blob/36c8f58540f87066149be6d1b6d680d94ab5b60f/notes/data/pfaffian-number/fifteen/README.md) · [Pant and Singh](https://arxiv.org/abs/2609.22928)
