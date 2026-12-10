"""Verify every radius-four center and look for a shorter second exchange."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import json,os,subprocess,tempfile
import numpy as np
from orbits import canonical

ROOT=Path(__file__).resolve().parent
LABELS=np.array([(1,)+b for b in product((1,-1),repeat=5)if b.count(-1)%2],dtype=np.int16)
PHYSICAL=np.kron(np.kron(LABELS.T,LABELS.T),LABELS.T)

def check(args):
    binary,scratch,solution=args
    sites=[j for j,w in solution]
    coefficients=np.array([w for j,w in solution],dtype=np.int16)
    assert len(set(sites))==45 and all(0<=j<4096 for j in sites)
    assert np.all(coefficients%3) and np.all(PHYSICAL[:,sites]@coefficients==8)
    other=sorted(set(range(4096))-set(sites))
    matrix=PHYSICAL%9
    for i,j in enumerate(sites):
        p=i+int(np.flatnonzero(matrix[i:,j]%3)[0]);matrix[[i,p]]=matrix[[p,i]]
        matrix[i]=matrix[i]*pow(int(matrix[i,j]),-1,9)%9
        factors=matrix[:,j].copy();factors[i]=0
        matrix=(matrix-factors[:,None]*matrix[i:i+1])%9
    assert np.array_equal(matrix[:45,sites],np.eye(45)) and not matrix[45:,sites].any()
    with tempfile.TemporaryDirectory(dir=scratch) as temp:
        work=Path(temp);src=work/'matrix';out=work/'candidates'
        src.write_bytes((coefficients%9).astype('u1').tobytes()+matrix[:,other].T.astype('u1').tobytes())
        subprocess.run([str(binary),str(src),str(out)],stdout=subprocess.DEVNULL,check=True)
        assert out.stat().st_size==0

def main():
    solutions=json.loads((ROOT/'representatives.json').read_text())
    old=np.loadtxt(ROOT/'formula45.txt',dtype=int);old=set(256*old[:,0]+16*old[:,1]+old[:,2])
    orbits=set()
    for sol in solutions:
        sites={j for j,w in sol}
        assert len(sites-old)<=4
        orbits.add(canonical(sorted(sites)))
    assert len(orbits)==len(solutions)==307
    with tempfile.TemporaryDirectory(dir=ROOT)as temp:
        work=Path(temp);binary=work/'check'
        subprocess.run(['g++','-std=c++20','-O3',str(ROOT/'check.cpp'),'-o',str(binary)],check=True)
        with ProcessPoolExecutor(max_workers=min(6,os.cpu_count() or 1))as pool:
            for _ in pool.map(check,((binary,work,sol)for sol in solutions)):
                pass
    print("All 307 mutually inequivalent centers passed the integer matching equations.")
    print("No second exchange using at most four new sites has length less than 45 modulo three.")

if __name__=='__main__':
    main()
