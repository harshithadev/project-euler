"""
Project Euler Problem 484: Arithmetic Derivative
https://projecteuler.net/problem=484

Find S(5*10^15).

Answer: 8907904768686152599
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


def arithmetic_derivative(number):
    original = number
    result = 0
    divisor = 2
    while divisor * divisor <= number:
        exponent = 0
        while number % divisor == 0:
            number //= divisor
            exponent += 1
        result += exponent * original // divisor
        divisor += 1
    if number > 1:
        result += original // number
    return result


def derivative_gcd_sum(limit):
    primes = primes_up_to(isqrt(limit))

    def powerful_sum(start, quotient):
        result = 0
        for index in range(start, len(primes)):
            prime = primes[index]
            square = prime * prime
            reduced = quotient // square
            if not reduced:
                break
            exponent_mod_prime = 1
            gcd_power = 1
            while reduced:
                previous = gcd_power
                exponent_mod_prime += 1
                if exponent_mod_prime == prime:
                    gcd_power *= square
                    exponent_mod_prime = 0
                elif exponent_mod_prime != 1:
                    gcd_power *= prime
                coefficient = gcd_power - previous
                if coefficient:
                    result += coefficient * reduced
                    if reduced > square:
                        result += coefficient * powerful_sum(
                            index + 1, reduced
                        )
                reduced //= prime
        return result

    return limit - 1 + powerful_sum(0, limit)


if __name__ == "__main__":
    assert arithmetic_derivative(20) == 24
    assert derivative_gcd_sum(10) == 17
    assert derivative_gcd_sum(100) == 440
    print(derivative_gcd_sum(5 * 10**15))
