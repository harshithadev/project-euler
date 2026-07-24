"""
Project Euler Problem 450: Hypocycloid and Lattice Points
https://projecteuler.net/problem=450

Find T(10^6).

Answer: 583333163984220940
"""

from functools import lru_cache
from math import gcd, isqrt


def mobius_prefix(limit: int):
    mobius = [0] * (limit + 1)
    composite = bytearray(limit + 1)
    primes = []
    mobius[1] = 1
    for number in range(2, limit + 1):
        if not composite[number]:
            primes.append(number)
            mobius[number] = -1
        for prime in primes:
            product = number * prime
            if product > limit:
                break
            composite[product] = 1
            if number % prime == 0:
                break
            mobius[product] = -mobius[number]
    weighted = [0] * (limit + 1)
    weighted_odd = [0] * (limit + 1)
    for number in range(1, limit + 1):
        weighted[number] = (
            weighted[number - 1] + mobius[number] * number
        )
        weighted_odd[number] = (
            weighted_odd[number - 1]
            + (mobius[number] * number if number & 1 else 0)
        )
    return weighted, weighted_odd


def pair_count(limit):
    middle = (limit - 1) // 2
    return middle * (limit - middle - 1)


def sum_first(limit):
    return (limit + 1) * pair_count(limit) // 2


def sum_second(limit):
    middle = (limit - 1) // 2
    return (
        middle * (middle + 1)
        * (3 * limit - 4 * middle - 2) // 6
    )


def odd_second(limit):
    maximum = (limit - 2) // 2
    middle = (maximum - 1) // 2
    if middle < 0:
        return 0
    sum_y = middle * (middle + 1) // 2
    sum_y2 = middle * (middle + 1) * (2 * middle + 1) // 6
    return (
        maximum * (middle + 1) ** 2
        - 4 * sum_y2 - 2 * sum_y
    )


def mod_four_second(limit):
    result = 0
    for residue, maximum in (
        (1, (limit - 2) // 4),
        (3, (limit - 6) // 4),
    ):
        middle = (maximum - 1) // 2
        if middle < 0:
            continue
        sum_y = middle * (middle + 1) // 2
        sum_y2 = middle * (middle + 1) * (2 * middle + 1) // 6
        linear_sum = (
            (middle + 1)
            * (2 * middle + residue)
        )
        result += (
            maximum * linear_sum
            - 8 * sum_y2 - 2 * residue * sum_y
        )
    return result


def weighted_coprime(limit, prefix, base_function):
    result = 0
    start = 1
    while start <= limit:
        quotient = limit // start
        end = limit // quotient
        result += (
            prefix[end] - prefix[start - 1]
        ) * base_function(quotient)
        start = end + 1
    return result


def axis_total(limit: int) -> int:
    prefix, odd_prefix = mobius_prefix(limit)

    @lru_cache(maxsize=None)
    def primitive(maximum):
        first = weighted_coprime(maximum, prefix, sum_first)
        second = weighted_coprime(maximum, prefix, sum_second)
        odd = weighted_coprime(maximum, odd_prefix, odd_second)
        four = weighted_coprime(
            maximum, odd_prefix, mod_four_second
        )
        return 4 * first + 2 * second + 2 * odd - 4 * four

    result = 0
    start = 1
    while start <= limit:
        quotient = limit // start
        end = limit // quotient
        result += (
            (start + end) * (end - start + 1) // 2
            * primitive(quotient)
        )
        start = end + 1
    return result


def primitive_triples(maximum):
    result = []
    for first in range(2, isqrt(2 * maximum) + 4):
        for second in range(1, first):
            if (
                (first - second) % 2 == 0
                or gcd(first, second) != 1
            ):
                continue
            hypotenuse = first * first + second * second
            if hypotenuse > maximum:
                break
            result.append((
                first * first - second * second,
                2 * first * second,
                hypotenuse,
            ))
    return result


def gaussian_power(real, imaginary, exponent):
    result_real, result_imaginary = 1, 0
    while exponent:
        if exponent & 1:
            result_real, result_imaginary = (
                result_real * real - result_imaginary * imaginary,
                result_real * imaginary + result_imaginary * real,
            )
        real, imaginary = (
            real * real - imaginary * imaginary,
            2 * real * imaginary,
        )
        exponent //= 2
    return result_real, result_imaginary


def nonaxis_total(limit: int) -> int:
    result = 0
    maximum_exponent = 1
    while 3 ** (maximum_exponent + 1) <= limit:
        maximum_exponent += 1
    for first_exponent in range(2, maximum_exponent + 1):
        maximum_hypotenuse = int(
            limit ** (1 / first_exponent)
        ) + 2
        while maximum_hypotenuse**first_exponent > limit:
            maximum_hypotenuse -= 1
        triples = primitive_triples(maximum_hypotenuse)
        for second_exponent in range(1, first_exponent):
            if gcd(first_exponent, second_exponent) != 1:
                continue
            for first, second, hypotenuse in triples:
                denominator = hypotenuse**first_exponent
                if (
                    denominator
                    * (first_exponent + second_exponent)
                    > limit
                ):
                    continue
                variants = {
                    (sign_a * a, sign_b * b)
                    for a, b in ((first, second), (second, first))
                    for sign_a in (-1, 1)
                    for sign_b in (-1, 1)
                }
                for real, imaginary in variants:
                    real_a, imaginary_a = gaussian_power(
                        real, imaginary, first_exponent
                    )
                    real_b, imaginary_b = gaussian_power(
                        real, imaginary, second_exponent
                    )
                    scale = hypotenuse ** (
                        first_exponent - second_exponent
                    )
                    numerator_x = (
                        first_exponent * real_b * scale
                        + second_exponent * real_a
                    )
                    numerator_y = (
                        first_exponent * imaginary_b * scale
                        - second_exponent * imaginary_a
                    )
                    common = gcd(
                        denominator,
                        gcd(abs(numerator_x), abs(numerator_y)),
                    )
                    base_denominator = denominator // common
                    multiplier = limit // (
                        base_denominator
                        * (first_exponent + second_exponent)
                    )
                    result += (
                        (abs(numerator_x) + abs(numerator_y))
                        // common
                        * multiplier * (multiplier + 1) // 2
                    )
    return result


def hypocycloid_sum(limit: int) -> int:
    return axis_total(limit) + nonaxis_total(limit)


if __name__ == "__main__":
    assert hypocycloid_sum(3) == 10
    assert hypocycloid_sum(10) == 524
    assert hypocycloid_sum(100) == 580442
    assert hypocycloid_sum(1000) == 583108600
    print(hypocycloid_sum(10**6))
