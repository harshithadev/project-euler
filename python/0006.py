"""
Project Euler Problem 6: Sum Square Difference
https://projecteuler.net/problem=6

Find the difference between the square of the sum and the sum of the
squares of the first 100 natural numbers.

Answer: 25164150
"""


def sum_square_difference(n: int) -> int:
    """Closed forms: sum = n(n+1)/2, sum of squares = n(n+1)(2n+1)/6."""
    s = n * (n + 1) // 2
    sq = n * (n + 1) * (2 * n + 1) // 6
    return s * s - sq


if __name__ == "__main__":
    print(sum_square_difference(100))
