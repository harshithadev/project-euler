"""
Project Euler Problem 198: Ambiguous Numbers
https://projecteuler.net/problem=198

Count ambiguous numbers x with 0 < x < 1/100 and denominator at most 10^8.

Answer: 52374425
"""
from math import isqrt


def ambiguous_count(max_denominator: int, reciprocal_bound: int = 100) -> int:
    """Count the required midpoints of neighbouring Farey fractions."""
    product_limit = max_denominator // 2

    # Midpoints of 0/1 and 1/n are 1/(2n).  Those below 1/R have
    # n > R/2; their reduced denominator is 2n.
    total = max(0, product_limit - reciprocal_bound // 2)

    # The remaining midpoints lie in a unique interval
    # (1/(n+1), 1/n), n >= R.  Stern-Brocot subdivision replaces a
    # denominator pair (a,b) by (a,a+b) and (a+b,b).
    for n in range(reciprocal_bound, isqrt(product_limit) + 1):
        stack = [(n, n + 1)]
        while stack:
            left, right = stack.pop()
            if left * right > product_limit:
                continue
            total += 1
            middle = left + right
            stack.append((left, middle))
            stack.append((middle, right))

    return total


if __name__ == "__main__":
    print(ambiguous_count(10 ** 8))
