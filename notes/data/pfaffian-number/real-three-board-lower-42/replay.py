"""Replay the full real lower bound for three independently weighted boards."""
import argparse
import hashlib
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
def replay(work):
    work.mkdir(parents=True,exist_ok=True)
    casefiles=[ROOT/name/'cases.json' for name in ('checker','integral41','smooth72','sparse-three')]
    assert len({hashlib.sha256(f.read_bytes()).digest() for f in casefiles})==1
    def check(path,*args):
        print('Checking',path.parent.name,flush=True)
        run([sys.executable,'-Bu',str(path),*map(str,args)],cwd=work,check=True)
    check(ROOT/'bridge/replay.py','--work',work/'unrestricted')
    for q in ('sparse-three','bounded42','integral41','smooth72','checker'):
        check(ROOT/q/'replay.py')
    check(ROOT/'checker/controls.py')
    print('PASS: three independent K3,3 boards require at least 42 signed-determinant products in characteristic zero.')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--work',type=Path,help='Directory for the large intermediate files.')
    options=parser.parse_args()
    if options.work:
        replay(options.work.resolve())
    else:
        with TemporaryDirectory() as name:
            replay(Path(name))
