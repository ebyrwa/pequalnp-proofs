"""Check the capacity of the three-heavy-label intersection on balanced boards."""
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import platform
import subprocess
import numpy as np
from base import A,F,single,wpath

C=np.flatnonzero(~single)
Q=np.array([[1 if i in e else -1 for i in range(6)]for e in combinations(range(6),2)])
BLOCKS=(Q@A[C].T%3!=0).astype(int)


def parent_labels():
    norm={tuple(v):i for i,v in enumerate(A[C])}
    perms=[]
    for p in permutations(range(6)):
        perms.append([norm[tuple(v[list(p)]*v[p[0]])]for v in A[C]])
    return np.array(perms)


def verify(work):
    root=Path(__file__).resolve().parent
    G=parent_labels()
    degrees=(np.array([18]*9+[20]),np.array([18]*8+[19,19]))
    masks=[sum(int(b)<<i for i,b in enumerate(row))for row in BLOCKS]
    if platform.system()=="Windows":
        exe=wpath(work/"Rows")
        subprocess.run(["wsl","g++","-O3","-std=c++20",wpath(root/"Rows.cpp"),"-o",exe],check=True)
        run=["wsl",exe]
    else:
        exe=str(work/"Rows");subprocess.run(["g++","-O3","-std=c++20",str(root/"Rows.cpp"),"-o",exe],check=True);run=[exe]
    @cache
    def rows(t,total):
        inp=' '.join(map(str,masks+degrees[t].tolist()+[int(total)]))+'\n'
        data=subprocess.check_output(run,input=inp.encode())
        return np.fromstring(data.decode(),sep=' ',dtype=np.int16).reshape(-1,10)
    @cache
    def margins(n):
        raw=np.loadtxt(work/f"four-{n}.txt",dtype=int,ndmin=2)
        raw=raw[np.all(raw[:,single]==0,axis=1)][:,C]
        return np.unique(np.concatenate([v[G] for v in raw]),axis=0)
    def pack(x):
        return int.from_bytes(np.packbits(x,bitorder="little").tobytes(),"little")
    def exclusion(a,b,i,j):
        x,y=degrees[a],degrees[b]
        data=[rows(b,int(t))for t in x]+[rows(a,int(t))for t in y]
        data+= [margins(n)for n in BLOCKS@y]+[margins(n)for n in BLOCKS@x]
        @cache
        def labels(obj,attr):
            arr=data[obj]
            v=arr[:,attr]if attr<10 else arr@BLOCKS[attr-10]
            return tuple(pack(v==z)for z in range(12))
        neighbors=[[]for v in data]
        def link(p,pi,q,qi):
            f,g=labels(p,pi),labels(q,qi)
            neighbors[p].append((q,f,g));neighbors[q].append((p,g,f))
        for u in range(10):
            for v in range(10):link(u,v,10+v,u)
            for k in range(15):
                link(u,10+k,20+k,u);link(10+u,10+k,35+k,u)
        domains=[(1<<len(rows))-1 for rows in data]
        domains[i]&=pack(data[i][:,j]>=5)
        nodes=0
        def complete(d,unsettled):
            nonlocal nodes
            nodes+=1
            while unsettled:
                p=unsettled.pop()
                if not d[p]:return False
                for q,src,dst in neighbors[p]:
                    opts=0
                    for f,g in zip(src,dst):
                        if f&d[p]:opts|=g
                    remainder=d[q]&opts
                    if not remainder:return False
                    if remainder!=d[q]:d[q]=remainder;unsettled.add(q)
            amb=[i for i in range(20)if d[i].bit_count()>1]
            if not amb:return True
            q=min(amb,key=lambda i:d[i].bit_count());v=d[q]
            while v:
                z=v&-v;v-=z;dc=d.copy();dc[q]=z
                if complete(dc,{q}):return True
            return False
        assert not complete(domains,set(range(50)))
        return nodes
    assert np.max(rows(0,20)[:,-1])==5
    for x in degrees:
        heavy=set(np.flatnonzero(x>18))
        stabil=[g for g in G if np.array_equal(x[g],x)]
        assert {g[min(heavy)] for g in stabil}==heavy
        for i in np.flatnonzero(x==18):
            assert np.any((BLOCKS@x==72)&(BLOCKS[:,i]!=0))
    print("Heavy pair at least five, complete-search nodes. One- and two-marked boards:",exclusion(0,1,9,8),
          "Two two-marked boards:",exclusion(1,1,8,8))
    print("Only three one-marked boards can have a fivefold triple, at their unique heavy labels. Its multiplicity is at most five.")
