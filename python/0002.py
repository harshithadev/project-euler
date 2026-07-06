"""
Project Euler Problem 2: Even Fibonacci Numbers
https://projecteuler.net/problem=2

Sum the even-valued terms of the Fibonacci sequence whose values do not
exceed four million.

Answer: 4613732
"""


def even_fibonacci_sum(limit: int) -> int:
    """Every third Fibonacci number is even, so step directly through the
    even subsequence instead of checking parity of every term."""
    total = 0
    a, b = 1, 2
    while a <= limit:
        if a % 2 == 0:
            total += a
        a, b = b, a + b
    return total


if __name__ == "__main__":
    print(even_fibonacci_sum(4_000_000))
