"""
Project Euler Problem 428: Necklace of Circles
https://projecteuler.net/problem=428

Find T(1,000,000,000).

Answer: 747215561862
"""

from functools import lru_cache
from math import isqrt


def character(number: int) -> int:
    remainder = number % 3
    return 0 if remainder == 0 else (1 if remainder == 1 else -1)


def character_prefix(limit: int) -> int:
    return (limit + 2) // 3 - (limit + 1) // 3


def primes_through(limit: int):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            start = prime * prime
            flags[start::prime] = b"\0" * (
                (limit - start) // prime + 1
            )
    return [
        number for number in range(2, limit + 1)
        if flags[number]
    ]


class PrimeTables:
    """Min_25-style tables for pi(x) and sum character(p)."""

    def __init__(self, limit: int):
        self.limit = limit
        self.root = isqrt(limit)
        values = []
        index = 1
        while index <= limit:
            quotient = limit // index
            values.append(quotient)
            index = limit // quotient + 1
        self.values = values
        self.small_index = [0] * (self.root + 1)
        self.large_index = [0] * (self.root + 1)
        for index, value in enumerate(values):
            if value <= self.root:
                self.small_index[value] = index
            else:
                self.large_index[limit // value] = index

        self.prime_count = [value - 1 for value in values]
        self.character_sum = [
            character_prefix(value) - 1 for value in values
        ]
        self.primes = primes_through(self.root)
        character_prime_prefix = [0]
        for prime in self.primes:
            character_prime_prefix.append(
                character_prime_prefix[-1] + character(prime)
            )

        for prime_index, prime in enumerate(self.primes, 1):
            square = prime * prime
            if square > limit:
                break
            primes_before = prime_index - 1
            character_before = character_prime_prefix[
                prime_index - 1
            ]
            prime_character = character(prime)
            for index, value in enumerate(values):
                if value < square:
                    break
                quotient_index = self.index_of(value // prime)
                self.prime_count[index] -= (
                    self.prime_count[quotient_index]
                    - primes_before
                )
                self.character_sum[index] -= (
                    prime_character
                    * (
                        self.character_sum[quotient_index]
                        - character_before
                    )
                )

    def index_of(self, value: int) -> int:
        if value <= self.root:
            return self.small_index[value]
        return self.large_index[self.limit // value]

    def count(self, value: int) -> int:
        return self.prime_count[self.index_of(value)]

    def character_prime_sum(self, value: int) -> int:
        return self.character_sum[self.index_of(value)]


class MultiplicativeSums:
    """
    Sum tau(m^2) and chi(m)*sum_(d|m^2) chi(d), restricted to gcd(m,6)=1.
    """

    def __init__(self, limit: int):
        self.table = PrimeTables(limit)
        self.primes = [
            prime for prime in self.table.primes if prime >= 5
        ]

    def prime_sum_f(self, limit: int) -> int:
        excluded = (limit >= 2) + (limit >= 3)
        return 3 * (self.table.count(limit) - excluded)

    def prime_sum_g(self, limit: int) -> int:
        excluded = (limit >= 2) + (limit >= 3)
        character_sum = self.table.character_prime_sum(limit)
        character_sum += limit >= 2
        return (
            self.table.count(limit) - excluded
            + 2 * character_sum
        )

    @staticmethod
    def prime_power_f(prime: int, exponent: int) -> int:
        return 2 * exponent + 1

    @staticmethod
    def prime_power_g(prime: int, exponent: int) -> int:
        if prime % 3 == 1:
            return 2 * exponent + 1
        return -1 if exponent & 1 else 1

    def recurrence(self, prime_sum, prime_power):
        primes = self.primes

        @lru_cache(maxsize=None)
        def subtotal(limit: int, start: int) -> int:
            previous = primes[start - 1] if start else 1
            if (
                start >= len(primes)
                or primes[start] * primes[start] > limit
            ):
                return prime_sum(limit) - prime_sum(previous)
            result = prime_sum(limit) - prime_sum(previous)
            for index in range(start, len(primes)):
                prime = primes[index]
                if prime * prime > limit:
                    break
                power = prime
                exponent = 1
                while power * prime <= limit:
                    result += (
                        prime_power(prime, exponent)
                        * subtotal(limit // power, index + 1)
                    )
                    result += prime_power(prime, exponent + 1)
                    power *= prime
                    exponent += 1
            return result

        return subtotal

    def sum_f(self, limit: int) -> int:
        if not hasattr(self, "_f"):
            self._f = self.recurrence(
                self.prime_sum_f, self.prime_power_f
            )
        return 1 + self._f(limit, 0)

    def sum_g(self, limit: int) -> int:
        if not hasattr(self, "_g"):
            self._g = self.recurrence(
                self.prime_sum_g, self.prime_power_g
            )
        return 1 + self._g(limit, 0)


def necklace_triplets(limit: int) -> int:
    """
    Apply Steiner's circle-necklace criterion after writing b=2^i*3^j*m.
    The resulting divisor counts are accumulated through two multiplicative
    summatory functions over m coprime to 6.
    """
    sums = MultiplicativeSums(limit)
    f_cache = {}
    g_cache = {}

    def f(value):
        if value not in f_cache:
            f_cache[value] = sums.sum_f(value)
        return f_cache[value]

    def g(value):
        if value not in g_cache:
            g_cache[value] = sums.sum_g(value)
        return g_cache[value]

    answer = 0
    power_two = 1
    exponent_two = 0
    while power_two <= limit:
        power_three = 1
        exponent_three = 0
        while power_two * power_three <= limit:
            quotient = limit // (power_two * power_three)
            divisor_sum = f(quotient)
            answer += (
                (2 * exponent_two + 2)
                * (2 * exponent_three + 1)
                * divisor_sum
            )
            answer += (
                (2 * exponent_two + 3)
                * (2 * exponent_three + 2)
                * divisor_sum
            )
            if exponent_three:
                answer += (
                    (2 * exponent_three - 1)
                    * (2 * exponent_two + 3)
                    * divisor_sum
                )
            power_three *= 3
            exponent_three += 1
        power_two *= 2
        exponent_two += 1

    power_two = 1
    exponent_two = 0
    while power_two <= limit:
        quotient = limit // power_two
        sign = 1 if exponent_two % 2 == 0 else -1
        answer += (
            (2 * exponent_two + 3) * f(quotient)
            - sign * g(quotient)
        ) // 2
        power_two *= 2
        exponent_two += 1
    return answer


if __name__ == "__main__":
    assert necklace_triplets(1) == 9
    assert necklace_triplets(20) == 732
    assert necklace_triplets(3000) == 438106
    print(necklace_triplets(10**9))
