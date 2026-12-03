# Five-board lower bounds over coefficient rings

Let two be a unit in a commutative ring $R$. Write the target as $r$ times the permanent on five independently weighted copies of $K_{3,3}$. If $3r$ is nonzero, every signed-determinant formula needs **at least 286 terms**. If $9r$ is nonzero, it needs **at least 298 terms**. The four-board lower bound under the latter hypothesis is 111. The known 168-term four-board formula times the four-term one-board formula gives a five-board upper bound of 672. [Four-board upper witness](https://github.com/ebyrwa/pequalnp-proofs/blob/32cc7beebc0e37f9b517ff97c6d4f785bca3b048/notes/data/pfaffian-number/FourUpper168.lean)

Over the integers modulo 9, the unscaled five-board target requires at least 286 terms. Multiplying the same target by three gives a formula with at most 196 terms. Over the integers modulo 27, the unscaled five-board target requires at least 298 terms. The real five-board minimum also lies between 298 and 672. [Bounds for targets killed by three](https://github.com/ebyrwa/pequalnp-proofs/blob/6c1d4358eb518a674d0e5ec28c3b4602795561ff/notes/data/pfaffian-number/universal/README.md)

## The integer incidence calculation

Signings on a board give sixteen normalized columns with six entries in $\{1,-1\}$. Use the fifteen integer covectors with exactly two minus signs, then the all-ones covector. Their values on the target are respectively two and six. Let $B$ be the binary incidence matrix whose rows are their supports on the sixteen signing columns. Each row and column contains six ones. Every pair of different columns meets in exactly two rows. Consequently $B^\mathsf{T}B=4I+2J$. The verifier constructs these supports directly from the six matching coordinates.

If an axis contains $x_i$ terms at label $i$ and $k=\sum_i x_i$, the raw counts on its sixteen restrictions form $Bx$. Let $a$ be a necessary count on each of the first fifteen restrictions, and $b$ a necessary count on the last. For $d=(a,\ldots,a,b)$, the slack vector $s=Bx-d$ is nonnegative. It must satisfy

$$\sum_D s_D=6k-15a-b,\qquad B^\mathsf{T}(s+d)=4x+2k\mathbf{1}.$$

The following cases have nonnegative total slack but fail the second identity modulo four. Each row of the table specifies the exact number of nonnegative slack vectors tested. Smaller lengths with negative total slack are impossible immediately.

| Length | First fifteen demands | Last demand | Total slack | Vectors tested |
| ---: | ---: | ---: | ---: | ---: |
| 110 | 41 | 41 | 4 | 3,876 |
| 285 | 109 | 70 | 5 | 15,504 |
| 296 | 111 | 109 | 2 | 136 |
| 297 | 111 | 109 | 8 | 490,314 |
| 455 | 182 | 0 | 0 | 1 |

The exhaustive check uses the Python standard library and runs with `python3 replay.py`. A separate proof uses degrees and triangles in a multigraph on six vertices to exclude the same coefficient-ring cases. [Proof by degree counting](audit/degree-proof.md)

## Applying the counts

If $3r\ne0$, each of the fifteen restrictions has target $2r$, which still satisfies $3(2r)\ne0$. The proved four-board lower bound on this target is 109. The last restriction has target $6r\ne0$. Every nonzero four-board target requires at least 70 terms when two is invertible. Thus $(a,b)=(109,70)$ excludes every length up to 285. [Four-board bounds over rings](https://github.com/ebyrwa/pequalnp-proofs/blob/6c1d4358eb518a674d0e5ec28c3b4602795561ff/notes/data/pfaffian-number/universal/README.md)

If $9r\ne0$, the three-board targets $2r$ and $6r$ both survive multiplication by three. Both require at least 41 terms. On four boards the $(41,41)$ test gives at least 111 terms. Returning to five boards, the first fifteen four-board restrictions with target $2r$ therefore require 111 terms. The last one, with target $6r$, still satisfies $3(6r)\ne0$ and requires 109. The rows with $(111,109)$ exclude all lengths up to 297. [Three-board ring lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/e1c2d9411634d09ce379e185ac62e2b9e2ac86bc/notes/data/pfaffian-number/ring41/README.md)

The bounds also transfer to a ring admitting an unscaled formula, equivalently a ring with a solution to $4x=2$. Its idempotent $e=2x$ splits off a factor $eR$ in which two is a unit. The complementary factor has characteristic dividing two. For a scaled target the conditions $6r\ne0$ and $18r\ne0$ on $R$ give respectively $3er\ne0$ and $9er\ne0$ on the unit factor. Projection preserves the lower bounds. The upper formula extends by putting the complementary target on one of its signings. [Coefficient-ring splitting](https://github.com/ebyrwa/pequalnp-proofs/blob/460ea22f615476ca09481d4f13ca6124b7cb8c0f/notes/data/pfaffian-number/CoefficientRings.md)

## Six boards in characteristic three

For a nonzero target in characteristic three, the fifteen ordinary cuts have target $2r\ne0$. Their integer evaluations on the sixteen columns are $0$ or $\pm4$, so their supports remain exactly the same after reduction. Each cut needs at least 182 terms on five boards. The last block simply has demand zero. At length 455 the total slack is zero. For any balanced label the six incident ordinary counts would give $4x_i=6\cdot182-2\cdot455=182$, an impossibility. Thus six boards need **at least 456** signed determinant terms. The seven-term substitution applied to the balanced 70-term four-board witness gives **at most 490**. Both exact counts on five and six boards remain open. [Five-board lower bound and signed witness](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md) · [Seven-term substitution](https://github.com/open-goat/pequalnp-proofs/discussions/153984)
