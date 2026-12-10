from pathlib import Path
from itertools import combinations,product,permutations
import argparse,platform,subprocess
from collections import Counter
import numpy as np
from filter182 import A,F,single,support,run as earlier_filter
ROOT=Path(__file__).resolve().parent
C=np.flatnonzero(~single)
def kernel(a):
 m=a.copy()%3;piv=[]
 for j in range(m.shape[1]):
  k=len(piv);ii=np.flatnonzero(m[k:,j])
  if not len(ii):continue
  p=k+ii[0];m[[k,p]]=m[[p,k]];m[k]=m[k]*m[k,j]%3
  v=m[:,j].copy();v[k]=0;m=(m-v[:,None]*m[k])%3;piv.append(j)
 free=[j for j in range(m.shape[1])if j not in piv];t=np.zeros((len(free),m.shape[1]),dtype=int)
 for i,j in enumerate(free):t[i,j]=1;t[i,piv]=-m[:len(piv),j]%3
 return t
def degrees(work):
 if platform.system()=='Windows':
  def lin(p):return '/mnt/'+p.resolve().as_posix()[0].lower()+p.resolve().as_posix()[2:]
  exe=lin(work/'Margins');subprocess.run(['wsl','g++','-O3','-std=c++20',lin(ROOT/'Margins.cpp'),'-o',exe],check=True);run=['wsl',exe]
 else:
  exe=str(work/'Margins');subprocess.run(['g++','-std=c++20','-O3',str(ROOT/'Margins.cpp'),'-o',exe],check=True);run=[exe]
 for n,q in [(182,70),(74,28),(72,28)]:
  with (work/f'degrees-{n}.txt').open('wb')as f:subprocess.run(run+[str(n),str(q)],stdout=f,check=True)
def check(work):
 rows=lambda n:np.loadtxt(work/f'degrees-{n}.txt',dtype=int,ndmin=2)
 # One-board rank facts in the circuit argument and the two regular codes.
 for k in range(3,8):
  for J in combinations(C,k):
   W=kernel(A[list(J)].T)
   if k==3:assert not len(W)
   if k in (4,5):assert not len(W)or(len(W)==1 and np.count_nonzero(W[0])==4)
   if k>=6:assert k-len(W)>=4
 for degree,d in [([18]*9+[20],3),([18]*8+[19,19],2)]:
  x=np.zeros(16,dtype=int);x[C]=degree;I=np.flatnonzero(x==18);W=kernel(F[support@x==72][:,I])
  words=np.array(list(product(range(3),repeat=len(W))))@W%3
  assert min(np.count_nonzero(t)for t in words if np.any(t))==d
  assert not np.any(support[support@x==72][:,x>18])
 # In the one-V configuration only two ordinary V labels are possible.
 # Orient every balanced four-board length-74 margin against each eligible pair.
 x=np.zeros(16,dtype=int);x[C]=[18]*8+[19,19];I=np.flatnonzero(x==18);H=np.flatnonzero(x>18)
 K=kernel(F[support@x==72][:,I]);words=(np.array(list(product(range(3),repeat=len(K))))@K)%3
 pairs={tuple(np.flatnonzero(z))for z in words if np.count_nonzero(z)==2}
 lookup={tuple(v):i for i,v in enumerate(A)}
 G=np.array([[lookup[tuple(v[list(p)]*v[p[0]])]for v in A]for p in permutations(range(6))])
 pure=np.unique(np.concatenate([v[G]for v in rows(74)if not any(v[single])]),axis=0)
 sizes=support@pure.T;assert len(pure)==8635 and len(pairs)==2
 for pair in pairs:
  h=np.zeros(16,dtype=int);h[I[list(pair)]]=1;h[H]=3;t=support@h
  accept=~np.any(sizes[t>0]==28,axis=0)&~np.any(sizes[(t!=0)&(t!=2)]==29,axis=0)
  assert np.count_nonzero(accept)==1 and np.all(pure[accept][:,H]==8)
 print("Each of the two possible ordinary V pairs leaves exactly one of 8,635 oriented pure length-74 margins. Both heavy V labels have degree eight.")
 b72=rows(72);profiles={tuple(sorted(map(int,x[C])))for x in b72 if not np.any(x[single]) and 9 in x[C]}
 assert profiles=={(7,)*9+(9,)}
 valid74=[]
 for x in rows(74):
  if x[single].sum()!=5 or np.count_nonzero(x[single])!=5:continue
  t=support@x;h=support[:,single]@x[single]
  if np.any(h[t==28]>1) or np.any(h[t==29]>2):continue
  valid74.append(x)
 assert len(valid74)==1 and sorted(valid74[0][C].tolist())==[6]+[7]*9
 raw=rows(182);candidates=[]
 for x in raw[(raw[:,single].sum(1)==5)&((raw[:,single]>0).sum(1)==5)]:
  cap=(21-x[C])//2
  if min(cap)>=0 and sum(cap)>=15:candidates.append(x)
 assert len(candidates)==342
 np.savetxt(work/'candidate.txt',candidates,fmt='%d')
 earlier_filter(work/'candidate.txt',ROOT/'signed-overlap.txt',work/'filtered.txt')
 data=np.loadtxt(work/'filtered.txt',dtype=int,ndmin=2)
 assert len(data)==2
 matches=[]
 for x in data:
  cap=(21-x[C])//2;loss=int(sum(cap)-15);t=support@x
  for v in product(*(range(1+min(loss,int(c)))for c in cap)):
   if sum(v)!=loss:continue
   r=x.copy();r[C]=cap-v
   if np.any(support[t==70]@r!=7):continue
   matches.append((x,r))
 assert len(matches)==1
 x,r=matches[0]
 assert x.tolist()==[0,1,1,17,1,17,18,19,1,19,17,17,17,17,19,1]
 assert r[C].tolist()==[2,2,0,1,1,2,2,2,2,1]
 print("At length 74 the five concentrated singleton terms allow only balanced degrees 6,7,7,7,7,7,7,7,7,7.")
 print("Of 342 eligible length-182 margins, two pass the signed filter and one passes the heavy-row constraint.")
 short=support[support@x==72];assert len(short)==6 and np.all(short@r==9)
 pairs=[tuple(int(k)for k in np.flatnonzero(v*x*single))for v in short]
 assert all(len(p)==2 for p in pairs)and len(set(pairs))==6
 print("The six length-72 cuts each give degree nine on each of three fixed boards. Their singleton pairs are",pairs)
 print("A minimum-singleton mixed representative has between 8 and 14 singleton terms and at least two complementary boards of type V.")
def main():
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path,default=ROOT/'work');w=p.parse_args().work.resolve();w.mkdir(exist_ok=True,parents=True)
 degrees(w);check(w)
if __name__=='__main__':main()
