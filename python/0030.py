"""
Project Euler Problem 30: Digit Fifth Powers
https://projecteuler.net/problem=30

Find the sum of all numbers that can be written as the sum of fifth powers
of their digits.

Answer: 443839
"""


def digit_power_sum(power: int) -> int:
    """Upper bound: 7 digits max, since 7 * 9^5 = 413343 has only 6 digits.
    Precompute digit powers and scan up to 6 * 9^power."""
    powers = [d ** power for d in range(10)]
    limit = (power + 2) * 9 ** power
    total = 0
    for n in range(10, limit):
        s = 0
        m = n
        while m:
            s += powers[m % 10]
            if s > n:
                break
            m //= 10
        if s == n:
            total += n
    return total


if __name__ == "__main__":
    print(digit_power_sum(5))
