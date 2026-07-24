"""
Project Euler Problem 577: Counting Hexagons
https://projecteuler.net/problem=577

Find the sum of H(n), 3 <= n <= 12345.

Answer: 265695031399260211
"""


def triangular(n):
    return n * (n + 1) // 2


def hexagons(n):
    return sum(
        scale * triangular(n + 1 - 3 * scale)
        for scale in range(1, n // 3 + 1)
    )


def hexagon_sum(limit):
    # Swap the sums: sum_{m=1..M} triangular(m) = C(M+2, 3).
    return sum(
        scale
        * (limit + 1 - 3 * scale)
        * (limit + 2 - 3 * scale)
        * (limit + 3 - 3 * scale)
        // 6
        for scale in range(1, limit // 3 + 1)
    )


if __name__ == "__main__":
    assert hexagons(3) == 1
    assert hexagons(6) == 12
    assert hexagons(20) == 966
    print(hexagon_sum(12345))
