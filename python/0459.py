"""
Project Euler Problem 459: Flipping Game
https://projecteuler.net/problem=459

Find W(10^6).

Answer: 3996390106631
"""

from functools import lru_cache
from math import isqrt

import numpy as np
from numba import njit


MAX_NIMBER = 1024
FERMAT_POWERS = [1 << (1 << exponent) for exponent in range(7)]


@njit(cache=True)
def strip_frequencies(limit, lengths):
    """Return a strip game's prefix nimber and its nimber frequencies."""
    prefixes = np.zeros(limit + 1, dtype=np.int32)
    frequencies = np.zeros(MAX_NIMBER, dtype=np.int64)
    marks = np.zeros(MAX_NIMBER, dtype=np.int32)
    counts = np.zeros(MAX_NIMBER, dtype=np.int32)
    touched = np.zeros(MAX_NIMBER, dtype=np.int32)
    allowed = 0

    for end in range(1, limit + 1):
        while allowed < len(lengths) and lengths[allowed] <= end:
            allowed += 1

        previous = prefixes[end - 1]
        touched_count = 0
        for index in range(allowed):
            candidate = previous ^ prefixes[end - lengths[index]]
            if marks[candidate] != end:
                marks[candidate] = end
                counts[candidate] = 1
                touched[touched_count] = candidate
                touched_count += 1
            else:
                counts[candidate] += 1

        mex = 0
        while marks[mex] == end:
            mex += 1

        prefixes[end] = previous ^ mex
        for index in range(touched_count):
            candidate = touched[index]
            frequencies[candidate ^ mex] += counts[candidate]

    return int(prefixes[limit]), frequencies


def fermat_index(value):
    index = 0
    while (
        index + 1 < len(FERMAT_POWERS)
        and FERMAT_POWERS[index + 1] <= value
    ):
        index += 1
    return index


@lru_cache(maxsize=None)
def nim_multiply(first, second):
    """Multiply two nimbers using recursive Fermat-power decomposition."""
    if first == 0 or second == 0:
        return 0
    if first == 1:
        return second
    if second == 1:
        return first
    if first < second:
        first, second = second, first

    first_index = fermat_index(first)
    second_index = fermat_index(second)
    if first_index != second_index:
        if first_index > second_index:
            fermat = FERMAT_POWERS[first_index]
            quotient, remainder = divmod(first, fermat)
            return (
                nim_multiply(quotient, second) << (1 << first_index)
            ) ^ nim_multiply(remainder, second)

        fermat = FERMAT_POWERS[second_index]
        quotient, remainder = divmod(second, fermat)
        return (
            nim_multiply(first, quotient) << (1 << second_index)
        ) ^ nim_multiply(first, remainder)

    fermat = FERMAT_POWERS[first_index]
    first_high, first_low = divmod(first, fermat)
    second_high, second_low = divmod(second, fermat)
    high_product = nim_multiply(first_high, second_high)
    low_product = nim_multiply(first_low, second_low)
    cross_product = nim_multiply(
        first_high ^ first_low, second_high ^ second_low
    ) ^ low_product
    correction = nim_multiply(high_product, fermat >> 1)
    return (
        (cross_product << (1 << first_index))
        ^ low_product
        ^ correction
    )


def nim_power(base, exponent):
    result = 1
    while exponent:
        if exponent & 1:
            result = nim_multiply(result, base)
        base = nim_multiply(base, base)
        exponent //= 2
    return result


def winning_moves(limit):
    squares = np.array(
        [number * number for number in range(1, isqrt(limit) + 1)],
        dtype=np.int32,
    )
    triangles = np.array(
        [
            number * (number + 1) // 2
            for number in range(1, isqrt(2 * limit) + 1)
            if number * (number + 1) // 2 <= limit
        ],
        dtype=np.int32,
    )

    square_nimber, square_frequency = strip_frequencies(limit, squares)
    triangle_nimber, triangle_frequency = strip_frequencies(
        limit, triangles
    )
    board_nimber = nim_multiply(square_nimber, triangle_nimber)

    if board_nimber == 0:
        square_zero = int(square_frequency[0])
        triangle_zero = int(triangle_frequency[0])
        return (
            square_zero * int(triangle_frequency.sum())
            + (int(square_frequency.sum()) - square_zero) * triangle_zero
        )

    total = 0
    for square in range(1, MAX_NIMBER):
        if square_frequency[square]:
            inverse = nim_power(square, 2**16 - 2)
            triangle = nim_multiply(board_nimber, inverse)
            if triangle < MAX_NIMBER:
                total += int(square_frequency[square]) * int(
                    triangle_frequency[triangle]
                )
    return total


if __name__ == "__main__":
    assert winning_moves(1) == 1
    assert winning_moves(2) == 0
    assert winning_moves(5) == 8
    assert winning_moves(100) == 31395
    print(winning_moves(10**6))
