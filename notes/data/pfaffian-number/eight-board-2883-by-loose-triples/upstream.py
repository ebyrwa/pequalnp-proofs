"""Rebuild the two-heavy pair tables from raw degrees and tight child profiles."""
import json
import numpy as np
from general import test
from edgeclasses import solve_edges, transforms
from fiveflags import A,B,flags,ROOT,v
from multi import report
from materialize import specified

def main():
    u=11
    xs,yes,unknown=test(u,2,500)
    assert len(xs)==8
    assert sorted(xs[3][i] for i in B)==[288]*9+[290]
    assert sorted(xs[4][i] for i in B)==[288]*8+[289]*2
    assert all(sum(xs[k][j] for j in B)==2882 for k in (3,4))
    assert all(3 in pair or pair==(4,4) for pair in yes+unknown)
    solve_edges(u,4)
    result=json.loads((ROOT/'edge-11-4.json').read_text())
    assert len(result['seq'])==1996 and len(result['edges'])==720
    edges,triples=report(u,4)
    assert len(edges)==16 and triples==4096
    a,b=917,1810
    assert (a,b) in edges
    specified(u,4,a,b,0,1)
    base=np.loadtxt(ROOT/f'material-{a}-{b}/tables.dat',dtype=int,ndmin=2).reshape(-1,10,10)
    assert len(base)==2
    G=[tuple(B.index(k) for k in g[B]) for g,h in transforms(xs[4])]
    tables={tuple(m[np.ix_(g,h)].flatten()) for m in base for g in G for h in G}
    assert len(tables)==32
    seq={tuple(row):i for i,row in enumerate(result['seq'])}
    H=A[result['T']]
    def incidence(m):
        rows=H@m
        assert set(rows.flatten())=={114,116}
        return seq[tuple(flags.index(tuple(x==114)) for x in rows)]
    reached=set()
    for row in tables:
        m=np.array(row).reshape(10,10)
        reached.add((incidence(m),incidence(m.T)))
    assert reached==edges
    ordered=sorted(tables)
    (ROOT/'actual-tables.txt').write_text(''.join(' '.join(map(str,row))+'\n' for row in ordered))
    print("Every viable directed flag pair is a relabeling of the tested pair. Exactly 32 labeled integer tables remain.")
if __name__=='__main__':main()
