"""Compute the support hierarchy of two independent K3,3 signing boards."""

from itertools import combinations_with_replacement, product


COLUMNS = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2]
TARGET = (1,) * 6


def extend(basis, row):
    row = [x % 3 for x in row]
    for pivot, b in basis:
        if row[pivot]:
            scale = row[pivot]
            row = [(x - scale * y) % 3 for x, y in zip(row, b)]
    for i, x in enumerate(row):
        if x:
            b = tuple(y * x % 3 for y in row)
            return tuple(sorted(basis + ((i, b),)))
    return basis


def local():
    full = [16] * 7
    detects = [16] * 7
    zero = [16] * 6
    full[0] = detects[0] = zero[0] = 0
    cores = {0: ()}
    for mask in range(1 << 16):
        if mask:
            bit = mask & -mask
            cores[mask] = extend(cores[mask ^ bit], COLUMNS[bit.bit_length() - 1])
        base = cores[mask]
        augmented = extend(base, TARGET)
        available = 16 - mask.bit_count()
        for r in range(1, 7 - len(base)):
            full[r] = min(full[r], available)
            if len(augmented) > len(base):
                detects[r] = min(detects[r], available)
        for r in range(1, 7 - len(augmented)):
            zero[r] = min(zero[r], available)
    assert full == detects == [0, 6, 10, 12, 14, 15, 16]
    assert zero == [0, 6, 12, 14, 15, 16]
    p = (-1, -1, 1, 1, 1, 1)
    p_zero = tuple(i for i, col in enumerate(COLUMNS) if sum(a*b for a,b in zip(p,col)) % 3 == 0)
    both_zero = tuple(i for i in p_zero if sum(COLUMNS[i]) % 3 == 0)
    q_zero = tuple(i for i,c in enumerate(COLUMNS) if sum(c) % 3 == 0)
    for hyperplane in (q_zero,p_zero):
        flag = [(), (9,), (9,10), (9,10,13,14), both_zero, hyperplane, tuple(range(16))]
        assert all(set(a) <= set(b) for a,b in zip(flag, flag[1:]))
        for r, flat in enumerate(flag):
            assert len(flat) == 16 - full[6-r]
            assert len(cores[sum(1 << i for i in flat)]) == r
    assert sum(p) % 3
    return full, zero


def square(d):
    weights = [257] * 37
    kernel = [257] * 36
    optimal = [set() for _ in weights]
    for increasing in combinations_with_replacement(range(7), 6):
        shape = increasing[::-1]
        r = sum(shape)
        support = sum((d[j+1]-d[j]) * d[size] for j,size in enumerate(shape))
        z = r - int(shape[1] >= 2)
        kernel[z] = min(kernel[z], support)
        if support < weights[r]:
            weights[r] = support
            optimal[r].clear()
        if support == weights[r]:
            optimal[r].add(shape)
    paths = { (0,)*6: [] }
    for r in range(1, 37):
        paths = {shape: paths[parent] + [shape]
                 for shape in sorted(optimal[r]) for parent in paths
                 if all(a <= b for a,b in zip(parent,shape))}
        if not paths:
            break
    return weights, kernel, optimal, paths, r


def cube(d, kernel=False):
    # A three-dimensional diagram consists of six nested planar diagrams.
    shapes = sorted((s[::-1] for s in combinations_with_replacement(range(7), 6)),
                    key=sum, reverse=True)
    index = {shape: i for i,shape in enumerate(shapes)}
    cost = [sum((d[j+1]-d[j]) * d[s] for j,s in enumerate(shape)) for shape in shapes]
    mass = [sum(shape) for shape in shapes]
    parents = [[index[shape[:i] + (v+1,) + shape[i+1:]]
                for i,v in enumerate(shape) if v < (shape[i-1] if i else 6)]
               for shape in shapes]
    infinity = 16**3 + 1
    previous = [[0] for _ in shapes]
    for j in range(6):
        width = 36*j + 1
        current = [[infinity]*(width+36) for _ in shapes]
        for i,shape in enumerate(shapes):
            best = previous[i]
            for parent in parents[i]:
                larger = previous[parent]
                for t, v in enumerate(larger):
                    if v < best[t]:
                        best[t] = v
            added = (d[j+1]-d[j]) * cost[i]
            volume = mass[i] - int(kernel and j == 1 and shape[1] >= 2)
            for t,v in enumerate(best):
                if v < infinity:
                    current[i][t+volume] = v + added
        previous = current
    return [x for col in zip(*previous) if (x := min(col)) < infinity]


def product_lower(d, tail, limit):
    # For a new single axis, the running rows form a decreasing diagram.
    previous = {(6,0): 0}
    for j in range(1,limit+1):
        current = {}
        for (last,area),cost in previous.items():
            for row in range(min(last,limit-area)+1):
                key = row, area+row
                value = cost + (tail[j]-tail[j-1]) * d[row]
                current[key] = min(current.get(key, 10**9), value)
        previous = current
    return [min(v for (_,area),v in previous.items() if area == r) for r in range(limit+1)]


if __name__ == "__main__":
    d, zero = local()
    w, kernel, shapes, paths, last = square(d)
    assert kernel == [v for v in w if v != 160]
    print("One board:", d[1:])
    print("One board, zero on the target:", zero[1:])
    print("Two boards:", w[1:])
    print("Two boards, detecting:", w[1:])
    print("Two boards, zero on the target:", kernel[1:])
    print("Optimal diagrams at each rank:", [len(x) for x in shapes[1:]])
    print("First failed nested-diagram step:", None if paths else last)
    tri = cube(d)
    assert len(tri) == 217 and tri[0] == 0 and tri[-1] == 16**3
    assert all(a < b for a,b in zip(tri,tri[1:]))
    assert tri[:7] == [36*x for x in d]
    zero_tri = cube(d, kernel=True)
    assert len(zero_tri) == 216 and all(a < b for a,b in zip(zero_tri,zero_tri[1:]))
    assert zero_tri == [v for v in tri if v != 2520]
    for title, table in [("also detecting",tri), ("zero on target",zero_tri)]:
        print(f"Three boards ({title}):")
        for start in range(1,len(table),12):
            print(f"{start:3}-{min(len(table)-1,start+11):3}", " ".join(map(str,table[start:start+12])))
    assert product_lower(d, d, 6) == [6*x for x in d]
    assert product_lower(d, w, 36) == [6*x for x in w]
    assert product_lower(d, tri, 43) == [6*x for x in tri[:44]]
    print("The first 6, 36, or 43 general weights scale by six per new board from n=1, 2, or 3.")
