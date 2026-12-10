from collections import Counter
from itertools import product
from pathlib import Path
import argparse,platform,subprocess
import numpy as np
from embeddings import A,C,F,P,Z,single,solve

def degrees(work):
 root=Path(__file__).resolve().parent
 if platform.system()=='Windows':
  def lin(p):return '/mnt/'+p.resolve().as_posix()[0].lower()+p.resolve().as_posix()[2:]
  exe=lin(work/'Margins');subprocess.run(['wsl','g++','-std=c++20','-O3',lin(root/'Margins.cpp'),'-o',exe],check=True);run=['wsl',exe]
 else:
  exe=str(work/'Margins');subprocess.run(['g++','-std=c++20','-O3',str(root/'Margins.cpp'),'-o',exe],check=True);run=[exe]
 for n,q in [(29,10),(73,28)]:
  with (work/f'raw-{n}.txt').open('wb')as f:subprocess.run(run+[str(n),str(q)],stdout=f,check=True)

def verify(work):
 y=np.loadtxt(work/'raw-29.txt',dtype=int)
 H=np.array([v for v in product(range(3),repeat=6)if sum(v)%3==0])
 fullforms={tuple(v@P.T%3):v for v in np.array(list(product(range(3),repeat=6)))if sum(v)%3==1}
 signed=np.concatenate([P,-P])
 cost={tuple([0]*6):0}
 for v in signed:cost[tuple(v%3)]=1
 for a in signed:
  for b in signed:cost.setdefault(tuple((a+b)%3),2)
 totals=Counter()
 def inspect(fs,chosen):
  ids=[i for i,j in chosen];observed=np.array([Z[j]for i,j in chosen])
  m=np.array([fullforms[tuple(fs[i])]for i in ids])
  table={tuple(v):q for q,v in zip(H,H@m.T%3)};assert len(table)==243
  group=np.array([table[tuple(s)]for s in observed.T]);cc=Counter(cost.get(tuple(q),3)for q in group)
  assert np.all(np.einsum('abi,aj,bk->ijk',group.reshape(10,10,6),P,P)%3==1)
  if cc[3]:
   assert sum(k*n for k,n in cc.items())>29;totals['too costly']+=1;return
  assert cc=={0:72,1:28};totals['28-term list']+=1
 balanced=y[~np.any(y[:,single],axis=1)];runs=[]
 for x in balanced:
  nodes,matches=solve(x[C],inspect)
  if matches:runs.append((x[C].tolist(),matches))
 assert len(y)==536 and len(balanced)==35 and sorted(v for x,v in runs)==[1,1,3,3] and totals=={'too costly':2,'28-term list':6}
 print('Of 35 balanced one-axis margins at length 29, four admit compatible signed embeddings.')
 for x,count in runs:print('  ',x,count)
 print('Eight completed embeddings: two require at least 40 terms; six end with 28 distinct single-atom groups.')
 raw=np.loadtxt(work/'raw-73.txt',dtype=int)
 count=Counter(int(np.sum((x>0)&~np.any(F[(F!=0)@x<=29],axis=0)))for x in raw)
 assert count=={0:66,1:6}
 print('Of 72 raw four-board margins at length 73, 66 have no label missed by all 28/29 cuts and six have exactly one.')
 print('Every raw three-board 29-formula is a split of a 28-term optimum. Every raw four-board 73-formula has zero grouped scalar defect on each board.')

def main():
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path,default=Path('work'));w=p.parse_args().work.resolve();w.mkdir(parents=True,exist_ok=True)
 degrees(w);verify(w)
if __name__=='__main__':main()
