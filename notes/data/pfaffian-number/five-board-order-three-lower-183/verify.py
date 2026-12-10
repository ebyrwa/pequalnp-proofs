"""Check the five-board lower bound for a nonzero target of additive order three."""
import argparse
import os
import shutil
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import subprocess
import tempfile
import zipfile
import numpy as np
from sympy import Matrix

import short_layers as short

ROOT=Path(__file__).resolve().parent
P,F,H=short.P,short.F,short.H
SINGLE=P.sum(1)!=0
BAL=np.flatnonzero(~SINGLE)
PAIRS=list(combinations(range(6),2))
ordinary=np.array([[1 if i in pair else -1 for i in range(6)] for pair in PAIRS])
Z=ordinary@P[BAL].T//4


def geometry_file(path):
    def mask(v):
        return sum(int(t)<<j for j,t in enumerate(v))
    data=[tuple(map(int,line.split()[1:4:2]))
          for line in (ROOT/'signed-overlap.txt').read_text().splitlines()
          if line.startswith('overlap ')]
    with path.open('w') as out:
        print(len(F),file=out)
        for f in F:
            print(mask(f==1),mask(f==2),file=out)
        print(mask(SINGLE),len(data),file=out)
        for a,b in data:
            print(a,b,file=out)


def rebuild(saved):
    with tempfile.TemporaryDirectory(dir=ROOT) as work:
        path=Path(work)
        wsl=os.name=='nt' and shutil.which('g++') is None
        prefix=['wsl'] if wsl else []
        def native(p):
            return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:] if wsl else str(p)
        def compile(src):
            dest=path/(src.stem+('.exe' if os.name=='nt' and not wsl else ''))
            subprocess.run(prefix+['g++','-std=c++20','-O3',native(src),'-o',native(dest)],check=True)
            return dest
        enum=compile(ROOT/'Margins.cpp')
        screen=compile(ROOT/'Screen.cpp')
        geometry_file(path/'geometry.in')
        for n,child in [(11,4),(29,10),(72,28),(73,28),(182,70)]:
            f=path/f'margins{n}.txt'
            with f.open('w') as out:
                subprocess.run(prefix+[native(enum),str(n),str(child)],stdout=out,check=True,cwd=path)
            if n<182:
                assert np.array_equal(np.loadtxt(f,dtype=int),np.loadtxt(ROOT/f.name,dtype=int))
        subprocess.run(prefix+[native(screen),'margins182.txt','passed.txt'],check=True,cwd=path)
        assert np.array_equal(np.loadtxt(path/'passed.txt',dtype=int),saved)


def axis(x):
    sizes=H@x
    units=(x>0)&~np.any(F[sizes==70],axis=0)
    singles=(x>0)&~np.any(F[sizes<=71],axis=0)
    if not np.any(x[SINGLE]):
        lens=(Z!=0)@x[BAL]
        for triple in combinations(range(15),3):
            if any(lens[i]>72 for i in triple) or np.any(Z[list(triple)].sum(0)):
                continue
            if any(x[BAL]@(Z[i]*Z[j]==-1)<=8 for i,j in combinations(triple,2)):
                continue
            if any(lens[i]!=72 for i in triple):
                return None
            selected=BAL[np.any(Z[list(triple)],axis=0)]
            units[selected]=False
            singles[selected]=False
    cols=np.flatnonzero(units)
    code=short.kernel(F[(sizes==71)|(sizes==72)][:,cols])
    rank=short.rank(code@P[cols])
    if not rank:
        return None
    eligible=tuple(map(int,np.flatnonzero(singles)))
    idx=np.array(eligible,dtype=int)
    scalar=short.kernel(F[(sizes==72)|(sizes==73)][:,idx])
    words=np.array(list(product(range(3),repeat=len(scalar))),dtype=int)@scalar%3
    wt=np.count_nonzero(words,axis=1)
    distance=int(min(wt[1:],default=1000))
    null=bool(np.any((wt!=0)&~np.any(words@P[idx]%3,axis=1)))
    return int(x[SINGLE].sum()),len(code)>rank,eligible,distance,null


def permits_singletons(x,eligible,total):
    if not total:
        return True
    if sum(x[i] for i in eligible)<total:
        return False
    sizes=H@x
    ids=sizes<=72
    selected=H[ids][:,list(eligible)]
    caps=np.where(sizes[ids]<=71,0,3)
    def assign(i,remaining,usage):
        if not remaining:
            return not np.any(usage==1)
        if sum(x[j] for j in eligible[i:])<remaining:
            return False
        for t in range(min(remaining,x[eligible[i]])+1):
            new=usage+t*selected[:,i]
            if np.any(new>caps):
                break
            if assign(i+1,remaining-t,new):
                return True
        return False
    return assign(0,total,np.zeros(len(caps),dtype=int))


def final_rows(xs):
    nodes={i:a for i,x in enumerate(xs) if (a:=axis(x)) is not None}
    @cache
    def pair(i,j):
        a,b=nodes[i],nodes[j]
        return permits_singletons(xs[i],a[2],b[0]) and permits_singletons(xs[j],b[2],a[0])
    kept=[]
    def visit(t):
        if len(t)<5:
            for i in nodes:
                if (not t or i>=t[-1]) and all(pair(i,j) for j in t):
                    visit(t+(i,))
            return
        if sum(nodes[i][1] for i in t)<2:
            return
        for a,i in enumerate(t):
            if not nodes[i][0]:
                continue
            other=[nodes[j]for j in t[:a]+t[a+1:]]
            if not any(z[4] for z in other) or __import__('math').prod(z[3] for z in other)>nodes[i][0]:
                return
        kept.append(t)
    visit(())
    unif=[i for i in nodes if not nodes[i][0] and sorted(xs[i,BAL])==[18]*9+[20]]
    assert len(kept)==17 and len(unif)==1
    assert all(sum(i==unif[0] for i in row)==3 and sum(nodes[i][0]>0 for i in row)==2 for row in kept)
    print(f'{len(xs)} signed margin orbits, {len(nodes)} surviving leading-coefficient orbits, {len(kept)} five-axis multisets.')
    print('Every multiset has three (18 x 9, 20) boards and two boards with singleton signings.')


def heavy_pair():
    # Six terms at the heavy pair require eight blocks of mass 6 and one of mass 8.
    # Solve all nine integer systems exactly, then use the remaining six blocks.
    z=(Z!=0).astype(int)
    for a in range(10):
        rest=[j for j in range(10) if j!=a]
        miss=z[z[:,a]==0][:,rest]
        hit=z[z[:,a]!=0][:,rest]
        assert miss.shape==(9,9) and np.all(miss.sum(0)==4)
        inv=Matrix(miss.tolist()).inv()
        for i in range(9):
            w=inv*Matrix([6+2*int(j==i) for j in range(9)])
            assert max(Matrix(hit.tolist())*w)>=6
    for n in (72,73):
        for x in np.loadtxt(ROOT/f'margins{n}.txt',dtype=int):
            invisible=(x>0)&~np.any(F[H@x<=29],axis=0)
            assert invisible.sum()<=1
    # A fixed five-column balanced basis spans the sum-zero signed module modulo 3^t.
    assert short.rank(P[BAL])==5 and short.rank(P[SINGLE])==6
    print('Every heavy pair holds at most five terms. The six singleton signing vectors are independent modulo three.')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--rebuild',action='store_true',help='regenerate and verify all margin tables with g++')
    args=p.parse_args()
    short.main()
    with zipfile.ZipFile(ROOT/'qualified.zip') as z:
        with z.open('qualified182.txt') as f:
            xs=np.loadtxt(f,dtype=int)
    assert xs.shape==(1627,16)
    if args.rebuild:
        rebuild(xs)
    final_rows(xs)
    heavy_pair()


if __name__=='__main__':
    main()

