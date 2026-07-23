"""
Project Euler Problem 278: Linear Combinations of Semiprimes
https://projecteuler.net/problem=278

Sum the largest nonrepresentable values for prime triples below 5000.

Answer: 1228215747273908452
"""
from sympy import primerange


def largest_nonrepresentable(p: int, q: int, r: int) -> int:
    return 2 * p * q * r - p * q - p * r - q * r


def semiprime_combination_sum(limit: int) -> int:
    primes = list(primerange(2, limit))
    prefix_sum = 0
    pair_product_sum = 0
    total = 0
    for index, prime in enumerate(primes):
        # Aggregate all pairs p<q from the preceding primes instead of visiting
        # every triple separately.  Across those pairs, sum(p+q)=(m-1)sum(p).
        pair_linear_sum = (index - 1) * prefix_sum if index >= 2 else 0
        total += (2 * prime - 1) * pair_product_sum - prime * pair_linear_sum
        pair_product_sum += prime * prefix_sum
        prefix_sum += prime
    return total


if __name__ == "__main__":
    print(semiprime_combination_sum(5000))
