"""Recover the three-coordinate projections of optimal four-board formulas from tight slices."""
from geometry import *
from math import prod
from itertools import combinations
from functools import lru_cache
G10=sorted(group);FULL=(1<<10)-1
BM=set(sets4)
def tr(rows):return tuple(sum(((rows[j]>>i)&1)<<j for j in range(10))for i in range(10))
def bits(rows):return sum(x<<(10*i)for i,x in enumerate(rows))
def unbits(m):return tuple((m>>(10*i))&FULL for i in range(10))
def change(rows,g,h):
    ans=[0]*10
    for i,m in enumerate(rows):ans[g[i]]=change_mask(m,h)
    return tuple(ans)
@lru_cache(maxsize=None)
def change_mask(m,g):return sum(1<<g[j]for j in range(10)if m>>j&1)
def graph_orbit(m):
    col={tuple(change_mask(z,g)for z in m)for g in G10};orb=set()
    for a in col:
        for p in G10:orb.add(tuple(a[j]for j in p))
    return orb
def margin(x,block):
    return tuple(sum(x[i]>>j&1 for i in range(10)if block>>i&1)for j in range(10))
@lru_cache(None)
def possible(x,y):
    if x not in typ or y not in typ:return ()
    i,g=typ[x];k,h=typ[y]
    if i!=k:return ()
    return tuple(bits(change(m,g,h))for m in graphs[i])
def slice_ok(row_pairs):
    for m in row_pairs:
        rows=unbits(m);x=tuple(t.bit_count()for t in rows);y=tuple(t.bit_count()for t in tr(rows))
        if m not in possible(x,y):return False
    return True

def prepare(margins_engine,pairs_engine):
    global base,orb,graphs,typ
    raw=next(l for l in subprocess.check_output([str(pairs_engine)],text=True).splitlines() if l.startswith('table '))
    base=tuple(sum(((v>>(3*(9-j)))&7)<<j for j in range(10))for v in map(int,raw.split()[1:]))
    orb=graph_orbit(base);orb|={tr(m)for m in orb}
    rows=subprocess.check_output([str(margins_engine),'28'],text=True).splitlines()
    lens={int(l.split()[1]):list(map(int,l.split()[2:]))for l in rows if l.startswith('shape ')}
    assert set(lens)=={4,5}
    graphs={i:list(projection(x,x))for i,x in lens.items()};typ={}
    for i,x in lens.items():
        for g in G10:
            v=[0]*10
            for j in range(10):v[g[j]]=x[B[j]]
            typ[tuple(v)]=(i,g)
    assert len(orb)==4320 and len(typ)==25
    return orb
