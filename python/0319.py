"""
Project Euler Problem 319: Bounded Sequences
https://projecteuler.net/problem=319

Compute t(10^10) modulo 10^9.

Answer: 268457129
"""
from array import array
from functools import lru_cache


MODULUS = 1_000_000_000


def _cube_root(value: int) -> int:
    root = int(value ** (1 / 3))
    while (root + 1) ** 3 <= value:
        root += 1
    while root ** 3 > value:
        root -= 1
    return root


def _mobius_prefix(limit: int):
    mobius = array("b", [0]) * (limit + 1)
    mobius[1] = 1
    composite = bytearray(limit + 1)
    primes = []
    for value in range(2, limit + 1):
        if not composite[value]:
            primes.append(value)
            mobius[value] = -1
        for prime in primes:
            product = value * prime
            if product > limit:
                break
            composite[product] = 1
            if value % prime == 0:
                break
            mobius[product] = -mobius[value]
    prefix = array("i", [0]) * (limit + 1)
    running = 0
    for value in range(1, limit + 1):
        running += mobius[value]
        prefix[value] = running
    return prefix


class _Mertens:
    def __init__(self, maximum: int):
        root = _cube_root(maximum)
        self.limit = root * root
        self.prefix = _mobius_prefix(self.limit)
        self.cache = {}

    def value(self, limit: int) -> int:
        if limit <= self.limit:
            return self.prefix[limit]
        if limit in self.cache:
            return self.cache[limit]
        result = 1
        left = 2
        while left <= limit:
            quotient = limit // left
            right = limit // quotient
            result -= (right - left + 1) * self.value(quotient)
            left = right + 1
        self.cache[limit] = result
        return result


@lru_cache(maxsize=None)
def _geometric_difference(length: int, modulus: int) -> int:
    if length <= 0:
        return 0
    doubled = 2 * modulus
    sum_three = ((pow(3, length + 1, doubled) - 3) % doubled) // 2
    sum_two = (pow(2, length + 1, modulus) - 2) % modulus
    return (sum_three - sum_two - length) % modulus


def bounded_sequence_count(length: int,
                           modulus: int = MODULUS) -> int:
    mertens = _Mertens(length)
    total = 0
    left = 1
    while left <= length:
        quotient = length // left
        right = length // quotient
        mobius_sum = mertens.value(right) - mertens.value(left - 1)
        total += mobius_sum * _geometric_difference(quotient, modulus)
        total %= modulus
        left = right + 1
    return (total + 1) % modulus


if __name__ == "__main__":
    print(bounded_sequence_count(10 ** 10))
