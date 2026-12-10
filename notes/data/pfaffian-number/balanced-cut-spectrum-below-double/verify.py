"""Check the one-board incidence data with standard-library Python."""
from collections import Counter
from itertools import combinations, product

# The balanced hyperplane is identified with F3^5 by its first five entries.
B = [tuple(x % 3 for x in ((1,) + v)) for v in product((1,-1),repeat=5) if v.count(-1)==3]
U = (1,)*6
def dot(a,v):
    return sum(x*y for x,y in zip(a,v))%3
def direction(a,b):
    if a==0:
        return (0,0) if b==0 else (0,1)
    return (1,a*b%3)
def norm(v):
    k=next((x for x in v if x),1)
    return tuple(k*x%3 for x in v)
def main():
    forms=list(product(range(3),repeat=5))
    code={f:tuple(dot(f,b) for b in B) for f in forms}
    assert len(set(code.values()))==243
    w=Counter(sum(bool(x)for x in code[f]) for f in forms if dot(f,U)==1)
    assert w=={4:15,7:60,10:6}
    ordinary=[]
    for i,j in combinations(range(6),2):
        ordinary.append(tuple(-(x[i]+x[j])%3 for x in B))
    assert len(set(ordinary))==15
    assert set(ordinary)=={code[f] for f in forms if dot(f,U)==1 and sum(map(bool,code[f]))==4}
    twosums={tuple(-(a+b)%3 for a,b in zip(v,w))for v in ordinary for w in ordinary}
    differences={tuple((a-b)%3 for a,b in zip(v,w))for v in ordinary for w in ordinary}
    assert twosums=={code[f]for f in forms if dot(f,U)==1 and sum(map(bool,code[f]))<8}
    assert differences=={code[f]for f in forms if dot(f,U)==0 and sum(map(bool,code[f]))<8}
    # Independence of every three balanced points implies that a plane
    # of vector dimension at most two contains no more than two labels.
    for a,b,c in combinations(B,3):
        assert all(tuple((j*x+k*y)%3 for x,y in zip(a,b))!=c for j,k in product(range(3),repeat=2))
    assert min(sum(bool(x) for x in code[f]) for f in forms if any(f))==4
    lines={norm(f) for f in forms if any(f)}
    spaces={}
    for f,g in combinations(lines,2):
        plus=norm(tuple((x+y)%3 for x,y in zip(f,g)))
        minus=norm(tuple((x-y)%3 for x,y in zip(f,g)))
        spaces.setdefault(tuple(sorted((f,g,plus,minus))),(f,g))
    assert len(spaces)==1210
    dims=Counter()
    exceptional=0
    seven_spaces=0
    for f,g in spaces.values():
        ds=Counter(direction(x,y)for x,y in zip(code[f],code[g]))
        n=10-ds.pop((0,0),0)
        dims[n]+=1
        assert n>=6
        target=direction(dot(f,U),dot(g,U))
        if n==6 and target!=(0,0):
            assert target not in ds and sorted(ds.values())==[2,2,2]
            exceptional+=1
        if n==7 and target!=(0,0):
            dirs=[(0,1),(1,0),(1,1),(1,2)]
            assert ds[target]==1 and sorted(ds[d] for d in dirs if d!=target)==[0,3,3]
            seven_spaces+=1
    assert exceptional==dims[6]==15 and seven_spaces==dims[7]==60
    print("Detecting forms normalized to one:",dict(sorted(w.items())))
    print("All two-dimensional local spaces by support:",dict(sorted(dims.items())))
    print("Six-site spaces that detect the target:",exceptional)
    f=lambda x:-(x[0]+x[1])%3
    g=lambda x:-(x[2]+x[3])%3
    j=lambda x:-(x[0]+x[2])%3
    q=lambda x,y:-(f(x)*f(y)+g(x)*g(y))%3
    q31=lambda x,y:-(f(x)*f(y)+j(x)*j(y))%3
    q112=lambda x,y,z:-(f(x)*f(y)*f(z)+g(x)*g(y)*g(z))%3
    assert f(U)==g(U)==j(U)==q(U,U)==q31(U,U)==q112(U,U,U)==1
    assert sum(bool(q31(x,y))for x,y in product(B,repeat=2))==31
    assert sum(bool(q112(x,y,z))for x,y,z in product(B,repeat=3))==112
    seven=lambda x:-(f(x)+j(x))%3
    assert seven(U)==1 and sum(bool(seven(x))for x in B)==7
    assert sum(bool(f(x) or g(x))for x in B)==6
    assert sum(bool(q(x,y))for x,y in product(B,repeat=2))==28
    assert any((f(x)*g(y)-f(y)*g(x))%3 for x,y in product(B,repeat=2))
    print("Four-, six-, seven-, 28-, 31- and 112-hit witnesses passed.")
if __name__=="__main__":
    main()
