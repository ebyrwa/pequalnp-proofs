"""Verify the 39-term singleton theorem and exclude a 102-term four-board unit formula."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations, product, combinations_with_replacement
from pathlib import Path
import json
import os
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
LABELS=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
SINGLE={i for i,v in enumerate(LABELS) if sum(v)}
ACTIONS={tuple(LABELS.index(tuple(col[i]*col[p[0]] for i in p)) for col in LABELS)
         for p in permutations(range(6))}


def rebuild(work,case):
    name,args=case
    exe=work/name
    subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3',str(HERE/(name+'.cpp')),'-o',str(exe)],check=True)
    return subprocess.run([str(exe),*args],cwd=work,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                          check=True,text=True).stdout


def verify():
    with tempfile.TemporaryDirectory(prefix='replay-',dir=HERE) as tmp:
        work=Path(tmp)
        with ThreadPoolExecutor(max_workers=2) as pool:
            logs=list(pool.map(lambda job:rebuild(work,job),[('margin',['39','21']),('colors',['14'])]))
        rows={tuple(map(int,l.split())) for l in (work/'color14.txt').read_text().splitlines()}
        both={v for v in rows if (v[1],v[0],v[2]) in rows}
        assert len(both)==66 and min(v[0] for v in both)==6 and min(v[2] for v in both)==1
        print('Every length-14 two-board unit formula contains a double singleton.')
        bounds={}
        for line in logs[0].splitlines():
            if line.startswith('done '):
                _,s,_,_,b=line.split()
                bounds[int(s)]=int(b)
        holds=lambda x,y,z:bounds[x]<=y and bounds[y]<=x and bounds[z]<=x
        short=[t for t in combinations_with_replacement(range(10,22),3) if sum(t)<=41 and holds(*t)]
        assert short==[(12,12,12),(13,13,13),(13,13,14),(13,14,14)]
        cand=set()
        for l in (work/'candidates39.txt').read_text().splitlines():
            s,b,*x=map(int,l.split())
            if (s,b) in [(12,12),(13,13),(14,13)]:
                cand.add(min(tuple(x[i] for i in p) for p in ACTIONS))
        assert len(cand)==6
        masks=[int(m) for t,m in (l.split() for l in (work/'cuts.txt').read_text().splitlines()) if t=='0']
        assert len(masks)==96
        allref=json.loads((HERE/'refutations.json').read_text())
        assert {tuple(x) for x,*_ in allref}==cand
        exceptional=None
        for x,s,shared,weights,demand,available in allref:
            rank=[0]*16
            target=0
            for i,w in weights:
                assert w>0
                if i==len(masks):
                    mask=sum(1<<j for j in SINGLE)
                    cost=shared
                else:
                    mask=masks[i]
                    n=sum(x[j] for j in range(16) if mask&(1<<j))
                    assert n>=13
                    cost=9 if n==13 else 6 if n==14 else 4
                for j in range(16):
                    if mask&(1<<j): rank[j]+=w
                target+=w*cost
            cap=sorted((v for v,m in zip(rank,x) for _ in range(m)),reverse=True)
            assert target==demand and sum(cap[:s])==available and demand>available
            source=sum(x[j] for j in SINGLE)
            assert (source,s) in [(12,12),(13,13),(14,13)]
            if shared:
                assert shared==1 and source==s==12 and exceptional is None
                assert any(sum(x[j] for j in range(16) if m>>j&1)==14 for m in masks)
                exceptional=tuple(x)
            print('Source / opposite / shared:',source,s,shared,'required / available:',demand,available)
        assert exceptional is not None
        print('39-term triples with a singleton sum at most 41 are excluded.')
        assert 2*51>=102 and 2*42>=102-21 and 2*30>=102-42
        assert 15*102-21*(6*102-15*38)==648
        assert 4*648>15*(4*42)
        print('PASS: three boards at 39 terms require 42 singleton occurrences; four boards require at least 103 terms modulo nine.')


if __name__=='__main__':
    verify()
