"""
Project Euler Problem 425: Prime Connection
https://projecteuler.net/problem=425

Find F(10^7), the sum of primes that are not 2's relatives.

Answer: 46479497324
"""

import numpy as np
from numba import njit


@njit
def prime_flags(limit: int):
    flags = np.ones(limit, dtype=np.uint8)
    flags[:2] = 0
    for prime in range(2, int(limit ** 0.5) + 1):
        if flags[prime]:
            for multiple in range(prime * prime, limit, prime):
                flags[multiple] = 0
    return flags


@njit
def root(parents, value):
    while parents[value] != value:
        parents[value] = parents[parents[value]]
        value = parents[value]
    return value


@njit
def unite(parents, sizes, first, second):
    first = root(parents, first)
    second = root(parents, second)
    if first == second:
        return
    if sizes[first] < sizes[second]:
        first, second = second, first
    parents[second] = first
    sizes[first] += sizes[second]


@njit(cache=True)
def nonrelative_sum(limit: int) -> int:
    """Activate primes in order and maintain their connected components."""
    primes = prime_flags(limit + 1)
    parents = np.arange(limit + 1, dtype=np.int32)
    sizes = np.ones(limit + 1, dtype=np.int32)
    answer = 0
    for value in range(2, limit + 1):
        if not primes[value]:
            continue

        highest_place = 1
        while highest_place * 10 <= value:
            highest_place *= 10

        place = 1
        while place <= highest_place:
            old_digit = value // place % 10
            first_digit = 1 if place == highest_place else 0
            for digit in range(first_digit, old_digit):
                neighbor = value - (old_digit - digit) * place
                if primes[neighbor]:
                    unite(parents, sizes, value, neighbor)
            place *= 10

        if highest_place > 1:
            neighbor = value % highest_place
            if (
                neighbor >= highest_place // 10
                and primes[neighbor]
            ):
                unite(parents, sizes, value, neighbor)

        if root(parents, value) != root(parents, 2):
            answer += value
    return answer


if __name__ == "__main__":
    assert nonrelative_sum(10**3) == 431
    assert nonrelative_sum(10**4) == 78728
    print(nonrelative_sum(10**7))
