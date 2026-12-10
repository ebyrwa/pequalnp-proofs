"""Lift the 96 ternary cuts and replay the integer 28-term obstruction."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,permutations,product
from pathlib import Path
import json
from earlier import branch

root=Path(__file__).resolve().parent
cols=[(1,*v)for v in product((1,-1),repeat=5)if v.count(-1)%2]
def support(w,prime):
    return sum((bool(z%3)if prime else bool(z))<<j for j,v in enumerate(cols)
                for z in [sum(a*b for a,b in zip(v,w))])
def minimal(masks):
    keep=set()
    for m in sorted(masks,key=int.bit_count):
        if not any(s&m==s for s in keep):keep.add(m)
    return keep
def run():
    import argparse,os,subprocess,tempfile
    from fourteen import check
    parser=argparse.ArgumentParser()
    parser.add_argument('--regenerate',action='store_true')
    args=parser.parse_args()
    supports=json.loads((root/'fourteen.json').read_text())
    if args.regenerate:
        with tempfile.TemporaryDirectory() as td:
            binary=Path(td)/'fourteen'
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',str(root/'fourteen_all.cpp'),'-o',str(binary)],check=True)
            raw=subprocess.check_output([str(binary),'0','14'],text=True)
            generated=sorted([list(map(int,v.split(',')))for v in l.split()[1:]] for l in raw.splitlines()if l.startswith('shape '))
            assert generated==supports
            print('The C++ enumeration regenerated all 52 fourteen-pair supports.')
    check(supports)
    cert=json.loads((root/'char3-27-branch.json').read_text())
    cuts=set(cert['cuts'])
    ter=minimal({support(w,True)for w in product((-1,0,1),repeat=6)if sum(w)%3})
    assert ter==cuts and len(cuts)==96
    lifts={}
    # Select the shortest integral separator among the bounded covectors.
    for w in product(range(-3,4),repeat=6):
        if not sum(w)%3 or next(q for q in w if q)<0:continue
        m=support(w,False)
        if m in cuts and (m not in lifts or sum(map(abs,w))<sum(map(abs,lifts[m]))):lifts[m]=w
    assert set(lifts)==cuts and all(sum(w)%3 and support(w,False)==m for m,w in lifts.items())
    for T in combinations(range(16),3):
        m=sum(1<<i for i in T);assert any(c&m==0 for c in cuts)
    special=[tuple(-1 if j in e else 1 for j in range(6)) for e in combinations(range(6),2)]
    ordinary=[support(w,False)for w in special]
    B=[i for i,a in enumerate(cols)if a.count(-1)==3]
    assert set(ordinary)<=cuts and all(sum(w)==2 for w in special)
    assert all(sum(m>>i&1 for m in ordinary)==5+(i in B)for i in range(16))
    assert all(sum((m>>i)&(m>>j)&1 for m in ordinary)==2 for i,j in combinations(B,2))
    # Recheck that the eight labeled rare-type cases exhaust both singleton and balanced choices.
    allrare=set()
    for p in permutations(range(6)):
        g=[cols.index(tuple(v[j]*v[p[0]]for j in p))for v in cols]
        for e in cert['cases']:allrare.add(tuple(sorted(g[j]for j in e['rare'])))
    assert allrare=={a for n in range(3)for a in combinations_with_replacement(range(16),n)}
    leaves=sum(branch(e,cert['cuts'])for e in cert['cases'])
    print('96 minimal ternary cuts, all with integer zero-pattern lifts.')
    print('Shortest lift norms by cut size:',sorted(Counter((m.bit_count(),sum(map(abs,w)))for m,w in lifts.items()).items()))
    print('560 triples excluded; 15 exact blocks; eight rare-label classes;',leaves,'integer branches.')
    print('PASS: a tensor congruent to a nonzero scalar times the target modulo three requires at least 4, 10, 28 terms on one, two, three boards.')
if __name__=='__main__':run()
