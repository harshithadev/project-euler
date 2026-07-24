"""
Project Euler Problem 398: Cutting Rope
https://projecteuler.net/problem=398

Find E(10^7, 100), rounded to five decimal places.

Answer: 2010.59096
"""

from fractions import Fraction
from math import comb


def exact_expectation(length: int, segments: int) -> Fraction:
    denominator = comb(length - 1, segments - 1)
    result = Fraction()
    for threshold in range(
        1, (length - 1) // (segments - 1) + 1
    ):
        first_top = (
            length - (segments - 1) * threshold
            + segments - 2
        )
        second_top = (
            length - segments * threshold + segments - 1
        )
        first = (
            comb(first_top, segments - 1)
            if first_top >= segments - 1 else 0
        )
        second = (
            comb(second_top, segments - 1)
            if second_top >= segments - 1 else 0
        )
        count = segments * first - (segments - 1) * second
        if count == 0:
            break
        result += Fraction(count, denominator)
    return result


def expected_second_shortest(length: int, segments: int) -> float:
    degree = segments - 1
    denominator_top = length - 1
    inverse_denominators = [
        1 / (denominator_top - index)
        for index in range(degree)
    ]
    first_top = second_top = denominator_top
    result = 0.0
    while first_top >= degree:
        first_ratio = 1.0
        for index in range(degree):
            first_ratio *= (
                (first_top - index)
                * inverse_denominators[index]
            )
        if second_top >= degree:
            second_ratio = 1.0
            for index in range(degree):
                second_ratio *= (
                    (second_top - index) / (first_top - index)
                )
            multiplier = (
                segments - (segments - 1) * second_ratio
            )
        else:
            multiplier = segments
        result += first_ratio * multiplier
        first_top -= segments - 1
        second_top -= segments
    return result


if __name__ == "__main__":
    assert exact_expectation(3, 2) == 2
    assert exact_expectation(8, 3) == Fraction(16, 7)
    print(f"{expected_second_shortest(10 ** 7, 100):.5f}")
