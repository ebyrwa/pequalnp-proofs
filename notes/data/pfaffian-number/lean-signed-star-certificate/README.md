# Lean certificate for the signed star substitution

The one-to-three substitution in the prime-power construction has an exact signed identity over the integers after multiplying by 16. These Lean files prove that identity for all ten balanced inputs and all 216 matching coordinates on the three output boards. They also check the image of the all-ones target, the zero image of the selected singleton, and the counts used to bound the number of correction terms. [Mathematical construction and finite separation](https://github.com/ebyrwa/pequalnp-proofs/blob/48be6eb23428af9513cfb0f2dca8040ec0ad2032/notes/data/pfaffian-number/prime-power-star-lift/README.md)

`StarData.lean` defines the signed matching columns, the dyadic map in cleared coordinates, the seven-term rule, and the seventy correction terms. Its finite identities use Lean kernel reduction. The theorem `StarLift.signed_rule` in `StarLift.lean` combines the coordinate identities. The construction of formulas on arbitrarily many boards and the asymptotic estimates follow by the induction in the mathematical proof.

## Replay

Use Lean 4.36.0 and the mathlib revision pinned in this directory. With Elan and Git available, run these commands in this directory.

~~~text
lake update
lake exe cache get
lake build
~~~

The final diagnostic lists the standard axioms used by the checked declarations. It includes propositional extensionality, classical choice, and quotient soundness.
