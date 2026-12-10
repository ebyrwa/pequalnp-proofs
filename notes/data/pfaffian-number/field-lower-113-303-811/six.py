"""Exclude six-board length 810 using the equality pattern at five-board length 303."""
import argparse
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(work,geom):
    work.mkdir(parents=True,exist_ok=True)
    def run(args,out):
        with out.open('wb')as f:subprocess.run(list(map(str,args)),stdout=f,check=True)
    for name,src in [('marg6',ROOT/'previous/src/margins5.cpp'),('fiber6',ROOT/'src/fibers810.cpp')]:
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',src,'-o',work/name],check=True)
    five=work/'at303.txt';run([work/'marg6',303,113],five)
    five_rows=[tuple(map(int,l.split())) for l in five.read_text().splitlines()[1:]]
    assert len(five_rows)==2 and all(sorted(row)==[18]+[19]*15 for row in five_rows)
    six=work/'at810.txt';run([work/'marg6',810,303],six)
    assert int(six.read_text().splitlines()[0])==15
    out=work/'pairs810.txt';run([work/'fiber6',geom,six,810,4000],out)
    assert out.read_text().splitlines()[-1]=='compatible pairs 0'
    print('Length 303 on five boards forces one 18 and fifteen 19s on every axis.')
    print('All 120 unordered six-board marginal pairs at length 810 are incompatible.')
    print('Six-board lower bound: 811.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('geometry',type=Path)
    o=p.parse_args();check(o.work.resolve(),o.geometry.resolve())
