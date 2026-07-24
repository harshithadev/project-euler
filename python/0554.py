"""
Project Euler Problem 554: Centaurs on a Chess Board
https://projecteuler.net/problem=554

Find the sum of C(F_i), 2 <= i <= 90, modulo 100000007.

Answer: 89539872
"""

import numpy as np
from numba import njit

MODULUS = 100_000_007


@njit
def sparse_factorials(targets):
    result = np.ones(len(targets), dtype=np.int64)
    position, value = 1, 1
    for index in range(1, targets[-1] + 1):
        value = value * index % MODULUS
        if position < len(targets) and index == targets[position]:
            result[position] = value
            position += 1
    return result


def needed_indices(numbers):
    needed = {0, 1}
    for number in numbers:
        total, chosen = 2 * number, number
        while total or chosen:
            upper, lower = total % MODULUS, chosen % MODULUS
            if lower <= upper:
                needed.update((upper, lower, upper - lower))
            total //= MODULUS
            chosen //= MODULUS
    return sorted(needed)


def binomial_mod(total, chosen, factorial, inverse):
    result = 1
    while total or chosen:
        upper, lower = total % MODULUS, chosen % MODULUS
        if lower > upper:
            return 0
        result = (
            result
            * factorial[upper]
            * inverse[lower]
            * inverse[upper - lower]
            % MODULUS
        )
        total //= MODULUS
        chosen //= MODULUS
    return result


def centaur_count(n, factorial, inverse):
    central = binomial_mod(2 * n, n, factorial, inverse)
    residue = n % MODULUS
    return (8 * central - 3 * residue * residue - 2 * residue - 7) % MODULUS


if __name__ == "__main__":
    fibonacci = [0, 1]
    for _ in range(2, 91):
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    targets = needed_indices(fibonacci[2:] + [1, 2, 10])
    values = sparse_factorials(np.array(targets, dtype=np.int64))
    factorial = dict(zip(targets, map(int, values)))
    inverse = {
        index: pow(value, MODULUS - 2, MODULUS)
        for index, value in factorial.items()
    }
    assert centaur_count(1, factorial, inverse) == 4
    assert centaur_count(2, factorial, inverse) == 25
    assert centaur_count(10, factorial, inverse) == 1477721
    print(
        sum(
            centaur_count(fibonacci[index], factorial, inverse)
            for index in range(2, 91)
        )
        % MODULUS
    )
