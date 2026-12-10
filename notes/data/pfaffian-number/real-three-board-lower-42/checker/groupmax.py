from pathlib import Path
from collections import defaultdict
import json,struct
cases=json.loads(Path('ref.json').read_text())[0];G={}
with open('all.bin','rb')as f:
 while buf:=f.read(68):
  q=struct.unpack_from('<I',buf)[0];seq=list(buf[4:]);z=G.get(q)
  if z is None:G[q]=(list(seq),list(seq));continue
  a,b=z
  for j,v in enumerate(seq):
   if v<a[j]:a[j]=v
   if v>b[j]:b[j]=v
ref=json.loads(Path('live.json').read_text())
with open('ranges.in','w')as f:
 print(len(ref),file=f)
 for q,a,i,ids in ref:
  zs=[G[k]for k in ids if k in G]
  if not zs:raise RuntimeError('missing raw roles')
  print(q,a,i,*(min(v[0][j]for v in zs)for j in range(64)),*(max(v[1][j]for v in zs)for j in range(64)),file=f)
