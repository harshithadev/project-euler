"""
Project Euler Problem 337: Totient Stairstep Sequences
https://projecteuler.net/problem=337

Find S(20,000,000) modulo 10^8.

Answer: 85068035
"""

import numpy as np
from numba import njit


MODULUS = 100_000_000


@njit(cache=True)
def stairstep_sequences(limit: int) -> int:
    """Use a totient sieve and range-add/point-query Fenwick DP."""
    phi = np.arange(limit + 1, dtype=np.int32)
    for prime in range(2, limit + 1):
        if phi[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                phi[multiple] -= phi[multiple] // prime

    differences = np.zeros(limit + 1, dtype=np.int32)
    total = 0
    for value in range(2, limit + 1):
        if value == 6:
            ways = 1
        else:
            index = int(phi[value])
            ways = 0
            while index:
                ways += int(differences[index])
                if ways >= MODULUS:
                    ways -= MODULUS
                index -= index & -index

        total += ways
        if total >= MODULUS:
            total -= MODULUS

        left = int(phi[value]) + 1
        if left < value and ways:
            index = left
            while index <= limit:
                updated = int(differences[index]) + ways
                if updated >= MODULUS:
                    updated -= MODULUS
                differences[index] = updated
                index += index & -index

            index = value
            while index <= limit:
                updated = int(differences[index]) - ways
                if updated < 0:
                    updated += MODULUS
                differences[index] = updated
                index += index & -index
    return total


if __name__ == "__main__":
    print(stairstep_sequences(20_000_000))
