"""
Project Euler Problem 311: Biclinic Integral Quadrilaterals
https://projecteuler.net/problem=311

Count biclinic integral quadrilaterals with squared-side sum at most 10^10.

Answer: 2466018557
"""
from math import isqrt

import numpy as np
from numba import njit


@njit
def _segmented_representation_count(maximum_sum: int,
                                    segment_span: int) -> int:
    total = 0
    # Relevant sums are even.  Use even segment endpoints so (z-lower)/2
    # indexes a compact counter array.
    lower = 0
    while lower <= maximum_sum:
        upper = min(maximum_sum + 2, lower + segment_span)
        counters = np.zeros((upper - lower) // 2, dtype=np.int16)
        maximum_x = int((upper - 1) ** 0.5)

        for x in range(maximum_x + 1):
            x_squared = x * x
            if x_squared >= upper:
                break
            needed = lower - x_squared
            y = 0 if needed <= 0 else int(needed ** 0.5)
            while x_squared + y * y < lower:
                y += 1
            if y < x + 2:
                y = x + 2
            if (y - x) & 1:
                y += 1

            maximum_y = int((upper - 1 - x_squared) ** 0.5)
            while y <= maximum_y:
                value = x_squared + y * y
                counters[(value - lower) // 2] += 1
                y += 2

        for count in counters:
            if count >= 3:
                total += count * (count - 1) * (count - 2) // 6
        lower = upper
    return total


def biclinic_quadrilateral_count(bound: int) -> int:
    # Apollonius gives a²+d²=b²+c²=(AO+BO)²+(BO-AO)², while the
    # four-side constraint makes this common sum at most bound/2.
    # Strict side ordering chooses any three distinct representations x<y
    # with equal parity, hence C(representation_count, 3).
    maximum_sum = bound // 2
    return _segmented_representation_count(maximum_sum, 10_000_000)


if __name__ == "__main__":
    print(biclinic_quadrilateral_count(10_000_000_000))
