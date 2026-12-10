"""Check arbitrary singleton extensions of the thirty known four-output marked maps."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse,json,lzma
import numpy as np
import children
import hull
from ranks import bb,cut,pairs,tensor,delta,rankall
HERE=Path(__file__).resolve().parent

def modrank(m):
    a=m.copy()%3;i=0
    for j in range(a.shape[1]):
        t=np.flatnonzero(a[i:,j])
        if len(t):
            h=i+int(t[0]);a[[i,h]]=a[[h,i]]
            a[i]=a[i]*a[i,j]%3
            q=a[:,j].copy();q[i]=0;a=(a-q[:,None]*a[i])%3
            i+=1
            if i==len(a):break
    return i

def geometry(exe):
    cuts,supp=hull.cuts_and_supports()
    rays=hull.read_rays(lzma.decompress((HERE/'rays.ext.xz').read_bytes()))
    if exe:hull.normaliz_replay(exe,cuts,rays)
    finite={r for r in rays if r[-1]}
    other=rays-finite
    assert other=={tuple(int(i==j)for j in range(17))for i in range(16)}
    group=hull.group();checked=set();exceptions=set()
    records=json.loads((HERE/'packings.json').read_text())
    for xs,pack in records:
        x=tuple(map(F,xs));d=lcm(*(q.denominator for q in x));r=tuple(int(q*d)for q in x)
        orbit={tuple(r[j]for j in p)+(d,)for p in group}
        assert orbit<=finite and not checked.intersection(orbit)
        checked.update(orbit)
        if pack:
            w={m:F(v)for m,v in pack}
            assert len(w)==len(pack) and set(w)<=supp|{0} and min(w.values())>=0
            for i in range(16):
                assert sum(v for m,v in w.items()if ((m==0 and i<10)or (m>>i)&1))<=28*x[i]
            assert sum(v*(184 if m==0 else 70)for m,v in w.items())>=1288
        else:
            for p in group:exceptions.add(tuple(28*x[i]for i in p))
    assert len(records)==132 and checked==finite and len(finite)==35421
    assert sum(not record[1]for record in records)==2
    print(f"Checked 130 generic vertex orbits. Two exceptional orbits give {len(exceptions)} labeled vectors.",flush=True)
    return exceptions,sorted(supp)

def reduce_map(x,a):
    t,c=x;n=6**4
    groups=np.zeros((10,n),np.int16)
    for word,s in zip(t,c):
        z=np.array([s],np.int16)
        for i,label in enumerate(word):
            if i!=a:z=(z[:,None]*bb[label]).ravel()
        groups[word[a]]+=z
    chart=np.vstack((np.column_stack((bb,groups)),np.ones(6+n,np.int16)))
    assert modrank(bb)==modrank(chart)==5
    return np.bincount(t[:,a],minlength=10)

def test_map(x,a,exceptions,supports):
    y=reduce_map(x,a)
    z=tensor(x,a)
    basic=np.zeros(15,int)
    for g in combinations(range(4),2):
        p=g+tuple(i for i in range(4)if i not in g)
        m=np.transpose(z,(0,)+tuple(i+1 for i in p))[:,:5,:5,:5,:5].reshape(15,25,25)
        basic=np.maximum(basic,rankall(m))
    lower,_=delta(x,a);lower=np.maximum(lower,basic)
    pairindex={p:i for i,p in enumerate(pairs)}
    for xx in exceptions:
        s,t=[i for i in range(6)if xx[i+10]]
        assert xx[s+10]==xx[t+10]
        # Only these two singleton coordinates enter this objective.
        # Keep every representation inequality involving no other singleton.
        two=int(lower[pairindex[s,t]]);left=right=0;mask=(1<<(s+10))|(1<<(t+10))
        for m in supports:
            outside=(m>>10)<<10
            if outside&~mask:continue
            need=70-sum(int(y[i])for i in range(10)if (m>>i)&1)
            if outside==mask:two=max(two,need)
            elif outside==(1<<(s+10)):left=max(left,need)
            elif outside==(1<<(t+10)):right=max(right,need)
            else:assert need<=0
        two=max(two,left+right)
        assert sum(xx[i]*int(y[i])for i in range(10))+xx[s+10]*two>=1288

def main(exe):
    exceptions,supports=geometry(exe)
    words=children.children()
    for k in ("old0","old12",(1,0,0,3),(1,0,3,4),(45,0,0,3),(45,0,3,4)):
        w=words[k];x=np.array(list(w),np.int16),np.array(list(w.values()),np.int16)
        for a in range(5):test_map(x,a,exceptions,supports)
        print(f"Verified all five marked axes of {k}.",flush=True)
    print("Every extension of each of the 30 marked maps has raw cost at least 1,288.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('--normaliz',help='Optional path to the Normaliz executable')
    main(p.parse_args().normaliz)
