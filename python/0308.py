"""
Project Euler Problem 308: An Amazing Prime-generating Automaton
https://projecteuler.net/problem=308

Count FRACTRAN iterations needed to produce 2 to the 10001st prime.

Answer: 1539669807660924
"""
from math import log


def _nth_prime(index: int) -> int:
    limit = (
        15 if index < 6
        else int(index * (log(index) + log(log(index)))) + 50
    )
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, int(limit ** 0.5) + 1):
        if sieve[prime]:
            sieve[prime * prime::prime] = b"\x00" * (
                (limit - prime * prime) // prime + 1
            )
    return [value for value, prime in enumerate(sieve) if prime][index - 1]


def _smallest_prime_factors(limit: int):
    factors = list(range(limit + 1))
    for prime in range(2, int(limit ** 0.5) + 1):
        if factors[prime] == prime:
            for multiple in range(prime * prime, limit + 1, prime):
                if factors[multiple] == multiple:
                    factors[multiple] = prime
    return factors


def _floor_quotient_sum(value: int, lower: int, upper: int) -> int:
    total = 0
    divisor = lower
    while divisor <= upper:
        quotient = value // divisor
        last = min(upper, value // quotient)
        total += quotient * (last - divisor + 1)
        divisor = last + 1
    return total


def primegame_iterations(prime_index: int) -> int:
    target = _nth_prime(prime_index)
    smallest = _smallest_prime_factors(target)
    total = 0
    previous_divisor = 0
    for value in range(2, target + 1):
        largest_proper = (
            1 if smallest[value] == value
            else value // smallest[value]
        )
        extra = 0 if value == 2 else previous_divisor - 1
        total += (
            value - 1
            + (6 * value + 2) * (value - largest_proper)
            + 2 * _floor_quotient_sum(
                value, largest_proper, value - 1,
            )
            + extra
        )
        previous_divisor = largest_proper
    return total


if __name__ == "__main__":
    print(primegame_iterations(10_001))
