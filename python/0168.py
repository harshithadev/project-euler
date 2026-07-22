"""
Project Euler Problem 168: Number Rotations
https://projecteuler.net/problem=168

Find the last five digits of the sum of all qualifying numbers below 10^100.

Answer: 59206
"""


def rotation_sum(maximum_digits: int, modulus: int = 100_000) -> int:
    """Solve the rotation equation for every last digit and multiplier."""
    total = 0
    for length in range(2, maximum_digits + 1):
        place = 10 ** (length - 1)
        for last_digit in range(1, 10):
            for multiplier in range(1, 10):
                numerator = last_digit * (place - multiplier)
                denominator = 10 * multiplier - 1
                if numerator % denominator:
                    continue
                prefix = numerator // denominator
                if 10 ** (length - 2) <= prefix < place:
                    total = (total + 10 * prefix + last_digit) % modulus
    return total


if __name__ == "__main__":
    print(rotation_sum(100))
