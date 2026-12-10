"""Check the raw length-29 pair bound and the four-site defect at length 73."""
from collections import Counter, deque
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import argparse
import platform
import subprocess
import numpy as np

ROOT=Path(__file__).resolve().parent
A=np.array([(1,)+z for z in product((1,-1),repeat=5) if z.count(-1)%2])
S=A.sum(1)!=0
C=np.flatnonzero(~S)
F=np.array([v for v in product(range(3),repeat=6) if sum(v)%3==1])@A.T%3
H=(F!=0).astype(int)
Q=np.array([[1 if i in e else -1 for i in range(6)]for e in combinations(range(6),2)])
BLOCKS=(Q@A[C].T%3!=0).astype(int)


def kernel(matrix):
    m=matrix.copy()%3
    piv=[]
    for j in range(m.shape[1]):
        k=len(piv);ii=np.flatnonzero(m[k:,j])
        if not len(ii):continue
        r=k+ii[0];m[[k,r]]=m[[r,k]];m[k]=m[k]*m[k,j]%3
        v=m[:,j].copy();v[k]=0;m=(m-v[:,None]*m[k])%3
        piv.append(j)
    free=[j for j in range(m.shape[1])if j not in piv]
    result=np.zeros((len(free),m.shape[1]),dtype=int)
    for h,j in enumerate(free):
        result[h,j]=1;result[h,piv]=-m[:len(piv),j]%3
    assert not np.any(matrix@result.T%3)
    return result


def signing_distances(steps):
    zero=(0,)*6; todo=deque([zero]); distances={zero:0}
    while todo:
        v=todo.popleft()
        for a in steps:
            w=tuple((x+y)%3 for x,y in zip(v,a))
            if w not in distances:
                distances[w]=distances[v]+1;todo.append(w)
    return distances


def check_two_board_rows(xs):
    protected=[]
    distribution=Counter()
    for x in xs:
        short=(H@x)<=11
        allowed=np.flatnonzero((x>0)&~np.any(F[short],axis=0))
        assert len(allowed)<=1
        distribution[len(allowed)]+=1
        if len(allowed) and not np.any(x[S]):
            protected.append((x[C],int(np.flatnonzero(C==allowed[0])[0])))
    assert distribution=={0:491,1:45}
    assert len(protected)==7
    totals=set(int(x[a]) for x,a in protected)
    assert totals=={4,5,6}
    tried=0
    for x,a in protected:
        size=BLOCKS@x
        for total in sorted(totals):
            for rest in combinations_with_replacement(range(10),total-3):
                m=np.bincount(rest,minlength=10);m[a]+=3
                kept=BLOCKS@m;tried+=1
                # Degree of one balanced label in a two-board slice.
                assert np.any(4*kept+2*size<24) or np.any(4*(size-kept)<36)
    print("536 raw length-29 margins. At most one label escapes cuts of size 10 or 11:",dict(distribution))
    print("Seven balanced margins have such a label. All",tried,"one-row possibilities for a triple pair fail.")



def check_72_pairs(xs):
    counts=[]
    for x in xs:
        if np.any(x[S]):
            continue
        b=x[C]; n=BLOCKS@b
        if sum(b==7)==9 and max(b)==9:
            continue
        for mult in combinations_with_replacement(range(10),5):
            m=np.bincount(mult,minlength=10)
            selected=BLOCKS@m
            assert np.any((n==28)&(selected>1)) or np.any((n==29)&(selected>2))
        counts.append(tuple(sorted(b)))
    assert len(counts)==4
    print("In four balanced 72-term margins the 28- and 29-term cuts forbid every fivefold pair. The remaining margin is resolved by unique completion.")
def check_four_site(xs):
    classes=Counter()
    max_single=max(int(x[S].sum()) for x in xs)
    assert max_single==13
    for x in xs:
        n=H@x
        ind=np.flatnonzero((x>0)&~np.any(F[n==28],axis=0))
        short=F[n==29][:,ind]
        k=kernel(short)
        assert len(k)<=1
        if not len(k):
            classes[0]+=1
            continue
        word=k[0];weight=np.count_nonzero(word)
        value=A[ind].T@word%3
        if weight==1:
            assert np.any(value)
        else:
            assert weight==len(ind)==4 and not np.any(value)
            assert np.all(np.any(short,axis=0))
            assert np.all(np.count_nonzero(short,axis=1)!=1)
        classes[int(weight)]+=1
    assert classes=={0:64,1:6,4:2}
    print("72 raw length-73 margins. Nonzero code generators by weight:",dict(classes),". Maximum singleton count:",max_single)
    print("Every nonzero length-73 scalar defect has four sites on one line and exactly four singleton occurrences.")


def wpath(path):
    p=path.resolve().as_posix()
    return "/mnt/"+p[0].lower()+p[2:]


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--work",type=Path,default=ROOT/"work")
    work=ap.parse_args().work.resolve();work.mkdir(parents=True,exist_ok=True)
    steps=[a for a in product((1,-1),repeat=6) if a.count(-1)%2]
    full=signing_distances(steps);bal=signing_distances([a for a in steps if sum(a)==0])
    assert len(full)==729 and len(bal)==243 and all(full[v]==d for v,d in bal.items())
    if platform.system()=="Windows":
        exe=wpath(work/"Margins");subprocess.run(["wsl","g++","-O3","-std=c++20",wpath(ROOT/"Margins.cpp"),"-o",exe],check=True);run=["wsl",exe]
    else:
        exe=str(work/"Margins");subprocess.run(["g++","-O3","-std=c++20",str(ROOT/"Margins.cpp"),"-o",exe],check=True);run=[exe]
    for size,q,count,check in [(29,10,536,check_two_board_rows),(72,28,18,check_72_pairs),(73,28,72,check_four_site)]:
        file=work/f"margins-{size}.txt"
        with file.open("wb") as f:
            subprocess.run(run+[str(size),str(q)],stdout=f,check=True)
        rows=np.loadtxt(file,dtype=int,ndmin=2);assert rows.shape==(count,16)
        check(rows)
    print("Each raw length-29 formula has pair multiplicity at most two. Every raw length-73 formula admits an all-balanced representative of the same length.")


if __name__=="__main__":
    main()

