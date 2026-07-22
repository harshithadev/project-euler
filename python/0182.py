"""
Project Euler Problem 182: RSA Encryption
https://projecteuler.net/problem=182

Sum valid exponents that minimize unconcealed messages for p=1009, q=3643.

Answer: 399788195976
"""
from math import gcd


def minimizing_exponent_sum(prime_p: int, prime_q: int) -> tuple[int, int]:
    """Return the minimum message count and sum of exponents attaining it."""
    p_minus_one = prime_p - 1
    q_minus_one = prime_q - 1
    totient = p_minus_one * q_minus_one
    minimum = None
    total = 0
    for exponent in range(2, totient):
        if gcd(exponent, totient) != 1:
            continue
        unconcealed = (
            (gcd(exponent - 1, p_minus_one) + 1)
            * (gcd(exponent - 1, q_minus_one) + 1)
        )
        if minimum is None or unconcealed < minimum:
            minimum = unconcealed
            total = exponent
        elif unconcealed == minimum:
            total += exponent
    return minimum, total


if __name__ == "__main__":
    print(minimizing_exponent_sum(1009, 3643)[1])
