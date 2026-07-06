"""
Project Euler Problem 52: Permuted Multiples
https://projecteuler.net/problem=52

Find the smallest x such that 2x, 3x, 4x, 5x, and 6x all contain the same
digits as x.

Answer: 142857
"""
from itertools import count


def smallest_permuted_multiple() -> int:
    for x in count(1):
        digits = sorted(str(x))
        if all(sorted(str(k * x)) == digits for k in range(2, 7)):
            return x


if __name__ == "__main__":
    print(smallest_permuted_multiple())
