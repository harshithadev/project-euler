"""
Project Euler Problem 432: Totient Sum
https://projecteuler.net/problem=432

Find the last nine digits of S(510510, 10^11).

Answer: 754862080
"""

from array import array
from math import isqrt


MODULUS = 1_000_000_000
SIEVE_LIMIT = 5_000_000


def totient_tables(limit: int):
    totient = array("I", [0]) * (limit + 1)
    totient[1] = 1
    primes = []
    for number in range(2, limit + 1):
        if totient[number] == 0:
            totient[number] = number - 1
            primes.append(number)
        for prime in primes:
            composite = number * prime
            if composite > limit:
                break
            if number % prime == 0:
                totient[composite] = totient[number] * prime
                break
            totient[composite] = totient[number] * (prime - 1)
    prefix = array("I", [0]) * (limit + 1)
    running = 0
    for number in range(1, limit + 1):
        running = (running + totient[number]) % MODULUS
        prefix[number] = running
    return totient, prefix, primes


def subset_products(primes):
    result = []
    for mask in range(1, 1 << len(primes)):
        value = 1
        parity = 0
        for index, prime in enumerate(primes):
            if mask >> index & 1:
                value *= prime
                parity ^= 1
        result.append((value, 1 if parity else -1))
    return sorted(result)


def totient_sum_last_digits(
    fixed: int = 510510, limit: int = 10**11
) -> int:
    totient, prefix, primes = totient_tables(SIEVE_LIMIT)
    factors = []
    remainder = fixed
    for prime in primes:
        if prime * prime > remainder:
            break
        if remainder % prime == 0:
            factors.append(prime)
            while remainder % prime == 0:
                remainder //= prime
    if remainder > 1:
        factors.append(remainder)
    subsets = subset_products(factors)
    fixed_totient = int(totient[fixed])
    phi_cache = {}

    def summatory_phi(value: int) -> int:
        if value <= SIEVE_LIMIT:
            return prefix[value]
        if value in phi_cache:
            return phi_cache[value]
        answer = value * (value + 1) // 2 % MODULUS
        root = isqrt(value)
        upper = value // root
        for small in range(1, upper):
            answer -= (
                prefix[small]
                * (value // small - value // (small + 1))
            )
        for divisor in range(2, root + 1):
            answer -= summatory_phi(value // divisor)
        answer %= MODULUS
        phi_cache[value] = answer
        return answer

    result_cache = {}

    def result(value: int) -> int:
        if value == 1:
            return fixed_totient
        if value in result_cache:
            return result_cache[value]
        answer = fixed_totient * summatory_phi(value)
        for product, sign in subsets:
            if product > value:
                break
            answer += sign * result(value // product)
        answer %= MODULUS
        result_cache[value] = answer
        return answer

    return result(limit)


def direct_totient_sum(fixed: int, limit: int) -> int:
    maximum = fixed * limit
    totient = list(range(maximum + 1))
    for prime in range(2, maximum + 1):
        if totient[prime] == prime:
            for multiple in range(prime, maximum + 1, prime):
                totient[multiple] -= totient[multiple] // prime
    return sum(
        totient[fixed * index] for index in range(1, limit + 1)
    )


if __name__ == "__main__":
    assert direct_totient_sum(510510, 2) == 276480
    print(f"{totient_sum_last_digits():09d}")
