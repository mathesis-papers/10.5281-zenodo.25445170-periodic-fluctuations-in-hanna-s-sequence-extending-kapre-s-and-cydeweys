"""Exact checks for Hanna's triangle and its hyperbinary formula."""
from math import comb
from pathlib import Path
import argparse


def verify(table):
    expected = [tuple(map(int, line.split())) for line in table.read_text().splitlines()
                if line.strip() and not line.lstrip().startswith('#')]
    if [n for n, value in expected] != list(range(851)):
        raise ValueError("Expected the table for indices 0 through 850")
    h = [1]
    for n in range(1, 851):
        h.append(h[n // 2] + (0 if n % 2 else h[n // 2 - 1]))
    row = [1]
    trinomial = [1]
    endpoints = []
    for n, published in expected:
        if n:
            old_sum = sum(row)
            row = [2 * x + y for x, y in zip(row, row[1:] + [0])]
            row.append(row[0])
            assert sum(row) == 3 * old_sum - endpoints[-1] + row[0], n
        endpoints.append(row[0])
        assert row[0] == row[-1] == published, n
        weights = [comb(n-k, k) << (n-2*k) for k in range(n//2 + 1)]
        assert sum(w * endpoints[k] for k, w in enumerate(weights)) == published, n
        assert 4 * sum(w * 3**k for k, w in enumerate(weights)) == 3**(n+1) + (-1)**n, n
        v = [0, 0] + trinomial + [0, 0]
        trinomial = [x + y + z for x, y, z in zip(v, v[1:], v[2:])]
        assert (n+1)*published == sum(m*h[m-1]*trinomial[n+1-m] for m in range(1, n+2)), n
    print("A092687, n = 0..850. Triangle endpoints, binomial transform and hyperbinary formula agree with the table.")
    print("Weight identity verified for n = 0..850. A092688 row-sum recurrence verified for n = 1..850.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run Python without optimization to enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table', type=Path, help='OEIS b092687.txt')
    verify(parser.parse_args().table)
