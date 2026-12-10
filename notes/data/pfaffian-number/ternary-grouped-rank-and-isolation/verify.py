"""Verify every sharp grouped cut relaxation over F3, using only the Python standard library."""
from collections import Counter,deque
from fractions import Fraction
from itertools import permutations,product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
V=list(product(range(3),repeat=6))
ID={v:i for i,v in enumerate(V)}
U=(1,)*6
U_ID=ID[U]
PROJECTIVE=[i for i,v in enumerate(V) if next((j for j in v if j),0)==1]
CUTS=[i for i,v in enumerate(V) if sum(v)%3==1]

def plus(a,b):
    return tuple((x+y)%3 for x,y in zip(a,b))

def detected(a,b):
    return sum(x*y for x,y in zip(V[a],V[b]))%3!=0

def costs():
    atoms=[tuple(x%3 for x in r)for r in product((1,-1),repeat=6)if r.count(-1)%2]
    assert len(atoms)==32
    todo=deque([(0,)*6]);dist={todo[0]:0}
    while todo:
        a=todo.popleft()
        for b in atoms:
            z=plus(a,b)
            if z not in dist:
                dist[z]=dist[a]+1;todo.append(z)
    assert len(dist)==729 and dist[U]==4
    return {ID[k]:v for k,v in dist.items()}

def span(basis):
    s={(0,)*6}
    for i in basis:
        a=V[i];b=plus(a,a);original=list(s)
        s.update(plus(v,a)for v in original)
        s.update(plus(v,b)for v in original)
    return frozenset(ID[v]for v in s)

def gaussian(n,k):
    return __import__('math').prod(3**n-3**i for i in range(k))//__import__('math').prod(3**k-3**i for i in range(k))

def main():
    dist=costs()
    acts=[[ID[tuple(v[i]for i in p)]for v in V]for p in permutations(range(6))]
    seen={d:set()for d in range(1,7)};summary={d:Counter()for d in seen}
    data=json.loads((HERE/'certificate.json').read_text())
    for c in data:
        d=len(c['basis']);s=span(c['basis'])
        assert len(s)==3**d and U_ID in s
        orbit={frozenset(p[z]for z in s)for p in acts}
        assert len(orbit)==c['orbitsize'] and orbit.isdisjoint(seen[d]);seen[d].update(orbit)
        col=[i for i in PROJECTIVE if i in s]
        x={int(i):Fraction(v)for i,v in c['primal'].items()}
        y={int(i):Fraction(v)for i,v in c['dual'].items()}
        assert set(x)<=set(col) and set(y)<=set(CUTS) and min(x.values())>0 and min(y.values())>0
        for f in CUTS:assert sum(a for i,a in x.items()if detected(f,i))>=1
        for i in col:assert sum(a for f,a in y.items()if detected(f,i))<=dist[i]
        value=Fraction(c['value'])
        assert sum(y.values())==value==sum(a*dist[i]for i,a in x.items())
        summary[d][value]+=len(orbit)
        if d==5 and value<Fraction(14,5):
            assert len(orbit)==1 and all(sum(V[i])%3==0 for i in s)
    for d in seen:
        assert len(seen[d])==gaussian(5,d-1)
        print('dimension',d,'subspaces',len(seen[d]),'exact value and multiplicity',[(str(q),c)for q,c in sorted(summary[d].items())])
    assert min(summary[4])==Fraction(14,5) and min(summary[3])==3
    print('All',len(data),'orbits and exact rational certificates passed.')
if __name__=='__main__':main()
