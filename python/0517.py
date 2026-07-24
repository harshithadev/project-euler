"""
Project Euler Problem 517: A Real Recursion
https://projecteuler.net/problem=517

Sum G(p) for primes 10^7 < p < 10010000 modulo 1000000007.

Answer: 581468882
"""

from array import array
from math import isqrt


MODULUS = 1_000_000_007
UPPER = 10_010_000


def factorial_tables(limit):
    factorial = array("I", [0]) * (limit + 1)
    inverse = array("I", [0]) * (limit + 1)
    factorial[0] = 1
    for value in range(1, limit + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse[limit] = pow(factorial[limit], MODULUS - 2, MODULUS)
    for value in range(limit, 0, -1):
        inverse[value - 1] = inverse[value] * value % MODULUS
    return factorial, inverse


def choose(n, k, factorial, inverse):
    if k < 0 or k > n:
        return 0
    return (
        factorial[n] * inverse[k] % MODULUS * inverse[n - k] % MODULUS
    )


def recursion_value(number, factorial, inverse):
    root = isqrt(number)
    floors = [0] * (root + 2)
    for multiple in range(1, root + 2):
        floors[multiple] = (
            number - isqrt(multiple * multiple * number) - 1
        )
    total = 0
    for multiple in range(1, root + 1):
        steps = multiple - 1
        ones = floors[multiple]
        total += choose(ones + steps, steps, factorial, inverse)
    for steps in range(root):
        upper = floors[steps + 1]
        lower = max(0, floors[steps + 2] + 1)
        if lower <= upper:
            total += choose(
                steps + upper + 1, steps + 1, factorial, inverse
            )
            total -= choose(
                steps + lower, steps + 1, factorial, inverse
            )
    return total % MODULUS


def interval_primes(start, end):
    flags = bytearray(b"\1") * (end - start)
    for prime in range(2, isqrt(end) + 1):
        is_prime = all(prime % divisor for divisor in range(2, isqrt(prime) + 1))
        if is_prime:
            first = max(
                prime * prime, (start + prime - 1) // prime * prime
            )
            flags[first - start :: prime] = b"\0" * (
                (end - 1 - first) // prime + 1
            )
    return [start + offset for offset, flag in enumerate(flags) if flag]


if __name__ == "__main__":
    factorial, inverse = factorial_tables(UPPER)
    assert recursion_value(90, factorial, inverse) == 7564511
    print(
        sum(
            recursion_value(prime, factorial, inverse)
            for prime in interval_primes(10_000_001, UPPER)
        )
        % MODULUS
    )
