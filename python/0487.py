"""
Project Euler Problem 487: Sums of Power Sums
https://projecteuler.net/problem=487

Sum S_10000(10^12) modulo each prime in [2*10^9, 2*10^9+2000].

Answer: 106650212746
"""

from math import isqrt


def interval_primes(start, end):
    small_flags = bytearray(b"\1") * (isqrt(end) + 2)
    small_flags[:2] = b"\0\0"
    for prime in range(2, isqrt(len(small_flags)) + 1):
        if small_flags[prime]:
            small_flags[prime * prime :: prime] = b"\0" * (
                (len(small_flags) - 1 - prime * prime) // prime + 1
            )
    small = [i for i, flag in enumerate(small_flags) if flag]
    return [
        number
        for number in range(start, end + 1)
        if all(number % prime for prime in small if prime * prime <= number)
    ]


def interpolate(values, point, prime, inverse_factorials):
    degree = len(values) - 1
    prefix = [1]
    for index in range(degree + 1):
        prefix.append(prefix[-1] * (point - index) % prime)
    suffix = [1] * (degree + 2)
    for index in range(degree, -1, -1):
        suffix[index] = suffix[index + 1] * (point - index) % prime
    result = 0
    for index, value in enumerate(values):
        term = value * prefix[index] * suffix[index + 1] % prime
        term *= inverse_factorials[index] * inverse_factorials[degree - index]
        result += -term if (degree - index) % 2 else term
    return result % prime


def power_power_sum(exponent, limit, prime):
    degree = exponent + 2
    factorial = 1
    factorials = [1]
    for value in range(1, degree + 1):
        factorial = factorial * value % prime
        factorials.append(factorial)
    inverse_factorials = [1] * (degree + 1)
    inverse_factorials[-1] = pow(factorial, prime - 2, prime)
    for value in range(degree, 0, -1):
        inverse_factorials[value - 1] = (
            inverse_factorials[value] * value % prime
        )

    first = [0] * (exponent + 2)
    second = [0] * (exponent + 3)
    first_sum = second_sum = 0
    for value in range(1, exponent + 3):
        power = pow(value, exponent, prime)
        first_sum = (first_sum + power) % prime
        second_sum = (second_sum + power * value) % prime
        if value < len(first):
            first[value] = first_sum
        second[value] = second_sum
    point = limit % prime
    first_value = interpolate(first, point, prime, inverse_factorials)
    second_value = interpolate(second, point, prime, inverse_factorials)
    return ((limit + 1) % prime * first_value - second_value) % prime


if __name__ == "__main__":
    assert sum(value**2 for value in range(1, 11)) == 385
    assert sum(
        sum(value**4 for value in range(1, end + 1))
        for end in range(1, 101)
    ) == 35375333830
    print(
        sum(
            power_power_sum(10_000, 10**12, prime)
            for prime in interval_primes(2_000_000_000, 2_000_002_000)
        )
    )
