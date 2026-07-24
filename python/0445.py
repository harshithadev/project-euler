"""
Project Euler Problem 445: Retractions A
https://projecteuler.net/problem=445

Sum R(C(10,000,000,k)) modulo 1,000,000,007.

Answer: 659104042
"""

import numpy as np
from numba import njit


MODULUS = 1_000_000_007


@njit
def modular_power(base, exponent):
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % MODULUS
        base = base * base % MODULUS
        exponent //= 2
    return result


@njit(cache=True)
def binomial_retraction_sum(limit: int) -> int:
    """
    R(n)=sigma_star(n)-n. Walk through C(N,k), updating its prime
    exponents and the product of (1+p^e) factors.
    """
    smallest = np.zeros(limit + 1, dtype=np.int32)
    prime_index = np.zeros(limit + 1, dtype=np.int32)
    primes = np.empty(limit // 2 + 1, dtype=np.int32)
    prime_count = 0
    for number in range(2, limit + 1):
        if smallest[number] == 0:
            smallest[number] = number
            primes[prime_count] = number
            prime_index[number] = prime_count + 1
            prime_count += 1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > limit:
                break
            smallest[product] = prime
            if prime == smallest[number]:
                break

    inverses = np.zeros(limit + 1, dtype=np.uint32)
    inverses[1] = 1
    for number in range(2, limit + 1):
        inverses[number] = (
            MODULUS
            - MODULUS // number
            * np.int64(inverses[MODULUS % number])
            % MODULUS
        )

    maximum_exponent = np.zeros(prime_count, dtype=np.int32)
    offset = np.zeros(prime_count, dtype=np.int32)
    term_count = 0
    for index in range(prime_count):
        quotient = limit
        exponent = 0
        prime = primes[index]
        while quotient:
            quotient //= prime
            exponent += quotient
        maximum_exponent[index] = exponent
        offset[index] = term_count
        term_count += exponent
    inverse_terms = np.empty(term_count, dtype=np.uint32)
    position = 0
    for index in range(prime_count):
        prime = primes[index]
        power = prime % MODULUS
        for _ in range(maximum_exponent[index]):
            inverse_terms[position] = (power + 1) % MODULUS
            position += 1
            power = power * prime % MODULUS

    chunk_size = 1_000_000
    prefix = np.empty(chunk_size, dtype=np.uint32)
    start = 0
    while start < term_count:
        end = min(start + chunk_size, term_count)
        product = 1
        for index in range(start, end):
            product = (
                product * np.int64(inverse_terms[index])
                % MODULUS
            )
            prefix[index - start] = product
        inverse_product = modular_power(product, MODULUS - 2)
        for index in range(end - 1, start - 1, -1):
            original = np.int64(inverse_terms[index])
            previous = (
                np.int64(prefix[index - start - 1])
                if index > start else 1
            )
            inverse_terms[index] = (
                inverse_product * previous % MODULUS
            )
            inverse_product = (
                inverse_product * original % MODULUS
            )
        start = end

    exponents = np.zeros(prime_count, dtype=np.int32)
    prime_powers = np.ones(prime_count, dtype=np.int64)
    unitary_product = 1
    zero_factors = 0
    sigma_sum = 0
    midpoint = limit // 2
    for selected in range(1, midpoint + 1):
        numerator = limit - selected + 1
        denominator = selected
        for value, direction in (
            (numerator, 1), (denominator, -1)
        ):
            remaining = value
            while remaining > 1:
                prime = smallest[remaining]
                index = prime_index[prime] - 1
                count = 0
                while remaining % prime == 0:
                    remaining //= prime
                    count += 1
                old_exponent = exponents[index]
                if old_exponent:
                    old_term = (
                        prime_powers[index] + 1
                    ) % MODULUS
                    if old_term:
                        unitary_product = (
                            unitary_product
                            * np.int64(inverse_terms[
                                offset[index] + old_exponent - 1
                            ])
                            % MODULUS
                        )
                    else:
                        zero_factors -= 1
                new_exponent = old_exponent + direction * count
                exponents[index] = new_exponent
                multiplier = (
                    modular_power(prime, count)
                    if direction > 0
                    else modular_power(
                        np.int64(inverses[prime]), count
                    )
                )
                prime_powers[index] = (
                    prime_powers[index] * multiplier % MODULUS
                )
                if new_exponent:
                    new_term = (
                        prime_powers[index] + 1
                    ) % MODULUS
                    if new_term:
                        unitary_product = (
                            unitary_product * new_term % MODULUS
                        )
                    else:
                        zero_factors += 1
        sigma = 0 if zero_factors else unitary_product
        sigma_sum += (
            sigma
            if limit % 2 == 0 and selected == midpoint
            else 2 * sigma
        )
        sigma_sum %= MODULUS
    binomial_sum = (modular_power(2, limit) - 2) % MODULUS
    return (sigma_sum - binomial_sum) % MODULUS


if __name__ == "__main__":
    assert binomial_retraction_sum(100_000) == 628701600
    print(binomial_retraction_sum(10_000_000))
