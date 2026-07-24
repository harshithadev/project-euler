"""
Project Euler Problem 537: Counting Tuples
https://projecteuler.net/problem=537

Find T(20000, 20000) modulo 1004535809.

Answer: 779429131
"""

from math import isqrt, log

MODULUS = 1_004_535_809
ROOT = 3


def first_primes(count):
    limit = 15 if count < 6 else int(count * (log(count) + log(log(count)))) + 20
    while True:
        flags = bytearray(b"\1") * (limit + 1)
        flags[:2] = b"\0\0"
        for prime in range(2, isqrt(limit) + 1):
            if flags[prime]:
                flags[prime * prime : limit + 1 : prime] = b"\0" * (
                    (limit - prime * prime) // prime + 1
                )
        primes = [n for n in range(2, limit + 1) if flags[n]]
        if len(primes) >= count:
            return primes[:count]
        limit *= 2


def transform(values, inverse=False):
    size = len(values)
    index = 0
    for position in range(1, size):
        bit = size >> 1
        while index & bit:
            index ^= bit
            bit >>= 1
        index ^= bit
        if position < index:
            values[position], values[index] = values[index], values[position]
    length = 2
    while length <= size:
        omega = pow(ROOT, (MODULUS - 1) // length, MODULUS)
        if inverse:
            omega = pow(omega, MODULUS - 2, MODULUS)
        half = length // 2
        for start in range(0, size, length):
            factor = 1
            for offset in range(half):
                left = values[start + offset]
                right = values[start + offset + half] * factor % MODULUS
                values[start + offset] = (left + right) % MODULUS
                values[start + offset + half] = (left - right) % MODULUS
                factor = factor * omega % MODULUS
        length *= 2
    if inverse:
        inverse_size = pow(size, MODULUS - 2, MODULUS)
        for index in range(size):
            values[index] = values[index] * inverse_size % MODULUS


def multiply(left, right, degree):
    full_length = len(left) + len(right) - 1
    size = 1
    while size < full_length:
        size *= 2
    a = left + [0] * (size - len(left))
    b = right + [0] * (size - len(right))
    transform(a)
    transform(b)
    for index in range(size):
        a[index] = a[index] * b[index] % MODULUS
    transform(a, True)
    return a[: min(full_length, degree + 1)]


def tuple_count(n, k):
    primes = first_primes(n + 1)
    polynomial = [1] + [primes[i] - primes[i - 1] for i in range(1, n + 1)]
    result = [1]
    while k:
        if k & 1:
            result = multiply(result, polynomial, n)
        k //= 2
        if k:
            polynomial = multiply(polynomial, polynomial, n)
    return result[n]


if __name__ == "__main__":
    assert tuple_count(3, 3) == 19
    assert tuple_count(10, 10) == 869985
    assert tuple_count(1000, 1000) == 578270566
    print(tuple_count(20_000, 20_000))
