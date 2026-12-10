"""Verify both attaining witnesses. Optionally replay the three final lower-bound reductions."""
import argparse
from hashlib import sha1
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.request import Request,urlopen
from witness import verify

ROOT=Path(__file__).resolve().parent
def lower(cache):
    records=json.loads((ROOT/'sources.json').read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory() as tmp:
        for ref in records:
            slug=ref['name'];wd=Path(tmp)/slug;wd.mkdir()
            for name,blob in ref['files'].items():
                dest=wd/name;dest.parent.mkdir(exist_ok=True,parents=True)
                if cache is None:
                    url=ref['raw_base']+'/'+name
                    with urlopen(Request(url,headers={'User-Agent':'five-board-replay'}),timeout=90) as response:data=response.read()
                else:data=(cache/slug/name).read_bytes()
                assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==blob
                dest.write_bytes(data)
            subprocess.run([sys.executable,'-B','verify.py',*ref['args']],cwd=wd,check=True)
            print('Passed',slug,ref['commit'],flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay-lower',action='store_true')
    parser.add_argument('--cache',type=Path)
    args=parser.parse_args()
    for n in (0,12):verify(ROOT/f'five184-{n}.txt')
    if args.replay_lower:lower(args.cache)
