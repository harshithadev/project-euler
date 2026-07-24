"""
Project Euler Problem 543: Prime-Sum Numbers
https://projecteuler.net/problem=543

Find the sum of S(F_k) for 3 <= k <= 44.

Answer: 199007746081234640
"""

from functools import cache
from math import isqrt

SIEVE_LIMIT = 30_000
flags = bytearray(b"\1") * (SIEVE_LIMIT + 1)
flags[:2] = b"\0\0"
for p in range(2, isqrt(SIEVE_LIMIT) + 1):
    if flags[p]:
        flags[p * p : SIEVE_LIMIT + 1 : p] = b"\0" * (
            (SIEVE_LIMIT - p * p) // p + 1
        )
PRIMES = [n for n in range(2, SIEVE_LIMIT + 1) if flags[n]]
PI = [0] * (SIEVE_LIMIT + 1)
count = 0
for n in range(SIEVE_LIMIT + 1):
    count += flags[n]
    PI[n] = count


@cache
def phi(x, count):
    if count == 0:
        return x
    return phi(x, count - 1) - phi(x // PRIMES[count - 1], count - 1)


@cache
def prime_count(x):
    if x <= SIEVE_LIMIT:
        return PI[x]
    fourth_root = isqrt(isqrt(x))
    while (fourth_root + 1) ** 4 <= x:
        fourth_root += 1
    cube_root = round(x ** (1 / 3))
    while (cube_root + 1) ** 3 <= x:
        cube_root += 1
    while cube_root**3 > x:
        cube_root -= 1
    a = prime_count(fourth_root)
    b = prime_count(isqrt(x))
    c = prime_count(cube_root)
    result = phi(x, a) + (b + a - 2) * (b - a + 1) // 2
    for i in range(a, b):
        quotient = x // PRIMES[i]
        result -= prime_count(quotient)
        if i < c:
            end = prime_count(isqrt(quotient))
            for j in range(i, end):
                result -= prime_count(quotient // PRIMES[j]) - j
    return result


def prime_sum_count(n):
    result = prime_count(n)
    if n >= 4:
        result += n // 2 - 1 + prime_count(n - 2) - 1
    if n >= 6:
        half = n // 2
        result += (half - 2) * (n + 1) - (half + 1) * half + 6
    return result


def fibonacci_prime_sum(last_index):
    first, second = 0, 1
    total = 0
    for index in range(1, last_index + 1):
        first, second = second, first + second
        if index >= 3:
            total += prime_sum_count(first)
    return total


if __name__ == "__main__":
    assert prime_sum_count(10) == 20
    assert prime_sum_count(100) == 2402
    assert prime_sum_count(1000) == 248838
    print(fibonacci_prime_sum(44))
