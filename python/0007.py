"""
Project Euler Problem 7: 10 001st Prime
https://projecteuler.net/problem=7

Find the 10 001st prime number.

Answer: 104743
"""
from math import log


def nth_prime(n: int) -> int:
    """Sieve of Eratosthenes up to the standard upper bound
    n(ln n + ln ln n) for the nth prime (valid for n >= 6)."""
    limit = int(n * (log(n) + log(log(n)))) + 10
    sieve = bytearray([1]) * limit
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:: i] = bytearray(len(sieve[i * i:: i]))
    count = 0
    for i in range(limit):
        if sieve[i]:
            count += 1
            if count == n:
                return i
    raise RuntimeError("sieve bound too small")


if __name__ == "__main__":
    print(nth_prime(10_001))
