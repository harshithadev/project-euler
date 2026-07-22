"""
Project Euler Problem 112: Bouncy Numbers
https://projecteuler.net/problem=112

Find the least number for which exactly 99 percent of the positive integers
up to it are neither digit-increasing nor digit-decreasing.

Answer: 1587000
"""


def is_bouncy(number: int) -> bool:
    digits = str(number)
    increasing = all(left <= right for left, right in zip(digits, digits[1:]))
    decreasing = all(left >= right for left, right in zip(digits, digits[1:]))
    return not increasing and not decreasing


def first_bouncy_ratio(numerator: int, denominator: int) -> int:
    """Scan once while maintaining the bouncy count and compare the target
    proportion by integer cross multiplication, avoiding floating point."""
    bouncy = 0
    number = 0
    while True:
        number += 1
        bouncy += is_bouncy(number)
        if bouncy * denominator == number * numerator:
            return number


if __name__ == "__main__":
    print(first_bouncy_ratio(99, 100))
