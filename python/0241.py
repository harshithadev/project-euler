"""
Project Euler Problem 241: Perfection Quotients
https://projecteuler.net/problem=241

Sum n <= 10^18 for which sigma(n) / n is an integer plus one half.

Answer: 482316491800641154
"""
from functools import cache
from math import gcd

from sympy import factorint


def prime_power_sigma(prime: int, exponent: int) -> int:
    return (prime ** (exponent + 1) - 1) // (prime - 1)


@cache
def smallest_prime_factor(number: int) -> tuple[int, int]:
    prime, exponent = min(factorint(number).items())
    return int(prime), int(exponent)


def numbers_with_quotient(target_numerator: int, limit: int) -> list[int]:
    """Find n for which sigma(n)/n equals target_numerator/2."""
    solutions = []

    # The reduced residual is target*n/sigma(n).  To finish at 1, every prime
    # in its denominator must occur in a later prime-power numerator.  Thus its
    # smallest denominator prime is forced, making this search exhaustive.
    stack = [(1, target_numerator, 2, frozenset())]
    while stack:
        number, numerator, denominator, used_primes = stack.pop()
        if numerator == denominator:
            solutions.append(number)
            continue
        if numerator < denominator or denominator == 1:
            continue
        if number * denominator > limit:
            continue

        prime, minimum_exponent = smallest_prime_factor(denominator)
        if prime in used_primes:
            continue

        prime_power = prime ** minimum_exponent
        exponent = minimum_exponent
        while number * prime_power <= limit:
            sigma = prime_power_sigma(prime, exponent)
            next_numerator = numerator * prime_power
            next_denominator = denominator * sigma
            common = gcd(next_numerator, next_denominator)
            next_numerator //= common
            next_denominator //= common
            if next_numerator < next_denominator:
                break
            stack.append(
                (
                    number * prime_power,
                    next_numerator,
                    next_denominator,
                    used_primes | {prime},
                )
            )
            prime_power *= prime
            exponent += 1
    return solutions


def perfection_quotient_sum(limit: int) -> int:
    # At most 15 distinct primes fit below 10^18.  Even using the 15 smallest,
    # 2*product(p/(p-1)) < 15, so the possible odd doubled quotients end at 13.
    return sum(
        sum(numbers_with_quotient(target, limit))
        for target in (3, 5, 7, 9, 11, 13)
    )


if __name__ == "__main__":
    print(perfection_quotient_sum(10 ** 18))
