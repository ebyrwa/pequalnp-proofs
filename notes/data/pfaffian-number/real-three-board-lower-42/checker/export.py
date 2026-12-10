from staging import *
P = plan()
Q={};refs={}
with open('queries.in','w')as f:
 for id,(k,h,e,R)in enumerate(P):
  for a,w in enumerate(R):
   b=1<<(2-a)
   hh=tuple(h[i]for t in [0,1]for i in range(8)if bool(i&b)==bool(t))
   ee=tuple(e[i]for t in [0,1]for i in range(8)if bool(i&b)==bool(t))
   for j,o in w:
    key=(hh,ee,j,o)
    if key not in Q:Q[key]=len(Q)
    refs.setdefault((id,a,j),[]).append(Q[key])
 print(len(Q),file=f)
 for (hh,ee,j,o),i in Q.items():print(i,*hh,*ee,*X[j],*o,file=f)
with open('ref.json','w')as f:json.dump([[[k,h,e]for k,h,e,R in P],[[*key,v]for key,v in refs.items()]],f,separators=(',',':'))
