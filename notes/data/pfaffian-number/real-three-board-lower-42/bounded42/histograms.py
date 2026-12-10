from pathlib import Path


def comp(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for q in comp(n - i, k - 1):
            yield (i, *q)


def orbit(h, e):
    from itertools import permutations

    def p(bits, g):
        return sum(((bits >> j) & 1) << k for k, j in enumerate(g))

    return min(
        tuple((h[p(i, g)], e[p(i, g)]) for i in range(8))
        for g in permutations(range(3))
    )


seen = set()
for ne in [1, 3, 5, 7]:
    n = 41 - ne
    for e7 in range(ne + 1):
        for m7 in range(1, n - 6, 2):
            if m7 + 2 * e7 < 27:
                continue
            for a in comp((n - 8 - (m7 - 1)) // 2, 7):
                o = tuple(1 + 2 * t for t in a) + (m7,)
                if any(o[j] + o[j ^ d] < 4 for j in range(8) for d in [1, 2, 4]):
                    continue
                if any(
                    sum(o[j] for j in range(8) if int(bool(j & d)) == t) < 12
                    for d in [1, 2, 4]
                    for t in (0, 1)
                ):
                    continue
                for erest in comp(ne - e7, 7):
                    e = erest + (e7,)
                    h = tuple(o[j] + e[j] for j in range(8))
                    if any(
                        sum(h[j] for j in range(8) if j & d) < 22 for d in [1, 2, 4]
                    ):
                        continue
                    if any(
                        h[b] <= 2 and min(h[b | s] for s in [1, 2, 4] if s != b) <= 2
                        for b in (1, 2, 4)
                    ):
                        continue
                    if any(
                        h[b] == 3
                        and all(h[b | s] == 1 for s in (1, 2, 4) if s != b)
                        and h[7] <= 22
                        for b in (1, 2, 4)
                    ):
                        continue
                    seen.add(orbit(h, e))
assert len(seen) == 63
print("Stage 1: 63 color and weight histograms, up to board permutations.")
Path("directhist.in").write_text(
    str(len(seen))
    + "\n"
    + "\n".join(" ".join(str(t[j]) for j in [0, 1] for t in v) for v in sorted(seen))
    + "\n"
)
