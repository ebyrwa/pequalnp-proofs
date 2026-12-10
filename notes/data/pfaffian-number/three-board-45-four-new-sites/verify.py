"""Build, classify, and lift every ternary solution with at most four new sites."""
import argparse
import json
import os
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import numpy as np

from lifts import assess
from orbits import canonical
from prepare import prepare

PACKAGE = Path(__file__).resolve().parent

def runner(wsl):
    def path(p):
        if not wsl:
            return str(p)
        return subprocess.check_output(["wsl","--exec","wslpath","-u",p.as_posix()],text=True).strip()
    return (["wsl","--exec"] if wsl else []),path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wsl",action="store_true",help="run the C++ stage in Windows Subsystem for Linux")
    parser.add_argument("--work-parent",type=Path,help="parent directory for temporary files")
    parser.add_argument("--formulas",type=Path,help="optional output for 330 exact integer formulas")
    args=parser.parse_args()
    prefix,local=runner(args.wsl)
    with tempfile.TemporaryDirectory(dir=args.work_parent) as tmp:
        scratch=Path(tmp).resolve()
        binary=scratch/("four.exe" if os.name=="nt" and not args.wsl else "four")
        matrix=scratch/"residuals.bin"
        candidates=scratch/"candidates.txt"
        old,new,coeff=prepare(matrix)
        subprocess.run(prefix+["g++","-std=c++17","-O3",local(PACKAGE/"four.cpp"),"-o",local(binary)],check=True)
        report=subprocess.check_output(prefix+[local(binary),local(matrix),local(candidates)],text=True)
        print(report.rstrip())
        visits=Counter()
        for line in report.splitlines():
            fields=line.split()
            if fields[:1]==["k"]:
                k,z,count=map(int,(fields[1],fields[3],fields[5]))
                assert z<=k, (k,z,count)
                if k==z:
                    visits[k]+=count
        assert visits=={2:24,3:36,4:270},visits
        formulas=assess(candidates,matrix,old,new,coeff)
        supports={tuple(i for i,w in f) for f in formulas}
        original=tuple(sorted(map(int,old)))
        assert len(formulas)==len(supports)==330 and original not in supports
        assert Counter(len(set(s)-set(original)) for s in supports)==visits
        classes=Counter(canonical(s) for s in supports|{original})
        assert len(classes)==307 and sum(classes.values())==331
        print("alternate supports by number of new sites",dict(sorted(visits.items())))
        print("integer identities with 45 terms",len(formulas))
        print("distinct support orbits including the seed",len(classes))
        print("orbit intersections by size",dict(sorted(Counter(classes.values()).items())))
        if args.formulas:
            args.formulas.write_text(json.dumps(formulas)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()

