"""Verify the rigid 46-site fibers and the closures used in the three-site proof."""
from itertools import combinations,product
from pathlib import Path
import numpy as np
import children
import edge_masks

ROOT=Path(__file__).resolve().parent
B=np.array(children.B,dtype=np.int16)
ALL=np.array(children.B+[v for t in product((1,-1),repeat=5)
                         if t.count(-1) in (1,5) for v in [(1,)+t]],dtype=np.int16)
assert len(ALL)==16
CUT=np.array([[(-1 if i in p else 1) for i in range(6)] for p in combinations(range(6),2)],np.int16)

def reduced(values):
    a=values.copy()%3
    n=0; piv=[]
    for j in range(a.shape[1]):
        k=np.flatnonzero(a[n:,j])
        if not len(k): continue
        h=n+int(k[0]);a[[n,h]]=a[[h,n]]
        a[n]=a[n]*a[n,j]%3
        c=a[:,j].copy();c[n]=0
        a=(a-c[:,None]*a[n])%3
        piv.append(j);n+=1
        if n==len(a): break
    return a,piv

def evaluations(words,positions):
    d=words.shape[1]
    points=np.array(np.unravel_index(positions,(6,)*d)).T
    a=np.ones((len(words),len(points)),np.int16)
    for j in range(d):a*=ALL[words[:,j,None],points[None,:,j]]
    return a

def signed_frame(key):
    w=children.read(f"six460-triangle-{key}.txt")
    src=np.array(list(w),np.int16);sign=np.array(list(w.values()),np.int16)
    rel,_=reduced(np.column_stack((B,np.eye(10,dtype=np.int16))))
    rel=rel[~np.any(rel[:,:6],axis=1),6:]
    assert len(rel)==5 and np.all(rel@B%3==0)
    for omit in range(6):
        rng=np.random.default_rng(4600700+100*key+omit)
        words=np.delete(src,omit,axis=1);label=src[:,omit]
        assert np.all(np.bincount(label,minlength=10)==46)
        for ix in combinations(range(5),3):
            assert len({tuple(v) for v in words[:,ix].tolist()})==460
        pts=np.ravel_multi_index(np.array(list(product(range(5),repeat=5))).T,(6,)*5)
        x=evaluations(words,rng.choice(pts,650,replace=False))
        assert len(reduced(x)[1])==455
        assert np.all((rel[:,label]*sign[None,:])@evaluations(words,pts)%3==0)
    print(f"Witness {key}: all six frames have rank 455 and exactly the five lifted balanced-label relations.",flush=True)

def closure(words,seed):
    rng=np.random.default_rng(seed)
    positions=np.ravel_multi_index(np.array(list(product(range(5),repeat=4))).T,(6,)*4)
    _,p=reduced(evaluations(words,positions))
    positions=positions[p];a=evaluations(words,positions);rank=len(p)
    _,s=reduced(a.T);square=a[s]
    inv,cols=reduced(np.column_stack((square,np.eye(rank,dtype=np.int16))))
    assert cols==list(range(rank));inv=inv[:,rank:]
    whole=evaluations(words,np.arange(6**4))
    candidates=np.ones(16**4,bool)
    for _ in range(32):
        z=rng.integers(0,3,6**4,dtype=np.int16)
        value=whole@z%3
        d=inv@value[s]%3
        assert np.all((value-a@d)%3==0)
        z[positions]=(z[positions]-d)%3
        v=z.reshape((6,)*4)
        for j in range(4): v=np.tensordot(v,ALL.T,axes=([0],[0]))%3
        candidates&=v.ravel()==0
    old=np.ravel_multi_index(words.T,(16,)*4)
    return rank, bool(np.all(candidates[old])and candidates.sum()==len(set(map(int,old)))==184)

def run():
    hits=CUT@ALL.T%3!=0
    assert all(np.any(hits[:,i]&~hits[:,j]&~hits[:,k]) for i in range(16)
               for j,k in combinations(set(range(16))-{i},2))
    assert all(len(reduced(CUT[CUT@b%3==0])[1])==5 for b in B)
    for w in (1,45):
        edge_masks.check(ROOT/f"six460-triangle-{w}.txt")
        signed_frame(w)
    children.run()
    allwords=children.children()
    reps=["old12",(1,0,0,3),(1,0,3,4),(45,0,0,3),(45,0,3,4)]
    for k,label in enumerate(reps,1):
        t=np.array(list(allwords[label]),np.int16)
        for a in range(5):
            rank,closed=closure(np.delete(t,a,axis=1),740007+100*k+a)
            assert rank==179 and closed
        print(f"Five-board representative {label}: all five projected spans contain exactly their 184 original four-board signing sites.",flush=True)
    print("Every local signing can be detected separately from any two others. The ordinary cuts killing any balanced signing span its entire annihilator.",flush=True)

if __name__=="__main__":run()
