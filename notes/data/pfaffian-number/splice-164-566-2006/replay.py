"""Reconstruct all three witnesses from the supplied two- and three-board data."""
from itertools import permutations, product
import json
from math import prod
from pathlib import Path
import check_witness

ROOT = Path(__file__).resolve().parent
COLS = [(1,)+s for s in product((1,-1),repeat=5) if s.count(-1)%2]
SINGLE = [i for i,c in enumerate(COLS) if sum(c)]
PERMS = list(permutations(range(6)))

def read_terms(name):
    rows = [tuple(map(int,line.split())) for line in (ROOT/name).read_text().splitlines()]
    terms = {r[:-1]:r[-1] for r in rows}
    assert len(rows)==len(terms)
    return terms

def verify_small(terms, boards):
    for p in product(range(6),repeat=boards):
        assert sum(c*prod(COLS[a][i] for a,i in zip(word,p)) for word,c in terms.items())==2**boards

def orient(terms, codes, boards):
    out={}
    for word,coeff in terms.items():
        dest=[]
        for k,code in zip(boards,codes):
            col=[COLS[word[k]][i] for i in PERMS[code]]
            dest.append(COLS.index(tuple(col[0]*a for a in col)))
            coeff*=col[0]
        out[tuple(dest)]=coeff
    return out

def replay(size):
    spec=json.loads((ROOT/f'recipe-{size}.json').read_text())
    n,m=spec['outer'],spec['inner']
    outer=read_terms(f'base-{n}.txt')
    verify_small(outer,n)
    alts=[orient(outer,a['permutations'],a['boards']) for a in spec['outer_actions']]
    target=[(SINGLE[i],)*m for i in range(len(alts))]
    forms={}
    for code,rows in spec['inner_forms'].items():
        f={tuple(w):c for w,c in rows}
        assert len(f)==len(rows)==len(read_terms(f'base-{m}.txt'))
        verify_small(f,m)
        for j,w in enumerate(target):
            unit=prod(1 if sum(COLS[a])>0 else -1 for a in w)
            assert f.get(w,0)==unit*int(code[j])
        forms[code]=f
    output={}
    for w,c in outer.items():
        levels=[]
        for a in alts:
            d=a.get(w,0)
            assert (c-d)%c==0 and (c-d)//c in (0,1,2)
            levels.append(str((c-d)//c))
        inner=forms[''.join(levels)]
        for v,b in inner.items():
            if v not in target:output[w+v]=c*b
    for v,a in zip(target,alts):
        unit=prod(1 if sum(COLS[i])>0 else -1 for i in v)
        for w in a.keys()-outer.keys():output[w+v]=a[w]*unit
    path=f'witness-{m+n}-{size}-{2**(m+n)}.txt'
    assert output==read_terms(path)
    check_witness.check(ROOT/path)

if __name__=='__main__':
    for size in (164,566,2006):replay(size)
