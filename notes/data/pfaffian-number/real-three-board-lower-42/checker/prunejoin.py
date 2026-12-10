from staging import *
cases,rawrefs,answers,coll = references()
counts=Counter();raw=defaultdict(set);patterns=Counter();rows=[]
for s in Path('binarytuples.in').read_text().splitlines():
 q,*ids=map(int,s.split());k,h,e=cases[q]
 if not permit([ax[i]for i in ids],h,strong(h)):continue
 raw[k].add(tuple(ids));patterns[q]+=1;rows.append([q,*ids])
print('joined roots',sum(map(len,raw.values())),'hist',len(raw),'per histogram',sorted((k,len(v))for k,v in raw.items()))
Path('binaryrem.json').write_text(json.dumps(rows,separators=(',',':')))
