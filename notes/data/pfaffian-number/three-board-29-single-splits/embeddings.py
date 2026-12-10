from functools import cache
from itertools import permutations,combinations,product
from collections import Counter
import numpy as np
A=np.array([(1,)+p for p in product((1,-1),repeat=5)if p.count(-1)%2],dtype=int)
single=A.sum(1)!=0
C=np.flatnonzero(~single)
F=np.array([p for p in product(range(3),repeat=6)if sum(p)%3==1])@A.T%3
P=A[C];idx={tuple(q):i for i,q in enumerate(P)}
G=np.array([[idx[tuple(q[list(p)]*q[p[0]])]for q in P]for p in permutations(range(6))])
S=np.array([[q[p[0]]for q in P]for p in permutations(range(6))])
pos=[];neg=[];lookup={}
for i,(g,s) in enumerate(zip(G,S)):
 a=sum(1<<(10*j+int(k))for j,k in enumerate(g)if s[j]==1);b=sum(1<<(10*j+int(k))for j,k in enumerate(g)if s[j]!=1)
 assert np.all(np.einsum('ij,ik,i->jk',P,P[g],s)%3==1)
 pos.append(a);neg.append(b);lookup[a,b]=i
forms={};T=np.array([F[i,C]for i in range(len(F)) if len(np.flatnonzero(F[i,C]))==4]);T=np.unique(T,axis=0)
def bp(q):return int.from_bytes(np.packbits(q,bitorder='little').tobytes(),'little')
def plus(a,b):
 p,n=a;q,r=b
 return ((p&~(q|r))|(q&~(p|n))|(n&r),(n&~(q|r))|(r&~(p|n))|(p&q))
sig=np.array([[[(a&c|b&d).bit_count(),(a&d|b&c).bit_count()]for c,d in zip(pos,neg)]for a,b in zip(pos,neg)],dtype=np.int8)
omega=sorted({(int(c),int(d))for c,d in sig.reshape(-1,2)})
both=np.array([x|y for x,y in zip(pos,neg)],dtype=object)
graph={m:[bp(np.all(v==m,axis=1))for v in sig]for m in omega};rankcost={}
Pmask=(1<<100)-1
Z=np.zeros((720,100),dtype=np.int8)
for i,g in enumerate(G):Z[i,10*np.arange(10)+g]=S[i]%3
# Independent simultaneous permutations on the two unmarked boards fix the
# identity optimum. Use the full stabilizer to identify equivalent choices.
def stabilizer():
 keys={tuple(g):i for i,g in enumerate(G)}
 aut=[]
 for p in range(len(G)):
  inverse=np.argsort(G[p]); ids=[keys[tuple(z)]for z in G[p,G[:,inverse]]]
  signs=S[p,inverse][None,:]*S[:,inverse]*S[p,G[:,inverse]]
  assert np.array_equal(S[ids],signs)
  aut.append(ids)
 return np.array(aut,dtype=np.int16)
AUT=stabilizer()
@cache
def neigh(k,opts):
 q=0
 for v in opts:q|=graph[v][k]
 return q
def solve(x,on_solution):
 t=T@x;ss=(T!=0).astype(int)@x;ii=np.flatnonzero(ss<=11);fs=T[ii];sizes=ss[ii];nn=len(ii);opts={}
 for i,j in combinations(range(nn),2):
  a,b=fs[i],fs[j];delta=2*(sizes[i]+sizes[j]-20)
  pp=((a!=0)&(a==b))@x;mm=((a*b!=0)&(a!=b))@x
  aa=((a+b)%3!=0)@x;dd=(a!=b)@x
  opts[i,j]=opts[j,i]=tuple(q for q in omega if q[0]>=pp-delta and q[1]>=mm-delta and sum(q)>=pp+mm-delta and 20-q[0]-2*q[1]<=aa and 20-q[1]-2*q[0]<=dd)
 keys=[tuple(v)for v in fs];a=min(range(nn),key=lambda i:sum(neigh(0,opts[i,j]).bit_count()for j in range(nn)if j!=i));dom={j:neigh(0,opts[a,j])for j in range(nn)if j!=a}
 nodes=0;complete=0
 def descend(dom,sol,span,stab,used):
  nonlocal nodes,complete
  nodes+=1
  # The search is finite and has no time-based pruning.
  if not dom:
   complete+=1
   if on_solution:on_solution(fs,sol)
   return
  j=min(dom,key=lambda i:(keys[i]not in span,dom[i].bit_count()));d=dom[j]
  if keys[j]in span:
   k=lookup.get(span[keys[j]],-1)
   if k<0:return
   d&=1<<k
  while d:
   opt=d&-d;k=opt.bit_length()-1
   if len(stab)>1:
    orbit=AUT[stab,k];new=stab[orbit==k]
    d&=~sum(1<<int(z)for z in np.unique(orbit))
   else:d-=opt;new=stab
   u=used|both[k]
   if u.bit_count()>29:continue
   nd={l:dd&neigh(k,opts[l,j])for l,dd in dom.items()if l!=j}
   if not all(nd.values()):continue
   sp=span
   if keys[j]not in span:
    sp=span.copy();v=(pos[k],neg[k]);fail=False
    for e,w in span.items():
     ev=np.array(e)
     for h,r in ((1,v),(2,v[::-1])):
      f=(ev+h*fs[j])%3;b=plus(w,r)
      if (b[0]|b[1]).bit_count()>(f!=0)@x:fail=True;break
      sp[tuple(f)]=b
     if fail:break
    if fail:continue
   descend(nd,sol+[(j,k)],sp,new,u)
 w=(pos[0],neg[0]);f=fs[a]
 descend(dom,[(a,0)],{(0,)*10:(0,0),tuple(f):w,tuple((-f)%3):w[::-1]},np.arange(720),both[0])
 return nodes,complete
