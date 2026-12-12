"""Explore the base-tree criterion. This program is separate from the Lean proofs.

Run python examples.py for the regression suite. To test your own cone, give
the parents of base vertices 2, 3, ... in order, starting at base vertex 1.
For example python examples.py 1 2 3 4 5 6 tests the seven-vertex path.
The apex 0 and all its incident edges are implicit.
"""
from itertools import product
from collections import Counter
import sys


def edges(x, y):
    return min(x, y), max(x, y)


def inspect(base):
    if len(base) < 4:
        raise ValueError("the illustrated large-tree test starts at four base vertices")
    all_edges = {edges(i, j) for i in base for j in base[i]}
    candidates = {(i, j) for i, j in all_edges if len(base[i]) <= 2 and len(base[j]) <= 2}
    witnesses = []
    for i, j in sorted(all_edges):
        for x, y in product(sorted(base[i] - {j}), sorted(base[j] - {i})):
            path = {edges(x, i), edges(i, j), edges(j, y)}
            if not witnesses or candidates - path:
                witnesses.append((x, i, j, y))
            candidates &= path
            if not candidates:
                return "five_fourths", witnesses
    # On an input tree, all but at most one edge through one vertex
    # is the union of the star and single-subdivision cases.
    if max(map(len, base.values())) >= len(base) - 2:
        return "four_thirds", sorted(candidates)
    return "interval_only", sorted(candidates)


def grow(parents):
    base = {v: set() for v in range(1, len(parents) + 2)}
    for v, p in enumerate(parents, 2):
        if not 1 <= p < v:
            raise ValueError(f"vertex {v} must choose a parent from 1 through {v - 1}")
        base[p].add(v)
        base[v].add(p)
    return base


def pruefer(code):
    n = len(code) + 2
    base = {v: set() for v in range(1, n + 1)}
    degree = {v: 1 + code.count(v) for v in base}
    for u in code:
        v = min(i for i in base if degree[i] == 1)
        degree[v] -= 1
        degree[u] -= 1
        base[v].add(u)
        base[u].add(v)
    x, y = [v for v in base if degree[v] == 1]
    base[x].add(y)
    base[y].add(x)
    return base


def reference(base):
    # Direct shape tests independent of the path intersection algorithm.
    for u in base:
        absent = set(base) - {u} - base[u]
        if len(absent) <= 1:
            return "four_thirds"
    for i in base:
        for j in base[i]:
            if len(base[i]) != 2 or len(base[j]) != 2:
                continue
            b, = base[i] - {j}
            d, = base[j] - {i}
            if all(base[x] in ({b}, {d}) for x in set(base) - {b, i, j, d}):
                return "interval_only"
    return "five_fourths"


def regression():
    cases = [
        ("star", [1, 1, 1, 1, 1], "four_thirds"),
        ("one subdivision", [1, 1, 1, 1, 2], "four_thirds"),
        ("path on five", [1, 2, 3, 4], "interval_only"),
        ("path on six", [1, 2, 3, 4, 5], "interval_only"),
        ("two endpoint bunches", [1, 2, 3, 1, 1, 4, 4], "interval_only"),
        ("path on seven", [1, 2, 3, 4, 5, 6], "five_fourths"),
        ("double star", [1, 1, 1, 2, 2], "five_fourths"),
    ]
    for name, parents, expected in cases:
        label, data = inspect(grow(parents))
        if label != expected:
            raise RuntimeError(name)
        print(f"{name}  {label}  {data}")
    print("Path-intersection vs direct shapes, labelled input regression only")
    for n in range(4, 8):
        counts = Counter()
        for code in product(range(1, n + 1), repeat=n - 2):
            tree = pruefer(code)
            label, _ = inspect(tree)
            if label != reference(tree):
                raise RuntimeError(code)
            counts[label] += 1
        print(n, "base vertices", sum(counts.values()), "inputs", dict(sorted(counts.items())))
    print("PASS examples and regression. No thresholds computed or assumed by Lean.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        regression()
    else:
        try:
            print(*inspect(grow([int(x) for x in sys.argv[1:]])))
        except ValueError as exc:
            raise SystemExit(str(exc)) from None
