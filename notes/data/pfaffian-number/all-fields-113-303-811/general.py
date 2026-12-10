"""Verify the 42-term statistic without a parent four-board multiplicity cap."""
import argparse
from hashlib import sha256
from pathlib import Path
import os
import subprocess
from replay import check_previous


def main(source,previous,work):
    work.mkdir(parents=True,exist_ok=True)
    check_previous(previous)
    program=(source/'profile_search.cpp').read_text()
    cap='if(*max_element(solver.x.begin(),solver.x.end())>7)continue;'
    assert program.count(cap)==1
    local=work/'uncapped.cpp';local.write_text(program.replace(cap,''))
    exe=work/'uncapped'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',local,'-o',exe],check=True)
    output=work/'all-axes.txt'
    with output.open('wb')as f:
        subprocess.run([exe,previous/'geometry.txt',previous/'hist.txt',previous/'margins.txt'],stdout=f,check=True)
    assert output.read_bytes()==(previous/'axes.txt').read_bytes()
    print('Uncapped output matches the complete capped rooted search:',sha256(output.read_bytes()).hexdigest())
    print('Every 42-term three-board formula has at least 48 singleton occurrences in characteristic outside two and three.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('previous_source',type=Path);p.add_argument('previous_output',type=Path)
    p.add_argument('--work',type=Path,default=Path('uncapped-output'));a=p.parse_args()
    main(a.previous_source.resolve(),a.previous_output.resolve(),a.work.resolve())
