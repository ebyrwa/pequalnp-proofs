from collections import defaultdict
from itertools import product
from pathlib import Path

A = defaultdict(lambda: defaultdict(list))
for l in Path("bothroles.in").read_text().splitlines():
    k, a, *v = map(int, l.split())
    A[k][a].append(v)
yes = {
    tuple(map(int, l.split()))
    for l in Path("feasible-roles.in").read_text().splitlines()
}
yesS = {
    tuple(map(int, l.split()))
    for l in Path("compatible-spairs.in").read_text().splitlines()
}
cases = [tuple(map(int, l.split())) for l in Path("cases.txt").read_text().splitlines()]


def ok(k, a, b, c):
    return tuple(sorted((a[2 * c], b[2 * c]))) in yes and (
        cases[k][7] + cases[k][15] > 27
        or (k, *sorted((a[2 * c + 1], b[2 * c + 1]))) in yesS
    )


for k, rows in A.items():
    r = 0
    for a, b in product(rows[0], rows[1]):
        if not ok(k, a, b, 2):
            continue
        r += sum(ok(k, a, c, 1) and ok(k, b, c, 0) for c in rows[2])
    assert r == 0, (k, r)
    print("Histogram", k, "has", r, "compatible triples.")


assert len(A) == 7
print("Stage 5: zero compatible triples in all seven remaining histogram orbits.")
