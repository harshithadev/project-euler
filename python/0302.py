"""
Project Euler Problem 302: Strong Achilles Numbers
https://projecteuler.net/problem=302

Count numbers below 10^18 for which both n and phi(n) are Achilles numbers.

Answer: 1170060
"""
from bisect import bisect_left, bisect_right
from math import gcd, isqrt


def _integer_cube_root(value: int) -> int:
    lower, upper = 0, 1
    while upper ** 3 <= value:
        upper *= 2
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if middle ** 3 <= value:
            lower = middle
        else:
            upper = middle
    return lower


def _sieve(limit: int):
    smallest = [0] * (limit + 1)
    primes = []
    for value in range(2, limit + 1):
        if smallest[value] == 0:
            smallest[value] = value
            primes.append(value)
        for prime in primes:
            product = value * prime
            if product > limit or prime > smallest[value]:
                break
            smallest[product] = prime
    return primes, smallest


def _factorize(value: int, smallest):
    factors = []
    while value > 1:
        prime = smallest[value]
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        factors.append((prime, exponent))
    return factors


def strong_achilles_count(upper_bound: int) -> int:
    limit = upper_bound - 1
    maximum_prime = _integer_cube_root(limit // 4)
    primes, smallest = _sieve(maximum_prime)
    predecessor_factors = [
        _factorize(prime - 1, smallest) if prime > 2 else []
        for prime in primes
    ]

    def apply(index, prime, exponent, phi_factors, singletons):
        changes = []
        contributions = [(prime, exponent - 1)] + predecessor_factors[index]
        for factor, addition in contributions:
            existed = factor in phi_factors
            old = phi_factors.get(factor, 0)
            changes.append((factor, old, existed))
            phi_factors[factor] = old + addition
            if old == 1:
                singletons.discard(factor)
            if old + addition == 1:
                singletons.add(factor)
        return changes

    def undo(changes, phi_factors, singletons):
        for factor, old, existed in reversed(changes):
            if existed:
                phi_factors[factor] = old
            else:
                del phi_factors[factor]
            if old == 1:
                singletons.add(factor)
            else:
                singletons.discard(factor)

    def phi_is_achilles(phi_factors):
        exponent_gcd = 0
        for exponent in phi_factors.values():
            exponent_gcd = gcd(exponent_gcd, exponent)
        return exponent_gcd == 1

    def extend(maximum_index, number, exponent_gcd, phi_factors,
               singletons, factor_count):
        if factor_count == 1 and number * 4 > limit:
            return 0
        if singletons:
            lower_prime = max(singletons)
            if number * lower_prime * lower_prime > limit:
                return 0
        else:
            lower_prime = 2

        total = 0
        if (not singletons and factor_count >= 2 and exponent_gcd == 1
                and phi_is_achilles(phi_factors)):
            total += 1
        remaining = limit // number
        if maximum_index < 0 or remaining < 4:
            return total

        upper_prime = min(primes[maximum_index], isqrt(remaining))
        lower_index = bisect_left(primes, lower_prime)
        upper_index = min(maximum_index,
                          bisect_right(primes, upper_prime) - 1)
        for index in range(upper_index, lower_index - 1, -1):
            prime = primes[index]
            minimum_exponent = 2 if prime in phi_factors else 3
            power = prime ** minimum_exponent
            exponent = minimum_exponent
            while power <= remaining:
                changes = apply(index, prime, exponent,
                                phi_factors, singletons)
                total += extend(
                    index - 1, number * power, gcd(exponent_gcd, exponent),
                    phi_factors, singletons, factor_count + 1,
                )
                undo(changes, phi_factors, singletons)
                power *= prime
                exponent += 1
        return total

    total = 0
    for index in range(len(primes) - 1, 0, -1):
        prime = primes[index]
        power = prime ** 3
        exponent = 3
        while power * 4 <= limit:
            phi_factors = {}
            singletons = set()
            changes = apply(index, prime, exponent,
                            phi_factors, singletons)
            total += extend(index - 1, power, exponent, phi_factors,
                            singletons, 1)
            undo(changes, phi_factors, singletons)
            power *= prime
            exponent += 1
    return total


if __name__ == "__main__":
    print(strong_achilles_count(10 ** 18))
