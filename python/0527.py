"""
Project Euler Problem 527: Randomized Binary Search
https://projecteuler.net/problem=527

Find R(10^10)-B(10^10), rounded to eight decimal places.

Answer: 11.92412011
"""

from functools import cache
from math import log


EULER_GAMMA = 0.5772156649015328606


def harmonic(number):
    if number < 2_000_000:
        return sum(1 / value for value in range(1, number + 1))
    inverse = 1 / number
    return (
        log(number)
        + EULER_GAMMA
        + inverse / 2
        - inverse**2 / 12
        + inverse**4 / 120
    )


def randomized(number):
    return 2 * (number + 1) / number * harmonic(number) - 3


@cache
def binary(number):
    if number <= 1:
        return float(number)
    left = (number + 1) // 2 - 1
    right = number - left - 1
    return 1 + left / number * binary(left) + right / number * binary(right)


if __name__ == "__main__":
    assert round(binary(6), 8) == 2.33333333
    assert round(randomized(6), 8) == 2.71666667
    print(f"{randomized(10**10) - binary(10**10):.8f}")
