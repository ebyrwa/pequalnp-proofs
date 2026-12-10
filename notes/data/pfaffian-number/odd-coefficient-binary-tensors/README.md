# Odd coefficients in products of signed determinants

Consider `n` independent 3-by-3 matrices of indeterminates. A term is a product of one signed determinant on each board. Suppose an integer linear combination of these terms equals `2^n` times the product of the permanents. After equal normalized signings are combined, the numbers of **odd coefficients** on one through six boards are at least

| Boards | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Odd coefficients | 4 | 12 | 32 | 88 | 236 | 630 |

The same bounds hold for an identity modulo `2^t` when `t ≥ 2n+1`. They also count odd numerators in a characteristic-zero permanent formula whose coefficients have common denominator `2^n`. The first three values are exact for the binary problem defined below. Lifting an optimal binary support to integer coefficients is a separate question.

The sixteen-column signing description comes from the original signed-determinant problem. The integral row coordinates come from the earlier signing-lattice calculation. The new ingredient is the support of the coefficient vector after reduction in those coordinates. [Original project discussion](https://github.com/open-goat/pequalnp-proofs/discussions/140460) · [Signing-lattice calculation and coefficient-ring context](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/SMITH.md)

## Reduction

Use the six matching monomials as coordinates. A signed determinant gives a sign column with an odd number of minus signs. Multiplying by an overall sign gives a representative with first coordinate +1. There are sixteen representatives. Put `u=(1,1,1,1,1,1)`. For a signing column `c`, use the integral normalized vector

~~~text
D⁻¹ U c = (c₀, (c₁−c₀)/2, (c₂−c₀)/2, (c₃−c₀)/2, (c₄−c₀)/2, (sum(c)−4c₀)/4).
~~~

Here `D=diag(1,2,2,2,2,4)`, and `U` is its product with the displayed row map. For the doubled target, `D⁻¹U(2u)=(2,0,0,0,0,1)`. Reduce the normalized columns modulo two to get vectors `Vᵢ`. The doubled target reduces to the last unit vector `e`. For an integer or a modular identity, apply the integer row map on each axis. Each tensor coordinate admits division by its own power of two, at most `2^(2n)`. At precision `t ≥ 2n+1`, the quotient remains valid modulo two in every coordinate. Thus the odd coefficients give a binary sum of products of the Vᵢ equal to `e^⊗n`. Repeated copies of the same tuple cancel in pairs. Call the minimum possible size of this binary sum `dₙ`.

## Lower bounds and explicit upper witnesses

Every Vᵢ has first coordinate one. Its four middle coordinates identify its label uniquely. The target has first coordinate zero, so each nonempty tensor formula has even length, by testing the first coordinate on every board. Two local columns cannot sum to e, since their four middle coordinates would coincide. Direct enumeration gives 80 four-label sets that sum to e. In particular `d₁=4`.

The 32 binary linear functionals taking the value one on e have cut supports of sizes six and ten. We call the sixteen size-six supports blocks. Each label lies in six blocks. Each pair of labels lies in two blocks, and two different blocks meet in two labels. All of these facts follow by direct tests on the sixteen vectors. Applying a block functional on one axis leaves a valid formula on the remaining axes. For a formula of length k, the sixteen raw restrictions total 6k. Thus `6k ≥ 16 dₙ₋₁`. For any label i on that axis, let xᵢ be its multiplicity and rᵦ the raw block sizes. Then

~~~text
sum of rᵦ over the six blocks through i = 4xᵢ + 2k.
~~~

Evenness and the recurrence give `d₂ ≥ 12` and `d₃ ≥ 32`. The verifier prints a 12-term binary identity and checks two 32-term identities directly in all 216 tensor coordinates. This proves equality. At length 32 every block has exactly 12 terms. The incidence equation gives xᵢ=2 on every axis.

On four boards the first possible length is 86. At this length the sixteen block sizes exceed 32 by a total of four. Every raw restriction is even, since it represents a positive tensor power of e. The incidence equation implies that the sum of the block excesses through each point is divisible by four. Two different blocks with excess two would violate this at a point of their difference. Thus one block has size 36 and fifteen have size 32. The six labels in the large block have multiplicity six and the other ten have multiplicity five. Choose a first-axis label i outside that block. Its six blocks are tight. In each tight restriction every label on a second axis occurs twice. Let yⱼ be one such label's full multiplicity and zᵢⱼ the joint multiplicity. Counting the six tight blocks gives `4zᵢⱼ + 2yⱼ = 12`. A second-axis label of multiplicity five violates this equation. This excludes 86 and proves `d₄ ≥ 88`. The recurrence and evenness give `d₅ ≥ 236` and `d₆ ≥ 630`.

## The structure at the three-board minimum

Every length-32 binary solution consists of eight disjoint four-term sets. Each uses two labels on each board. Within the resulting two-by-two-by-two cube it uses the four vertices of one parity. On each axis the eight pairs use all sixteen labels. There are precisely two possible local pairings up to dictionary symmetry, and both occur.

**Two-board input.** At length 12, write the block sizes `4+2eᵦ`. The nonnegative integers eᵦ sum to four. The incidence equation recovers `xᵢ = (sum of eᵦ through i)/2`. Enumerating these multisets, requiring integral multiplicities, and checking all 32 restrictions gives 180 possible margins in two symmetry classes. One class has two duplicated labels, eight single labels, and six missing labels. Its multiplicities are the sum of the two blocks through its duplicated pair. The other class has twelve single labels and four missing labels.

When both margins have duplicate labels, the four edges between the repeated pair on each axis all occur. The other eight edges form a matching. For this finite check, choose one of the two representative margins and visit its size-four blocks. In each such block, the opposite labels must be four different labels summing to e. Fix the first such set by a symmetry of the opposite axis. The checker verifies the symmetry actions by linear maps fixing e, including transitivity on all 80 allowed sets. Assign the remaining sets across the rows with their prescribed multiplicities. Every nonempty row is in some size-four block for both representatives. At each leaf test all 36 tensor entries. The two representatives give 1,152 and 2,304 distinct fixed-first-set supports. In precisely 288 supports both margins have duplicates. All 288 pass the four-edge test.

**Three-board argument.** Fix axes A and B. Every B label occurs twice. If the associated two A labels differ, exactly two A blocks see both. If the two A labels agree, six do. The total number of duplicate B labels in the sixteen A restrictions is therefore at least 32. It is at most 32 by the two-board margin test. Equality rules out repeated A–B pairs. It also forces two duplicated B labels on each A restriction. The same holds for all ordered axis pairs. Thus the B–C projection is a simple graph of degree two at every vertex. In every A block its 12-term formula contains a complete two-by-two square. Each such square is an entire connected component of this degree-two graph.

There are sixteen block-square incidences. A square involves at least two distinct A labels, since the A–B projection is simple. At most two blocks can contain that square. A graph with 32 edges has at most eight disjoint squares. Equality follows in both counts. The two blocks of any square meet in exactly two A labels, and the square's four edges alternate between them by simplicity in the other two projections. Each A label occurs twice overall. Thus the axis pairs of different cubes are disjoint.

For each matched pair Pᵢ on A, the two blocks through it each contain one complete pair and meet every other pair in at most one label. The twelve restricted terms have identical multiplicity on the two endpoints of any opposite pair Qⱼ, namely the number of selected labels of Pⱼ. The only repeated opposite labels are Qᵢ. The length-12 margin is the sum of the two opposite blocks through Qᵢ. It depends only on Qᵢ. Hence the two A blocks through Pᵢ meet every other A pair in equal numbers. This is the test in `match32.py`. It leaves 105 of 16,065 pairings with one complete pair per block, in exactly two orbits. The verifier constructs a 32-term example for each orbit. The printed bits select the cube parities, in the order `REPS` in `check32.py`.

Each matrix entry recording that intersection number is also the intersection count for either opposite block through Qᵢ with Qⱼ. Outside Qᵢ those two blocks are disjoint, and each has at most one point of Qⱼ. Their combined counts on the two endpoints of Qⱼ agree. Thus, after the cubes are identified, the intersection matrices on all three axes agree. The optional test enumerates all identifications between the two representative local pairings. It solves the eight cube flips as a 216-row binary linear system. It counts 1,327,104 successful identifications for three copies of the first type, 4,096 for three copies of the second, and none for mixed types. These counts treat the three axes and their normalized labels as fixed.

## Replay

Use Python 3.10 or later. All programs use the Python standard library.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check that the last line reads `PASS`.

For the optional count of cube identifications, run `python -B check32.py`.

