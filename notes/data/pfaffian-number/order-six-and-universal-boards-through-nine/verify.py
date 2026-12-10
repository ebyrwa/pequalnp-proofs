"""Replay the integral identities and the signed-determinant counting certificates."""
from functools import cache
from itertools import combinations, combinations_with_replacement, product
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / "residue-bound"
spec = importlib.util.spec_from_file_location("residues", SOURCES / "verify.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def identities():
    target = (1,) * 6
    for edge, cut in zip(v.edges, v.cuts):
        row = tuple(-1 if k in edge else 1 for k in range(6))
        assert sum(row) == 2
        values = [sum(a*b for a,b in zip(row, col)) for col in v.columns]
        assert {i for i,x in enumerate(values) if x} == set(cut)
        assert set(values) <= {-4, 0, 4}
    for unused in combinations(range(6), 2):
        shared = tuple(-2*int(i in unused) for i in range(6))
        for k in set(range(6)) - set(unused):
            singleton = tuple(1-2*int(i == k) for i in range(6))
            balanced = tuple(x+y for x,y in zip(singleton, shared))
            assert sum(singleton) == 4 and sum(balanced) == 0
            assert all(abs(x) == 1 for x in balanced)
            assert tuple(balanced[0]*x for x in balanced) in v.columns
    for modulus in range(2, 73):
        for scalar in range(1, modulus):
            if 3*scalar % modulus == 0:
                assert all(pow(2,k,modulus)*scalar%modulus in (scalar,modulus-scalar)
                           for k in range(12))
            for dyadic in range(modulus):
                if 2*dyadic%modulus: continue
                assert all((s*dyadic-dyadic)%modulus == 0 for s in (-1,1))
                if 6*scalar%modulus == 0 and 2*scalar%modulus and 3*scalar%modulus:
                    assert (4*scalar+3*scalar)%modulus == scalar
    print("Checked all 15 exact cut rows and every two-unused-position singleton replacement.")


def raw(work):
    u = 8
    Q, q = 16*u+8, 40*u+20
    for k in (50, 51, 52):
        axes = [tuple(map(int, x.split())) for x in v.run(work/"axes", [str(100*u+k),str(q)])]
        @cache
        def options(x, d, singleton):
            lengths = [sum(x[j] for j in cut) for cut in v.cuts]
            if singleton:
                forbidden = set().union(*(set(c) for c,n in zip(v.cuts,lengths) if n==q))
                return v.singleton_rows(d,[0 if i in forbidden else n for i,n in enumerate(x)])
            bounds = [b for n in lengths for b in ((4*u+2,4*u+2) if n==q else
                                                    ((6*Q-2*n+3)//4,n-(9*Q+3)//4))]
            line, = v.run(work/"fibers2", [], [list(map(int,v.single)),*v.hit,[1],[d,*x,*bounds]])
            data = iter(map(int,line.split()))
            result = [tuple(next(data) for _ in x) for _ in range(next(data))]
            assert next(data,None) is None
            return result
        accepted = []
        for i,j in combinations_with_replacement(range(len(axes)),2):
            rows = [*v.hit,[Q,0,1],[i,j]]
            for a,b in ((i,j),(j,i)):
                for h,d in enumerate(axes[a]):
                    opts = options(axes[b],d,v.single[h])
                    if not opts: break
                    assert max(max(item) for item in opts) < 32
                    rows.append([len(opts)])
                    rows.extend(opts)
                else: continue
                break
            else:
                result, = v.run(work/"feasible",[],rows)
                a,b,count,nodes,*cells = map(int,result.split())
                if count:
                    assert count == 1 and k == 52 and i == j
                    x = axes[i]
                    assert all(x[h]==0 for h in range(16) if v.single[h])
                    assert sorted(x[h] for h in v.balanced) == [84]*4+[86]*6
                    assert all(cells[16*s+t]==u+int(x[s]==x[t]) for s in v.balanced for t in v.balanced)
                    accepted.append((i,j))
        assert len(accepted) == int(k==52)
        print(f"Offset {k}: {len(axes)} raw axial orbits; {len(accepted)} compatible pair tables.",flush=True)


def main():
    identities()
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        for name in ("axes","feasible","fibers2"):
            source=(ROOT if name=="fibers2" else SOURCES)/(name+".cpp")
            subprocess.run([os.environ.get("CXX","g++"),"-std=c++20","-O3",str(source),"-o",str(work/name)],check=True)
        raw(work)
    for folder in (SOURCES, ROOT/"grid-theorem"):
        subprocess.run([sys.executable,"-B","verify.py"],check=True,cwd=folder)
    print("Order-three and order-six lower bounds on six to nine boards: 460, 1152, 2882, 7206.")

if __name__=="__main__":
    main()
