"""
Project Euler Problem 77: Prime Summations
https://projecteuler.net/problem=77

What is the first value that can be written as the sum of primes in over
five thousand different ways?

Answer: 71
"""
from sympy import primerange


def first_with_prime_partitions(threshold: int) -> int:
    limit = 100  # grows if needed; 71 is well inside
    while True:
        primes = list(primerange(2, limit + 1))
        ways = [1] + [0] * limit
        for p in primes:
            for amount in range(p, limit + 1):
                ways[amount] += ways[amount - p]
        for n in range(2, limit + 1):
            if ways[n] > threshold:
                return n
        limit *= 2


if __name__ == "__main__":
    print(first_with_prime_partitions(5000))
