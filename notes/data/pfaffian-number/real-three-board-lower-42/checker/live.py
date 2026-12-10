from staging import *
cases,rawrefs,answers,coll = references()
live=set();hCounts=Counter()
for k,(h,axes)in enumerate(data['cases']):
 req=strong(h)
 if req is None:continue
 E={j for j,(i,u,e)in enumerate(cases)if i==k and all(e[1<<(2-j)]==0 for j in req)}
 querySets=[defaultdict(set)for a in range(3)]
 for a,ids in enumerate(axes):
  for i in ids:
   for q in coll[k][a,i]&E:querySets[a][q].add(i)
 for q in set.intersection(*(set(z)for z in querySets)):
  ids=[set()for _ in range(3)]
  for triple in product(*(z[q]for z in querySets)):
   if not permit([ax[i]for i in triple],h,req):continue
   for a,i in enumerate(triple):ids[a].add(i)
  if not ids[0]:continue
  for a in range(3):
   for i in ids[a]:live.add((q,a,i))
  hCounts[k]+=1
print('live h,e',hCounts,'records',len(live),flush=True)
refs={(q,a,i):[r for r in rs if answers[r]]for q,a,i,rs in rawrefs if(q,a,i)in live}
i2r=defaultdict(set)
for (q,a,i),rs in refs.items():i2r[cases[q][0]].update(rs)
print('live queries',sorted((a,len(q))for a,q in i2r.items()),'total',len(set.union(*i2r.values())))
Path('live.json').write_text(json.dumps([[q,a,i,rs]for(q,a,i),rs in refs.items()],separators=(',',':')))
Path('selector.in').write_text('\n'.join(map(str,sorted(set.union(*i2r.values())))))
