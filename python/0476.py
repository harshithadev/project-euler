"""
Project Euler Problem 476: Circle Packing II
https://projecteuler.net/problem=476

Find S(1803), rounded to five decimal places.

Answer: 110242.87794
"""

from math import pi, sqrt

from numba import njit


def packed_area(first, second, third):
    first, second, third = sorted((first, second, third))
    semiperimeter = (first + second + third) / 2
    radius_squared = (
        (semiperimeter - first)
        * (semiperimeter - second)
        * (semiperimeter - third)
        / semiperimeter
    )
    sine_first = sqrt(
        (semiperimeter - second)
        * (semiperimeter - third)
        / (second * third)
    )
    sine_second = sqrt(
        (semiperimeter - first)
        * (semiperimeter - third)
        / (first * third)
    )
    ratio_first = (1 - sine_first) / (1 + sine_first)
    if sine_second <= 2 * sine_first / (1 + sine_first * sine_first):
        ratio_second = (1 - sine_second) / (1 + sine_second)
        factor = 1 + ratio_first**2 + ratio_second**2
    else:
        factor = 1 + ratio_first**2 + ratio_first**4
    return pi * radius_squared * factor


@njit(cache=True)
def average_without_pi(limit):
    total = 0.0
    count = 0
    for first in range(1, limit // 2 + 1):
        for second in range(first, limit - first + 1):
            for difference in range(1, first + 1):
                third = first + second - difference
                twice_sum = 2 * (first + second)
                first_part = 2 * first - difference
                second_part = 2 * second - difference
                radius_squared = (
                    difference
                    * first_part
                    * second_part
                    / (4.0 * (twice_sum - difference))
                )
                sine_first = sqrt(
                    difference
                    * first_part
                    / (4.0 * second * third)
                )
                sine_second = sqrt(
                    difference
                    * second_part
                    / (4.0 * first * third)
                )
                ratio_first = (1 - sine_first) / (1 + sine_first)
                if (
                    sine_second
                    <= 2 * sine_first / (1 + sine_first * sine_first)
                ):
                    ratio_second = (1 - sine_second) / (1 + sine_second)
                    factor = 1 + ratio_first**2 + ratio_second**2
                else:
                    factor = 1 + ratio_first**2 + ratio_first**4
                total += radius_squared * factor
                count += 1
    return total / count


def average_area(limit):
    return pi * average_without_pi(limit)


if __name__ == "__main__":
    assert round(packed_area(1, 1, 1), 5) == 0.31998
    assert round(average_area(2), 5) == 0.31998
    assert round(average_area(5), 5) == 1.25899
    print(f"{average_area(1803):.5f}")
