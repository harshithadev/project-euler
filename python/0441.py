"""
Project Euler Problem 441: The Inverse Summation of Coprime Couples
https://projecteuler.net/problem=441

Find S(10^7), rounded to four decimal places.

Answer: 5000088.8395
"""

from math import gcd

import numpy as np
from numba import njit


@njit(cache=True)
def inverse_coprime_sum(limit: int) -> float:
    half = limit // 2
    mobius = np.zeros(half + 1, dtype=np.int8)
    composite = np.zeros(half + 1, dtype=np.uint8)
    primes = np.empty(half // 2 + 1, dtype=np.int32)
    prime_count = 0
    mobius[1] = 1
    for number in range(2, half + 1):
        if not composite[number]:
            primes[prime_count] = number
            prime_count += 1
            mobius[number] = -1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > half:
                break
            composite[product] = 1
            if number % prime == 0:
                break
            mobius[product] = -mobius[number]

    harmonic = np.zeros(limit + 1, dtype=np.float64)
    harmonic_two = np.zeros(limit + 1, dtype=np.float64)
    value = compensation = 0.0
    value_two = compensation_two = 0.0
    for number in range(1, limit + 1):
        inverse = 1.0 / number
        corrected = inverse - compensation
        updated = value + corrected
        compensation = (updated - value) - corrected
        value = updated
        harmonic[number] = value
        corrected = inverse * inverse - compensation_two
        updated = value_two + corrected
        compensation_two = (updated - value_two) - corrected
        value_two = updated
        harmonic_two[number] = value_two

    phi_over_q = 0.0
    btotal_over_q = 0.0
    for divisor in range(1, half + 1):
        mu = mobius[divisor]
        if mu == 0:
            continue
        inverse = 1.0 / divisor
        quotient = half // divisor
        h = harmonic[quotient]
        p1 = (h * h - harmonic_two[quotient]) / 2
        phi_over_q += mu * quotient * inverse
        btotal_over_q += mu * p1 * inverse * inverse
    phi_over_q -= 1.0

    part_a = 0.0
    weighted_btotal = 0.0
    combined_b = 0.0
    for divisor in range(1, half + 1):
        mu = mobius[divisor]
        if mu == 0:
            continue
        inverse = 1.0 / divisor
        inverse_two = inverse * inverse
        maximum = limit // divisor
        first = limit // (2 * divisor) + 1
        part_a += (
            mu
            * (
                maximum
                * (harmonic[maximum] - harmonic[first - 1])
                - (maximum - first + 1)
            )
            * inverse
        )
        h_maximum = harmonic[maximum]
        h_before = harmonic[first - 1]
        p1_difference = (
            h_maximum * h_maximum
            - harmonic_two[maximum]
            - h_before * h_before
            + harmonic_two[first - 1]
        ) / 2
        sum_hm1 = (
            maximum * harmonic[maximum - 1] - (maximum - 1)
        )
        if first > 2:
            before = first - 1
            sum_hm1 -= (
                before * harmonic[before - 1] - (before - 1)
            )
        weighted_btotal += mu * (
            (limit + 1) * p1_difference * inverse_two
            - sum_hm1 * inverse
        )
        length = maximum - first
        sum_h = (
            (length + 1) * harmonic[length] - length
            if length else 0.0
        )
        reverse_sum = 0.0
        for remainder in range(1, length + 1):
            reverse_sum += (
                harmonic[remainder] / (maximum - remainder)
            )
        combined_b += mu * (
            sum_h * inverse
            - limit * reverse_sum * inverse_two
        )
    return (
        phi_over_q + btotal_over_q + part_a
        + weighted_btotal + combined_b
    )


def brute_force(limit: int) -> float:
    total = 0.0
    for maximum in range(2, limit + 1):
        for second in range(2, maximum + 1):
            for first in range(1, second):
                if (
                    first + second >= maximum
                    and gcd(first, second) == 1
                ):
                    total += 1 / (first * second)
    return total


if __name__ == "__main__":
    assert brute_force(2) == 0.5
    assert round(brute_force(10), 4) == 6.9147
    assert round(brute_force(100), 4) == 58.2962
    print(f"{inverse_coprime_sum(10_000_000):.4f}")
