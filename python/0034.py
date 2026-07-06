"""
Project Euler Problem 34: Digit Factorials
https://projecteuler.net/problem=34

Find the sum of all numbers which are equal to the sum of the factorial of
their digits (excluding 1! and 2!).

Answer: 40730
"""
from math import factorial


def digit_factorial_sum() -> int:
    """Upper bound: 7 * 9! = 2540160, since an 8-digit number can't reach
    8 * 9!."""
    facts = [factorial(d) for d in range(10)]
    total = 0
    for n in range(10, 7 * facts[9] + 1):
        s, m = 0, n
        while m:
            s += facts[m % 10]
            if s > n:
                break
            m //= 10
        if s == n:
            total += n
    return total


if __name__ == "__main__":
    print(digit_factorial_sum())
