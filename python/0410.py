"""
Project Euler Problem 410: Circle and Tangent Line
https://projecteuler.net/problem=410

Find F(10^8,10^9) + F(10^9,10^8).

Answer: 799999783589946560
"""

import numpy as np
from numba import njit


@njit
def distinct_odd_prime_factor_counts(limit: int):
    counts = np.zeros(limit // 2 + 1, dtype=np.uint8)
    for prime in range(3, limit + 1, 2):
        if counts[prime // 2] == 0:
            for multiple in range(
                prime, limit + 1, 2 * prime
            ):
                counts[multiple // 2] += 1
    return counts


@njit
def block_prefixes(limit: int, counts, block_size: int):
    block_count = limit // block_size + 1
    even = np.zeros(block_count + 1, dtype=np.int64)
    odd = np.zeros(block_count + 1, dtype=np.int64)
    for number in range(2, limit + 1, 2):
        odd_part = number // (number & -number)
        even[number // block_size + 1] += (
            1 << counts[odd_part // 2]
        )
    for number in range(3, limit + 1, 2):
        factor_count = counts[number // 2]
        if factor_count:
            odd[number // block_size + 1] += (
                1 << (factor_count - 1)
            )
    for index in range(1, len(even)):
        even[index] += even[index - 1]
        odd[index] += odd[index - 1]
    return even, odd


@njit
def direct_weight_sum(
    left: int, right: int, parity: int, counts
) -> int:
    if left % 2 != parity:
        left += 1
    result = 0
    for number in range(left, right + 1, 2):
        if parity == 0:
            odd_part = number // (number & -number)
            result += 1 << counts[odd_part // 2]
        else:
            factor_count = counts[number // 2]
            if factor_count:
                result += 1 << (factor_count - 1)
    return result


@njit
def weight_sum(
    left: int,
    right: int,
    parity: int,
    counts,
    prefix,
    block_size: int,
) -> int:
    if left > right:
        return 0
    if left % 2 != parity:
        left += 1
    if left > right:
        return 0
    left_block = left // block_size
    right_block = right // block_size
    if left_block == right_block:
        return direct_weight_sum(
            left, right, parity, counts
        )
    return (
        prefix[right_block] - prefix[left_block + 1]
        + direct_weight_sum(
            left, (left_block + 1) * block_size - 1,
            parity, counts,
        )
        + direct_weight_sum(
            right_block * block_size, right,
            parity, counts,
        )
    )


@njit
def tangent_count(
    radius_bound: int,
    coordinate_bound: int,
    counts,
    even_prefix,
    odd_prefix,
    block_size: int,
) -> int:
    maximum = min(radius_bound, coordinate_bound)
    total = 0
    start = 1
    while start <= maximum:
        radius_quotient = radius_bound // start
        coordinate_quotient = coordinate_bound // start
        end = min(
            maximum,
            radius_bound // radius_quotient,
            coordinate_bound // coordinate_quotient,
        )
        odd_coordinates = (coordinate_quotient + 1) // 2
        even_coordinates = coordinate_quotient // 2
        per_even = 4 * (
            odd_coordinates * ((radius_quotient + 1) // 2)
            + even_coordinates * (radius_quotient // 2)
        )
        per_odd = (
            4 * radius_quotient * coordinate_quotient
        )
        total += per_even * weight_sum(
            start, end, 0, counts,
            even_prefix, block_size,
        )
        total += per_odd * weight_sum(
            start, end, 1, counts,
            odd_prefix, block_size,
        )
        start = end + 1
    return total + 2 * radius_bound * coordinate_bound


@njit(cache=True)
def requested_tangent_count() -> int:
    limit = 10 ** 8
    block_size = 1024
    counts = distinct_odd_prime_factor_counts(limit)
    even, odd = block_prefixes(
        limit, counts, block_size
    )
    assert tangent_count(
        1, 5, counts, even, odd, block_size
    ) == 10
    assert tangent_count(
        2, 10, counts, even, odd, block_size
    ) == 52
    assert tangent_count(
        10, 100, counts, even, odd, block_size
    ) == 3384
    return (
        tangent_count(
            10 ** 8, 10 ** 9, counts,
            even, odd, block_size,
        )
        + tangent_count(
            10 ** 9, 10 ** 8, counts,
            even, odd, block_size,
        )
    )


if __name__ == "__main__":
    print(requested_tangent_count())
