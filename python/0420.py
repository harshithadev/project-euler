"""
Project Euler Problem 420: 2x2 Positive Integer Matrix
https://projecteuler.net/problem=420

Find F(10^7).

Answer: 145159332
"""

from array import array
from math import gcd, isqrt


def divisor_counts(limit: int) -> array:
    smallest = array("I", [0]) * (limit + 1)
    counts = array("I", [0]) * (limit + 1)
    exponents = array("B", [0]) * (limit + 1)
    counts[1] = 1
    primes = []
    for number in range(2, limit + 1):
        if smallest[number] == 0:
            smallest[number] = number
            counts[number] = 2
            exponents[number] = 1
            primes.append(number)
        for prime in primes:
            product = number * prime
            if product > limit:
                break
            smallest[product] = prime
            if prime == smallest[number]:
                exponents[product] = exponents[number] + 1
                counts[product] = (
                    counts[number] // (exponents[number] + 1)
                    * (exponents[product] + 1)
                )
                break
            exponents[product] = 1
            counts[product] = 2 * counts[number]
    return counts


def matrix_count(trace_bound: int) -> int:
    maximum_u = isqrt(trace_bound - 2)
    maximum_k = 2 * maximum_u
    counts = divisor_counts(maximum_k * maximum_k // 4)
    prefixes = [None] * (maximum_k + 1)
    for k in range(2, maximum_k + 1):
        prefix = array("I", [0]) * k
        total = 0
        for value in range(1, k):
            total += counts[value * (k - value)]
            prefix[value] = total
        prefixes[k] = prefix
    result = 0
    for u in range(2, maximum_u + 1):
        maximum_v = min(
            u - 1, isqrt(trace_bound - 1 - u * u)
        )
        for v in range(1, maximum_v + 1):
            common = gcd(u, v)
            reduced_u = u // common
            reduced_v = v // common
            k = common * (
                2 if reduced_u % 2 and reduced_v % 2 else 1
            )
            if k <= 1:
                continue
            denominator = u + v
            low = max(1, v * k // denominator + 1)
            high = min(
                k - 1, (u * k - 1) // denominator
            )
            if low <= high:
                result += (
                    prefixes[k][high] - prefixes[k][low - 1]
                )
    return result


if __name__ == "__main__":
    assert matrix_count(50) == 7
    assert matrix_count(1000) == 1019
    print(matrix_count(10 ** 7))
