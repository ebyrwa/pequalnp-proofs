"""Rebuild the unrestricted margin bridge and replay both prime-characteristic arguments."""
import argparse
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

ROOT = Path(__file__).resolve().parent

def same(a,b):
    assert sha256(a.read_bytes()).digest()==sha256(b.read_bytes()).digest()

def proof(path, *args):
    run([sys.executable, '-Bu', str(path), *map(str,args)], check=True)

def verify(work, verified_bridge=False):
    work.mkdir(parents=True,exist_ok=True)
    same(ROOT/'checker/cases.json',ROOT/'lift/cases.json')
    same(ROOT/'bridge/hints.json',ROOT/'modular/hints.json')
    if not verified_bridge:
        proof(ROOT/'bridge/replay.py','--work',work)
    proof(ROOT/'lift/verify.py')
    proof(ROOT/'modular/verify.py',work)
    print('PASS: three independently weighted boards need at least 42 signed-determinant products over every prime characteristic above 378.')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--work',type=Path,help='Keep the unrestricted intermediate files in this directory.')
    p.add_argument('--verified-bridge',type=Path,help='Reuse the output of a previously completed unrestricted bridge.')
    args=p.parse_args()
    if args.verified_bridge:verify(args.verified_bridge.resolve(),True)
    elif args.work:verify(args.work.resolve())
    else:
        with TemporaryDirectory() as dirname:verify(Path(dirname))
