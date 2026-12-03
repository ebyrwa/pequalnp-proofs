"""Necessary axis and pair margins of a putative length-181 formula."""
import argparse
from functools import lru_cache
from itertools import combinations_with_replacement
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

SOURCE = Path(__file__).resolve().parent


def read_previous(previous):
    sys.path.insert(0, str(previous / "near"))
    spec = importlib.util.spec_from_file_location("previous_five", previous / "replay.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_axes(prior, shapes, histogram):
    rows = shapes(181, 70)
    assert len(rows) == 25967
    surviving = [x for x in rows if prior.allowed_axis(x, histogram)]
    assert len(surviving) == 116
    info = {}
    for x in surviving:
        small = [(v, prior.mass(x, v)) for v in prior.dual if prior.mass(x, v) <= 71]
        free = tuple(j for j in range(16) if x[j] and all(not v[j] for v, _ in small))
        singles = sum(x[j] for j in prior.single)
        info[x] = singles, free, sum(x[j] for j in free), small

    balanced = [x for x in surviving if info[x][0] == 0]
    assert len(balanced) == 1
    N = balanced[0]
    assert sorted(N[j] for j in prior.B) == [18] * 9 + [19]
    others = [x for x in surviving if x != N]
    assert min(info[x][0] for x in others) == 5

    def possible(x, y):
        # Singleton terms on Y can occur only in free fibers on X.
        for a, b in ((x, y), (y, x)):
            _, free, capacity, _ = info[a]
            forced, _, _, small = info[b]
            if forced > capacity:
                return False
            if len(free) == 1 and capacity == forced:
                label = free[0]
                for cut, size in small:
                    inside = sum(b[j] for j in prior.single if cut[j])
                    acceptable = {0} if label in prior.single else ({7} if size == 70 else {7, 8})
                    if inside not in acceptable:
                        return False
        return True

    edges = [(x, y) for x, y in combinations_with_replacement(others, 2) if possible(x, y)]
    assert len(edges) == 1
    x, y = edges[0]
    assert x == y
    singles, free, capacity, small = info[x]
    assert singles == 18 and capacity == 19 and len(free) == 1 and free[0] in prior.B
    tight = [cut for cut, size in small if size == 70]
    assert len(tight) == 9
    assert all(sum(x[j] for j in prior.single if cut[j]) == 6 for cut in tight)
    assert not any(all(cut[j] for cut in tight) for j in range(16))
    print("25967 axis margins, 116 survive; N is the unique balanced margin. At least four axes are N.", flush=True)


def enumerate_pairs(prior, shapes, work):
    blocks = sorted(prior.sets4)
    group = sorted(prior.group)
    values = {}
    lines = [" ".join(map(str, blocks))]
    lines.extend(" ".join(map(str, permutation)) for permutation in group)
    for size in (72, 73):
        normalized = [x for x in shapes(size, 28) if all(x[j] == 0 for j in prior.single)]
        patterns = sorted({tuple(x[prior.B[j]] for j in g) for x in normalized for g in group})
        values[size] = set(patterns)
        lines.append(str(len(patterns)))
        lines.extend(" ".join(map(str, x)) for x in patterns)
        print(f"{size}-term restrictions: {len(normalized)} normalized patterns, {len(patterns)} labeled.", flush=True)
    exe = work / "Pair181"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O3", str(SOURCE / "Pair181.cpp"), "-o", str(exe)], check=True)
    run = subprocess.check_output([str(exe)], input="\n".join(lines) + "\n", text=True)
    (work / "pair-enumeration.txt").write_text(run, encoding="utf8")
    assert "row options 742 1678" in run and "completions 7445 pair classes 128" in run
    tables = [tuple(tuple((z >> (4*(9-j))) & 15 for j in range(10)) for z in map(int, line.split()[1:]))
              for line in run.splitlines() if line.startswith("table ")]
    assert len(tables) == 128
    return blocks, group, tables, values


def restrict(m, b):
    return tuple(sum(m[i][j] for i in range(10) if b >> i & 1) for j in range(10))


def classify(blocks, group, tables, patterns, verifier=None):
    d0 = [b for b in blocks if not b & 1]
    assert len(d0) == 9
    stabilizer = [g for g in group if g[0] == 0]
    assert len(stabilizer) == 72
    signatures = []
    for m in tables:
        tight = [(a, b) for a in blocks for b in blocks if
                 sum(z for j, z in enumerate(restrict(m, a)) if b >> j & 1) == 28]
        escaped = {(i, j) for i in range(10) for j in range(10) if m[i][j] and
                   not any((a >> i & 1) and (b >> j & 1) for a, b in tight)}
        assert escaped <= {(0, 0)} and m[0][0] <= 4
        arcs = []
        for oriented in (m, tuple(zip(*m))):
            assert tuple(map(sum, oriented)) == (19,) + (18,)*9
            for b in blocks:
                assert restrict(oriented, b) in patterns[73 if b & 1 else 72]
            covered = nonuniform = odd = even = 0
            for h, b in enumerate(d0):
                x = restrict(oriented, b)
                active = sum(1 << j for j, z in enumerate(x) if z)
                span = {0}
                for t in blocks:
                    if sum(z for j, z in enumerate(x) if t >> j & 1) == 28:
                        span |= {u ^ t for u in span}
                if active in span:
                    covered |= 1 << h
                if len({z % 2 for z in x}) != 1:
                    nonuniform |= 1 << h
                elif x[0] % 2:
                    odd |= 1 << h
                else:
                    even |= 1 << h
            arcs.append((covered, nonuniform, odd, even))
        signatures.append(arcs)

    actions = [tuple(d0.index(sum(1 << g[j] for j in range(10) if b >> j & 1)) for b in d0)
               for g in stabilizer]

    @lru_cache(None)
    def images(signature):
        return {tuple(sum(((v >> i) & 1) << j for i, j in enumerate(g)) for v in signature) for g in actions}

    def pair(a, b):
        return not ((a[0] & b[1]) or (b[0] & a[1]) or (a[0] & b[0] & (a[2] ^ b[2])))

    def trio(a, b, c):
        return not any(x[0] & ((y[2] ^ z[2]) | (y[3] ^ z[3]))
                       for x, y, z in ((a, b, c), (b, a, c), (c, a, b)))

    def can_extend(a, pool):
        opts = [b for b in pool if pair(a, b)]
        for i, b in enumerate(opts):
            cs = [c for c in opts[i:] if pair(b, c) and trio(a, b, c)]
            for j, c in enumerate(cs):
                for d in cs[j:]:
                    if pair(c, d) and trio(a, c, d) and trio(b, c, d):
                        return True
        return False

    ids = list(range(len(tables)))
    while True:
        reps = {s for i in ids for s in signatures[i]}
        pool = sorted({u for s in reps for u in images(s)})
        good = {s for s in reps if can_extend(s, pool)}
        if verifier is not None:
            data = [str(len(pool)), *(f"{s[0]} {s[3]} {s[2]}" for s in pool)]
            result = subprocess.check_output([str(verifier)], input="\n".join(data)+"\n", text=True)
            accepted = {pool[int(k)] for k in result.split()}
            assert good == (accepted & reps)
        keep = [i for i in ids if all(s in good for s in signatures[i])]
        if keep == ids:
            break
        ids = keep
    assert len(ids) == 5
    assert all(s == (511, 0, 0, 511) for i in ids for s in signatures[i])
    final = [tables[i] for i in ids]
    # The only possible even 72-profile has four sixes and six eights.
    assert {tuple(sorted(restrict(m, b))) for m0 in final for m in (m0,tuple(zip(*m0))) for b in d0} == {(6,)*4 + (8,)*6}
    print(f"Every non-(0,0) occupied cell is covered; all five axes are N. {len(ids)} pair types survive.", flush=True)
    print("All nine cuts avoiding zero have all-even marginals on each of the other four axes.", flush=True)
    return final


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, default=SOURCE.parent / "previous")
    parser.add_argument("--prior-work", type=Path, help="A completed work directory of previous/replay.py.")
    parser.add_argument("--work-dir", required=True, type=Path)
    args = parser.parse_args()
    work = args.work_dir.resolve()
    work.mkdir(parents=True, exist_ok=True)
    prior = read_previous(args.previous.resolve())
    near = args.prior_work.resolve() / "near" if args.prior_work else work / "near"
    if not args.prior_work:
        prior.check_near(near)
    histogram = []
    for line in (near / "signed-overlap.txt").read_text().splitlines():
        if line.startswith("overlap "):
            pieces = line.split()
            total, opposite = int(pieces[1]), int(pieces[3])
            histogram.append((total - opposite, opposite))
    assert (70, 0) in histogram

    def shapes(k, q):
        raw = subprocess.check_output([str(near / "near_ternary"), str(k), str(q)], text=True)
        return [tuple(map(int, row.split())) for row in raw.splitlines()]

    check_axes(prior, shapes, histogram)
    blocks, group, tables, patterns = enumerate_pairs(prior, shapes, work)
    star = work / "StarCheck"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O3", str(SOURCE / "StarCheck.cpp"), "-o", str(star)], check=True)
    final = classify(blocks, group, tables, patterns, verifier=star)
    (work / "pair-tables.json").write_text(json.dumps(final, separators=(",", ":")) + "\n", encoding="utf8")


if __name__ == "__main__":
    main()

