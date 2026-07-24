"""
Project Euler Problem 515: Dissonant Numbers
https://projecteuler.net/problem=515

Find D(10^9,10^5,10^5).

Answer: 2422639000800
"""

from math import isqrt


def interval_primes(start, length):
    end = start + length
    small = bytearray(b"\1") * (isqrt(end) + 1)
    small[:2] = b"\0\0"
    for prime in range(2, isqrt(len(small)) + 1):
        if small[prime]:
            small[prime * prime :: prime] = b"\0" * (
                (len(small) - 1 - prime * prime) // prime + 1
            )
    flags = bytearray(b"\1") * length
    for prime, flag in enumerate(small):
        if flag:
            first = max(
                prime * prime, (start + prime - 1) // prime * prime
            )
            flags[first - start :: prime] = b"\0" * (
                (end - 1 - first) // prime + 1
            )
    return [start + offset for offset, flag in enumerate(flags) if flag]


def dissonant_sum(start, length, iterations):
    return sum(
        pow(iterations - 1, -1, prime)
        for prime in interval_primes(start, length)
    )


if __name__ == "__main__":
    assert dissonant_sum(101, 1, 10) == 45
    assert dissonant_sum(10**3, 10**2, 10**2) == 8334
    assert dissonant_sum(10**6, 10**3, 10**3) == 38162302
    print(dissonant_sum(10**9, 10**5, 10**5))
