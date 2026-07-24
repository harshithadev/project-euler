"""
Project Euler Problem 357: Prime Generating Integers
https://projecteuler.net/problem=357

Sum all qualifying n <= 100,000,000.

Answer: 1739023853137
"""

from math import isqrt


def primality_table(limit: int) -> bytearray:
    prime = bytearray(b"\x01") * (limit + 1)
    prime[:2] = b"\x00\x00"
    for value in range(2, isqrt(limit) + 1):
        if prime[value]:
            start = value * value
            prime[start::value] = b"\x00" * (
                (limit - start) // value + 1
            )
    return prime


def prime_generating_integer_sum(limit: int) -> int:
    prime = primality_table(limit + 1)
    total = 1
    for number in range(2, limit + 1, 4):
        if not prime[number + 1]:
            continue
        valid = True
        for divisor in range(2, isqrt(number) + 1):
            if (
                number % divisor == 0
                and not prime[divisor + number // divisor]
            ):
                valid = False
                break
        if valid:
            total += number
    return total


if __name__ == "__main__":
    print(prime_generating_integer_sum(100_000_000))
