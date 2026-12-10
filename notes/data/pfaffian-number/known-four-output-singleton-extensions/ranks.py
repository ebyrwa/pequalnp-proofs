from functools import cache
from itertools import combinations,product
from pathlib import Path
import numpy as np
import children
@cache
def sparse(i,j):
 delta=np.zeros(6,np.int16);delta[i]=1;delta[j]=-1
 for a,b in combinations(range(10),2):
  for x,y in product((1,-1),repeat=2):
   if np.all((x*bb[a]+y*bb[b]-delta)%3==0):return a,x,b,y
 raise ValueError()
bb=np.array(children.B,np.int16);pairs=list(combinations(range(6),2));cut=np.array([[(-1 if i in e else 1)for i in range(6)]for e in pairs],np.int16)%3
def rankall(m):
    a=m.copy()%3;shape=a.shape[:-2];k=a.shape[-1]
    a=a.reshape(-1,k,k);n=len(a);r=np.zeros(n,int)
    ix=np.arange(n)
    for j in range(k):
        mask=(a[:,:,j]!=0)&(np.arange(k)[None,:]>=r[:,None])
        q=np.flatnonzero(np.any(mask,axis=1))
        if not len(q):continue
        h=mask[q].argmax(1);g=r[q];p=a[q,h].copy();a[q,h]=a[q,g];p=p*p[:,j,None]%3;a[q,g]=p
        y=a[q,:,j].copy();y[np.arange(len(q)),g]=0
        a[q]=(a[q]-y[:,:,None]*p[:,None,:])%3;r[q]+=1
    return r.reshape(shape)
def tensor(x,a):
    t,c=x;n=t.shape[1]-1
    vals=np.zeros((10,6**n),np.int16)
    for word,s in zip(t,c):
        q=np.array([s])
        for i,b in enumerate(word):
            if i!=a:q=(q[:,None]*bb[b]).ravel()
        vals[word[a]]+=q
    z=[]
    for i,j in pairs:
        g,s,h,e=sparse(i,j)
        z.append((s*vals[g]+e*vals[h])%3)
    return np.array(z).reshape((15,)+(6,)*n)
def delta(x,a):
    z=tensor(x,a);n=len(z.shape)-1;out=np.zeros(15,int);rank_bound={}
    for keep in combinations(range(n),2):
        omit=tuple(i for i in range(n)if i not in keep)
        T=np.transpose(z,(0,)+tuple(i+1 for i in omit+keep))
        for k in range(len(omit)):
            T=np.tensordot(cut,T,axes=(1,k+1))%3
            T=np.moveaxis(T,0,k+1)
        T=T[..., :5,:5]
        ranks=rankall(T).reshape(15,-1).sum(1)
        d=6**(n-2);lower=(ranks+d-1)//d
        out=np.maximum(out,lower);rank_bound[str(keep)]=ranks.tolist()
    return out,rank_bound
