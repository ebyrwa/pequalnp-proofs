"""Check the two-board upper witness and replay the exhaustive lower bound."""
from itertools import combinations, product
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def check_design():
    words = [(1,) + w for w in product((1, -1), repeat=5) if w.count(-1) % 2]
    normals = [(1,) + w for w in product((1, -1), repeat=5) if not w.count(-1) % 2]
    blocks = [{i for i, a in enumerate(words) if sum(x*y for x, y in zip(f, a)) % 9}
              for f in normals]
    assert all(sum(f) % 9 for f in normals)
    assert len(set(map(frozenset, blocks))) == 16
    assert all(len(b) == 6 for b in blocks)
    assert all(sum(i in b for b in blocks) == 6 for i in range(16))
    assert all(sum(i in b and j in b for b in blocks) == 2
               for i, j in combinations(range(16), 2))
    witness = [tuple(map(int, row.split())) for row in (ROOT/"witness.txt").read_text().splitlines()]
    assert len(witness) == len({(i, j) for i, j, c in witness}) == 13
    assert all(c % 3 for i, j, c in witness)
    assert all(sum(c*words[i][r]*words[j][s] for i, j, c in witness) == 4
               for r, s in product(range(6), repeat=2))
    print("All sixteen cut incidences and all 36 integer coefficients passed.", flush=True)


if __name__ == "__main__":
    check_design()
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        exe = Path(temp)/"margins"
        subprocess.run(["g++", "-O3", "-std=c++20", str(ROOT/"margins.cpp"), "-o", str(exe)], check=True)
        output = subprocess.check_output([str(exe), "12"], text=True)
        expected = ["cut class 0: 96, terminal minima (1,4) (2,3) (3,1) (6,0)",
                    "cut class 1: 127, terminal minima (0,4) (2,3) (3,1) (6,0)",
                    "margin orbits 5", "colored margin count 0"]
        assert output.splitlines() == expected, output
        print(output, end="")
