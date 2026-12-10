from dual import pivots
from algebra import *
def proj(a):
    loc=np.flatnonzero(a);return (a*int(a[loc[0]])%3).astype(np.int8).tobytes()if len(loc)else bytes(len(a))
def spaces(q,extra,stats=False):
    r,v=quotient(q.T,PAIR);zero=bytes(v.shape[1])
    classes={}
    for i,row in enumerate(v):classes.setdefault(proj(row),[]).append(i)
    inside=classes.pop(zero,[]);keys=list(classes);counts=[len(classes[k])for k in keys];ix={k:i for i,k in enumerate(keys)}
    arr=np.array([np.frombuffer(k,dtype=np.int8)for k in keys]);opt={};dim=r+extra
    if extra==1:
        for key,ids in classes.items():
            inds=inside+ids
            if len(inds)>=dim and len(pivots(PAIR[inds]))==dim:opt[key]=inds
    else:
        for j,a in enumerate(arr):
            sumv=(arr[j+1:]+a)%3;diff=(arr[j+1:]-a)%3
            for p,vv in enumerate((sumv,diff)):
                if len(vv):vv[:]=vv*vv[np.arange(len(vv)),np.argmax(vv!=0,axis=1)][:,None]%3
            for t,(b,c)in enumerate(zip(sumv,diff),start=j+1):
                ids=sorted(i for i in(j,t,ix.get(b.tobytes(),-1),ix.get(c.tobytes(),-1))if i>=0)
                if ids[:2]!=[j,t]or len(inside)+sum(counts[i]for i in ids)<dim:continue
                cols=inside+sum((classes[keys[i]]for i in ids),[])
                if len(pivots(PAIR[cols]))==dim:opt[tuple(ids)]=cols
    return r,list(opt.values())
