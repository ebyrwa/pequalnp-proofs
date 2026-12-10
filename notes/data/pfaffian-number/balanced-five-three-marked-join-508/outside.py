"""Prove that 162 terms must remain after removing any one balanced marked label."""
from geometry import *
from collections import Counter
heavy=0
sides=[np.flatnonzero(B[heavy]==s).tolist() for s in (1,-1)]
other=[]
for a,b in product(*sides):
    x=B[heavy].copy();x[[a,b]]*=-1
    other.append(labels.index(tuple(x*x[0])))
grid=[edges.index(tuple(sorted((a,b)))) for a,b in product(*sides)]
rook=np.array([[(i//3==j//3)^(i%3==j%3) for j in range(9)]for i in range(9)])
assert np.array_equal(A[np.ix_(grid,other)],rook)
forms=F[np.ix_(grid,other)]
overlap=[tuple(map(int,line.split()[1:4:2])) for line in (ROOT/'signed-overlap.txt').read_text().splitlines() if line.startswith('overlap')]
assert (70,0) in overlap

def grids(t):
    slack=4*t-630
    group=[tuple(3*(p[j%3] if flip else p[j//3])+(q[j//3] if flip else q[j%3]) for j in range(9)) for p,q,flip in product(permutations(range(3)),permutations(range(3)),(0,1))]
    seen=set()
    for chosen in combinations(range(slack+8),8):
        bounds=(-1,*chosen,slack+8)
        E=tuple(b-a-1 for a,b in zip(bounds,bounds[1:]))
        if E in seen:continue
        seen.update(tuple(E[i] for i in g) for g in group)
        cells=[350-2*t+sum(E[(i//3)*3:(i//3+1)*3])+sum(E[i%3::3])-E[i] for i in range(9)]
        if any(v%2 or v<0 for v in cells):continue
        x=np.array(cells)//2
        assert sum(x)==t and np.array_equal(rook@x,70+np.array(E))
        yield x

def pass_pairs(x):
    sizes=rook@x
    for i,j in combinations(np.flatnonzero(sizes<=71),2):
        f,g=forms[i],forms[j]
        same=int(((f!=0)&(f==g))@x);opp=int(((f*g!=0)&(f!=g))@x)
        excess=2*(sizes[i]+sizes[j]-140)
        plus=int(((f+g)%3!=0)@x);minus=int((f!=g)@x)
        if not any(I-N>=same-excess and N>=opp-excess and I>=same+opp-excess
                   and 140-I-N<=plus and 140-2*I+N<=minus for I,N in overlap):return False
    return True

def bad_triangle(x):
    sizes=rook@x
    for inds in combinations(range(9),3):
        f=forms[list(inds)]
        if sorted(sizes[list(inds)])!=[70,72,72] or np.any(f.sum(0)%3):continue
        if all(int(((a*b!=0)&(a!=b))@x)>8 for a,b in combinations(f,2)):
            return True
    return False

def check():
    for t,want in zip(range(158,162),[(1,0),(11,0),(71,0),(382,3)]):
        xs=list(grids(t));left=[x for x in xs if pass_pairs(x)]
        assert (len(xs),len(left))==want and all(bad_triangle(x) for x in left)
        print('Outside terms',t,'integer grid orbits',len(xs),'after pair screen',len(left),'after triangle screen',0)
    deg=np.bincount([w[0]for w,c in five()])
    assert sum(deg)-max(deg)==162
    print('The minimum number outside a specified balanced label is 162 on a pure marked axis.')
