"""
Project Euler Problem 451: Modular Inverses
https://projecteuler.net/problem=451

Sum I(n) for 3 <= n <= 20,000,000.

Answer: 153651073760956
"""

import numpy as np
from numba import njit


@njit
def inverse_mod(value, modulus):
    old_r, r = value, modulus
    old_s, s = 1, 0
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
    return old_s % modulus


@njit
def largest_self_inverse(number, smallest, roots):
    roots[0] = number - 1
    root_count = 1
    best = 1
    remaining = number
    while remaining > 1:
        prime = smallest[remaining]
        prime_power = 1
        while remaining % prime == 0:
            remaining //= prime
            prime_power *= prime
        if prime_power == 2:
            continue
        cofactor = number // prime_power
        projector = (
            cofactor
            * inverse_mod(cofactor % prime_power, prime_power)
            % number
        )
        delta_two = 2 * projector % number
        previous_count = root_count
        extra_two_roots = (
            prime_power % 2 == 0 and prime_power >= 8
        )
        for index in range(previous_count):
            original = roots[index]
            candidate = (original + delta_two) % number
            roots[root_count] = candidate
            root_count += 1
            if best < candidate < number - 1:
                best = candidate
            if extra_two_roots:
                half = prime_power // 2
                candidate = (
                    original + half * projector
                ) % number
                roots[root_count] = candidate
                root_count += 1
                if best < candidate < number - 1:
                    best = candidate
                candidate = (
                    original + (half + 2) * projector
                ) % number
                roots[root_count] = candidate
                root_count += 1
                if best < candidate < number - 1:
                    best = candidate
    return best


@njit(cache=True)
def modular_inverse_sum(limit: int) -> int:
    smallest = np.zeros(limit + 1, dtype=np.int32)
    primes = np.empty(limit // 2 + 1, dtype=np.int32)
    prime_count = 0
    for number in range(2, limit + 1):
        if smallest[number] == 0:
            smallest[number] = number
            primes[prime_count] = number
            prime_count += 1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > limit:
                break
            smallest[product] = prime
            if prime == smallest[number]:
                break
    roots = np.empty(512, dtype=np.int64)
    answer = 0
    for number in range(3, limit + 1):
        answer += largest_self_inverse(number, smallest, roots)
    return answer


if __name__ == "__main__":
    small = np.zeros(101, dtype=np.int32)
    for value in range(2, 101):
        if small[value] == 0:
            for multiple in range(value, 101, value):
                if small[multiple] == 0:
                    small[multiple] = value
    workspace = np.empty(512, dtype=np.int64)
    assert largest_self_inverse(7, small, workspace) == 1
    assert largest_self_inverse(15, small, workspace) == 11
    assert largest_self_inverse(100, small, workspace) == 51
    print(modular_inverse_sum(20_000_000))
