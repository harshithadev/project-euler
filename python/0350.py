"""
Project Euler Problem 350: Constraining the Least Greatest and Greatest Least
https://projecteuler.net/problem=350

Find f(10^6, 10^12, 10^18) modulo 101^4.

Answer: 84664213
"""

from array import array


MODULUS = 101 ** 4


def smallest_prime_factors(limit: int) -> array:
    factors = array("I", [0]) * (limit + 1)
    factors[1] = 1
    primes = []
    for value in range(2, limit + 1):
        if factors[value] == 0:
            factors[value] = value
            primes.append(value)
        for prime in primes:
            composite = value * prime
            if composite > limit or prime > factors[value]:
                break
            factors[composite] = prime
    return factors


def coprime_lcm_prefix(limit: int, length: int,
                       modulus: int) -> array:
    max_exponent = limit.bit_length() - 1
    powers = [
        pow(base, length, modulus)
        for base in range(max_exponent + 2)
    ]
    prime_power_contribution = [0] * (max_exponent + 1)
    for exponent in range(1, max_exponent + 1):
        prime_power_contribution[exponent] = (
            powers[exponent + 1]
            - 2 * powers[exponent]
            + powers[exponent - 1]
        ) % modulus

    factors = smallest_prime_factors(limit)
    exponents = bytearray(limit + 1)
    rest = array("I", [0]) * (limit + 1)
    counts = array("I", [0]) * (limit + 1)
    rest[1] = counts[1] = 1
    for value in range(2, limit + 1):
        prime = factors[value]
        quotient = value // prime
        if factors[quotient] == prime:
            exponents[value] = exponents[quotient] + 1
            rest[value] = rest[quotient]
        else:
            exponents[value] = 1
            rest[value] = quotient
        counts[value] = (
            counts[rest[value]]
            * prime_power_contribution[exponents[value]]
        ) % modulus

    prefix = array("I", [0]) * (limit + 1)
    running = 0
    for value in range(1, limit + 1):
        running = (running + counts[value]) % modulus
        prefix[value] = running
    return prefix


def constrained_lists(gcd_minimum: int, lcm_maximum: int,
                      length: int,
                      modulus: int = MODULUS) -> int:
    if gcd_minimum > lcm_maximum:
        return 0
    prefix = coprime_lcm_prefix(
        lcm_maximum // gcd_minimum, length, modulus
    )
    result = 0
    divisor = gcd_minimum
    while divisor <= lcm_maximum:
        quotient = lcm_maximum // divisor
        end = lcm_maximum // quotient
        result += (
            (end - divisor + 1) % modulus
            * prefix[quotient]
        )
        result %= modulus
        divisor = end + 1
    return result


if __name__ == "__main__":
    print(constrained_lists(10 ** 6, 10 ** 12, 10 ** 18))
