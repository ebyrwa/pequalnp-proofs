from pathlib import Path
import sys,numpy as np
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
    if a==b and I==a0==b0 and not err:continue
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
def dictionary_rank(v):
 m=v.T.copy()%3;rank=0
 for col in range(m.shape[1]):
  inds=np.flatnonzero(m[rank:,col])
  if not len(inds):continue
  j=rank+inds[0];m[[j,rank]]=m[[rank,j]];m[rank]=m[rank]*m[rank,col]%3
  c=m[:,col].copy();c[rank]=0;m=(m-c[:,None]*m[rank])%3;rank+=1
 return rank
def full_dictionary():
 for t in (3,4,5):
  for q in combinations(range(16),t):
   r=dictionary_rank(A[list(q)])
   if t==3:assert r==3
   if t==4:assert r>=3
   if t==5 and r<5:
    assert r==4 and any(dictionary_rank(A[list(w)])==3 for w in combinations(q,4))
def preliminary(x):
 L=B@x
 for i,j in combinations(np.flatnonzero(L<=71),2):
  f,g=T[i],T[j];p=((f!=0)&(f==g))@x;n=((f*g!=0)&(g!=f))@x;delta=2*(L[i]+L[j]-140);sp=((f+g)%3!=0)@x;sm=(f!=g)@x
  if not any(I!=70 and I-N>=p-delta and N>=n-delta and I>=p+n-delta and 140-I-N<=sp and 140-2*I+N<=sm for I,N in H[0,0]):return False
 return True
def generate(w):
 def native(p):return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:]if os.name=='nt'else str(p)
 pre=['wsl']if os.name=='nt'else[]
 exe=w/'Margins';subprocess.run(pre+['g++','-std=c++20','-O3',native(ROOT/'Margins.cpp'),'-o',native(exe)],check=True)
 for n,q,name in [(183,70,'raw.txt'),(73,28,'raw73.txt')]:
  with (w/name).open('wb')as f:subprocess.run(pre+[native(exe),str(n),str(q)],stdout=f,check=True)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,default=Path('work'));w=ap.parse_args().work.resolve();w.mkdir(exist_ok=True,parents=True);generate(w)
 full_dictionary()
 f=np.array([u for u in product(range(3),repeat=6)if sum(u)%3==1])@A.T%3
 hidden_shapes=[]
 for x in np.loadtxt(w/'raw73.txt',dtype=int):
  unseen=np.flatnonzero((x>0)&~np.any(f[(f!=0)@x<=29],axis=0))
  if len(unseen):
   assert len(unseen)==1
   hidden_shapes.append((int(x[single].sum()),int(np.count_nonzero(x[single])),bool(single[unseen[0]]),int(x[unseen[0]])))
 assert sorted(hidden_shapes)==sorted([(3,1,True,3),(2,1,True,2),(1,1,False,9),(0,0,False,10),(0,0,False,9),(3,2,True,2)])
 print('Raw 73: six margins have an eligible label; all eligible labels are unique. All required ranks checked on all 16 signings.')
 raw=np.loadtxt(w/'raw.txt',dtype=np.int16);X=raw[~np.any(raw[:,single],axis=1)][:,C];assert len(X)==2304
 passed=[x for x in X if preliminary(x)];assert len(passed)==66
 survivors=[];U=0
 for x in passed:
  res=cand(x)
  if not res:continue
  short,s,choices=res;assert len(choices)==1
  centers=np.array(choices[0]);even=short[centers==1];split=any(s==71)or any(B[even]@x==73)
  cover=sorted(set(even)|set(short[s<=71]));miss=np.flatnonzero(~np.any(B[cover],axis=0))
  if sorted(x)==[18]*9+[21]:
   assert not split and len(even)==9 and np.all((B@x)[even]==72) and len(miss)==1 and x[miss[0]]==21
   U+=1;continue
  assert split
  survivors.append((x,short,s,centers,miss))
 assert U==1 and len(survivors)==10
 remaining=[v for v in survivors if len(v[4])]
 assert len(remaining)==1
 x,short,s,centers,miss=remaining[0];assert x.tolist()==[18]*8+[19,20] and miss.tolist()==[9]
 assert len(short)==9 and np.all(centers==1) and np.count_nonzero(s==73)==4 and np.count_nonzero(s==72)==5
 num=0
 for n in product(range(2),repeat=9):
  hits=B[short,:9]@np.array(n)
  if np.all(hits[s==73]==2) and np.all(hits[s==72]<=1):num+=1
 assert num==0
 print('Balanced 183-term marginal orbits:',len(X),'preliminary survivors:',len(passed))
 print('Eleven profiles with a center-type realization. One is the nine-grid with a 21-term heavy label.')
 print('All ten other profiles force a split. Nine cover every label by triple-simple 70/71 or even-based 72/73 cuts.')
 print('Final degrees:',x.tolist(),'five length-72 cuts, four length-73 cuts, only the 20-label is uncovered.')
 print('Checked all 512 binary incidence vectors at the required common tail; none satisfies the nine cuts.')
 print('No all-balanced five-board 183-term formula exists over F3. The balanced minimum is exactly 184.')
if __name__=='__main__':main()
