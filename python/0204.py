"""
Project Euler Problem 204: Generalised Hamming Numbers
https://projecteuler.net/problem=204

Count the generalized Hamming numbers of type 100 not exceeding 10^9.

Answer: 2944730
"""
from functools import lru_cache


def primes_up_to(limit: int) -> tuple[int, ...]:
    primes = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in primes if prime * prime <= candidate):
            primes.append(candidate)
    return tuple(primes)


def hamming_count(limit: int, hamming_type: int) -> int:
    primes = primes_up_to(hamming_type)

    @lru_cache(maxsize=None)
    def count(maximum: int, prime_index: int) -> int:
        if prime_index < 0:
            return 1
        prime = primes[prime_index]
        without_prime = count(maximum, prime_index - 1)
        with_prime = count(maximum // prime, prime_index) if maximum >= prime else 0
        return without_prime + with_prime

    return count(limit, len(primes) - 1)


if __name__ == "__main__":
    print(hamming_count(10 ** 9, 100))
