"""
Project Euler Problem 216: The Primality of 2n^2 - 1
https://projecteuler.net/problem=216

Count prime values of 2n^2-1 for 1 < n <= 50,000,000.

Answer: 5437849
"""
import numpy as np


def prime_quadratic_count(limit: int) -> int:
    """Use the two modular roots of each discovered factor as sieve strides."""
    if limit < 2:
        return 0

    sequence = np.arange(limit + 1, dtype=np.uint64)
    np.square(sequence, out=sequence)
    sequence *= 2
    sequence -= 1
    sequence[:2] = 0

    composite = np.zeros(limit + 1, dtype=np.bool_)
    prime_count = limit - 1

    for index in range(2, limit + 1):
        prime = int(sequence[index])
        if not 1 < prime <= 2 * limit:
            continue

        starts = (index + prime, index + (2 * (prime - index)) % prime)
        for start in starts:
            if start <= index:
                start += prime

            values = sequence[start::prime]
            flags = composite[start::prime]
            prime_count -= int(np.count_nonzero(~flags))
            flags[:] = True

            divisible = values % prime == 0
            while divisible.any():
                values[divisible] //= prime
                divisible = values % prime == 0

    return prime_count


if __name__ == "__main__":
    print(prime_quadratic_count(50_000_000))
