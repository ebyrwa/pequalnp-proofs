"""A six-cut obstruction to a 181-term formula on five independent boards."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
import argparse
import json
import os
import subprocess

HERE = Path(__file__).resolve().parent
CUT_IDS = (0, 5, 7, 3, 4, 8)

def overlaps(s, t):
    return len(s & t), sum((x ^ 1) in t for x in s)

def coordinates(code):
    word = code // 2
    return (word // 1000, word // 100 % 10, word // 10 % 10, word % 10)

def apply(s, placement, actions):
    order = placement[:4]
    maps = [actions[j] for j in placement[4:]]
    out = set()
    for word in s:
        digits = coordinates(word)
        value, sign = 0, word % 2
        for axis, g in enumerate(maps):
            i = digits[order[axis]]
            value = 10*value + g[i]
            sign ^= int(g[10+i] < 0)
        out.add(2*value + sign)
    return frozenset(out)

def low_labels(margin):
    assert sorted(margin) == [6]*4 + [8]*6
    return sum(1 << i for i, v in enumerate(margin) if v == 6)

@cache
def marginal_masks(s):
    axis_counts = [Counter() for _ in range(4)]
    for word in s:
        for counts, x in zip(axis_counts, coordinates(word)):
            counts[x] += 1
    return tuple(low_labels([counts[i] for i in range(10)]) for counts in axis_counts)

def generate_cuts():
    cols = [(1,)+v for v in product((1,-1), repeat=5) if v.count(-1) == 3]
    rows = {tuple(sum(a*b for a,b in zip(u,col)) % 3 for col in cols)
            for u in product(range(3), repeat=6) if sum(u) % 3 == 1}
    cuts = sorted(r for r in rows if r[0] == 0 and sum(map(bool,r)) == 4)
    assert len(cuts) == 9
    assert all(any(r[i] and r[j] for r in cuts)
               for i,j in combinations(range(1,10),2))
    six = [cuts[i] for i in CUT_IDS]
    for i,j in combinations(range(6),2):
        opposite = ((i in (0,1,2) and j in (0,1,2))
                    or (i in (0,3,4) and j in (0,3,4)) or (i,j) in ((1,5),(3,5)))
        same = sum(bool(a) and a == b for a,b in zip(six[i],six[j]))
        neg = sum(a*b != 0 and a != b for a,b in zip(six[i],six[j]))
        assert (same,neg) == ((0,2) if opposite else (1,0))
    return six

def allowed_masks(tables, actions, cuts):
    group = [r[:10] for r in actions]
    fixing_zero = [g for g in group if g[0] == 0]
    assert len(set(group)) == 720 and len(fixing_zero) == 72
    images = {mask:tuple(sum(1<<g[i] for i in range(10) if (mask >> i) & 1) for g in group)
              for mask in range(1024) if mask.bit_count() == 4}
    patterns = set()
    for m in tables:
        for matrix in (m, list(zip(*m))):
            assert [sum(r) for r in matrix] == [19]+[18]*9
            for p in fixing_zero:
                masks = []
                for cut in cuts:
                    row = [sum(matrix[p[i]][j] for i,w in enumerate(cut) if w) for j in range(10)]
                    masks.append(low_labels(row))
                patterns.update(zip(*(images[mask] for mask in masks)))
    return patterns

def run(tables_file, signed_input, work):
    work.mkdir(exist_ok=True, parents=True)
    tables = json.loads(tables_file.read_text())
    assert len(tables) == 5
    rows = [tuple(map(int,l.split())) for l in signed_input.read_text().splitlines()]
    assert len(rows) == 792
    actions = rows[:720]
    ref = frozenset(2*(1000*a+100*b+10*c+d)+int(s<0) for a,b,c,d,s in rows[720:])
    assert len(ref) == 72
    binary = work / "Neighbors"
    subprocess.run([os.environ.get("CXX","c++"), "-std=c++20", "-O3", str(HERE/"Neighbors.cpp"),
                    "-o",str(binary)], check=True)
    with signed_input.open() as stream:
        subprocess.run([str(binary)], stdin=stream, cwd=work, check=True)
    moves, neighbors = [], []
    for line in (work/"neighbors.txt").read_text().splitlines():
        v = tuple(map(int,line.split()))
        assert len(v) == 80
        placement, support = v[:8], frozenset(v[8:])
        assert apply(ref,placement,actions) == support and overlaps(ref,support) == (0,36)
        moves.append(placement)
        neighbors.append(support)
    assert len(set(neighbors)) == len(neighbors) == 64
    around = [frozenset(apply(q,move,actions) for q in neighbors) for move in moves]
    edges = [(i,j) for i,j in combinations(range(64),2) if overlaps(neighbors[i],neighbors[j]) == (0,36)]
    positive = {(i,j) for i,j in combinations(range(64),2) if overlaps(neighbors[i],neighbors[j]) == (18,0)}
    assert len(edges) == 32 and len(positive) == 768
    six = allowed_masks(tables,actions,generate_cuts())
    five = {t[:5] for t in six}
    def admits(vertices, patterns):
        return all(v in patterns for v in zip(*(marginal_masks(s) for s in vertices)))
    anchors = viable = corners = survivors = 0
    for e,f in permutations(edges,2):
        if not all(tuple(sorted((i,j))) in positive for i in e for j in f):
            continue
        for (r,s),(c,t) in product(permutations(e),permutations(f)):
            anchors += 1
            vertices = [ref, neighbors[r], neighbors[s], neighbors[c], neighbors[t]]
            if not admits(vertices, five):
                continue
            viable += 1
            for q in around[r] & around[c]:
                corners += 1
                survivors += int(admits(vertices+[q], six))
    assert (anchors,viable,corners,survivors) == (1536,128,128,0)
    print(f"{anchors} five-cut placements; {viable} pass all four one-axis tests.")
    print(f"{corners} extensions to a sixth cut; {survivors} pass the required marginal tests.")
    print("Five independent boards in characteristic three require at least 182 terms.",flush=True)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tables",required=True,type=Path)
    p.add_argument("--signed-input",required=True,type=Path)
    p.add_argument("--work-dir",required=True,type=Path)
    a = p.parse_args()
    run(a.tables.resolve(),a.signed_input.resolve(),a.work_dir.resolve())
