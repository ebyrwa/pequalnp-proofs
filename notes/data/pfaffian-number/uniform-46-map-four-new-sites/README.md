# Four new five-board sites are necessary to improve the uniform substitution

Fix either exact 460-term formula on six independent K₃,₃ boards over F₃. Omit one board. The five-board projections form a set S of 460 signing sites. The result applies to both witnesses and all six choices of the omitted board.

For k additional boards, let m be the minimum length on k+1 boards when one specified board uses balanced signings. Every other board may use all sixteen signing labels. The minimum on 5+k boards with five-board sites in S is exactly **46m**. The minimum stays the same when up to three arbitrary sites outside S are permitted, even if all coefficients on S are changed.

In particular, a seven-board formula shorter than **1,288** must use at least four new five-board sites outside each such S on any chosen five boards. On eight boards the threshold is **3,220**. These claims concern actual length after collecting equal products. They apply to all symmetry copies of the witnesses. The thresholds are attained by the published uniform substitution. [Exact six-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md)

## The original sites

Write b₁,…,b₁₀ for the balanced signings with positive first coordinate, and u for the all-one target. Each omitted-board label b occurs at 46 sites. Write aₛ for the matching column at site s, including the original term coefficient. The 460 columns have rank 455. Their five independent scalar relations are precisely the following vectors. Take any scalars qᵦ satisfying Σqᵦb=0, and assign qᵦ to each of the 46 sites in b's group. The constraints on q have dimension five because the b span a five-dimensional space. The rank computation shows these are all the relations. The sums of the signed columns within each group give the published map T(b), with T(u)=u⁵.

Group any formula using S by its five-board site and absorb the original sign into the remaining k-board tensor Zₛ. In the construction obtained by applying T to a shortest marked formula, Zₛ is constant throughout every 46-site group. Subtract this initial assignment. At each matching on the k boards, the difference belongs to the 460-column kernel, so Zₛ still has one common value Zᵦ per group. Its change satisfies the same relations as the b. Therefore Σb⊗Zᵦ=u⊗uᵏ. If ℓ(Zᵦ) is the least length on the remaining boards, Σℓ(Zᵦ)≥m. Each of the 46 sites of its group costs at least ℓ(Zᵦ). Conversely, substitution achieves 46m.

## Four-board closures

Every projection of S onto three of its five boards has distinct sites. Apply an ordinary cut f to one of the five boards and let S_f be the surviving projections on the other four. It has 184 distinct sites. The 180 five-board children of the two six-board optima have five symmetry classes. The supplied signed transports check that classification directly, leaving five choices of omitted coordinate in each of five representatives.

For all 25 choices, S_f spans a space of rank 179. Among all 16⁴ four-board signing columns, exactly its original 184 sites belong to this span. The checker constructs linear forms that vanish on the old columns and shows their simultaneous zero set in the dictionary has exactly 184 members. It checks their vanishing by exact arithmetic, so the fixed seed used to choose the forms is immaterial.

An ordinary cut has two entries −1 and four entries +1. For any three distinct local labels there is an ordinary cut detecting the first and killing the other two. The checker tests all sixteen labels. It also verifies that the ordinary cuts killing a balanced label span its full five-dimensional annihilator.

## Up to three outside sites

Let U be the span of S. Consider a nonempty scalar combination of at most three distinct outside columns belonging to U. Discard zero coefficients. If a term's local label differs from all the others on a coordinate, choose a cut isolating it there. With only one term any cut detecting it suffices. Its four-board projection then belongs to the span of S_f. Closure supplies an old site agreeing off that coordinate whose label survives the cut.

A new site can match an old site off at most one coordinate. Otherwise the two old sites agree on at least three coordinates and therefore coincide. Matching that site off two different coordinates would make the new site old. A lone outside term is impossible because it could be isolated on all five coordinates.

For two terms, any differing coordinate isolates each. They must therefore lie on one coordinate line. For three terms with three distinct labels on one coordinate, that coordinate uses the unique possible isolation for all three. Any other varying coordinate would isolate at least one term a second time, so these terms also lie on one coordinate line.

The remaining case has three terms and at most two labels per coordinate. Each varying coordinate has exactly one outlier. No term can be the outlier twice. If two or more coordinates vary, form the word of coordinatewise majorities. Each outlier's old neighbor agrees with this majority word off its exceptional coordinate. The old neighbors for two different coordinates agree on the other three, so they coincide and equal the majority word. Yet the cut isolating an outlier kills the majority label there, whereas its unique old neighbor must survive. This excludes the case.

On a coordinate line, isolation supplies one old site with the common four-board projection. Triple simplicity makes it unique. Every ordinary cut killing its local label leaves the common four-board projection outside S_f and hence outside its span. Thus the local sum of the outside terms is killed by all the covectors in the old label's annihilator. It is a scalar multiple of that label. Three distinct projective signing columns are independent over F₃. Indeed, three signed units sum to zero modulo three only when the three signs agree. Thus two outside sites cannot have a relation modulo U. On three outside sites the relation space has dimension at most one, and any relation evaluates to a multiple of one old site.

Finally, at each matching on the other k boards, the coefficients of the outside sites must belong to that same relation space modulo U. If it vanishes, all outside tensors vanish. Otherwise all three are scalar multiples of one common tensor Z. Their total can be replaced by at most ℓ(Z) terms at the old site, and their original cost was at least 3ℓ(Z). They cannot improve the minimum on S.

This proof extends the project's earlier local support analysis of the 490-term star. The 455-dimensional frames, the four-board closure calculations and the isolation argument here concern the two 460-term witnesses. [Earlier 490-term support theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/ac279821420d86a9096c308cac9c9e8cbce1b161/notes/data/pfaffian-number/six-board-490-three-new-sites/README.md) · [Published 46-term maps](https://github.com/ebyrwa/pequalnp-proofs/blob/2540748b492600751bdbcad24956e8bf8b618467/notes/data/pfaffian-number/six-board-uniform-substitution-rate/README.md)

## Replay

Use Python 3.10 or later with NumPy. Run this command in the packet directory.

~~~sh
python -B verify.py
~~~
