"""
Project Euler Problem 466: Distinct Terms in a Multiplication Table
https://projecteuler.net/problem=466

Find P(64, 10^16).

Answer: 258381958195474745
"""

from functools import lru_cache
from math import gcd


def minimal_divisors(values):
    result = []
    for value in sorted(set(values)):
        if value > 1 and not any(value % divisor == 0 for divisor in result):
            result.append(value)
    return tuple(result)


def forbidden_divisors(row, rows):
    return minimal_divisors(
        larger // gcd(larger, row) for larger in range(row + 1, rows + 1)
    )


def divisible_count(limit, divisors):
    divisors = tuple(value for value in divisors if value <= limit)

    @lru_cache(maxsize=None)
    def inclusion_exclusion(start, current_lcm):
        total = 0
        for index in range(start, len(divisors)):
            divisor = divisors[index]
            new_lcm = current_lcm // gcd(current_lcm, divisor) * divisor
            if new_lcm <= limit:
                total += limit // new_lcm
                total -= inclusion_exclusion(index + 1, new_lcm)
        return total

    return inclusion_exclusion(0, 1)


def distinct_products(rows, columns):
    cache = {}
    total = 0
    for row in range(1, rows + 1):
        forbidden = forbidden_divisors(row, rows)
        if forbidden not in cache:
            cache[forbidden] = divisible_count(columns, forbidden)
        total += columns - cache[forbidden]
    return total


if __name__ == "__main__":
    assert distinct_products(3, 4) == 8
    assert distinct_products(64, 64) == 1263
    assert distinct_products(12, 345) == 1998
    assert distinct_products(32, 10**15) == 13826382602124302
    print(distinct_products(64, 10**16))
