"""
Project Euler Problem 548: Gozinta Chains
https://projecteuler.net/problem=548

Find the sum of n <= 10^16 for which g(n) = n.

Answer: 12144044603581281
"""

from functools import cache
from math import gcd

LIMIT = 10**16
MAX_EXPONENT_SUM = LIMIT.bit_length()


def first_primes(count):
    primes, candidate = [], 2
    while len(primes) < count:
        if all(candidate % prime for prime in primes if prime * prime <= candidate):
            primes.append(candidate)
        candidate += 1
    return primes


FACTOR_PRIMES = first_primes(2060)
PRIMES = FACTOR_PRIMES[:60]
COMBINATIONS = [[0] * 111 for _ in range(111)]
for n in range(111):
    COMBINATIONS[n][0] = COMBINATIONS[n][n] = 1
    for k in range(1, n):
        COMBINATIONS[n][k] = (
            COMBINATIONS[n - 1][k - 1] + COMBINATIONS[n - 1][k]
        )


def is_prime(n):
    if n < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % prime == 0:
            return n == prime
    odd, shifts = n - 1, 0
    while odd % 2 == 0:
        odd //= 2
        shifts += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % n == 0:
            continue
        value = pow(base, odd, n)
        if value in (1, n - 1):
            continue
        for _ in range(shifts - 1):
            value = value * value % n
            if value == n - 1:
                break
        else:
            return False
    return True


RANDOM_STATE = 0x9E3779B97F4A7C15


def random_64():
    global RANDOM_STATE
    value = RANDOM_STATE & ((1 << 64) - 1)
    value ^= value >> 12
    value ^= (value << 25) & ((1 << 64) - 1)
    value ^= value >> 27
    RANDOM_STATE = value
    return value * 2685821657736338717 & ((1 << 64) - 1)


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    while True:
        constant = random_64() % (n - 1) + 1
        x = random_64() % n
        y, divisor = x, 1
        while divisor == 1:
            x = (x * x + constant) % n
            y = (y * y + constant) % n
            y = (y * y + constant) % n
            divisor = gcd(abs(x - y), n)
        if divisor != n:
            return divisor


def factor(n, result):
    if n == 1:
        return
    if is_prime(n):
        result[n] = result.get(n, 0) + 1
        return
    for prime in FACTOR_PRIMES[:2000]:
        if prime * prime > n:
            break
        if n % prime == 0:
            exponent = 0
            while n % prime == 0:
                exponent += 1
                n //= prime
            result[prime] = result.get(prime, 0) + exponent
            factor(n, result)
            return
    divisor = pollard_rho(n)
    factor(divisor, result)
    factor(n // divisor, result)


@cache
def signature(n):
    factors = {}
    factor(n, factors)
    return tuple(sorted(factors.values(), reverse=True))


@cache
def gozinta_signature(exponents, limit=None):
    total_degree = sum(exponents)
    if total_degree == 0:
        return 1
    arrangements = [0] * (total_degree + 1)
    for slots in range(1, total_degree + 1):
        product = 1
        for exponent in exponents:
            product *= COMBINATIONS[exponent + slots - 1][slots - 1]
        arrangements[slots] = product
    result = 0
    for nonempty in range(1, total_degree + 1):
        exact = 0
        for slots in range(1, nonempty + 1):
            term = COMBINATIONS[nonempty][slots] * arrangements[slots]
            exact += -term if (nonempty - slots) & 1 else term
        result += exact
        if limit is not None and result > limit:
            return limit + 1
    return result


def gozinta(n):
    return gozinta_signature(signature(n))


def signatures():
    current = []

    def visit(position, maximum, used, product):
        if current:
            yield tuple(current)
        if used == MAX_EXPONENT_SUM:
            return
        power = PRIMES[position]
        for exponent in range(1, min(maximum, MAX_EXPONENT_SUM - used) + 1):
            new_product = product * power
            if new_product > LIMIT:
                break
            current.append(exponent)
            yield from visit(position + 1, exponent, used + exponent, new_product)
            current.pop()
            power *= PRIMES[position]

    yield from visit(0, MAX_EXPONENT_SUM, 0, 1)


def fixed_point_sum():
    solutions = {1}
    for exponents in signatures():
        value = gozinta_signature(exponents, LIMIT)
        if value <= LIMIT and signature(value) == exponents:
            solutions.add(value)
    return sum(solutions)


if __name__ == "__main__":
    assert gozinta(12) == 8
    assert gozinta(48) == 48
    assert gozinta(120) == 132
    print(fixed_point_sum())
