"""
Project Euler Problem 495: Writing n as the Product of k Distinct Integers
https://projecteuler.net/problem=495

Find W(10000!,30) modulo 1000000007.

Answer: 789107601
"""

from math import isqrt


MODULUS = 1_000_000_007


def exponent_frequencies(factorial_number):
    flags = bytearray(b"\1") * (factorial_number + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(factorial_number) + 1):
        if flags[prime]:
            flags[prime * prime :: prime] = b"\0" * (
                (factorial_number - prime * prime) // prime + 1
            )
    frequencies = {}
    for prime in range(2, factorial_number + 1):
        if flags[prime]:
            quotient = factorial_number
            exponent = 0
            while quotient:
                quotient //= prime
                exponent += quotient
            frequencies[exponent] = frequencies.get(exponent, 0) + 1
    return frequencies


def partitions(number, maximum=None):
    if number == 0:
        yield []
        return
    maximum = min(number, maximum or number)
    for first in range(maximum, 0, -1):
        for remainder in partitions(number - first, first):
            yield [first] + remainder


def product_partitions(frequencies, factors):
    maximum_exponent = max(frequencies)
    factorial = [1] * (factors + 1)
    for value in range(1, factors + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse_factorial = [
        pow(value, MODULUS - 2, MODULUS) for value in factorial
    ]
    total = 0
    for cycle_lengths in partitions(factors):
        cycles = len(cycle_lengths)
        coefficients = [0] * (maximum_exponent + 1)
        coefficients[0] = 1
        for length in cycle_lengths:
            for exponent in range(length, maximum_exponent + 1):
                coefficients[exponent] += coefficients[exponent - length]
                coefficients[exponent] %= MODULUS
        value = 1
        for exponent, frequency in frequencies.items():
            value *= pow(coefficients[exponent], frequency, MODULUS)
            value %= MODULUS
        if not value:
            continue
        multiplicities = {}
        for length in cycle_lengths:
            multiplicities[length] = multiplicities.get(length, 0) + 1
        weight = 1
        for length, count in multiplicities.items():
            weight *= pow(length, -count, MODULUS)
            weight *= inverse_factorial[count]
            weight %= MODULUS
        if (factors - cycles) % 2:
            weight = -weight
        total = (total + weight * value) % MODULUS
    return total


if __name__ == "__main__":
    assert product_partitions({4: 1, 2: 1}, 4) == 7
    assert product_partitions(exponent_frequencies(100), 10) == 287549200
    print(product_partitions(exponent_frequencies(10000), 30))
