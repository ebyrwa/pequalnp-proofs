"""Classify the balanced 72-term four-board formulas with even one-axis marginals."""
from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
from tempfile import TemporaryDirectory
import argparse
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
NEAR = HERE.parent / "previous" / "near"
sys.dont_write_bytecode = True
sys.path.insert(0, str(NEAR))
from geometry import A, B, sets4, group, projection
from linear import column, add
import tight_slices as ts
from tight_slices import possible, slice_ok


def classes28(work):
    engine = work / "TernaryMargins"
    build(NEAR / "TernaryMargins.cpp", engine)
    output = subprocess.check_output([str(engine), "28"], text=True)
    lens = {int(line.split()[1]): list(map(int, line.split()[2:]))
            for line in output.splitlines() if line.startswith("shape ")}
    assert set(lens) == {4, 5}
    ts.graphs = {i: list(projection(x, x)) for i, x in lens.items()}
    ts.typ = {}
    for kind, x in lens.items():
        for g in sorted(group):
            w = [0]*10
            for j in range(10):
                w[g[j]] = x[B[j]]
            ts.typ[tuple(w)] = (kind, g)
    assert len(ts.typ) == 25
    assert {i: len(v) for i, v in ts.graphs.items()} == {4: 24, 5: 6}


def build(source, binary):
    subprocess.run([os.environ.get("CXX","c++"), "-O3", "-std=c++20", str(source),
                    "-o", str(binary)], check=True)


def mass(x, mask):
    return sum(q for j, q in enumerate(x) if mask >> j & 1)


def variants(m, rows=True, cols=True):
    return {tuple(tuple(m[i][j] for j in q) for i in p)
            for p in (Sg if rows else [range(10)]) for q in (Sg if cols else [range(10)])}


def setup(work):
    global T, Sg, ms, pair, ids, allpair
    classes28(work)
    D = sorted(sets4)
    assert len(D)==15 and all(m.bit_count()==4 for m in D)
    for i in range(10):
        assert sum(m>>i&1 for m in D)==6
        for j in range(i):assert sum((m>>i&1)*(m>>j&1) for m in D)==2
    shapes=set();admissible=0
    for lo in combinations(range(10),4):
        v=tuple(6 if j in lo else 8 for j in range(10))
        if min(mass(v,m) for m in D)>=28:
            admissible+=1
            shapes.add(min(tuple(v[i]for i in g)for g in group))
    assert admissible==15 and len(shapes)==1
    x=shapes.pop();T=sorted(m for m in D if mass(x,m)==28)
    Sg=sorted(g for g in group if all(x[g[i]]==x[i] for i in range(10)))
    assert len(T)==12 and len(Sg)==48
    assert all(any(m>>i&1 for m in T) for i in range(10))
    ins=work/'pair-input.txt'
    with ins.open('w') as f:
        for row in (D,x,x,*sorted(group)):print(*row,file=f)
        print(len(ts.typ),file=f)
        for w in sorted(ts.typ):print(*w,file=f)
        print(0,file=f)
    engine=work/'EvenPairs';build(HERE/'PairTables.cpp',engine)
    with ins.open() as f:out=subprocess.check_output([str(engine),'0','0'],stdin=f,text=True)
    (work/'pair-tables.log').write_text(out)
    ms=[tuple(tuple(v>>(3*(9-j))&7 for j in range(10))for v in map(int,l.split()[1:]))
        for l in out.splitlines()if l.startswith('table ')]
    assert len(ms)==8
    missed={i:[j for j in range(10) if j!=i and not any(m>>i&m>>j&1 for m in T)]for i in range(10)}
    assert max(map(len,missed.values()))==1
    pair={i:js[0]for i,js in missed.items()if js}
    caps=[sum(min(m[i][j],m[pair[i]][pair[j]]) for i in pair for j in pair)//2 for m in ms]
    doubles=[sum(r.count(2)for r in m)for m in ms]
    ids=[i for i,m in enumerate(ms)if max(map(max,m))<=2]
    while (keep:=[i for i in ids if any(caps[i]>=doubles[j] and caps[j]>=doubles[i] for j in ids)])!=ids:ids=keep
    assert ids==[0,1,2,6,7]
    allpair=sorted(set().union(*(variants(ms[i])for i in ids)))
    assert len(allpair)==870
    print('Balanced even axis:',x,'pair-table orbits:',len(ms),'retained:',ids,flush=True)


dig=lambda m:sum(1<<(10*i+j)for i,r in enumerate(m)for j,t in enumerate(r)if t)
def margin(m,q):return tuple(sum(m[i][j]for i in range(10)if q>>i&1)for j in range(10))
def tables(s):
    v=[[[0]*10 for i in range(10)]for ax in range(3)]
    for a,b,c in s:v[0][a][b]+=1;v[1][a][c]+=1;v[2][b][c]+=1
    return tuple(tuple(tuple(l)for l in m)for m in v)
def transverse(s):
    for a in (1,2):
        j,k=[q for q in range(3)if q!=a]
        for b in T:
            ds=[10*r[j]+r[k]for r in s if b>>r[a]&1]
            if len(set(ds))!=28 or not slice_ok([sum(1<<z for z in ds)]):return False
    return True
def solve(ab,ac,bc,ls):
    cells=[(i,j)for i,r in enumerate(bc)for j,n in enumerate(r)if n]
    domains=[]
    for b,c in cells:
        labs=[i for i in range(10)if ab[i][b]and ac[i][c]]
        opts=[(i,)for i in labs]if bc[b][c]==1 else[(i,j)for i,j in combinations(labs,2)if pair.get(i)==j]
        if not opts:return
        domains.append(opts)
    checks=sorted(ls,key=lambda row:len(row[1]))
    def search(n,opts):
        if n==len(checks):
            for z in product(*opts):
                s=tuple(sorted((a,b,c)for v,(b,c)in zip(z,cells)for a in v))
                if tables(s)==(ab,ac,bc)and transverse(s):yield s
            return
        cut,masks=checks[n]
        for mask in masks:
            new=[]
            for o,(b,c)in zip(opts,cells):
                target=mask>>(10*b+c)&1
                subset=[t for t in o if sum((cut>>i)&1 for i in t)==target]
                if not subset:break
                new.append(subset)
            else:yield from search(n+1,new)
    yield from search(0,domains)
def marginal(S,i,j):
    m=[[0]*10 for _ in range(10)]
    for r in S:m[r[i]][r[j]]+=1
    return tuple(map(tuple,m))
def strips(S):
    for a in range(4):
        remain=[b for b in range(4)if b!=a]
        for q in T:
            part=[r for r in S if q>>r[a]&1];assert len(part)==28
            for j,k in combinations(remain,2):
                ds=[10*r[j]+r[k]for r in part]
                if len(set(ds))!=28 or not slice_ok([sum(1<<z for z in ds)]):return False
    return True
def same(P,Q):
    out={(a,b):(c,d)for a,b,c,d in Q}
    for board in permutations(range(4)):
        p=[tuple(t[i]for i in board)for t in P]
        keys={(a,b)for a,b,c,d in p}
        if len(keys)<72:continue
        for g in Sg:
            for h in Sg:
                if any((g[a],h[b])not in out for a,b in keys):continue
                cmap={};dmap={}
                for a,b,c,e in p:
                    y,z=out[g[a],h[b]]
                    if c in cmap and cmap[c]!=y or e in dmap and dmap[e]!=z:break
                    cmap[c]=y;dmap[e]=z
                else:
                    if tuple(cmap[i]for i in range(10))in Sg and tuple(dmap[i]for i in range(10))in Sg:return True
    return False

def all_triples():
    acs=[];seen=set()
    for m in allpair:
        if m not in seen:
            acs.append(m);seen.update(variants(m,rows=False))
    assert len(acs)==25
    bs=[(m,dig(m))for m in allpair];result={}
    for i in ids:
        ab=ms[i];total=set()
        for ac in acs:
            pools=[(q,possible(margin(ab,q),margin(ac,q)))for q in T]
            if not all(z for _,z in pools):continue
            for bc,bm in bs:
                options=[]
                for q,pool in pools:
                    hits=[t for t in pool if t&bm==t]
                    if not hits:break
                    options.append((q,hits))
                else:total.update(solve(ab,ac,bc,options))
        result[i]=sorted(total)
    assert {i:len(v)for i,v in result.items()}=={0:4,1:0,2:0,6:0,7:2}
    # Every three-coordinate projection has two simple pairs. Type 0 is the
    # only simple pair orbit, so the first two boards may be chosen of type 0.
    for choices in result.values():
        for triple in choices:
            assert sorted(len({(t[i],t[j])for t in triple}) for i,j in combinations(range(3),2))==[48,72,72]
    assert [i for i in ids if max(map(max,ms[i]))==1]==[0]
    print('Triple representatives per fixed AB type:',{i:len(v)for i,v in result.items()},flush=True)
    return result[0]


def coefficients(s):
    width=6**4;mask=(1<<width)-1;piv={}
    def reduce(v):
        while (bits:=(v[0]|v[1])&mask):
            lead=bits&-bits
            if lead not in piv:break
            p=piv[lead];v=add(v,p[::-1] if v[0]&lead else p)
        return v
    for j,t in enumerate(s):
        p,n=column(t);v=reduce((p|(1<<(width+j)),n));nz=(v[0]|v[1])&mask
        assert nz, 'unexpected dependence'
        lead=nz&-nz;piv[lead]=v if v[0]&lead else v[::-1]
    v=reduce((mask,0))
    assert not (v[0]|v[1])&mask and len(piv)==72
    coeff=[1 if v[1]>>(width+j)&1 else -1 if v[0]>>(width+j)&1 else 0 for j in range(72)]
    assert all(coeff)
    # Check all 1,296 matching coordinates directly in the stated orientation.
    for pt in product(range(6),repeat=4):
        total=0
        for t,w in zip(s,coeff):
            for i,j in zip(t,pt):w*=A[B[i]][j]
            total+=w
        assert total%3==1
    return coeff


def run(work):
    work.mkdir(parents=True,exist_ok=True);setup(work)
    triple=all_triples();supports=[]
    for u,v in product(triple,repeat=2):
        d={(a,b):z for a,b,z in v}
        s=tuple(sorted((a,b,c,d[a,b])for a,b,c in u))
        if marginal(s,2,3) in allpair and strips(s):supports.append(s)
    assert len(supports)==len(set(supports))==8
    reference=[tuple(map(int,l.split()))for l in (HERE/'reference72.txt').read_text().splitlines()]
    rs=tuple(row[:4]for row in reference)
    assert rs in supports and all(same(s,rs) for s in supports)
    for s in supports:
        co=coefficients(s)
        if s==rs:assert co==[r[-1]for r in reference] and Counter(co)=={1:44,-1:28}
    with (work/'even-distance.in').open('w')as out:
        for g in permutations(range(6)):
            images=[];flips=[]
            for j in B:
                v=tuple(A[j][t]for t in g);flips.append(v[0])
                images.append(B.index(A.index(tuple(v[0]*q for q in v))))
            print(*images,*flips,file=out)
        for row in reference:print(*row,file=out)
    print('Eight rank-72 supports, one orbit. The reference has 44 positive and 28 negative coefficients.',flush=True)
    print('Verified 1,296 matching coordinates on each support; wrote even-distance.in.',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--work-dir',type=Path);args=parser.parse_args()
    if args.work_dir:run(args.work_dir.resolve())
    else:
        with TemporaryDirectory()as temp:run(Path(temp))
