"""
Project Euler Problem 556: Squarefree Gaussian Integers
https://projecteuler.net/problem=556

Find f(10^14).

Answer: 52126939292957
"""

import numpy as np
from numba import njit


@njit
def integer_square_root(n):
    root = int(n**0.5)
    while (root + 1) * (root + 1) <= n:
        root += 1
    while root * root > n:
        root -= 1
    return root


@njit
def precompute(limit):
    smallest = np.zeros(limit + 1, dtype=np.int32)
    smallest[0] = smallest[1] = 1
    root = integer_square_root(limit)
    for prime in range(2, root + 1):
        if smallest[prime] == 0:
            smallest[prime] = prime
            for multiple in range(prime * prime, limit + 1, prime):
                if smallest[multiple] == 0:
                    smallest[multiple] = prime
    for value in range(2, limit + 1):
        if smallest[value] == 0:
            smallest[value] = value

    mobius = np.zeros(limit + 1, dtype=np.int16)
    mobius[1] = 1
    for value in range(2, limit + 1):
        prime = smallest[value]
        rest, exponent = value // prime, 1
        while rest % prime == 0:
            rest //= prime
            exponent += 1
        if prime == 2:
            coefficient = -1 if exponent == 1 else 0
        elif prime % 4 == 1:
            coefficient = -2 if exponent == 1 else (1 if exponent == 2 else 0)
        else:
            coefficient = -1 if exponent == 2 else 0
        mobius[value] = coefficient * mobius[rest]
    prefix = np.zeros(limit + 1, dtype=np.int64)
    for value in range(1, limit + 1):
        prefix[value] = prefix[value - 1] + mobius[value]

    representations = np.zeros(limit + 1, dtype=np.uint16)
    representations[1] = 4
    for value in range(2, limit + 1):
        prime = smallest[value]
        rest, exponent = value // prime, 1
        while rest % prime == 0:
            rest //= prime
            exponent += 1
        base = representations[rest]
        if base == 0:
            representations[value] = 0
        elif prime == 2:
            representations[value] = base
        elif prime % 4 == 1:
            representations[value] = base * (exponent + 1)
        else:
            representations[value] = base if exponent % 2 == 0 else 0
    lattice = np.zeros(limit + 1, dtype=np.uint32)
    for value in range(1, limit + 1):
        lattice[value] = lattice[value - 1] + representations[value]
    return prefix, lattice


@njit
def lattice_points_nonzero(limit):
    radius = integer_square_root(limit)
    height, total = radius, 0
    for width in range(1, radius + 1):
        while width * width + height * height > limit:
            height -= 1
        total += height
    return 4 * (total + radius)


@njit
def squarefree_count(n, prefix, lattice):
    maximum = integer_square_root(n)
    small_limit = len(lattice) - 1
    total, divisor = 0, 1
    while divisor <= maximum:
        quotient = n // (divisor * divisor)
        last = min(integer_square_root(n // quotient), maximum)
        coefficient = prefix[last] - prefix[divisor - 1]
        if coefficient:
            points = (
                lattice[quotient]
                if quotient <= small_limit
                else lattice_points_nonzero(quotient)
            )
            total += coefficient * points
        divisor = last + 1
    return total // 4


if __name__ == "__main__":
    target = 10**14
    prefix, lattice = precompute(integer_square_root(target))
    assert squarefree_count(10, prefix, lattice) == 7
    assert squarefree_count(100, prefix, lattice) == 54
    assert squarefree_count(10**4, prefix, lattice) == 5218
    assert squarefree_count(10**8, prefix, lattice) == 52126906
    print(squarefree_count(target, prefix, lattice))
