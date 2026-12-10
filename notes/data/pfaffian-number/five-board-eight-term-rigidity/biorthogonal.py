"""Enumerate simultaneous biorthogonal bases of full-rank signed residual matrices."""
from exchange import *
from functools import cache

class Expansion:
    def __init__(self,words):
        self.piv={}
        self.n=len(words)
        for i,w in enumerate(words):
            v=incident(w);coeff=(1<<i,0)
            while v[0]|v[1]:
                bit=(v[0]|v[1])&-(v[0]|v[1])
                if bit not in self.piv:
                    self.piv[bit]=(v,coeff) if v[0]&bit else (v[::-1],coeff[::-1]);break
                q,r=self.piv[bit];neg=bool(v[0]&bit)
                v=vec_add(v,q[::-1] if neg else q);coeff=vec_add(coeff,r[::-1] if neg else r)
    def expand(self,v):
        out=(0,0)
        while v[0]|v[1]:
            bit=(v[0]|v[1])&-(v[0]|v[1])
            if bit not in self.piv:return None
            q,r=self.piv[bit];neg=bool(v[0]&bit)
            v=vec_add(v,q[::-1] if neg else q);out=vec_add(out,r if neg else r[::-1])
        return out
    def labels(self,k):
        return {w:x for w in product(range(10),repeat=k) if (x:=self.expand(incident(w))) is not None}

def dot(x,y):
    a,b=x;c,d=y
    return (((a&c)|(b&d)).bit_count()-((a&d)|(b&c)).bit_count())%3

def inspect(sub,sign):
    n=len(sub);tests=[]
    for left in splits:
        right=tuple(i for i in boards if i not in left)
        ls=[tuple(w[i] for i in left) for w in sub];rs=[tuple(w[i] for i in right) for w in sub]
        L=Expansion(ls);R=Expansion(rs)
        if min(len(L.piv),len(R.piv))<n:continue
        optsL=L.labels(2);optsR=R.labels(3)
        minus=sum((s<0)<<i for i,s in enumerate(sign))
        optsR={w:((a&~minus)|(b&minus),(b&~minus)|(a&minus)) for w,(a,b) in optsR.items()}
        tests.append((left,right,optsL,optsR))
    if not tests:return None,None
    def words(t):
        left,right,l,r=t
        for x,y in product(l,r):
            if not dot(l[x],r[y]):continue
            w=[0]*5
            for i,k in zip(left,x):w[i]=k
            for i,k in zip(right,y):w[i]=k
            yield tuple(w)
    center=min(tests,key=lambda z:len(z[2])*len(z[3]))
    labels=[];coords=[];coeff=[]
    for w in words(center):
        xyz=[];value=0
        for left,right,l,r in tests:
            x=l.get(tuple(w[i] for i in left));y=r.get(tuple(w[i] for i in right))
            if x is None or y is None:break
            t=dot(x,y)
            if t==0 or (value and t!=value):break
            value=t;xyz.append((x,y))
        else:
            labels.append(w);coords.append(xyz);coeff.append(1 if value==1 else -1)
    assert all(w in labels and coeff[labels.index(w)]==s for w,s in zip(sub,sign))
    adj=[0]*len(labels)
    for i,first in enumerate(coords):
        for j,second in enumerate(coords[:i]):
            if all(not dot(x,v) and not dot(u,y) for (x,y),(u,v) in zip(first,second)):
                adj[i]|=1<<j;adj[j]|=1<<i
    # Every clique of size n supplies a signed decomposition by the first full-rank split.
    original=frozenset(sub);others=[];nodes=0
    def search(mask,clique):
        nonlocal nodes
        nodes+=1
        k=n-len(clique)
        if k==0:
            if frozenset(labels[i] for i in clique)!=original:
                others.append([(labels[i],coeff[i]) for i in clique])
            return
        # Greedy coloring gives a safe upper bound on the remaining clique size.
        rest=mask;order=[];bounds=[];color=0
        while rest:
            color+=1;batch=rest
            while batch:
                b=batch&-batch;i=b.bit_length()-1;rest^=b;batch&=~(b|adj[i])
                order.append(i);bounds.append(color)
        for i,h in zip(reversed(order),reversed(bounds)):
            if h<k:return
            search(mask&adj[i],clique+(i,))
            if others:return
            mask^=1<<i
    search((1<<len(labels))-1,())
    return not others,(len(tests),len(labels),nodes,others[:1])
