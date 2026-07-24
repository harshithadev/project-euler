"""
Project Euler Problem 408: Admissible Paths Through a Grid
https://projecteuler.net/problem=408

Find P(10,000,000) modulo 1,000,000,007.

Answer: 299742733
"""

from math import isqrt

import numpy as np
from numba import njit


MODULUS = 1_000_000_007


def inadmissible_points(bound: int):
    squares = [
        root * root for root in range(1, isqrt(bound) + 1)
    ]
    square_sums = {
        root * root
        for root in range(1, isqrt(2 * bound) + 1)
    }
    points = [
        (x_coordinate, y_coordinate)
        for x_coordinate in squares
        for y_coordinate in squares
        if x_coordinate + y_coordinate in square_sums
    ]
    points.sort(key=lambda point: (sum(point), point[0]))
    return np.asarray(points, dtype=np.int64).reshape((-1, 2))


@njit
def modular_power(base: int, exponent: int, modulus: int) -> int:
    base = np.int64(base)
    result = np.int64(1)
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result


@njit
def factorial_tables(limit: int, modulus: int):
    factorial = np.empty(limit + 1, dtype=np.uint32)
    inverse_factorial = np.empty(limit + 1, dtype=np.uint32)
    factorial[0] = 1
    for number in range(1, limit + 1):
        factorial[number] = (
            np.int64(factorial[number - 1]) * number % modulus
        )
    inverse_factorial[limit] = modular_power(
        int(factorial[limit]), modulus - 2, modulus
    )
    for number in range(limit, 0, -1):
        inverse_factorial[number - 1] = (
            np.int64(inverse_factorial[number]) * number % modulus
        )
    return factorial, inverse_factorial


@njit
def binomial(
    top: int, bottom: int, factorial, inverse_factorial
) -> int:
    return (
        np.int64(factorial[top])
        * np.int64(inverse_factorial[bottom]) % MODULUS
        * np.int64(inverse_factorial[top - bottom]) % MODULUS
    )


@njit(cache=True)
def path_count_from_points(bound: int, points) -> int:
    factorial, inverse_factorial = factorial_tables(
        2 * bound, MODULUS
    )
    point_count = len(points)
    ways = np.zeros(point_count, dtype=np.int64)
    for index in range(point_count):
        x_coordinate = points[index, 0]
        y_coordinate = points[index, 1]
        total = binomial(
            x_coordinate + y_coordinate,
            x_coordinate,
            factorial,
            inverse_factorial,
        )
        for previous in range(index):
            previous_x = points[previous, 0]
            previous_y = points[previous, 1]
            if (
                previous_x <= x_coordinate
                and previous_y <= y_coordinate
            ):
                delta_x = x_coordinate - previous_x
                delta_y = y_coordinate - previous_y
                total -= (
                    ways[previous]
                    * binomial(
                        delta_x + delta_y,
                        delta_x,
                        factorial,
                        inverse_factorial,
                    )
                ) % MODULUS
        ways[index] = total % MODULUS

    total = binomial(
        2 * bound, bound, factorial, inverse_factorial
    )
    for index in range(point_count):
        x_coordinate = points[index, 0]
        y_coordinate = points[index, 1]
        total -= (
            ways[index]
            * binomial(
                2 * bound - x_coordinate - y_coordinate,
                bound - x_coordinate,
                factorial,
                inverse_factorial,
            )
        ) % MODULUS
    return total % MODULUS


def admissible_path_count(bound: int) -> int:
    return int(path_count_from_points(
        bound, inadmissible_points(bound)
    ))


if __name__ == "__main__":
    assert admissible_path_count(5) == 252
    assert admissible_path_count(16) == 596994440
    assert admissible_path_count(1000) == 341920854
    print(admissible_path_count(10_000_000))
