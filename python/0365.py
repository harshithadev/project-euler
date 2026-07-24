"""
Project Euler Problem 365: A Huge Binomial Coefficient
https://projecteuler.net/problem=365

Sum C(10^18,10^9) modulo every product of three primes in (1000,5000).

Answer: 162619462356610313
"""

from math import isqrt


def primes_between(low: int, high: int) -> list[int]:
    sieve = bytearray(b"\x01") * high
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(high - 1) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * (
                (high - 1 - start) // prime + 1
            )
    return [
        prime for prime in range(low + 1, high)
        if sieve[prime]
    ]


def lucas_binomial(number: int, chosen: int, prime: int) -> int:
    factorial = [1] * prime
    for value in range(1, prime):
        factorial[value] = factorial[value - 1] * value % prime
    inverse = [1] * prime
    inverse[-1] = pow(factorial[-1], -1, prime)
    for value in range(prime - 1, 0, -1):
        inverse[value - 1] = inverse[value] * value % prime

    result = 1
    while number or chosen:
        top = number % prime
        bottom = chosen % prime
        if bottom > top:
            return 0
        result *= (
            factorial[top]
            * inverse[bottom]
            * inverse[top - bottom]
        )
        result %= prime
        number //= prime
        chosen //= prime
    return result


def huge_binomial_sum() -> int:
    primes = primes_between(1000, 5000)
    residues = [
        lucas_binomial(10 ** 18, 10 ** 9, prime)
        for prime in primes
    ]
    inverses = [[
        pow(primes[first], -1, primes[second])
        for second in range(first + 1, len(primes))
    ] for first in range(len(primes))]

    total = 0
    for first in range(len(primes) - 2):
        p = primes[first]
        a = residues[first]
        for second in range(first + 1, len(primes) - 1):
            q = primes[second]
            b = residues[second]
            x_pq = a + p * (
                (b - a) % q
                * inverses[first][second - first - 1]
                % q
            )
            pq = p * q
            for third in range(second + 1, len(primes)):
                r = primes[third]
                inverse_pq = (
                    inverses[first][third - first - 1]
                    * inverses[second][third - second - 1]
                ) % r
                total += x_pq + pq * (
                    (residues[third] - x_pq) % r
                    * inverse_pq % r
                )
    return total


if __name__ == "__main__":
    print(huge_binomial_sum())
