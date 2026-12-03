"""Recover the three-coordinate projections of optimal four-board formulas from tight slices."""
from ternary_optima import *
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
raw=next(l for l in subprocess.check_output([str(Path(sys.argv[2]).resolve())],text=True).splitlines() if l.startswith('table '))
base=tuple(sum(((v>>(3*(9-j)))&7)<<j for j in range(10)) for v in map(int,raw.split()[1:]))
orb=graph_orbit(base);orb|={tr(m)for m in orb}
lens={int(l.split()[1]):list(map(int,l.split()[2:])) for l in rows if l.startswith('shape ')}
graphs={i:list(projection(lens[i],lens[i])) for i in (4,5)}
typ={}
for i in (4,5):
    for g in G10:
        v=[0]*10
        for j in range(10):v[g[j]]=lens[i][B[j]]
        typ[tuple(v)]=(i,g)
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
def solve(ab,ac,bc,slices):
    edge=[(j,k)for j in range(10)for k in range(10)if bc[j]>>k&1]
    initial=[sum(1<<i for i in range(10)if (ab[i]>>j)&(ac[i]>>k)&1)for j,k in edge]
    if not all(initial):return
    tests=sorted(slices,key=lambda t:len(t[1]))
    def go(n,avail):
        if n==len(tests):
            assert all(s.bit_count()==1 for s in avail)
            S=tuple(sorted((m.bit_length()-1,j,k)for m,(j,k)in zip(avail,edge)))
            for axis in (1,2):
                os=[i for i in range(3)if i!=axis]
                proj=[sum(1<<(10*t[os[0]]+t[os[1]])for t in S if block>>t[axis]&1)for block in BM]
                if not slice_ok(proj):return
            yield S;return
        block,opts=tests[n]
        for s in opts:
            v=[a&(block if s>>(10*j+k)&1 else FULL^block)for a,(j,k)in zip(avail,edge)]
            if all(v):yield from go(n+1,v)
    yield from go(0,initial)
if __name__=='__main__':
    seen=set();creps=[]
    for m in sorted(orb):
        if m in seen:continue
        creps.append(m);seen.update(tuple(change_mask(z,h)for z in m)for h in G10)
    print('70-cell pair tables',len(orb),'opposite-axis quotient',len(creps),flush=True)
    hits=[];exam=0
    for k,ac in enumerate(creps):
        pools=[(b,possible(margin(base,b),margin(ac,b)))for b in BM]
        if not all(p for b,p in pools):continue
        filtered=0;local=0
        for bc in orb:
            mask=bits(bc);kept=[]
            for b,opt in pools:
                p=[s for s in opt if s&mask==s]
                if not p:break
                kept.append((b,p))
            else:
                filtered+=1
                for S in solve(base,ac,bc,kept):hits.append(S);local+=1
        print('relative class',k,'candidate BC',filtered,'verified projections',local,flush=True);exam+=filtered
    print('total projections',len(hits),'passed BC',exam,flush=True)
    assert len(orb)==4320 and len(creps)==6 and len(hits)==2 and exam==1
    # The A,C quotient used only the group acting on C. The A,B labels
    # stayed fixed throughout. We can therefore normalize D independently.
    keys=sorted((a,b)for a,b,c in hits[0])
    maps=[{(a,b):c for a,b,c in t}for t in hits]
    assert all(sorted(m)==keys for m in maps) and len(keys)==70
    canon=[]
    for ci,di in product(range(2),repeat=2):
        support=tuple((a,b,maps[ci][a,b],maps[di][a,b])for a,b in keys)
        if any(len({(term[i],term[j])for term in support})!=70 for i,j in combinations(range(4),2)):continue
        canon.append(support)
    assert len(canon)==2 and {(*v[:2],v[3],v[2])for v in canon[0]}==set(canon[1])
    # Solve the overdetermined 1296 by 70 prime-field system by exact elimination.
    terms=canon[0]; pivots={}
    for matching in product(range(6),repeat=4):
        row=[prod(A[B[a]][j]for a,j in zip(term,matching))%3 for term in terms]+[1]
        for j in sorted(pivots):
            v=row[j]
            if v:row=[(a-v*b)%3 for a,b in zip(row,pivots[j])]
        j=next((i for i,c in enumerate(row)if c),None)
        if j is None:continue
        assert j<70,'Inconsistent coefficient equation'
        pivots[j]=[(row[j]*a)%3 for a in row]
    assert set(pivots)==set(range(70))
    co=[0]*70
    for j in reversed(range(70)):
        row=pivots[j];co[j]=(row[-1]-sum(a*b for a,b in zip(row[:70],co)))%3
    assert all(co)
    assert all(sum(c*prod(A[B[a]][j]for a,j in zip(term,matching)) for c,term in zip(co,terms))%3==1 for matching in product(range(6),repeat=4))
    print('70-term full supports after independent coordinate normalization:',len(canon))
    print('One orbit after exchanging boards; full column rank 70; 1296 matching equations checked.')
    for t,c in zip(terms,co):print('term',*(B[i]for i in t),c)
