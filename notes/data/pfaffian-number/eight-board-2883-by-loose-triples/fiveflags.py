"""Enumerate possible light matchings on the five cuts missing both heavy labels."""
from general import *
from geometry import subcode
from collections import defaultdict
def transforms(x):
    return [(g,np.array([v.cuts.index(tuple(sorted(g[list(c)]))) for c in v.cuts])) for g in G16 if np.array_equal(np.asarray(x)[g],x)]
def flag_sequences(u,x,y):
    tight=np.array([k for k,c in enumerate(v.cuts) if sum(x[j] for j in c)==100*u+52])
    active=np.flatnonzero(x)
    C=subcode(tight,active)
    rank=len(C).bit_length()-1
    proj=next(pos for pos in combinations(range(len(tight)),rank) if len({tuple((z>>i)&1 for i in pos) for z in C})==len(C))
    coeffs=[]
    for i in range(len(tight)):
        coeffs.append(next(k for k in range(1<<rank) if all(((z>>i)&1)==(sum((z>>b)&1 for a,b in enumerate(proj) if (k>>a)&1)%2) for z in C)))
    cols,pats=options(u,x,y)
    if not cols:return [],tight
    patterns=[]
    for j in B:
        patterns.append({sum(int(sum(z[c] for c in v.cuts[e])==10*u+4)<<i for i,e in enumerate(tight)) for z in cols[j]})
    flagmasks=[sum(a<<i for i,a in enumerate(f)) for f in flags]
    reverse={v:j for j,v in enumerate(flagmasks)};reverse.update({v^1023:j for j,v in enumerate(flagmasks)})
    output=[]
    for chosen in product(flagmasks,repeat=rank):
        combo=[0]
        for m in chosen:combo.extend([z^m for z in combo])
        vec=[reverse.get(combo[k]) for k in coeffs]
        if None in vec:continue
        if any(sum(flags[h][j]<<i for i,h in enumerate(vec)) not in perm for j,perm in enumerate(patterns)):continue
        output.append(tuple(vec))
    return output,tight
def index_relations(u=3,a=4,b=4):
    xs=list_axes(u,2);x,y=xs[a],xs[b]
    seq,T=flag_sequences(u,x,y);seq2,S=flag_sequences(u,y,x)
    print('seq',len(seq),len(seq2),'tight edges',T,S,flush=True)
    match=[set(k for k,c in enumerate(v.cuts) if not any(v.columns[B[i]] and B[i] in c for i in range(10) if f[i])) for f in flags]
    assert all(len(c)==3 for c in match)
    def matrix(f,V):return tuple(tuple(k in match[z] for k in V) for z in f)
    cls=defaultdict(list);rev=defaultdict(list)
    for i,p in enumerate(seq):cls[matrix(p,S)].append(i)
    for i,p in enumerate(seq2):rev[tuple(zip(*matrix(p,T)))].append(i)
    pairs=sum(len(z)*len(rev[k]) for k,z in cls.items())
    print('compatible vectors',pairs,'adjacency kinds',sum(k in rev for k in cls),
        'edge counts',Counter(sum(sum(row) for row in k) for k in cls if rev[k]),flush=True)
    return xs,seq,seq2,T,S,cls,rev,match
if __name__=='__main__':index_relations(*map(int,sys.argv[1:]))
