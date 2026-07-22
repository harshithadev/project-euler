"""
Project Euler Problem 113: Non-bouncy Numbers
https://projecteuler.net/problem=113

Count the positive integers below 10^100 whose digits are monotonic in at
least one direction.

Answer: 51161058134250
"""
from math import comb


def non_bouncy_count(digits: int) -> int:
    """Stars-and-bars counts increasing and decreasing digit strings; subtract
    zero and the repeated-digit strings counted in both families."""
    return comb(digits + 9, 9) + comb(digits + 10, 10) - 10 * digits - 2


if __name__ == "__main__":
    print(non_bouncy_count(100))
