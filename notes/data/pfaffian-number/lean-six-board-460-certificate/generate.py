"""Generate Lean literals by reading the public six-board edge-mask witness."""
from pathlib import Path
from itertools import permutations,combinations
ROOT=Path(__file__).resolve().parent
words=[tuple(map(int,s.split())) for s in (ROOT/'six460-triangle-1.txt').read_text().splitlines() if s and not s.startswith('#')]
assert len(words)==460
perms=list(permutations(range(3)))
def flag(w,a,p):
    return (sum((w[a]>>(3*i+p[i]))&1 for i in range(3))+sum(p[i]>p[j] for i,j in combinations(range(3),2)))%2
def code(a,p):
    k=0
    for w in words:k=4*k+flag(w,a,p)
    return k
def arr(xs):return '#['+','.join(map(str,xs))+']'
data=arr([arr(w) for w in words]);pc=arr([arr([code(a,p) for p in perms]) for a in range(6)])
out='import Mathlib.Data.Nat.Bitwise\nimport Mathlib.Tactic\n\nnamespace Six460\nset_option linter.style.longLine false\n\n'
out+='def masks : Array (Array Nat) := '+data+'\n\n'
out+='def edges : Array (Array Nat) := '+arr([arr([3*i+p[i] for i in range(3)])for p in perms])+'\n'
out+='def oddPerm : Array Bool := #[false,true,true,false,false,true]\n\n'
out+='def bits : Array (Array Nat) := '+pc+'\n\nend Six460\n'
(ROOT/'Witness.lean').write_bytes(out.encode())
