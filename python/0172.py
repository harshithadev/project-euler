"""
Project Euler Problem 172: Few Repeated Digits
https://projecteuler.net/problem=172

Count 18-digit numbers in which no digit occurs more than three times.

Answer: 227485267000992000
"""
from itertools import product
from math import factorial


def numbers_with_limited_repetition(length: int, maximum_copies: int) -> int:
    """Enumerate digit multiplicities and remove arrangements led by zero."""
    factorials = [factorial(value) for value in range(length + 1)]
    total = 0
    for counts in product(range(maximum_copies + 1), repeat=10):
        if sum(counts) != length:
            continue
        denominator = 1
        for count in counts:
            denominator *= factorials[count]
        arrangements = factorials[length] // denominator
        if counts[0]:
            leading_zero_denominator = factorials[counts[0] - 1]
            for count in counts[1:]:
                leading_zero_denominator *= factorials[count]
            arrangements -= factorials[length - 1] // leading_zero_denominator
        total += arrangements
    return total


if __name__ == "__main__":
    print(numbers_with_limited_repetition(18, 3))
