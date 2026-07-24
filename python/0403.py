"""
Project Euler Problem 403: Lattice Points Enclosed by Parabola and Line
https://projecteuler.net/problem=403

Find S(10^12) modulo 10^8.

Answer: 18224771
"""

from math import isqrt


def value(number: int) -> int:
    return (number ** 3 + 5 * number + 6) // 6


def prefix(number: int) -> int:
    if number < 0:
        return 0
    square = number * number
    cube = square * number
    fourth = square * square
    return (
        fourth + 2 * cube + 11 * square
        + 34 * number + 24
    ) // 24


def double_prefix(number: int) -> int:
    if number < 0:
        return 0
    first = number * (number + 1) // 2
    second = (
        number * (number + 1) * (2 * number + 1) // 6
    )
    third = first * first
    fourth = (
        number * (number + 1) * (2 * number + 1)
        * (3 * number * number + 3 * number - 1) // 30
    )
    return (
        fourth + 2 * third + 11 * second
        + 34 * first + 24 * (number + 1)
    ) // 24


def prefix_range(left: int, right: int) -> int:
    return (
        0 if left > right
        else double_prefix(right) - double_prefix(left - 1)
    )


def lattice_point_sum(bound: int) -> int:
    root = isqrt(bound)
    total = 2 * prefix(bound) - 1
    if bound >= 1:
        total += 2 * (
            prefix(bound + 1) + prefix(bound - 2) - 1
        )
    if bound >= 2:
        total += 2 * (value(bound) + value(bound + 1))

    small_total = 0
    for parameter in range(2, min(root, bound - 1) + 1):
        quotient = bound // parameter
        small_total += (
            prefix(quotient + parameter)
            + prefix(quotient - parameter) - 1
        )
    total += 2 * small_total

    large_total = 0
    for quotient in range(1, root + 1):
        left = max(bound // (quotient + 1) + 1, root + 1)
        right = bound // quotient
        if left > right or right <= root:
            continue
        if right == bound:
            right -= 1
        if left <= right:
            large_total += (
                prefix_range(left + quotient, right + quotient)
                - prefix_range(
                    left - quotient - 1,
                    right - quotient - 1,
                )
            )
    total += 2 * large_total
    diagonal = 2 * min(bound // 2, isqrt(bound)) + 1
    return (total + diagonal) // 2


if __name__ == "__main__":
    assert lattice_point_sum(5) == 344
    assert lattice_point_sum(100) == 26709528
    print(lattice_point_sum(10 ** 12) % (10 ** 8))
