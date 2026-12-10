from collections import Counter
from pathlib import Path
from itertools import combinations,permutations,product
import argparse,json,os,subprocess
import numpy as np
from embeddings import P,C,F,H,single,forms,run

ROOT=Path(__file__).resolve().parent
PERMS=list(permutations(range(6)))
lookup={tuple(v):i for i,v in enumerate(P)}
G=np.array([[lookup[tuple(v[list(p)]*v[p[0]])]for v in P]for p in PERMS])
sg=np.array([[v[p[0]]for v in P]for p in PERMS])
TRANSPORT=[((0,1,3,2),[121,252,406,482]),((0,2,1,3),[0,408,316,489]),((0,1,3,2),[26,354,365,606])]

def generate(work):
 def native(p):return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:]if os.name=='nt'else str(p)
 pre=['wsl']if os.name=='nt'else []
 def compile_cpp(name,flags=[]):
  exe=work/name
  subprocess.run(pre+['g++','-O3','-std=c++20']+flags+[native(ROOT/(name+'.cpp')),'-o',native(exe)],check=True)
  return pre+(['--cd',native(work)] if pre else [])+[native(exe)]
 with (work/'degrees.txt').open('wb')as f:subprocess.run(compile_cpp('Margins')+['72','28'],stdout=f,check=True)
 with (work/'input.txt').open('w')as out:
  for v,s in zip(G,sg):print(*v,*s,file=out)
  for ref in json.loads((ROOT/'references.json').read_text()):
   a=np.array(ref,dtype=int);coef=np.where(a[:,3]==1,1,-1);tables=[P[a[:,i]]for i in range(3)]
   assert np.all(np.einsum('ai,aj,ak,a->ijk',*tables,coef)%3==1)
   assert all(len(set(zip(a[:,i],a[:,j])))==28 for i,j in combinations(range(3),2))
   for v,s in zip(a,coef):print(*v[:3],s,file=out)
 for name in ['Gen','Auto']:
  cmd=compile_cpp(name)
  with (work/'input.txt').open('rb')as inp:subprocess.run(cmd,stdin=inp,cwd=work,check=True)

def key(t,c):
 return tuple(sorted(tuple(int(i)for i in v)+(int(s),)for v,s in zip(t,c)))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,default=Path('work'));work=ap.parse_args().work.resolve();work.mkdir(exist_ok=True,parents=True)
 generate(work);os.chdir(work)
 y=np.loadtxt('degrees.txt',dtype=int)
 invisible=[np.flatnonzero((x>0)&~np.any(F[(F!=0)@x<=29],axis=0))for x in y]
 assert sum(bool(len(i))for i in invisible)==2 and all(len(i)<=1 for i in invisible)
 for x,ind in zip(y,invisible):
  if not len(ind):continue
  rest=x[single]
  if any(rest):
   assert x[ind[0]]==2 and single[ind[0]] and rest.sum()==2 and np.all(x[C]==7)
  else:assert not single[ind[0]]and x[ind[0]]==9 and sorted(x[C])==[7]*9+[9]
 R=np.loadtxt(ROOT/'reference72.txt',dtype=int);target=set()
 for order,g in TRANSPORT:
  s=R[:,order];ix=np.broadcast_to(np.array(g),s.shape);target.add(key(G[ix,s],R[:,4]*sg[ix,s].prod(1)))
 assert len(target)==3
 got=set();state_counts=Counter();counts={}
 def inspect(x,anchor,fs,sol,Z,W):
  ids=list(sol);values=np.array([Z[sol[i]]for i in ids]);m=np.array([forms[tuple(fs[i])]for i in ids]);table={tuple(z):h for h,z in zip(H,H@m.T%3)}
  if len(table)<243:
   assert sorted(x)==[7]*9+[9] and len(table)==81
   state_counts['puncture']+=1;return
  group=np.array([table[tuple(v)]for v in values.T]);indices=np.flatnonzero(np.any(group,axis=1));atoms=group[indices]
  assert np.all(np.einsum('abci,aj,bk,cl->ijkl',group.reshape(10,10,10,6),P,P,P)%3==1)
  labels=[];coeff=[]
  for v in atoms:
   p=np.flatnonzero(np.all((P*v[0])%3==v,axis=1));assert len(p)==1
   labels.append(p[0]);coeff.append(1 if v[0]==1 else -1)
  n=len(indices);state_counts[n]+=1
  if n==72:
   word=key(np.column_stack([labels,indices//100,indices//10%10,indices%10]),coeff)
   assert word in target;got.add(word)
  else:assert n==70
 for x in y[~np.any(y[:,single],axis=1)]:
  shape=tuple(sorted(map(int,x[C])));z=[]
  for a in range(2):
   nodes,stats=run(x[C],a,inspect);z.append((nodes,stats['complete']))
  counts[shape]=z
  print('Marked degree profile',shape,'search nodes and complete embeddings at both anchors',z)
 assert sorted(sum(z for n,z in v)for v in counts.values())==[0,3,6,6,6]
 assert state_counts=={72:3,70:12,'puncture':6} and got==target
 print('Three full-rank embeddings give the all-even signed orbit; twelve give 70 one-atom groups.')
 print('The rank-four case has the 9,7,...,7 puncture profile. The only other unrestricted profile with an invisible label repeats one singleton twice.')
 print('Every raw four-board formula of length 72 is all-even, or an elementary two-term enlargement of a 70-term star.')
if __name__=='__main__':main()
