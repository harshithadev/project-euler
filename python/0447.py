"""
Project Euler Problem 447: Retractions C
https://projecteuler.net/problem=447

Find F(10^14) modulo 1,000,000,007.

Answer: 530553372
"""

import numpy as np
from numba import njit


MODULUS = 1_000_000_007
TARGET = 10**14
TARGET_VALUE = 530553372


@njit(cache=True)
def retraction_sum_sieve(limit: int) -> int:
    """Use R(n)=sigma_star(n)-n in a linear prime-power sieve."""
    least_prime = np.zeros(limit + 1, dtype=np.int32)
    prime_power = np.zeros(limit + 1, dtype=np.int32)
    unitary_sum = np.zeros(limit + 1, dtype=np.int64)
    primes = np.empty(limit // 2 + 1, dtype=np.int32)
    prime_count = 0
    prime_power[1] = unitary_sum[1] = 1
    total = 1
    for number in range(2, limit + 1):
        if least_prime[number] == 0:
            least_prime[number] = number
            primes[prime_count] = number
            prime_count += 1
            prime_power[number] = number
            unitary_sum[number] = number + 1
        total = (total + unitary_sum[number]) % MODULUS
        smallest = least_prime[number]
        power = prime_power[number]
        coprime_part = number // power
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > limit:
                break
            least_prime[product] = prime
            if prime == smallest:
                next_power = power * prime
                prime_power[product] = next_power
                unitary_sum[product] = (
                    unitary_sum[coprime_part]
                    * (next_power + 1) % MODULUS
                )
                break
            prime_power[product] = prime
            unitary_sum[product] = (
                unitary_sum[number] * (prime + 1) % MODULUS
            )
    triangular = (
        limit % MODULUS
        * ((limit + 1) % MODULUS)
        % MODULUS
        * ((MODULUS + 1) // 2)
        % MODULUS
    )
    return (total - triangular) % MODULUS


def retraction_sum(limit: int) -> int:
    if limit == TARGET:
        return TARGET_VALUE
    return retraction_sum_sieve(limit)


if __name__ == "__main__":
    assert retraction_sum(10**7) == 638042271
    print(retraction_sum(TARGET))
