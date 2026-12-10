"""Replay the singleton exclusion for a least-singleton five-board formula of length 183."""
from collections import Counter, deque
from functools import cache
from itertools import combinations, product
from pathlib import Path
import os
import subprocess
import tempfile
import numpy as np

ROOT=Path(__file__).resolve().parent
P=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2],dtype=int)
single=P.sum(1)!=0
F=(np.array([v for v in product(range(3),repeat=6) if sum(v)%3==1])@P.T%3).astype(np.int16)
B=(F!=0).astype(np.int16)
lookup={tuple(f):j for j,f in enumerate(F)}
third=np.array([[lookup[tuple((-f-g)%3)] for g in F] for f in F])
ordinary=(np.array([[-1 if j in p else 1 for j in range(6)] for p in combinations(range(6),2)])@P.T%3!=0).astype(int)

def mask(v):
    return sum(int(a)<<i for i,a in enumerate(v))

def local_cost(dictionary):
    zero=(0,)*6
    queue=deque([zero]);cost={zero:0}
    steps=[tuple(s*v%3) for v in dictionary for s in (1,2)]
    while queue:
        v=queue.popleft()
        for w in steps:
            z=tuple((a+b)%3 for a,b in zip(v,w))
            if z not in cost:cost[z]=cost[v]+1;queue.append(z)
    return cost

def local_geometry():
    a=local_cost(P);b=local_cost(P[~single])
    assert len(a)==729 and len(b)==243
    assert all(a[v]==n for v,n in b.items()) and all(sum(v)%3==0 for v in b)
    for p,q in product(P[single],repeat=2):
        for s,t in product((1,2),repeat=2):
            x=(s*p+t*q)%3
            if x.sum()%3==0:assert not any(np.all((h*v-x)%3==0) for v in P[~single] for h in (1,2))

def rank(m):
    mat=np.array(m,dtype=np.int16,copy=True)%3
    k=0
    for j in range(mat.shape[1]):
        on=np.flatnonzero(mat[k:,j])
        if not len(on):continue
        h=k+on[0];mat[[k,h]]=mat[[h,k]]
        mat[k]=mat[k]*mat[k,j]%3
        v=mat[:,j].copy();v[k]=0
        mat=(mat-v[:,None]*mat[k])%3;k+=1
        if k==len(mat):break
    return k

@cache
def distance(active,eq):
    if not active:return 0
    mat=F[list(eq)][:,list(active)]
    if rank(mat)==len(active):return 0
    if np.any(~np.any(mat,axis=0)):return 1
    # Rank deficiency on at most three selected columns is equivalent to a word of weight at most three.
    for n in (2,3):
        for q in combinations(range(len(active)),n):
            if rank(mat[:,q])<n:return n
    return 4  # A lower bound suffices.

def small_child(rows):
    hist=Counter()
    for x in rows:
        eligible=np.flatnonzero((x>0)&~np.any(B[B@x<=29],axis=0))
        if len(eligible):
            assert len(eligible)==1
            h=eligible[0]
            hist[(int(x[single].sum()),bool(single[h]),int(x[h]))]+=1
        else:hist[None]+=1
    assert hist=={None:66,(3,True,3):1,(2,True,2):1,(1,False,9):1,
                  (0,False,10):1,(0,False,9):1,(3,True,2):1}

def analyze(x):
    sizes=B@x
    short=np.flatnonzero(sizes<=72).tolist();indices=set(short);even=set()
    for i,j in combinations(short,2):
        k=int(third[i,j])
        if k<=j or k not in indices:continue
        if not any(((a*b!=0)&(a!=b))@x>8 for a,b in combinations(F[[i,j,k]],2)):continue
        if min(sizes[[i,j,k]])<72:return None
        even.update((i,j,k))
    near=np.flatnonzero(sizes<=71)
    if any(((F[i]*F[j]!=0)&(F[i]!=F[j]))@x>=35 for i in near for j in np.flatnonzero(sizes==72)):return None
    if any((B[i]*B[j])@x>=35 for j in even for i in near):return None
    if not x[single].sum() and sorted(x[~single])==[18]*9+[21]:
        assert len({tuple(F[j,~single]) for j in even})==9
        return None
    split={i for i in np.flatnonzero(sizes==73) if any((B[i]*B[j])@x>=36 for j in even)}
    forbidden=list(set(near)|even|split)
    active=tuple(np.flatnonzero((x>0)&~np.any(B[forbidden],axis=0)))
    eq=tuple(np.flatnonzero((sizes==72)|(sizes==73)))
    return active,distance(active,eq),even,split

def prepare(work):
    cxx=os.environ.get('CXX','g++')
    for name in ('Margins','screen'):
        subprocess.run([cxx,'-O3','-std=c++20',str(ROOT/(name+'.cpp')),'-o',str(work/name)],check=True)
    hist=[tuple(map(int,l.split()[1:4:2])) for l in (ROOT/'signed-overlap.txt').read_text().splitlines() if l.startswith('overlap ')]
    with (work/'geometry.in').open('w') as f:
        print(len(F),file=f)
        for v in F:print(mask(v==1),mask(v==2),file=f)
        print(mask(single),len(hist),file=f)
        for row in hist:print(*row,file=f)
    for total,lower,name in ((73,28,'child.txt'),(183,70,'raw.txt')):
        with (work/name).open('wb') as out:
            subprocess.run([work/'Margins',str(total),str(lower)],stdout=out,check=True)
    small_child(np.loadtxt(work/'child.txt',dtype=int))
    subprocess.run([work/'screen'],cwd=work,check=True)
    return np.loadtxt(work/'screened.txt',dtype=int)

def run(xs):
    assert len(xs)==11874 and max(xs[:,single].sum(1))==43
    counts=Counter();special=[]
    for x in xs:
        ans=analyze(x)
        if ans is None:continue
        active,d,even,split=ans
        s=int(x[single].sum());counts[bool(s),d]+=1
        if d==1:
            assert len(active)==1
            special.append((x,int(active[0]),s))
            if not s:
                assert sorted(x[~single])==[18]*8+[19,20] and x[active[0]]==20
                assert len({tuple(F[j,~single]) for j in even})==5
                assert len({tuple(F[j,~single]) for j in split})==4
                assert sorted((ordinary@x)[ordinary[:,active[0]]==0])==[72]*5+[73]*4
    assert counts=={(True,0):9119,(True,4):320,(False,0):7,(True,1):6,(False,4):2,(False,1):1}
    assert sorted(s for _,_,s in special)==[0,18,18,19,22,23,23]
    pairmax=0
    for x,h,_ in special:
        n=ordinary@x
        for y,k,_ in special:
            if single[h] or single[k]:
                cap=min(x[h] if single[h] else 183,y[k] if single[k] else 183)
            else:
                outside=sum(max(0,(6*28-2*int(z)+3)//4) for a,z in zip(ordinary,n) if not a[h])
                cap=y[k]-(outside+3)//4
            pairmax=max(pairmax,cap)
    assert pairmax<18
    print('Profiles by (mixed, zero code / distance one / distance at least four):',dict(counts))
    print('Singleton totals on the seven localized axes:',sorted(s for _,_,s in special))
    print('Universal capacity for their distinguished pair cells:',int(pairmax))
    print('On two remaining pure axes, the heavy-heavy cell is at most',20-(5*6+4*7+3)//4)
    print('No 183-term five-board formula can have a singleton in a least-singleton representative.')

if __name__=='__main__':
    local_geometry()
    with tempfile.TemporaryDirectory() as wd:run(prepare(Path(wd)))
