from mixed_witness import *
def coset_reps(H):
    seen=set();res=[]
    for i,p in enumerate(images):
        if tuple(p) in seen:continue
        res.append(i)
        for h in H:seen.add(tuple(p[images[h]]))
    assert len(seen)==720 and len(res)*len(H)==720
    return res
autos=automorphisms()
orders={o for o,h in autos}
pure=[h for o,h in autos if o==tuple(range(4))]
seen=set(); reps=[]
for o in permutations(range(4)):
    if o in seen:continue
    reps.append(o);seen.update(tuple(s[j]for j in o)for s in orders)
assert len(seen)==24
print('full stabilizer',len(autos),'pure',len(pure),'board representatives',reps)
with open(D/'even-full.in','w')as f:
    for z in raw[:720]:print(*z,file=f)
    for z in raw[790:]:print(*z,file=f)
    print(len(reps),file=f)
    n=0
    for o in reps:
        H=pure.copy();lists=[]
        for j in o:
            opt=coset_reps({a[j] for a in H});lists.append(opt);H=[a for a in H if a[j]==0]
        assert len(H)==1
        n+=prod(map(len,lists));print('coset sizes',list(map(len,lists)))
        print(*o,file=f)
        for opt in lists:print(len(opt),*opt,file=f)
    print('labelled supports',n)
