"""
Project Euler Problem 338: Cutting Rectangular Grid Paper
https://projecteuler.net/problem=338

Find G(10^12) modulo 10^8.

Answer: 15614292
"""

from numba import njit


MODULUS = 100_000_000


@njit
def divisor_summatory(number: int) -> int:
    """Return sum(floor(number / k), k=1..number)."""
    root = int(number ** 0.5)
    while (root + 1) * (root + 1) <= number:
        root += 1
    while root * root > number:
        root -= 1

    result = 0
    for divisor in range(1, root + 1):
        result += number // divisor
    return 2 * result - root * root


@njit
def triple_divisor_summatory(number: int, modulus: int) -> int:
    """Count ordered positive triples whose product is at most number."""
    boundary = int(number ** (1.0 / 3.0))
    while (boundary + 1) ** 3 <= number:
        boundary += 1
    while boundary ** 3 > number:
        boundary -= 1

    one_small = 0
    for first in range(1, boundary + 1):
        one_small += divisor_summatory(number // first)
        one_small %= modulus

    two_small = 0
    for first in range(1, boundary + 1):
        for second in range(1, boundary + 1):
            two_small += number // (first * second)
        two_small %= modulus

    return (
        3 * one_small
        - 3 * two_small
        + boundary ** 3
    ) % modulus


@njit
def adjacent_floor_product_sum(number: int, modulus: int) -> int:
    """Sum floor(N/i)*floor(N/(i-1)) using quotient blocks."""
    total = 0
    index = 2
    while index <= number:
        right_quotient = number // index
        left_quotient = number // (index - 1)
        right_end = number // right_quotient
        left_end = number // left_quotient + 1
        end = min(right_end, left_end, number)
        block_total = (
            (end - index + 1) % modulus
            * (right_quotient % modulus)
        ) % modulus
        block_total = (
            block_total * (left_quotient % modulus)
        ) % modulus
        total += block_total
        total %= modulus
        index = end + 1
    return total


@njit
def grid_cutting_sum(number: int,
                     modulus: int = MODULUS) -> int:
    product_sum = adjacent_floor_product_sum(number, modulus)
    triples = triple_divisor_summatory(number, modulus)
    pairs = divisor_summatory(number) % modulus
    return (product_sum - triples + pairs) % modulus


if __name__ == "__main__":
    print(grid_cutting_sum(10 ** 12))
