"""
Project Euler Problem 504: Square on the Inside
https://projecteuler.net/problem=504

Count quadrilaterals for 1 <= a,b,c,d <= 100 with a square number of
interior lattice points.

Answer: 694687
"""

from math import gcd, isqrt

import numpy as np
from numba import njit


@njit(cache=True)
def square_interiors(limit, edge_points, squares):
    total = 0
    for first in range(1, limit + 1):
        for second in range(1, limit + 1):
            for third in range(1, limit + 1):
                for fourth in range(1, limit + 1):
                    interior = (
                        (first + third) * (second + fourth)
                        - edge_points[first, second]
                        - edge_points[second, third]
                        - edge_points[third, fourth]
                        - edge_points[first, fourth]
                    ) // 2 + 1
                    total += squares[interior]
    return total


def quadrilaterals(limit):
    edge_points = np.zeros((limit + 1, limit + 1), dtype=np.int32)
    for first in range(1, limit + 1):
        for second in range(1, limit + 1):
            edge_points[first, second] = gcd(first, second)
    maximum = 2 * limit * limit
    squares = np.zeros(maximum + 1, dtype=np.int8)
    for root in range(1, isqrt(maximum) + 1):
        squares[root * root] = 1
    return square_interiors(limit, edge_points, squares)


if __name__ == "__main__":
    assert quadrilaterals(4) == 42
    print(quadrilaterals(100))
