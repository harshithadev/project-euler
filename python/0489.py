"""
Project Euler Problem 489: Common Factors Between Two Sequences
https://projecteuler.net/problem=489

Find H(18,1900).

Answer: 1791954757162
"""

from math import isqrt


def primes_up_to(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [value for value in range(2, limit + 1) if flags[value]]


PRIMES = primes_up_to(12000)


def factorize(number):
    factors = {}
    for prime in PRIMES:
        if prime * prime > number:
            break
        while number % prime == 0:
            number //= prime
            factors[prime] = factors.get(prime, 0) + 1
    if number > 1:
        factors[number] = factors.get(number, 0) + 1
    return factors


def square_root_mod(number, prime):
    number %= prime
    if not number or prime == 2:
        return number
    if pow(number, (prime - 1) // 2, prime) != 1:
        return None
    if prime % 4 == 3:
        return pow(number, (prime + 1) // 4, prime)
    odd = prime - 1
    power = 0
    while odd % 2 == 0:
        odd //= 2
        power += 1
    nonresidue = 2
    while pow(nonresidue, (prime - 1) // 2, prime) != prime - 1:
        nonresidue += 1
    root = pow(number, (odd + 1) // 2, prime)
    value = pow(number, odd, prime)
    coefficient = pow(nonresidue, odd, prime)
    while value != 1:
        index = 1
        squared = value * value % prime
        while squared != 1:
            squared = squared * squared % prime
            index += 1
        multiplier = pow(coefficient, 1 << (power - index - 1), prime)
        root = root * multiplier % prime
        coefficient = multiplier * multiplier % prime
        value = value * coefficient % prime
        power = index
    return root


def initial_roots(a, b, prime):
    if a % prime == 0 or prime in (2, 3):
        return [
            value
            for value in range(prime)
            if (value**3 + b) % prime == 0
            and ((value + a) ** 3 + b) % prime == 0
        ]
    discriminant = -3 * a * a % prime
    root = square_root_mod(discriminant, prime)
    if root is None:
        return []
    inverse_six = pow(6, -1, prime)
    candidates = {
        (-3 * a + root) * inverse_six % prime,
        (-3 * a - root) * inverse_six % prime,
    }
    return [
        value
        for value in candidates
        if (value**3 + b) % prime == 0
        and ((value + a) ** 3 + b) % prime == 0
    ]


def lifted_roots(a, b, prime, maximum_exponent):
    roots = initial_roots(a, b, prime)
    modulus = prime
    exponent = int(bool(roots))
    while roots and exponent < maximum_exponent:
        larger_modulus = modulus * prime
        updated = []
        for root in roots:
            for digit in range(prime):
                candidate = root + digit * modulus
                if (
                    (candidate**3 + b) % larger_modulus == 0
                    and ((candidate + a) ** 3 + b) % larger_modulus == 0
                ):
                    updated.append(candidate)
        if not updated:
            break
        roots = updated
        modulus = larger_modulus
        exponent += 1
    return roots, modulus if roots else 1


def combine(first_roots, first_modulus, second_roots, second_modulus):
    inverse = pow(first_modulus, -1, second_modulus)
    modulus = first_modulus * second_modulus
    roots = {
        first
        + first_modulus
        * ((second - first) * inverse % second_modulus)
        for first in first_roots
        for second in second_roots
    }
    return list(roots), modulus


def smallest_maximum(a, b):
    factors = factorize(a**6 + 27 * b * b)
    for prime, exponent in factorize(a).items():
        factors[prime] = factors.get(prime, 0) + 3 * exponent
    roots = [0]
    modulus = 1
    for prime, exponent in factors.items():
        prime_roots, prime_modulus = lifted_roots(a, b, prime, exponent)
        if prime_roots:
            roots, modulus = combine(
                roots, modulus, prime_roots, prime_modulus
            )
    return min(roots)


def common_factor_sum(maximum_a, maximum_b):
    return sum(
        smallest_maximum(a, b)
        for a in range(1, maximum_a + 1)
        for b in range(1, maximum_b + 1)
    )


if __name__ == "__main__":
    assert smallest_maximum(1, 1) == 5
    assert common_factor_sum(5, 5) == 128878
    assert common_factor_sum(10, 10) == 32936544
    print(common_factor_sum(18, 1900))
