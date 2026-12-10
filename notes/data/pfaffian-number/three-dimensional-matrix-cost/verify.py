"""Replay the projective-line certificates and the four-dimensional example."""
from fractions import Fraction as F
from itertools import product
from vertices import LABELS, symmetry, vertices


POINTS = LABELS+[(0,0,1)]
LINES = {tuple(i for i,p in enumerate(POINTS) if sum(a*b for a,b in zip(f,p))%3==0)
         for f in product(range(3),repeat=3) if next((a for a in f if a),0)==1}
COVERS = [
    [(9,10,11,12,1)],
    [(9,10,11,12,'1/2')],
    [(9,10,11,12,'1/2'),(2,5,8,9,'1/2')],
    [(0,5,7,11,'1/2'),(2,5,8,9,'1/2'),(1,3,8,11,'1/2')],
    [(0,5,7,11,'3/20'),(0,4,8,10,'1/10'),(2,5,8,9,'1/10'),
     (1,4,7,9,'1/10'),(1,5,6,10,'3/20'),(2,3,7,10,'3/20')],
    [(9,10,11,12,'1/2'),(2,5,8,9,'1/4')],
    [(0,5,7,11,'1/3'),(2,5,8,9,'1/6'),(2,4,6,11,'1/3'),(1,3,8,11,'1/3')],
    [(0,5,7,11,'1/15'),(0,4,8,10,'1/15'),(2,5,8,9,'1/15'),
     (1,4,7,9,'1/15'),(2,4,6,11,'1/15'),(1,5,6,10,'1/15'),
     (2,3,7,10,'1/15'),(1,3,8,11,'1/15')]]


def main():
    reps=vertices(symmetry())
    assert len(LINES)==13 and len(reps)==len(COVERS)==8
    for (v,size),cover in zip(reps,COVERS):
        capacity=[F(0)]*13
        total=F(0)
        for *line,weight in cover:
            assert tuple(line) in LINES
            w=F(weight)
            assert w>0
            for j in line:
                capacity[j]+=w
            total+=w
        assert all(y>=x for y,x in zip(capacity,v))
        assert total<=sum(v)-1
        print(f"Orbit size {size:3d}, cover mass {total}, remaining mass {sum(v)-total}")
    p1=[(1,0),(1,1),(1,2),(0,1)]
    atoms=[(a*c,a*d,b*c,b*d)for (a,b),(c,d) in product(p1,repeat=2)]
    supports=[]
    for f in product(range(3),repeat=4):
        if (f[0]+f[3])%3==1:
            supports.append(sum(sum(x*y for x,y in zip(f,m))%3!=0 for m in atoms))
    assert len(set(atoms))==16 and min(supports)==9 and set(supports)=={9,12}
    print("The rank-four example has scalar minimum 9 and matrix cost at most 16 at d=2.")


if __name__=='__main__':
    main()
