"""
Project Euler Problem 414: Kaprekar Constant
https://projecteuler.net/problem=414

Find the last 18 digits of the stated sum of S(6k+3).

Answer: 552506775824935461
"""

import numpy as np
from numba import njit


MODULUS = 10 ** 18


@njit
def state_index(first: int, second: int) -> int:
    return first * (first + 1) // 2 + second


@njit(cache=True)
def kaprekar_sum(base: int) -> int:
    parameter = (base - 3) // 6
    target = state_index(
        4 * parameter + 2, 2 * parameter + 1
    )
    size = base * (base + 1) // 2
    following = np.zeros(size, dtype=np.int32)
    weights = np.zeros(size, dtype=np.int64)
    for first in range(1, base):
        row = first * (first + 1) // 2
        complement = base - first
        low = min(first - 1, complement)
        high = max(first - 1, complement)
        following[row] = state_index(
            base - 1 - low, base - 1 - high
        )
        weights[row] = complement * (20 * first - 10)
        for second in range(1, first + 1):
            a = first
            b = complement
            c = second - 1
            d = base - second - 1
            if a > b:
                a, b = b, a
            if c > d:
                c, d = d, c
            if a > c:
                a, c = c, a
            if b > d:
                b, d = d, b
            if b > c:
                b, c = c, b
            following[row + second] = state_index(
                base - 1 - a, d - b
            )
            weights[row + second] = (
                complement
                * (
                    30 * first - 10
                    if second == first
                    else 120 * second * (first - second) - 20
                )
            )

    distances = np.full(size, -1, dtype=np.int16)
    distances[0] = 0
    distances[target] = 0
    path = np.empty(size, dtype=np.int32)
    total = 0
    for start in range(1, size):
        if distances[start] != -1:
            continue
        current = start
        length = 0
        while distances[current] == -1:
            path[length] = current
            length += 1
            current = following[current]
        distance = distances[current]
        for path_index in range(length - 1, -1, -1):
            node = path[path_index]
            distance += 1
            distances[node] = distance
            total += weights[node] * (distance + 1)
    total += weights[target] - 1
    return total % MODULUS


@njit(cache=True)
def requested_kaprekar_sum() -> int:
    total = 0
    for multiplier in range(2, 301):
        total = (
            total + kaprekar_sum(6 * multiplier + 3)
        ) % MODULUS
    return total


if __name__ == "__main__":
    assert kaprekar_sum(15) == 5274369
    assert kaprekar_sum(111) == 400668930299
    print(f"{requested_kaprekar_sum():018d}")
