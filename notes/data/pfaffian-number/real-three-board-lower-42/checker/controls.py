from pathlib import Path
from collections import Counter
from itertools import product
import os,subprocess,tempfile
ROOT=Path(__file__).resolve().parent
sandbox=tempfile.TemporaryDirectory()
D=Path(sandbox.name)
w=[tuple(map(int,l.split()))for l in (ROOT/'formula45.txt').read_text().splitlines()]
S=33047
def write(c,terms):
 h=Counter(tuple(S>>l&1 for l in row[:3]) for row in terms)
 e=Counter(tuple(S>>l&1 for l in row[:3]) for row in terms if row[3]%2==0)
 rows=[]
 for a in range(3):
  if a==c:continue
  b=3-a-c;v=[[0]*16 for _ in range(6)]
  for row in terms:
   v[5][row[a]]+=1
   if S>>row[c]&1:v[2*(row[3]%2==0)+(S>>row[b]&1)][row[a]]+=1
  for i in range(16):v[4][i]=5 # explicit upper pair capacity for the test only
  assert all(sum(1 for row in terms if row[a]==i and row[b]==j)<=5 for i in range(16)for j in range(16))
  rows.append(sum(v,[]))
 return rows,h[1,1,1],e[1,1,1]
allr=[];tests=[]
for c in range(3):
 for side in range(3):
  # Split a signed unit into 3 and -2 at the same triple in a distinct projected color.
  remaining=[j for j in range(3)if j!=c]; found=[]
  for ix,row in enumerate(w):
   if not(S>>row[c]&1)or abs(row[3])!=1:continue
   a,b=remaining;q=(S>>row[a]&1)+2*(S>>row[b]&1)
   if q!=side:continue
   t=w[:ix]+w[ix+1:]+[(*row[:3],3*row[3]),(*row[:3],-2*row[3])]
   try:rs,h,e=write(c,t)
   except AssertionError:continue
   masks=[3,3,3,3];masks[side]=7;tests.append((masks,h,e,len(allr),len(allr)+1));allr+=rs;break
with (D/'fullroles.in').open('w')as f:
 print(len(allr),file=f)
 for r in allr:print(*r,file=f)
with (D/'fulltests.in').open('w')as f:
 print(len(tests),file=f)
 for m,h,e,a,b in tests:print(*m,h,e,file=f)
 print(len(tests),file=f)
 for i,(_,_,_,a,b)in enumerate(tests):print(i,a,b,file=f)
assert len(tests)==9
exe=D/('fullsigned.exe' if os.name=='nt' else 'fullsigned')
subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',str(ROOT/'fullsigned.cpp'),'-o',str(exe)],check=True)
res=subprocess.run([str(exe)],cwd=D,capture_output=True,text=True,check=True)
assert '9 / 9 incl 0 unresolved' in res.stderr
assert len(res.stdout.splitlines())==9
print('PASS: nine direct signed tests with a 3 and a -2 replacing a unit. Every test found a witness.')
sandbox.cleanup()
