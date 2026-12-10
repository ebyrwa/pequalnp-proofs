"""Check the binary grid and the eight normalized margin types in the two-extra-term case."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import os,subprocess,tempfile
ROOT=Path(__file__).resolve().parent
labels=[(1,)+z for z in product((1,-1),repeat=5) if z.count(-1)%2]
balanced=[j for j,c in enumerate(labels) if not sum(c)]
edges=list(combinations(range(6),2))
cuts=[{j for j,c in enumerate(labels) if sum(c[i]*(-1 if i in e else 1) for i in range(6))%3}for e in edges]

def binary_span(words):
    space={0}
    for w in words:space|={w^y for y in space}
    return space

def grid():
    heavy=balanced[0];c=labels[heavy]
    left=[i for i,a in enumerate(c) if a>0];right=[i for i,a in enumerate(c) if a<0]
    cross=[edges.index(tuple(sorted((a,b)))) for a,b in product(left,right)]
    other=[]
    for a,b in product(left,right):
        z=tuple(-v if i in (a,b) else v for i,v in enumerate(c))
        other.append(labels.index(tuple(v*z[0] for v in z)))
    assert sorted(other+[heavy])==balanced
    masks=[sum(int(j in cuts[e])<<i for i,e in enumerate(cross)) for j in other]
    for i,m in enumerate(masks):
        assert m==sum(int((i//3==j//3)^(i%3==j%3))<<j for j in range(9))
    space=binary_span(masks)
    assert len(space)==16 and all(v.bit_count()%2==0 for v in space)
    assert sum(all((v&w).bit_count()%2==0 for w in space) for v in space)==1
    # A rank-at-most-two system of column differences must use row flags only
    # or column flags only if its evaluation vector at every cell is nonzero.
    for a,b in product(space,repeat=2):
        if (a|b)!=511:continue
        rows=[tuple(((a>>i)&1,(b>>i)&1) for i in range(k,k+3)) for k in (0,3,6)]
        assert len(set(rows))==1 or all(len(set(row))==1 for row in rows)
    assert not any(all((m&y).bit_count()==2 for m in masks) for y in range(512))
    print('Nine grid cuts have binary rank four, a nondegenerate dot product, and no 0/1 solution to the uniform-two equations.')

def raw_types():
    # Subtract 25(u-3) from each balanced margin to work at u=3.
    with tempfile.TemporaryDirectory() as folder:
        program=Path(folder)/'axes'
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3',str(ROOT/'axes.cpp'),'-o',str(program)],check=True)
        lines=subprocess.check_output([program,'882','352'],text=True).splitlines()
    stats=Counter()
    for row in lines:
        x=list(map(int,row.split()))
        occupied={j for j,v in enumerate(x) if v}
        sing=occupied-set(balanced)
        if len(sing) in range(1,5):continue
        tight=[c for c in cuts if sum(x[j] for j in c)==352]
        space=binary_span([sum(int(j in c)<<k for k,c in enumerate(tight)) for j in occupied])
        if sing:
            assert occupied<=set().union(*tight)
        else:
            assert (1<<len(tight))-1 not in space
        stats[bool(sing)]+=1
    assert len(lines)==18 and stats=={False:5,True:3}
    print('18 raw margin orbits at two extra terms. All five pure normalized orbits fail the even-parameter parity test. All three mixed orbits cover every occupied label by a tight cut.')

if __name__=='__main__':
    grid();raw_types()
    print('At least 250u+132 terms for odd u and 250u+133 for even u. In particular, h8 >= 2882 and h9 >= 7206.')
