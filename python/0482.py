"""
Project Euler Problem 482: The Incenter of a Triangle
https://projecteuler.net/problem=482

Find S(10^7).

Answer: 1400824879147
"""

from math import gcd, isqrt, sqrt


def pythagorean_pairs(radius_limit, coordinate_limit):
    pairs = [[] for _ in range(radius_limit + 1)]
    for first in range(2, isqrt(coordinate_limit) + 2):
        for second in range(1, first):
            if (first - second) % 2 == 0 or gcd(first, second) != 1:
                continue
            a = first * first - second * second
            b = 2 * first * second
            hypotenuse = first * first + second * second
            for radius, coordinate in ((a, b), (b, a)):
                maximum = min(
                    radius_limit // radius,
                    coordinate_limit // coordinate,
                )
                for multiplier in range(1, maximum + 1):
                    pairs[multiplier * radius].append(
                        (
                            multiplier * coordinate,
                            multiplier * hypotenuse,
                        )
                    )
    return pairs


def incenter_sum(perimeter_limit):
    semiperimeter_limit = perimeter_limit // 2
    radius_limit = int(semiperimeter_limit * sqrt(3) / 9) + 2
    pairs = pythagorean_pairs(
        radius_limit, semiperimeter_limit - 2
    )
    total = 0
    for radius, entries in enumerate(pairs):
        coordinates = dict(entries)
        values = sorted(coordinates)
        radius_squared = radius * radius
        for first_index, first in enumerate(values):
            for second in values[first_index:]:
                denominator = first * second - radius_squared
                if denominator <= 0:
                    continue
                numerator = radius_squared * (first + second)
                if numerator % denominator:
                    continue
                third = numerator // denominator
                if (
                    third < second
                    or first + second + third > semiperimeter_limit
                    or third not in coordinates
                ):
                    continue
                total += (
                    2 * (first + second + third)
                    + coordinates[first]
                    + coordinates[second]
                    + coordinates[third]
                )
    return total


if __name__ == "__main__":
    assert incenter_sum(1000) == 3619
    print(incenter_sum(10**7))
