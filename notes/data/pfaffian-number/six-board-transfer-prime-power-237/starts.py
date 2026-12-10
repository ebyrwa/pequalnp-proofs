"""Check the independent dyadic seed formulas and project singleton labels at a marked board."""
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np
from frame import ROOT
LABELS=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2],dtype=np.int16)
SINGLE=np.flatnonzero(LABELS.sum(1)!=0)
def read():
    exact={}
    for path in sorted((ROOT/"starts").glob("*.txt")):
        a=np.loadtxt(path,dtype=np.int64,ndmin=2);n=a.shape[1]-1
        sites=a[:,:n];cs=a[:,n];den=cs.sum()
        assert den>0 and not int(den)&(int(den)-1)
        assert len({tuple(w) for w in sites})==len(sites) and np.all(cs)
        signs=LABELS[sites]
        # Each term's sign is (-1) to the parity of one choice in each axis.
        bits=[[sum(1<<k for k,z in enumerate(signs[:,axis,j]) if z<0) for j in range(6)]for axis in range(n)]
        buckets={int(c):sum(1<<i for i in np.flatnonzero(cs==c).tolist()) for c in set(cs)}
        masks=[0]
        for vals in bits:masks=[m^v for m in masks for v in vals]
        assert all(sum(c*(m&b).bit_count() for c,b in buckets.items())==0 for m in masks)
        valuations=[]
        for c in cs:
            e=0
            while c%3==0:c//=3;e+=1
            valuations.append(e)
        exact[n]=(sites,np.array(valuations))
    return exact
def seed_bounds(exact,n,t):
    sites,es=exact[n];active=sites[es<t]
    loads=[]
    for col in active.T:
        h=np.bincount(col,minlength=16)[SINGLE]
        loads.append(len(col)+int(h.sum())-2*int(h.max()))
    return len(active),min(loads)
