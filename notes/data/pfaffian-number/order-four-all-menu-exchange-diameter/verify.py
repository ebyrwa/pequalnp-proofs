"""Verify simultaneous bridges and construct the full two-board exchange graph."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product


def simultaneous_rows(n):
    m = 2*n + 2
    ones = (1 << m) - 1
    prefix = 0
    rows = []
    for i in range(n):
        pair = 3 << (2*i)
        a = ones ^ pair
        b = prefix ^ (1 << (2*i)) ^ (1 << (2*n))
        rows.extend((a,b))
        prefix |= pair
    assert all(x.bit_count() % 2 == 0 for x in rows)
    assert all((x & y).bit_count() % 2 == ((i ^ 1) == j)
               for i,x in enumerate(rows) for j,y in enumerate(rows))
    assert all((ones ^ a).bit_count() == 2 for a in rows[::2])
    points = [sum(((row >> j) & 1) << i for i,row in enumerate(rows)) for j in range(m)]
    assert len(set(points)) == m


def menu(triple):
    other = sorted(set(range(6)) - set(triple))
    raw = [sum(1 << i for i in other)] + [1 << i for i in other]
    return tuple(x ^ 63 if x & 1 else x for x in raw)


def two_boards():
    menus = [menu(t) for t in combinations(range(6),3)]
    sites = []
    classes = []
    for first, second in product(menus,repeat=2):
        for i,j in product(range(4),repeat=2):
            edges = tuple(sorted(64*a+b for ia,a in enumerate(first) for ib,b in enumerate(second)
                                 if (ia == i) ^ (ib == j)))
            assert len(edges) == 6
            sites.append(edges)
            classes.append(int(i==0)+int(j==0))
    assert len(sites) == len(set(sites)) == 6400
    # Six-site supports are neighbors iff they retain at least two sites.
    pairs = defaultdict(list)
    for i, support in enumerate(sites):
        for retained in combinations(support,2):
            pairs[retained].append(i)
    graph = []
    for i, support in enumerate(sites):
        neighbors = set().union(*(pairs[key] for key in combinations(support,2)))
        neighbors.remove(i)
        graph.append(neighbors)
    for i, neighbors in enumerate(graph):
        assert all(i in graph[j] for j in neighbors)
    for kind in range(3):
        orbit = [i for i,t in enumerate(classes) if t == kind]
        degrees = {len(graph[i]) for i in orbit}
        assert len(degrees) == 1
        start = orbit[0]
        distance = {start:0}
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in distance:
                    distance[v] = distance[u]+1
                    queue.append(v)
        assert len(distance) == 6400
        print("triple-negative centers",kind,"class size",len(orbit),
              "degree",degrees.pop(),"distance counts",dict(sorted(Counter(distance.values()).items())))


if __name__ == '__main__':
    for n in (1,2,3,4,5,8,16,32,64):
        simultaneous_rows(n)
    print("Simultaneous two-site bridges checked through 64 boards.")
    two_boards()
