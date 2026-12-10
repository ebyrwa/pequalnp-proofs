from pathlib import Path
import argparse,subprocess,platform
from itertools import product,combinations
import numpy as np
from filter182 import A,F,single,support,run as signed_filter
from neighborhood import generate
from large import screen

ROOT=Path(__file__).resolve().parent
C=np.flatnonzero(~single)
def kernel(matrix):
 m=matrix.copy()%3;piv=[]
 for j in range(m.shape[1]):
  k=len(piv);ii=np.flatnonzero(m[k:,j])
  if not len(ii):continue
  r=k+ii[0];m[[k,r]]=m[[r,k]];m[k]=m[k]*m[k,j]%3
  f=m[:,j].copy();f[k]=0;m=(m-f[:,None]*m[k])%3;piv.append(j)
 free=[j for j in range(m.shape[1])if j not in piv];k=np.zeros((len(free),m.shape[1]),dtype=int)
 for i,j in enumerate(free):k[i,j]=1;k[i,piv]=-m[:len(piv),j]%3
 return k
def allwords(k):
 return np.array(list(product(range(3),repeat=len(k))),dtype=int)@k%3
def no_five(x,ind):
 m=support[support@x==72][:,ind];true=allwords(kernel(A[ind].T))
 for w in true:
  c=np.flatnonzero(w)
  if len(c)!=4:continue
  for j in c:
   n=np.zeros(len(ind),int);n[c]=1;n[j]+=1
   assert np.any((m@n)%2)
def pair_capacity(work):
 masks=[]
 for pair in combinations(range(6),2):
  f=np.array([1 if i in pair else -1 for i in range(6)])
  masks.append(sum(int(b)<<j for j,b in enumerate((A[C]@f)%3!=0)))
 if platform.system()=='Windows':
  def lin(p):return '/mnt/'+p.resolve().as_posix()[0].lower()+p.resolve().as_posix()[2:]
  exe=lin(work/'Rows')
  subprocess.run(['wsl','g++','-std=c++20','-O3',lin(ROOT/'Rows.cpp'),'-o',exe],check=True);run=['wsl',exe]
 else:
  exe=str(work/'Rows');subprocess.run(['g++','-std=c++20','-O3',str(ROOT/'Rows.cpp'),'-o',exe],check=True);run=[exe]
 bounds=[]
 for d in [[18]*9+[20],[18]*8+[19,19]]:
  for t in [18,19,20]:
   data=subprocess.check_output(run,input=(' '.join(map(str,masks+d+[t]))+'\n').encode())
   rows=np.fromstring(data.decode(),sep=' ',dtype=int)
   bounds.append(int(rows.max()))
 assert all(b<=5 for b in bounds)
 print("The six ordinary row-domain upper bounds for U/V pairs are",bounds)
def geometry(work):
 pair_capacity(work)
 raw=np.loadtxt(work/'degrees.txt',dtype=int);z=[]
 for x in raw[np.all(raw[:,single]==0,axis=1)]:
  s=support@x;ind=np.flatnonzero((x>0)&~np.any(F[s<=71],axis=0))
  if len(kernel(F[s==72][:,ind])):z.append(x)
 np.savetxt(work/'balanced-in.txt',z,fmt='%d');signed_filter(work/'balanced-in.txt',ROOT/'signed-overlap.txt',work/'balanced-out.txt')
 xs=np.loadtxt(work/'balanced-out.txt',dtype=int);assert len(xs)==12
 counts={};singles=[]
 for x in xs:
  s=support@x;ind=np.flatnonzero((x>0)&~np.any(F[s<=71],axis=0));k=kernel(F[s==72][:,ind]);W=allwords(k)
  d=int(min(np.count_nonzero(w)for w in W if np.any(w)));counts[d]=counts.get(d,0)+1
  if d!=1:no_five(x,ind)
  if d==1:singles.append(tuple(sorted(x[C])));continue
  assert d in (2,4)
  if d==2:
   part=[tuple(np.flatnonzero(v))for v in np.unique(support[s==72][:,ind],axis=0) if np.any(v)]
   assert len(part)==3 and all(len(a)==2 for a in part) and set().union(*(set(p)for p in part))==set(range(len(ind)))
 assert counts=={1:2,2:1,4:9} and set(singles)=={(18,)*9+(20,), (18,)*8+(19,19)}
 # One-coordinate checks for a minimal relation of up to six sparse pure products.
 for n in (3,4,5,6):
  for s in combinations(range(10),n):
   k=kernel(A[C[list(s)]].T)
   if n==3:assert not len(k)
   if n==4:assert len(k)<=1 and (not len(k)or np.count_nonzero(k[0])==4)
   if n==5:assert len(k)<=1 and (not len(k)or np.count_nonzero(k[0])==4)
   if n==6:assert len(k)<=2
 # On a 72-term four-board formula whose other three boards are all balanced,
 # each either has a distinguished label of degree nine, or has two labels of
 # degree eight that are separately seen by 29-term cuts. Both cases force h<=4.
 four=np.loadtxt(work/'four-72.txt',dtype=int)
 for x in four[np.all(four[:,single]==0,axis=1)]:
  s=support@x;ind=np.flatnonzero((x>0)&~np.any(F[s==28],axis=0))
  if not len(ind):continue
  if sorted(x[C])==[7]*9+[9]:assert len(ind)==1;continue
  assert sorted(x[C])==[7]*8+[8,8] and len(ind)==2
  rows=support[s==29][:,ind]
  assert all(any(np.array_equal((np.arange(2)==j).astype(int),r)for r in rows)for j in range(2))
 print("All 12 balanced profiles checked. Distance four and distance two are excluded. Exactly the two one- or two-heavy profiles remain.")
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,default=ROOT/'work');work=ap.parse_args().work.resolve();work.mkdir(parents=True,exist_ok=True)
 if platform.system()=='Windows':
  def lin(p):return '/mnt/'+p.resolve().as_posix()[0].lower()+p.resolve().as_posix()[2:]
  exe=lin(work/'Margins');subprocess.run(['wsl','g++','-O3','-std=c++20',lin(ROOT/'Margins.cpp'),'-o',exe],check=True);run=['wsl',exe]
 else:
  exe=str(work/'Margins');subprocess.run(['g++','-std=c++20','-O3',str(ROOT/'Margins.cpp'),'-o',exe],check=True);run=[exe]
 for n,q,file in [(182,70,'degrees.txt'),(72,28,'four-72.txt')]:
  with (work/file).open('wb')as f:subprocess.run(run+[str(n),str(q)],stdout=f,check=True)
 generate(ROOT,work);screen(ROOT,work);geometry(work)
 print("If a minimum-singleton length-182 representative is mixed, it has 5 to 14 singleton occurrences confined to one board. Each other board has degrees (18 x 9,20) or (18 x 8,19,19).")
if __name__=='__main__':main()
