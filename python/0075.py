"""
Project Euler Problem 75: Singular Integer Right Triangles
https://projecteuler.net/problem=75

For how many wire lengths L <= 1,500,000 can exactly one integer-sided
right triangle be formed?

Answer: 161667
"""
from math import gcd


def singular_triangle_count(limit: int) -> int:
    """Generate primitive triples via Euclid's formula (m > n, coprime,
    opposite parity); every triple is a multiple of a primitive one, so
    count perimeter multiples in a flat array."""
    counts = [0] * (limit + 1)
    m = 2
    while 2 * m * (m + 1) <= limit:
        for n in range(1 + m % 2, m, 2):
            if gcd(m, n) == 1:
                perimeter = 2 * m * (m + n)
                for p in range(perimeter, limit + 1, perimeter):
                    counts[p] += 1
        m += 1
    return counts.count(1)


if __name__ == "__main__":
    print(singular_triangle_count(1_500_000))
