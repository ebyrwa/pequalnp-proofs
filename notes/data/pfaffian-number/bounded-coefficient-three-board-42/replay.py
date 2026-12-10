"""Cold replay using Python 3.10+ and a C++20 compiler."""

from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os
import sys

SOURCE = Path(__file__).resolve().parent
COLUMNS = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2]
SINGLETONS = sum((1 << i) for i, v in enumerate(COLUMNS) if sum(v))
assert SINGLETONS == 33047


def binary_vector(v):
    transformed = [v[0], *((a - v[0]) // 2 for a in v[1:5]), (sum(v) - 4 * v[0]) // 4]
    return sum((n & 1) << i for i, n in enumerate(transformed))


def prepare(directory):
    lines = (directory / "margins.in").read_text().splitlines()
    geometry = (directory / "geometry.in").read_text().splitlines()
    vectors = [binary_vector(v) for v in COLUMNS]
    assert list(map(list, COLUMNS)) == [
        list(map(int, line.split())) for line in geometry[1:17]
    ]
    cuts = [int(line) for line in geometry[17:]]
    blocks = [b for b in cuts if b.bit_count() == 6]
    assert len(blocks) == 16 and len(cuts) == 127 and int(lines[0]) == 1205
    assert set(blocks) == {
        m
        for w in range(32, 64)
        if (
            m := sum(1 << i for i, v in enumerate(vectors) if (w & v).bit_count() % 2)
        ).bit_count()
        == 6
    }
    with (directory / "ax.in").open("w") as target:
        print(len(lines) - 1, SINGLETONS, file=target)
        for i, line in enumerate(lines[1:]):
            print(i, line, file=target)
        print(*vectors, file=target)
        print(*blocks, file=target)
    (directory / "vectors.in").write_text(" ".join(map(str, vectors)))


def positive_control(directory, execute):
    terms = [
        tuple(map(int, line.split()))
        for line in (SOURCE / "formula45.txt").read_text().splitlines()
    ]
    assert (
        len(terms) == 45
        and len({t[:3] for t in terms}) == 45
        and all(abs(t[3]) in (1, 2) for t in terms)
    )
    for i, j, k in product(range(6), repeat=3):
        assert (
            sum(
                w * COLUMNS[a][i] * COLUMNS[b][j] * COLUMNS[c][k]
                for a, b, c, w in terms
            )
            == 8
        )
    for color, (filename, solver) in enumerate(
        [("roles.in", "binary_pairs"), ("sroles.in", "signed_pairs")]
    ):
        roles = []
        pairs = []
        for source in range(3):
            other = [j for j in range(3) if j != source]
            pair = []
            for a in other:
                b = next(j for j in other if j != a)
                cols = [[0] * 16 for _ in range(2)]
                for t in terms:
                    if t[3] % 2 and (SINGLETONS >> t[source]) & 1 == color:
                        cols[(SINGLETONS >> t[b]) & 1][t[a]] += 1
                pair.append(len(roles))
                roles.append(cols[0] + cols[1])
            pairs.append(([0] if color else []) + pair)
        with (directory / filename).open("w") as out:
            print(len(roles), file=out)
            for row in roles:
                print(*row, file=out)
            print(len(pairs), file=out)
            for pair in pairs:
                print(*pair, file=out)
        receipt = directory / "positive.out"
        execute(solver, receipt)
        assert [
            list(map(int, line.split())) for line in receipt.read_text().splitlines()
        ] == pairs
    print(
        "Positive control: 216 matching coefficients and six pair checks passed.",
        flush=True,
    )


def main():
    with TemporaryDirectory() as sandbox:
        directory = Path(sandbox)

        def script(name):
            run(
                [sys.executable, str(SOURCE / (name + ".py"))],
                cwd=directory,
                check=True,
            )

        def execute(name, out):
            with out.open("w") as f:
                run(
                    [str(directory / (name + (".exe" if os.name == "nt" else "")))],
                    cwd=directory,
                    check=True,
                    stdout=f,
                )

        for name in ["margins", "heavy", "partitions", "binary_pairs", "signed_pairs"]:
            run(
                [
                    os.environ.get("CXX", "g++"),
                    "-std=c++20",
                    "-O3",
                    str(SOURCE / (name + ".cpp")),
                    "-o",
                    str(directory / (name + (".exe" if os.name == "nt" else ""))),
                ],
                check=True,
            )
        script("sparse_three")
        script("histograms")
        execute("margins", directory / "margins.in")
        prepare(directory)
        execute("heavy", directory / "heavy.in")
        script("placements")
        execute("partitions", directory / "partitions.log")
        script("roles")
        execute("binary_pairs", directory / "feasible-roles.in")
        execute("signed_pairs", directory / "compatible-spairs.in")
        script("join")
        positive_control(directory, execute)
    print(
        "PASS: three boards require at least 42 terms with coefficients ±1/8 or ±1/4.",
        flush=True,
    )


if __name__ == "__main__":
    main()
