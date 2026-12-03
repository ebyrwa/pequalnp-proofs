"""Check the incidence and all short slack lists for the coefficient-ring bounds."""
from itertools import combinations, product
from math import comb

columns = [(1,)+v for v in product((1,-1), repeat=5) if v.count(-1) % 2]
def support(covector):
    return sum(1<<i for i,col in enumerate(columns) if sum(x*y for x,y in zip(covector,col)))

pair_cuts = [tuple(-1 if j in p else 1 for j in range(6)) for p in combinations(range(6),2)]
assert all(sum(c) == 2 for c in pair_cuts)
blocks = [support(c) for c in pair_cuts] + [support([1]*6)]
assert len(set(blocks)) == 16 and all(m.bit_count() == 6 for m in blocks)
assert all(sum(1 for m in blocks if (m>>i)&(m>>j)&1) == 2+4*(i==j)
           for i,j in product(range(16),repeat=2))
assert all(all(sum(x*y for x,y in zip(c,col)) in (-4,0,4) for col in columns) for c in pair_cuts)

def verify(k, strong, weak):
    demands = [strong]*15+[weak]
    excess = 6*k - sum(demands)
    assert 0 <= excess <= 8
    # B^T (demands + slack) = 4*x + 2*k*1.
    residue = [(2*k - sum(t for b,t in zip(blocks,demands) if (b>>j)&1)) % 4 for j in range(16)]
    wanted = tuple(sum(((r>>bit)&1)<<j for j,r in enumerate(residue)) for bit in (0,1))
    tried = passed = 0
    def search(start, left, low, high):
        nonlocal tried,passed
        if left == 0:
            tried += 1
            passed += (low,high) == wanted
            return
        for j in range(start,16):
            # Add one at each of the six points of block j in sixteen mod-four counters.
            b = blocks[j]
            search(j,left-1,low^b,high^(low&b))
    search(0,excess,0,0)
    assert tried == comb(15+excess,15) and passed == 0
    print(f"length {k}, demands {strong} and {weak}, excess {excess}: {tried} choices, {passed} pass.")

if __name__ == "__main__":
    for case in [(110,41,41),(285,109,70),(296,111,109),(297,111,109),(455,182,0)]:
        verify(*case)
    print("Four-board lower bound 111 when 9r is nonzero.")
    print("Five-board lower bounds 286 when 3r is nonzero and 298 when 9r is nonzero, with 2 a unit.")
    print("Six-board lower bound 456 in characteristic three.")
