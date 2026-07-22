"""
Project Euler Problem 203: Squarefree Binomial Coefficients
https://projecteuler.net/problem=203

Sum the distinct squarefree values in the first 51 rows of Pascal's triangle.

Answer: 34029210557338
"""
from math import comb


def primes_up_to(limit: int) -> list[int]:
    primes = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in primes if prime * prime <= candidate):
            primes.append(candidate)
    return primes


def squarefree_binomial_sum(rows: int) -> int:
    coefficients = {
        comb(row, column)
        for row in range(rows)
        for column in range(row // 2 + 1)
    }
    prime_squares = [prime * prime for prime in primes_up_to(rows - 1)]
    return sum(
        coefficient
        for coefficient in coefficients
        if all(coefficient % square for square in prime_squares)
    )


if __name__ == "__main__":
    print(squarefree_binomial_sum(51))
