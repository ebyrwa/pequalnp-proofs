"""Verify the two six-board witnesses, the twelve maps, and the derived upper bounds."""
from pathlib import Path
import os, subprocess, tempfile
from maps import ROOT, audit, formula, rank, B
from itertools import combinations
import numpy as np

def main():
    files=sorted(ROOT.glob("six460-*.txt"))
    assert len(files)==2
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/"audit"
        subprocess.run([os.environ.get("CXX","g++"),"-std=c++20","-O3",str(ROOT/"audit.cpp"),"-o",str(exe)],check=True)
        subprocess.run([str(exe),*map(str,files)],check=True)
    for path in files:audit(path)
    # Every ordinary pair gives a four-term expression for the one-board target.
    for pair in combinations(range(6),2):
        f=np.array([-1 if j in pair else 1 for j in range(6)])
        combination=(2*(B@f))%3
        assert np.count_nonzero(combination)==4 and np.all((combination@B)%3 == 1)
    rates=[4,10,28,70]
    for n in range(5,17):rates.append(46*rates[n-5])
    assert rates[:12]==[4,10,28,70,184,460,1288,3220,8464,21160,59248,148120]
    assert 46*1000000**4 < 2604291**4
    assert 81*46<4096
    print("Bounds for one to sixteen boards:",rates)
    print("Every seed map is balanced, costs 46 per input, and adds four boards.")

if __name__=="__main__":main()
