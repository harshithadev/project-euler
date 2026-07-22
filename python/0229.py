"""
Project Euler Problem 229: Four Representations Using Squares
https://projecteuler.net/problem=229

Count integers up to 2*10^9 represented by a^2+k*b^2 for k=1,2,3,7.

Answer: 11325263
"""
from math import sqrt

import numpy as np
from numba import njit


@njit
def four_representation_count(limit: int, block_size: int = 4_000_000) -> int:
    maximum_a = int(sqrt(limit))
    next_b = np.ones((4, maximum_a + 1), dtype=np.int32)
    multipliers = np.array((1, 2, 3, 7), dtype=np.int64)
    total = 0

    for low in range(0, limit + 1, block_size):
        high = min(limit + 1, low + block_size)
        represented = np.zeros(high - low, dtype=np.uint8)

        for multiplier_index in range(4):
            multiplier = multipliers[multiplier_index]
            flag = 1 << multiplier_index
            for a in range(1, maximum_a + 1):
                square_a = a * a
                if square_a + multiplier > limit:
                    break
                b = next_b[multiplier_index, a]
                value = square_a + multiplier * b * b
                while value < high:
                    represented[value - low] |= flag
                    b += 1
                    value = square_a + multiplier * b * b
                next_b[multiplier_index, a] = b

        for flags in represented:
            if flags == 15:
                total += 1

    return total


if __name__ == "__main__":
    print(four_representation_count(2_000_000_000))
