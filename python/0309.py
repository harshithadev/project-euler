"""
Project Euler Problem 309: Integer Ladders
https://projecteuler.net/problem=309

Count integer crossing-ladder triples with both ladder lengths below 1,000,000.

Answer: 210139
"""
import numpy as np
from numba import njit


@njit
def _gcd(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


@njit
def integer_ladder_count(limit: int) -> int:
    counts = np.zeros(limit, dtype=np.int32)
    m = 2
    while m * m < limit:
        for n in range(1 + (m & 1), m, 2):
            if _gcd(m, n) != 1:
                continue
            leg_a = m * m - n * n
            leg_b = 2 * m * n
            hypotenuse = m * m + n * n
            for scale in range(1, (limit - 1) // hypotenuse + 1):
                counts[scale * leg_a] += 1
                counts[scale * leg_b] += 1

        m += 1

    offsets = np.empty(limit + 1, dtype=np.int64)
    offsets[0] = 0
    for width in range(limit):
        offsets[width + 1] = offsets[width] + counts[width]
    heights = np.empty(offsets[limit], dtype=np.int32)
    cursors = offsets[:-1].copy()

    m = 2
    while m * m < limit:
        for n in range(1 + (m & 1), m, 2):
            if _gcd(m, n) != 1:
                continue
            leg_a = m * m - n * n
            leg_b = 2 * m * n
            hypotenuse = m * m + n * n
            for scale in range(1, (limit - 1) // hypotenuse + 1):
                width = scale * leg_a
                heights[cursors[width]] = scale * leg_b
                cursors[width] += 1
                width = scale * leg_b
                heights[cursors[width]] = scale * leg_a
                cursors[width] += 1
        m += 1

    total = 0
    for width in range(limit):
        start, end = offsets[width], offsets[width + 1]
        for left in range(start, end):
            for right in range(left + 1, end):
                first, second = heights[left], heights[right]
                if first * second % (first + second) == 0:
                    total += 1
    return total


if __name__ == "__main__":
    print(integer_ladder_count(1_000_000))
