"""
Project Euler Problem 351: Hexagonal Orchards
https://projecteuler.net/problem=351

Find H(100,000,000).

Answer: 11762187201804552
"""

from math import isqrt


def totient_summatory(limit: int) -> int:
    """Compute the summatory totient at all harmonic-division values."""
    root = isqrt(limit)
    small = [0] * (root + 1)
    large = [0] * (limit // root + 1)

    for value in range(1, root + 1):
        result = value * (value + 1) // 2
        square_root = isqrt(value)
        for divisor in range(2, square_root + 1):
            result -= small[value // divisor]
        for quotient in range(1, square_root + 1):
            if value // quotient != quotient:
                result -= (
                    value // quotient
                    - value // (quotient + 1)
                ) * small[quotient]
        small[value] = result

    for index in range(limit // root, 0, -1):
        value = limit // index
        result = value * (value + 1) // 2
        square_root = isqrt(value)
        for divisor in range(2, square_root + 1):
            quotient = value // divisor
            if quotient <= root:
                result -= small[quotient]
            else:
                result -= large[index * divisor]
        for quotient in range(1, square_root + 1):
            if value // quotient != quotient:
                result -= (
                    value // quotient
                    - value // (quotient + 1)
                ) * small[quotient]
        large[index] = result
    return large[1]


def hidden_points(order: int) -> int:
    return (
        3 * order * (order + 1)
        - 6 * totient_summatory(order)
    )


if __name__ == "__main__":
    print(hidden_points(100_000_000))
