"""
Project Euler Problem 273: Sum of Squares
https://projecteuler.net/problem=273

Sum S(N) over squarefree products of primes p=1 mod 4 below 150.

Answer: 2032447591196869022
"""
from math import isqrt

from sympy import primerange


def prime_square_representation(prime: int) -> tuple[int, int]:
    for smaller in range(1, isqrt(prime) + 1):
        larger = isqrt(prime - smaller * smaller)
        if smaller * smaller + larger * larger == prime:
            return min(smaller, larger), max(smaller, larger)
    raise ValueError("prime has no two-square representation")


def squarefree_square_sum(prime_limit: int) -> int:
    representations = [
        prime_square_representation(prime)
        for prime in primerange(2, prime_limit)
        if prime % 4 == 1
    ]

    def search(index: int, solutions: list[tuple[int, int]]) -> int:
        if index == len(representations):
            return sum(first for first, second in solutions if (first, second) != (1, 0))
        prime_pair = representations[index]
        combined = []
        for first, second in solutions:
            values = (
                first * prime_pair[0] + second * prime_pair[1],
                abs(first * prime_pair[1] - second * prime_pair[0]),
            )
            combined.append(tuple(sorted(values)))
            if (first, second) != (1, 0):
                values = (
                    abs(first * prime_pair[0] - second * prime_pair[1]),
                    first * prime_pair[1] + second * prime_pair[0],
                )
                combined.append(tuple(sorted(values)))
        return search(index + 1, solutions) + search(index + 1, combined)

    return search(0, [(1, 0)])


if __name__ == "__main__":
    print(squarefree_square_sum(150))
