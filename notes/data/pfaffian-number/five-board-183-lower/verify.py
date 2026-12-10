from collections import Counter
from pathlib import Path
from itertools import combinations,permutations,product
import argparse,json,os,subprocess
import numpy as np
from embeddings import P,C,F,H,T,single,forms,run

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
 exe=compile_cpp('Margins')
 for n,q in [(73,28),(182,70)]:
  with (work/f'degrees-{n}.txt').open('wb')as f:subprocess.run(exe+[str(n),str(q)],stdout=f,check=True)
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

WORDS=np.array(list(product(range(10),repeat=3)),dtype=int)
SITES=np.array(list(product(range(6),repeat=3)),dtype=int)
EVAL=np.prod(P[WORDS[:,None,:],SITES[None,:,:]],axis=2,dtype=int)

def solution(rows,target):
 m=rows.copy()%3;n=len(m);basis=np.eye(n,dtype=int);r=target.copy()%3;co=np.zeros(n,dtype=int);k=0
 for j in range(m.shape[1]):
  choices=np.flatnonzero(m[k:,j])
  if not len(choices):continue
  i=k+choices[0];m[[i,k]]=m[[k,i]];basis[[i,k]]=basis[[k,i]]
  s=m[k,j];m[k]=m[k]*s%3;basis[k]=basis[k]*s%3
  v=m[k+1:,j].copy();m[k+1:]=(m[k+1:]-v[:,None]*m[k])%3;basis[k+1:]=(basis[k+1:]-v[:,None]*basis[k])%3
  v=r[j];r=(r-v*m[k])%3;co=(co+v*basis[k])%3
  k+=1
  if k==n:break
 assert k==n and not np.any(r) and np.all((co@rows-target)%3==0)
 return co

def verify_73(raw):
 counts=Counter();runs=[]
 def inspect(x,anchor,fs,sol,Z,W):
  ids=list(sol);obs=np.array([Z[sol[i]]for i in ids]);m=np.array([forms[tuple(fs[i])]for i in ids])
  sig=H@m.T%3;table={tuple(z):y for y,z in zip(H,sig)}
  ix=np.flatnonzero(np.any(obs,axis=0))
  if len(table)==243:
   yy=np.array([table[tuple(v)]for v in obs.T])
   assert np.all(np.einsum('abci,aj,bk,cl->ijkl',yy.reshape(10,10,10,6),P,P,P)%3==1)
   atoms=yy[ix];lbl=[]
   for v in atoms:
    match=np.flatnonzero(np.all((P*v[0])%3==v,axis=1));assert len(match)==1;lbl.append(match[0])
   n=len(ix);counts[n]+=1
   if n==72:
    labels=np.column_stack([lbl,WORDS[ix]])
    assert all(sorted(np.bincount(col,minlength=10))==[6]*4+[8]*6 for col in labels.T)
   else:assert n==70
   return
  assert len(table)==81 and len(ix)==63
  null=np.flatnonzero(~np.any(fs,axis=0));assert len(null)==1
  heavy=null[0];assert x[heavy]in [9,10] and sorted(x)==([7]*9+[10]if x[heavy]==10 else [7]*8+[8,9])
  lookup={tuple(s*v%3):(i,s)for i,v in enumerate(P@m.T)if i!=heavy for s in (1,2)};assert len(lookup)==18
  ac=np.array([lookup[tuple(v)]for v in obs[:,ix].T]);a,c=ac.T;assert all(np.bincount(a,minlength=10)[np.arange(10)!=heavy]==7)
  ordinary=WORDS[ix];full=np.column_stack([a,ordinary])
  assert all(len(set(zip(full[:,i],full[:,j])))==63 for i,j in combinations(range(4),2))
  residual=(1-P[a].T@(c[:,None]*EVAL[ix]))%3
  assert np.all((residual-residual[0]*P[heavy,:,None])%3==0)
  good=np.ones(1000,dtype=bool)
  for i in range(3):
   deg=np.bincount(ordinary[:,i],minlength=10);assert sorted(deg)==[6]*7+[7]*3
   good&=deg[WORDS[:,i]]==6
  for i,j in combinations(range(3),2):good&=~np.isin(10*WORDS[:,i]+WORDS[:,j],10*ordinary[:,i]+ordinary[:,j])
  allowed=np.flatnonzero(good);assert len(allowed)==25
  co=solution(EVAL[allowed],residual[0]);assert np.count_nonzero(co)==7
  counts['star off one heavy label']+=1
 for x in raw[~np.any(raw[:,single],axis=1)]:
  total=0
  for a in range(2):
   n,st=run(x[C],a,inspect);total+=st['complete']
  runs.append(total)
 assert len(runs)==11 and counts=={70:24,72:6,'star off one heavy label':12}
 print('Length 73: 11 balanced degree orbits; 24 full-rank star groups, six full-rank even groups, 12 rank-four punctures.')
 print('Every puncture gives 63 distinct ordinary atoms that extend to an explicitly checked seven-term completion.')

def verify_182(raw):
 hist=[(int(z.split()[1]),int(z.split()[3]))for z in (ROOT/'signed-overlap.txt').read_text().splitlines()if z.startswith('overlap')]
 B=(T!=0).astype(int);nin=nstar=ntri=0;left=[]
 for full in raw[~np.any(raw[:,single],axis=1)]:
  x=full[C];nin+=1;L=B@x;survives=True;all_distinct=True
  ids=np.flatnonzero(L<=71);parent={i:i for i in ids};different=[]
  def root(i):
   while parent[i]!=i:i=parent[i]
   return i
  for i,j in combinations(ids,2):
   f,g=T[i],T[j];p=((f!=0)&(f==g))@x;n=((f*g!=0)&(f!=g))@x;loss=2*(L[i]+L[j]-140)
   plus=((f+g)%3!=0)@x;minus=(f!=g)@x
   diff=any(I!=70 and I-M>=p-loss and M>=n-loss and I>=p+n-loss and 140-I-M<=plus and 140-2*I+M<=minus for I,M in hist)
   same=n<=loss and plus>=70
   if not diff:all_distinct=False
   if not diff and not same:survives=False;break
   if not diff:parent[root(i)]=root(j)
   if not same:different.append((i,j))
  survives=survives and all(root(i)!=root(j)for i,j in different)
  assert survives==all_distinct
  if not survives:continue
  nstar+=1
  short=np.flatnonzero(L<=72);tri=[v for v in combinations(short,3)if not np.any(T[list(v)].sum(0)%3)]
  for q in tri:
   for i,j in combinations(q,2):
    f,g=T[i],T[j];assert ((f*g!=0)&(f!=g))@x>8
  if any(min(L[list(q)])<72 for q in tri):continue
  ntri+=1;forced={v for q in tri for v in q}
  # A 71 and a 72 cannot share 35 opposite occurrences.
  if any(((T[i]*T[j]!=0)&(T[i]!=T[j]))@x>=35 for i in np.flatnonzero(L==71)for j in np.flatnonzero(L==72)):continue
  span={0}
  for j in forced:
   v=sum(1<<i for i in np.flatnonzero(B[j]));span|={t^v for t in span}
  left.append((x,L,forced,1023 in span))
 assert (nin,nstar,ntri,len(left))==(956,19,8,5)
 # Among all 19 pair-compatible profiles, the U profile is the only even one.
 # The 71/72 and triangle exclusions also apply independently on every board.
 even=[x for x,l,f,h in left if np.all(x%2==0)]
 assert len(even)==1 and sorted(even[0])==[18]*9+[20]
 U=[(x,L,forced)for x,L,forced,_ in left if sorted(x)==[18]*9+[20]][0]
 assert len(U[2])==9 and all(U[1][j]==72 for j in U[2])
 final=[(x,L,forced)for x,L,forced,full in left if not full and sorted(x)!=[18]*9+[20]]
 assert len(final)==1
 x,L,forced=final[0];assert sorted(x)==[18]*8+[19,19] and len(forced)==5
 pairs=[]
 for i in np.flatnonzero(L==73):
  js=[int(j)for j in forced if (B[i]*B[j])@x==36];assert js;pairs.append(js)
 assert len(pairs)==8 and np.all(np.any(B[np.isin(L,[72,73])],axis=0))
 print('Length 182: 956 balanced candidate margins; 19 pass signed overlaps, also when equal-star identifications are allowed; eight pass the triangle test; five pass the 71/72 test.')
 print('Three of the five force even complementary margins, and the one-heavy U profile is covered by the nine-cut 184 bound.')
 print('Only (18 x 8,19,19) remains, with five required even cuts at length 72 and eight cuts at length 73.')
 print('Numbers of compulsory 36-position overlaps for the eight 73-cuts:',[len(v)for v in pairs])
 print('The 72/73 cuts cover every label, completing the duplicate-fiber contradiction.')

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,default=Path('work'));w=ap.parse_args().work.resolve();w.mkdir(exist_ok=True,parents=True)
 generate(w);os.chdir(w)
 verify_73(np.loadtxt('degrees-73.txt',dtype=int));verify_182(np.loadtxt('degrees-182.txt',dtype=int))
 print('Every unrestricted five-board formula in characteristic three needs at least 183 terms. The known upper bound is 184.')
if __name__=='__main__':main()
