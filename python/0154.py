"""
Project Euler Problem 154: Exploring Pascal's Pyramid
https://projecteuler.net/problem=154

Count coefficients of (x + y + z)^200000 divisible by 10^12.

Answer: 479742450
"""
import numpy as np


def digit_sums(limit: int, base: int) -> np.ndarray:
    """Return the base-`base` digit sum of every integer through `limit`."""
    values = np.arange(limit + 1, dtype=np.int64)
    quotients = values.copy()
    sums = np.zeros(limit + 1, dtype=np.uint8)
    while np.any(quotients):
        sums += (quotients % base).astype(np.uint8)
        quotients //= base
    return sums


def count_coefficients(layer: int, power: int) -> int:
    """Count trinomial coefficients divisible by 10**power.

    Legendre's formula expresses each factorial valuation through digit sums.
    Only a <= b <= c are scanned; their 1, 3, or 6 permutations are counted.
    NumPy evaluates each row in compiled vector operations because the target
    layer contains more than three billion unordered positions.
    """
    values = np.arange(layer + 1, dtype=np.int64)
    sums_5 = digit_sums(layer, 5)
    sums_2 = np.fromiter(
        (number.bit_count() for number in range(layer + 1)),
        dtype=np.uint8,
        count=layer + 1,
    )
    required_5 = int(sums_5[layer]) + 4 * power
    required_2 = int(sums_2[layer]) + power

    total = 0
    for first in range(layer // 3 + 1):
        last_second = (layer - first) // 2
        second = values[first:last_second + 1]
        third = layer - first - second

        enough_5 = sums_5[first] + sums_5[second] + sums_5[third] >= required_5
        if not np.any(enough_5):
            continue
        second = second[enough_5]
        third = third[enough_5]
        enough_2 = sums_2[first] + sums_2[second] + sums_2[third] >= required_2
        total += 6 * int(np.count_nonzero(enough_2))

        def qualifies(a: int, b: int, c: int) -> bool:
            return (
                int(sums_5[a]) + int(sums_5[b]) + int(sums_5[c]) >= required_5
                and int(sums_2[a]) + int(sums_2[b]) + int(sums_2[c]) >= required_2
            )

        # Two equal exponents have only three distinct permutations.
        if qualifies(first, first, layer - 2 * first):
            total -= 3
        remainder = layer - first
        if remainder % 2 == 0 and qualifies(first, remainder // 2, remainder // 2):
            total -= 3
        # The all-equal term was subtracted twice but has one permutation.
        if layer == 3 * first and qualifies(first, first, first):
            total += 1
    return total


if __name__ == "__main__":
    print(count_coefficients(200_000, 12))
