"""Reconstruct the dyadic correction and all four starting formulas with exact arithmetic."""
from frame import B,U,ROOT,F,balanced_defect,coordinates,distribution,inverse,source,transform
from collections import Counter
from functools import reduce
from itertools import product
import json
import numpy as np

def correction():
    data=json.loads((ROOT/"digit.json").read_text())
    raw=source(ROOT/data["witness"],data["axis"])
    frames=tuple(map(tuple,data["frames"]));out_z=data["output_z"]
    base,d=balanced_defect(raw,data["input_z"],out_z)
    a,den=coordinates(base,d,frames,out_z)
    words=np.zeros((10,)*5,dtype=np.int64)
    for *site,c in data["digit"]:
        assert not words[tuple(site)] and abs(c)==1
        words[tuple(site)]=c
    b=words;scale=1
    for axis,(ids,z) in enumerate(zip(frames,out_z)):
        inv,sd=inverse(ids,z)
        b=transform(b,inv[:5]@B.T,axis);scale*=sd
    # Using arbitrary precision here also checks the fixed-width construction arithmetic.
    residual=a.astype(object)*scale-3*den*b.astype(object)
    assert np.all(residual%9==0)
    D=distribution(residual)
    assert not D or min(D)>=2
    D[1]=int(np.count_nonzero(words))
    return dict(sorted(D.items()))
def seeds():
    labels=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2],dtype=np.int64)
    Z=(1,1,1,1,1,-1)
    out={};bal={}
    for record in json.loads((ROOT/"seeds.json").read_text()):
        n=record["boards"];den=record["den"];assert den>0 and not den&(den-1)
        h=Counter();m=Counter();tensor=np.zeros(6**n,dtype=np.int64)
        for *sites,c in record["terms"]:
            assert tuple(labels[sites[-1]])==Z or sum(labels[sites[-1]])==0
            tensor+=c*reduce(np.kron,(labels[k] for k in sites))
            e=0;v=c;assert c
            while v%3==0:v//=3;e+=1
            h[e]+=1
            if sum(labels[sites[-1]])==0:m[e]+=1
        assert np.all(tensor==den)
        out[n]=dict(sorted(h.items()));bal[n]=dict(sorted(m.items()))
    return out,bal
if __name__=="__main__":
    print("Balanced carry:",correction())
    print("Starting counts by valuation:",seeds())
