"""
Project Euler Problem 143: Torricelli Triangles
https://projecteuler.net/problem=143

Sum distinct p+q+r <= 120000 arising from integral Torricelli triangles.

Answer: 30758397
"""
from math import gcd, isqrt


def torricelli_sum(limit: int) -> int:
    """Compatible distance pairs satisfy p^2+pq+q^2=square.  Generate their
    primitive parametrization, build an adjacency graph, and find triangles."""
    neighbours = [set() for _ in range(limit + 1)]
    for m in range(2, isqrt(limit) + 2):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m - n) % 3 == 0:
                continue
            first = m * m - n * n
            second = 2 * m * n + n * n
            for scale in range(1, limit // (first + second) + 1):
                left, right = sorted((scale * first, scale * second))
                neighbours[left].add(right)
                neighbours[right].add(left)

    totals = set()
    for p in range(1, limit // 3 + 1):
        for q in neighbours[p]:
            if q <= p:
                continue
            for r in neighbours[p] & neighbours[q]:
                if r > q and p + q + r <= limit:
                    totals.add(p + q + r)
    return sum(totals)


if __name__ == "__main__":
    print(torricelli_sum(120_000))
