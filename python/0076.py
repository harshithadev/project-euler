"""
Project Euler Problem 76: Counting Summations
https://projecteuler.net/problem=76

How many different ways can 100 be written as a sum of at least two
positive integers?

Answer: 190569291
"""


def summation_count(n: int) -> int:
    """Partition-counting DP with parts 1..n-1 (excluding the single-term
    partition), identical to the coin-sum DP."""
    ways = [1] + [0] * n
    for part in range(1, n):
        for amount in range(part, n + 1):
            ways[amount] += ways[amount - part]
    return ways[n]


if __name__ == "__main__":
    print(summation_count(100))
