import numpy as np
from itertools import combinations,product
from collections import Counter
from functools import cache
from pathlib import Path
import argparse,os,subprocess
A=np.array([(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2])
single=A.sum(1)!=0;C=np.flatnonzero(~single);P=A[C]
F=np.array([v for v in product(range(3),repeat=6)if sum(v)%3==1])@P.T%3
T=np.unique(F[np.count_nonzero(F,axis=1)==4],axis=0);B=(T!=0).astype(int);ROOT=Path(__file__).resolve().parent
def hist(f):return [tuple(map(int,l.split()[1:4:2]))for l in f.read_text().splitlines()if l.startswith('overlap')]
H={(0,0):hist(ROOT/'signed-overlap.txt'),(0,1):hist(ROOT/'mixed-overlap.txt'),(1,1):hist(ROOT/'even-overlap.txt')};H[1,0]=H[0,1]
def cand(x):
 L=B@x;short=np.flatnonzero(L<=73);forms=T[short];sizes=L[short];n=len(short);tri=[q for q in combinations(range(n),3)if not np.any(forms[list(q)].sum(0)%3)]
 forced={i for q in tri for i in q}
 for q in tri:
  for i,j in combinations(q,2):assert ((forms[i]*forms[j]!=0)&(forms[i]!=forms[j]))@x>20
 if any(sizes[i]<72 for i in forced):return []
 allowed={}
 for i,j in combinations(range(n),2):
  f,g=forms[i],forms[j];p=int(((f!=0)&(f==g))@x);m=int(((f*g!=0)&(f!=g))@x);tot=p+m;plus=((f+g)%3!=0)@x;minus=(f!=g)@x
  vals=set()
  for a,b in product([0,1],repeat=2):
   k,l=int(sizes[i]),int(sizes[j]);a0=72 if a else 70;b0=72 if b else 70
   if k<a0 or l<b0:continue
   slack=2*((k-a0)+(l-b0))
   # Distance to centre: at most four sites for every star-based reduced word, zero for an even-based word.
   err=(4 if not a and k>=72 else 0)+(4 if not b and l>=72 else 0)
   for I,N in H[a,b]:
    # Equal centers are allowed even when both errors vanish.
    if a==b and I==a0==b0 and m>slack:continue
    if I-N<p-slack or N<m-slack or I<tot-slack:continue
    if a0+b0-I-N>plus+err or a0+b0-2*I+N>minus+err:continue
    # Exact raw intersection limits with one side supported on its centre (the duplicates cost at most its excess size).
    is0=(a==1 or k<=71);is1=(b==1 or l<=71)
    if is0 and is1 and tot>I+min(k-a0,l-b0):continue
    if is0 and not is1 and tot>I+1+(k-a0):continue
    if is1 and not is0 and tot>I+1+(l-b0):continue
    vals.add((a,b));break
  if not vals:return []
  allowed[i,j]=vals
 keep=[]
 for mask in range(1<<n):
  v=[(mask>>i)&1 for i in range(n)]
  if any(not v[i]for i in forced)or any(v[i] and sizes[i]<72 for i in range(n)):continue
  if all((v[i],v[j])in modes for (i,j),modes in allowed.items()):keep.append(v)
 return (short,sizes,keep)if keep else []


