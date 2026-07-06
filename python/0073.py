"""
Project Euler Problem 73: Counting Fractions in a Range
https://projecteuler.net/problem=73

How many reduced proper fractions lie strictly between 1/3 and 1/2 for
denominators up to 12,000?

Answer: 7295372
"""
from math import gcd


def fractions_between(limit: int) -> int:
    count = 0
    for d in range(4, limit + 1):
        for n in range(d // 3 + 1, (d + 1) // 2):
            if gcd(n, d) == 1:
                count += 1
    return count


if __name__ == "__main__":
    print(fractions_between(12_000))
