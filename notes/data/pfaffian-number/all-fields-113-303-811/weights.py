"""Solve the two-board support equations over the rationals and record exceptional primes."""
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parent
COLS=[v for v in product((1,-1),repeat=6)if v[0]==1 and v.count(-1)%2]
SINGLE={i for i,v in enumerate(COLS) if sum(v)}


def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n


def weights(edges,bad):
    rows=[[Fraction(COLS[a][i]*COLS[b][j])for a,b in edges]+[Fraction(1)]
          for i,j in product(range(6),repeat=2)]
    n=len(edges)
    for c in range(n):
        k=next(i for i in range(c,36)if rows[i][c])
        rows[c],rows[k]=rows[k],rows[c]
        f=rows[c][c]
        bad.update(primes(abs(f.numerator)));bad.update(primes(f.denominator))
        rows[c]=[v/f for v in rows[c]]
        for i in range(36):
            if i!=c and rows[i][c]:
                f=rows[i][c]
                rows[i]=[a-f*b for a,b in zip(rows[i],rows[c])]
    obstruction=next((row[-1]for row in rows[n:]if row[-1]),None)
    if obstruction:
        bad.update(primes(abs(obstruction.numerator)));bad.update(primes(obstruction.denominator))
        return None
    return [row[-1]for row in rows[:n]]


