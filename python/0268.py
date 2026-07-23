"""
Project Euler Problem 268: At Least Four Distinct Prime Factors Less Than 100
https://projecteuler.net/problem=268

Count positive integers below 10^16 divisible by at least four distinct primes
below 100.

Answer: 785478606870985
"""
from math import comb

from sympy import primerange


def numbers_with_small_prime_factors(
    upper_bound: int, minimum_factors: int, prime_limit: int
) -> int:
    maximum = upper_bound - 1
    primes = list(primerange(2, prime_limit))
    total = 0

    def choose(start: int, product: int, chosen: int) -> None:
        nonlocal total
        for index in range(start, len(primes)):
            next_product = product * primes[index]
            if next_product > maximum:
                break
            next_chosen = chosen + 1
            if next_chosen >= minimum_factors:
                coefficient = (-1) ** (next_chosen - minimum_factors) * comb(
                    next_chosen - 1, minimum_factors - 1
                )
                total += coefficient * (maximum // next_product)
            choose(index + 1, next_product, next_chosen)

    choose(0, 1, 0)
    return total


if __name__ == "__main__":
    print(numbers_with_small_prime_factors(10 ** 16, 4, 100))
