"""Couple the raw row domains to every tight child's labeled cut margins."""
from functools import cache
from itertools import permutations
import verify as v
G=[tuple(v.columns.index(tuple(c[g[0]]*c[k] for k in g)) for c in v.columns) for g in permutations(range(6))]

@cache
def projections(work,n,q):
    raw=[tuple(map(int,line.split())) for line in v.run(work/'axes',[str(n),str(q)])]
    return {tuple(x[j] for j in g) for x in raw for g in G}

def build(work,Q,axes,db,pair,extra=0):
    a,b=pair
    xs=[axes[a],axes[b]]
    domains={};adj={};obs={};inequalities=[]
    def node(k,ls):
        domains[k]=ls;adj[k]=[]
    def edge(p,s,f,g):
        adj[p].append(s);adj[s].append(p)
        obs[p,s]=[f(x) for x in domains[p]];obs[s,p]=[g(x) for x in domains[s]]
    def mass(x,c):return sum(x[k] for k in c)
    for t,(i,j) in enumerate(((a,b),(b,a))):
        for k,d in enumerate(axes[i]):
            opts=v.singleton_rows(d,axes[j]) if v.single[k] else db[j,d]
            node((t,k),opts)
    for i in range(16):
        for j in range(16):
            edge((0,i),(1,j),lambda x:x[j],lambda y:y[i])
    active=[[],[]];mid=v.step(Q)
    for t,x in enumerate(xs):
        for i,c in enumerate(v.cuts):
            n=mass(x,c)
            if n>mid+extra:continue
            k=(t,16+i);opp=xs[1-t]
            opts=[p for p in projections(work,n,Q) if all(y<=z for y,z in zip(p,opp))]
            # Independent coordinate ranges from permitted opposite rows.
            for j in range(16):
                allow={mass(line,c) for line in domains[1-t,j]}
                opts=[p for p in opts if p[j] in allow]
            if not opts:return None
            node(k,opts);active[t].append(i)
            for j in range(16):
                edge(k,(1-t,j),lambda x:x[j],lambda y:mass(y,c))
    for i in active[0]:
        for j in active[1]:
            edge((0,16+i),(1,16+j),lambda x:mass(x,v.cuts[j]),lambda y:mass(y,v.cuts[i]))
    for i,c in enumerate(v.cuts):
        if i in active[0]:continue
        for j,d in enumerate(v.cuts):
            if j in active[1]:continue
            terms=[((0,k),[mass(row,d) for row in domains[0,k]]) for k in c]
            inequalities.append((Q,terms))
    if any(not d for d in domains.values()):return None
    keys=sorted(domains);index={k:i for i,k in enumerate(keys)}
    lines=[[len(keys)]]
    for k in keys:
        ns=adj[k];lines.append([len(ns),len(domains[k])]);lines.append([index[n] for n in ns])
        lines.extend(zip(*(obs[k,y] for y in ns)))
    lines.append([len(inequalities)])
    for q,terms in inequalities:
        lines.append([q,len(terms)])
        for k,h in terms:lines.append([index[k],*h])
    return lines

