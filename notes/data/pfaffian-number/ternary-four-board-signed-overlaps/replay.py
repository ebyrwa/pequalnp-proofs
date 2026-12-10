"""Rebuild the four-board signed-orbit comparison from the two checked reference supports."""
from pathlib import Path
from contextlib import ExitStack
import argparse,os,subprocess,sys,tempfile
HERE=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work',type=Path)
    parser.add_argument('--threads',type=int,default=3)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as temporary:
        work=(args.work or Path(temporary)).resolve();work.mkdir(parents=True,exist_ok=True)
        env=dict(os.environ,OMP_NUM_THREADS=str(args.threads))
        def call(argv,inp=None,out=None):
            with ExitStack() as fp:
                src=fp.enter_context((work/inp).open('rb'))if inp else None
                dst=fp.enter_context((work/out).open('wb'))if out else None
                subprocess.run(argv,cwd=work,env=env,check=True,stdin=src,stdout=dst)
        def native_path(p):
            if os.name!='nt':return str(p)
            return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:]
        native=['wsl.exe','env','OMP_NUM_THREADS='+str(args.threads)] if os.name=='nt' else []
        def executable(prog):return native+[native_path(work/prog)]
        call([sys.executable,str(HERE/'mixed_input.py'),str(work)])
        for prog in('MixedOverlap','AuditMixed','EvenFull'):
            call(native+['g++','-O3','-std=c++20','-fopenmp',native_path(HERE/(prog+'.cpp')),'-o',native_path(work/prog)])
        call(executable('MixedOverlap'),'mixed.in','mixed.log')
        call(executable('AuditMixed'),'mixed.in','audit-mixed.log')
        hist=lambda p:[s for s in p.read_text().splitlines() if s.startswith('overlap ')]
        assert hist(work/'mixed.log')==hist(work/'audit-mixed.log')==hist(HERE/'mixed.log')
        call([sys.executable,str(HERE/'mixed_witness.py'),str(work)],out='mixed-witness.log')
        assert (work/'mixed-witness.log').read_text().splitlines()==(HERE/'mixed-witness.log').read_text().splitlines()
        for f in('sum74-1.txt','relation92-1.txt'):
            assert (work/f).read_text().splitlines()==(HERE/f).read_text().splitlines()
        call([sys.executable,str(HERE/'even_full_input.py'),str(work)],out='even-input.log')
        call(executable('EvenFull'),'even-full.in','even-full.log')
        assert hist(work/'even-full.log')==hist(HERE/'even-full.log')
        print((work/'mixed.log').read_text().splitlines()[-1])
        print((work/'mixed-witness.log').read_text().strip())
        print((work/'even-full.log').read_text().splitlines()[-1])
if __name__=='__main__':main()
