from pathlib import Path
import sys,numpy as np
from itertools import product,combinations
from collections import Counter
from functools import cache

A=np.array([(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2])
single=A.sum(1)!=0
C=np.flatnonzero(~single)
F=np.array([v for v in product(range(3),repeat=6)if sum(v)%3==1])@A.T%3
P=A[C];T=np.unique(np.array([f[C]for f in F if np.count_nonzero(f[C])==4]),axis=0)
H=np.array([v for v in product(range(3),repeat=6)if sum(v)%3==0])
forms={tuple(v@P.T%3):v for v in np.array(list(product(range(3),repeat=6)))if sum(v)%3==1}
ALL=np.unique(np.array(list(product(range(3),repeat=6)))@P.T%3,axis=0);key={tuple(z):i for i,z in enumerate(ALL)}
ADD=np.array([[key[tuple(z)]for z in ((ALL+v)%3)]for v in ALL]);SUB=np.array([[key[tuple(z)]for z in ((v-ALL)%3)]for v in ALL])
@cache
def costlib():
 from collections import deque
 cost={(0,)*6:0};q=deque(cost)
 while q:
  v=q.popleft()
  for w in np.concatenate([P,-P]):
   z=tuple((v+w)%3)
   if z not in cost:cost[z]=cost[v]+1;q.append(z)
 return np.array([cost[tuple(v)]for v in H])
@cache
def load(a):
 N,ref=np.loadtxt(f'meta-{a}.txt',dtype=int);W=np.fromfile(f'local-{a}.bin',np.int16).reshape(-1,28);graph=np.fromfile(f'graph-{a}.bin',np.uint8).reshape(N,N)
 pos=[sum(1<<(int(z)-1)for z in t if z>0)for t in W];neg=[sum(1<<(-int(z)-1)for z in t if z<0)for t in W]
 Z=np.zeros((N,1000),np.int8)
 for k,t in enumerate(W):Z[k,np.abs(t).astype(int)-1]=np.where(t>0,1,2)
 lookup={v:i for i,v in enumerate(zip(pos,neg))};modes=np.unique(graph)
 return N,ref,W,graph,pos,neg,Z,lookup,modes
def plus(a,b):
 p,n=a;q,r=b
 return ((p&~(q|r))|(q&~(p|n))|(n&r),(n&~(q|r))|(r&~(p|n))|(p&q))
@cache
def bits_for(anchor,k,options):
 graph=load(anchor)[3]
 return int.from_bytes(np.packbits(np.isin(graph[k],options),bitorder='little').tobytes(),'little')
def run(x,a,cb):
 N,ref,W,graph,pos,neg,Z,lookup,modes=load(a);size=(T!=0)@x;fs=T[size<=29];s=size[size<=29]
 # Choose the cut with the largest lower bound on all intersections.
 scores=[]
 for i in range(len(fs)):
  score=100
  for j in range(len(fs)):
   if i==j:continue
   f,g=fs[i],fs[j];p=((f!=0)&(f==g))@x;n=((f*g!=0)&(f!=g))@x;delta=2*(s[i]+s[j]-56);vp=((f+g)%3!=0)@x;vm=(f!=g)@x
   score=min(score,min((I for I in range(29)for M in range(I+1)if I>=p+n-delta and I-M>=p-delta and M>=n-delta and 56-I-M<=vp and 56-2*I+M<=vm),default=100))
  scores.append(score)
 order=[int(np.argmax(scores))]+[i for i in range(len(fs))if i!=int(np.argmax(scores))]
 fs=fs[order];s=s[order];enc=[key[tuple(f)]for f in fs];nc=len(fs);cap=(ALL!=0)@x
 allowed={}
 for i,j in combinations(range(nc),2):
  f,g=fs[i],fs[j];p=((f!=0)&(f==g))@x;n=((f*g!=0)&(f!=g))@x;delta=2*(s[i]+s[j]-56);vp=((f+g)%3!=0)@x;vm=(f!=g)@x
  def feasible(I,M):
   return I>=p+n-delta and I-M>=p-delta and M>=n-delta and 56-I-M<=vp and 56-2*I+M<=vm
  if i==0:assert not any(feasible(I,M)for I in range(6)for M in range(I+1))
  allowed[i,j]=allowed[j,i]=tuple(int(z)for z in modes if feasible(int(z%32),int(z%32 if z>=32 else 0)))
 d={i:bits_for(a,ref,allowed[0,i])for i in range(1,nc)};stats=Counter();nodes=0;w=(pos[ref],neg[ref])
 @cache
 def synd(seq):
  rows=np.array([forms[tuple(fs[j])]for j in seq]);po=3**np.arange(len(seq));codes=(H@rows.T%3)@po
  lut=np.full(3**len(seq),100);np.minimum.at(lut,codes,costlib())
  return po,lut
 aut=np.fromfile(f"aut-{a}.bin",np.int16).reshape(-1,N)
 def descend(d,sol,span,seen,stab):
  nonlocal nodes;nodes+=1
  if not d:
   stats['complete']+=1
   if cb:cb(x,a,fs,sol,Z,W)
   return
  j=min(d,key=lambda i:(enc[i]not in span,d[i].bit_count()));options=d[j]
  if enc[j] in span:
   k=lookup.get(span[enc[j]])
   if k is None:return
   options&=1<<k
  while options:
   z=options&-options;k=z.bit_length()-1
   if len(stab)>1:
    orbit=aut[stab,k];options&=~sum(1<<int(jj)for jj in np.unique(orbit));new=stab[orbit==k]
   else:options-=z;new=stab
   u=seen|pos[k]|neg[k]
   if u.bit_count()>sum(x):continue
   nd={l:v&bits_for(a,k,allowed[l,j])for l,v in d.items()if l!=j}
   if not all(nd.values()):continue
   ns=dict(sol);ns[j]=k;syn=tuple(sorted(ns));po,lut=synd(syn);ids=[ns[i]for i in syn];ix=np.unique(np.abs(W[ids]).ravel()).astype(int)-1
   if sum(lut[po@Z[np.ix_(ids,ix)]])>sum(x):continue
   sp=span
   if enc[j]not in sp:
    sp=span.copy();v=(pos[k],neg[k]);fail=False
    for e,b in span.items():
     for c,m in ((ADD[e,enc[j]],v),(SUB[e,enc[j]],v[::-1])):
      out=plus(b,m)
      if (out[0]|out[1]).bit_count()>cap[c]:fail=True;break
      sp[c]=out
     if fail:break
    if fail:continue
   descend(nd,ns,sp,u,new)
 descend(d,{0:ref},{0:(0,0),enc[0]:w,SUB[0,enc[0]]:w[::-1]},pos[ref]|neg[ref],np.arange(len(aut)))
 return nodes,stats
