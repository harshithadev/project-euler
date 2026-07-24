"""
Project Euler Problem 452: Long Products
https://projecteuler.net/problem=452

Find F(10^9,10^9) modulo 1,234,567,891.

Answer: 345558983
"""

from functools import lru_cache
from math import isqrt


MODULUS = 1_234_567_891
SIEVE_LIMIT = 1_000_000


flags = bytearray(b"\1") * (SIEVE_LIMIT + 1)
flags[:2] = b"\0\0"
for prime in range(2, isqrt(SIEVE_LIMIT) + 1):
    if flags[prime]:
        flags[prime * prime::prime] = b"\0" * (
            (SIEVE_LIMIT - prime * prime) // prime + 1
        )
PRIMES = [
    number for number in range(2, SIEVE_LIMIT + 1)
    if flags[number]
]
PI = [0] * (SIEVE_LIMIT + 1)
for number in range(1, SIEVE_LIMIT + 1):
    PI[number] = PI[number - 1] + flags[number]


def integer_root(number: int, degree: int) -> int:
    estimate = int(number ** (1 / degree))
    while (estimate + 1) ** degree <= number:
        estimate += 1
    while estimate**degree > number:
        estimate -= 1
    return estimate


@lru_cache(maxsize=None)
def phi_count(number: int, prime_count: int) -> int:
    if prime_count == 0:
        return number
    if prime_count == 1:
        return number - number // 2
    return (
        phi_count(number, prime_count - 1)
        - phi_count(
            number // PRIMES[prime_count - 1],
            prime_count - 1,
        )
    )


@lru_cache(maxsize=None)
def prime_count(number: int) -> int:
    if number <= SIEVE_LIMIT:
        return PI[number]
    a = prime_count(integer_root(number, 4))
    b = prime_count(isqrt(number))
    c = prime_count(integer_root(number, 3))
    result = (
        phi_count(number, a)
        + (b + a - 2) * (b - a + 1) // 2
    )
    for index in range(a, b):
        quotient = number // PRIMES[index]
        result -= prime_count(quotient)
        if index < c:
            for second in range(index, prime_count(isqrt(quotient))):
                result -= (
                    prime_count(quotient // PRIMES[second])
                    - second
                )
    return result


def long_products(limit: int) -> int:
    maximum_exponent = limit.bit_length() - 1
    weights = [1] * (maximum_exponent + 1)
    for exponent in range(1, maximum_exponent + 1):
        weights[exponent] = (
            weights[exponent - 1]
            * ((limit + exponent - 1) % MODULUS)
            % MODULUS
            * pow(exponent, MODULUS - 2, MODULUS)
            % MODULUS
        )

    @lru_cache(maxsize=None)
    def subtotal(maximum: int, start: int) -> int:
        if maximum < 2 or PRIMES[start] > maximum:
            return 1
        first_prime = PRIMES[start]
        if first_prime * first_prime > maximum:
            return (
                1
                + (
                    prime_count(maximum)
                    - prime_count(first_prime - 1)
                ) * weights[1]
            ) % MODULUS
        root = isqrt(maximum)
        result = (
            1
            + (prime_count(maximum) - prime_count(root))
            * weights[1]
        ) % MODULUS
        index = start
        while PRIMES[index] <= root:
            prime = PRIMES[index]
            power = prime
            exponent = 1
            while power <= maximum:
                result += (
                    weights[exponent]
                    * subtotal(maximum // power, index + 1)
                )
                result %= MODULUS
                exponent += 1
                power *= prime
            index += 1
        return result

    return subtotal(limit, 0)


if __name__ == "__main__":
    assert long_products(10) == 571
    assert long_products(10**6) == 252903833
    print(long_products(10**9))
