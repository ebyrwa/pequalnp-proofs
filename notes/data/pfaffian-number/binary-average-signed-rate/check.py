"""Verify the two 37-term expansions and the common eight-term error."""
from itertools import permutations, product
from math import prod
from pathlib import Path
import json

D=Path(__file__).resolve().parent
C=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
ps=list(permutations(range(6)))
rows=[tuple(map(int,l.split())) for l in (D/'base-3.txt').read_text().splitlines()]
f={t[:3]:t[3] for t in rows}
assert len(f)==len(rows)==45
o=json.loads((D/'orientation.json').read_text())
g={}
for word,c in f.items():
    dest=[]
    for src,code in zip(o['boards'],o['permutations']):
        v=[C[word[src]][j] for j in ps[code]]
        dest.append(C.index(tuple(v[0]*x for x in v)))
        c*=v[0]
    g[tuple(dest)]=c
err={w:f[w] for w in f.keys()&g.keys() if f[w]==-g[w]}
minus={w:c for w,c in f.items() if w not in err}
plus={w:c for w,c in g.items() if w not in err}
assert (len(minus),len(plus),len(err))==(37,37,8)

def value(terms,x):
    return sum(c*prod(C[a][i] for a,i in zip(w,x)) for w,c in terms.items())

for x in product(range(6),repeat=3):
    e=value(err,x)
    assert value(minus,x)==8-e and value(plus,x)==8+e
print('All 216 matching coefficients verified for W-E, W+E and E, with costs 37, 37 and 8.')
