"""Independently test the rooted three-board symmetry in every enumerated histogram."""
from itertools import permutations
from pathlib import Path
import sys

def audit(histograms):
    mappings=[]
    for p in permutations(range(3)):
        images=tuple(sum(((i>>(2-j))&1)<<(2-p[j]) for j in range(3)) for i in range(8))
        mappings.append((p[0],images))
    def move(h,images):
        v=[0]*8
        for i,j in enumerate(images):v[j]=h[i]
        return tuple(v)
    for canonical in histograms:
        for _,p in mappings:
            h=move(canonical,p)
            transformed=[(axis,move(h,im))for axis,im in mappings]
            best=min(x for i,x in transformed)
            positions={a for a,x in transformed if x==best}
            root=(-h[4],h[3])
            keys=sorted([root,(-h[2],h[5]),(-h[1],h[6])])
            rule=(h[0],-keys[2][0],-keys[1][0],keys[0][1],-keys[0][0],keys[1][1],keys[2][1],h[7])
            assert best==rule==canonical
            assert positions=={i for i,v in enumerate(keys)if v==root}
    print('Verified the histogram representative and all tied root positions under every board permutation.')

if __name__=='__main__':
    rows=[tuple(map(int,l.split(' / ')[0].split()[1:]))for l in Path(sys.argv[1]).read_text().splitlines() if l.startswith('case ')]
    assert len(rows)==5927
    audit(rows)
