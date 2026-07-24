"""
Project Euler Problem 421: Prime Factors of n^15+1
https://projecteuler.net/problem=421

Find the stated double sum for n <= 10^11 and primes <= 10^8.

Answer: 2304215802083466198
"""

from math import isqrt


def odd_primes(limit: int):
    size = (limit + 1) // 2
    flags = bytearray(b"\x01") * size
    flags[0] = 0
    for index in range(1, isqrt(limit) // 2 + 1):
        if flags[index]:
            prime = 2 * index + 1
            start = prime * prime // 2
            flags[start::prime] = b"\x00" * (
                (size - start - 1) // prime + 1
            )
    index = flags.find(1, 1)
    while index >= 0:
        yield 2 * index + 1
        index = flags.find(1, index + 1)


def exact_order_fifteen(value: int, prime: int) -> bool:
    return (
        value != 1
        and pow(value, 3, prime) != 1
        and pow(value, 5, prime) != 1
    )


def subgroup_generator(prime: int, order: int) -> int:
    exponent = (prime - 1) // order
    for base in range(2, min(prime, 500)):
        value = pow(base, exponent, prime)
        if (
            value != 1
            and (
                order != 15
                or exact_order_fifteen(value, prime)
            )
        ):
            return value
    raise RuntimeError("subgroup generator not found")


def prime_factor_sum(
    maximum_n: int, maximum_prime: int
) -> int:
    root_counts = [1] * 30
    root_counts[1] = 15
    root_counts[11] = 5
    for residue in (7, 13, 19):
        root_counts[residue] = 3
    result = (
        2 * ((maximum_n + 1) // 2)
        if maximum_prime >= 2 else 0
    )
    for prime in odd_primes(maximum_prime):
        order = root_counts[prime % 30]
        quotient, remainder = divmod(maximum_n, prime)
        if order == 1:
            count = quotient + (remainder == prime - 1)
        else:
            generator = subgroup_generator(prime, order)
            threshold = prime - remainder
            root = 1
            extra = 0
            for _ in range(order):
                extra += root >= threshold
                root = root * generator % prime
            count = order * quotient + extra
        result += prime * count
    return result


def small_distinct_prime_sum(number: int,
                             maximum_prime: int) -> int:
    value = number ** 15 + 1
    return sum(
        prime for prime in ([2] + list(odd_primes(maximum_prime)))
        if value % prime == 0
    )


if __name__ == "__main__":
    assert small_distinct_prime_sum(2, 10) == 3
    assert small_distinct_prime_sum(2, 1000) == 345
    assert small_distinct_prime_sum(10, 100) == 31
    assert small_distinct_prime_sum(10, 1000) == 483
    print(prime_factor_sum(10 ** 11, 10 ** 8))
