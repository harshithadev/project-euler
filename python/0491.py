"""
Project Euler Problem 491: Double Pandigital Number Divisible by 11
https://projecteuler.net/problem=491

Count double pandigital numbers divisible by 11.

Answer: 194505988824000
"""

from math import factorial


def double_pandigital_count(maximum_digit):
    positions = maximum_digit + 1
    total_digit_sum = maximum_digit * (maximum_digit + 1)
    total = 0

    def choose(digit, remaining, odd_sum, counts):
        nonlocal total
        if digit > maximum_digit:
            if remaining or (2 * odd_sum - total_digit_sum) % 11:
                return
            odd_permutations = factorial(positions)
            even_permutations = factorial(positions)
            for count in counts:
                odd_permutations //= factorial(count)
                even_permutations //= factorial(2 - count)
            if counts[0]:
                leading_zero = factorial(positions - 1)
                leading_zero //= factorial(counts[0] - 1)
                for count in counts[1:]:
                    leading_zero //= factorial(count)
                odd_permutations -= leading_zero
            total += odd_permutations * even_permutations
            return
        for count in range(min(2, remaining) + 1):
            choose(
                digit + 1,
                remaining - count,
                odd_sum + count * digit,
                counts + [count],
            )

    choose(0, positions, 0, [])
    return total


if __name__ == "__main__":
    print(double_pandigital_count(9))
