"""
Project Euler Problem 251: Cardano Triplets
https://projecteuler.net/problem=251

Count Cardano triplets (a, b, c) with a+b+c <= 110,000,000.

Answer: 18946051
"""
from numba import njit


@njit
def integer_gcd(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


@njit
def modular_inverse(value: int, modulus: int) -> int:
    old_remainder, remainder = modulus, value
    old_coefficient, coefficient = 0, 1
    while remainder:
        quotient = old_remainder // remainder
        old_remainder, remainder = (
            remainder,
            old_remainder - quotient * remainder,
        )
        old_coefficient, coefficient = (
            coefficient,
            old_coefficient - quotient * coefficient,
        )
    return old_coefficient % modulus


@njit
def cardano_triplet_count(limit: int) -> int:
    # Every triplet has a=3pq-1, b=pr, c=sq^2, where gcd(q,r)=1, r is
    # odd, and 8pq=s*r^2+3.  For fixed q,r the possible p form one
    # arithmetic progression modulo r^2.
    bound = limit + 1
    total = 0
    maximum_q = int(limit ** 0.5)
    while (maximum_q + 1) ** 2 <= limit:
        maximum_q += 1
    while maximum_q ** 2 > limit:
        maximum_q -= 1

    for q in range(1, maximum_q + 1):
        q_squared = q * q

        # r=1: s=8pq-3, so every positive p up to this bound works.
        denominator = 8 * q * q_squared + 3 * q + 1
        total += (bound + 3 * q_squared) // denominator

        cube_bound = 8 * q * bound
        maximum_r = int(cube_bound ** (1.0 / 3.0)) + 3
        if maximum_r % 2 == 0:
            maximum_r += 1

        for r in range(3, maximum_r + 1, 2):
            if integer_gcd(q, r) != 1:
                continue
            r_squared = r * r
            inverse = modular_inverse((8 * q) % r_squared, r_squared)
            first_p = (3 * inverse) % r_squared
            if first_p == 0:
                first_p = r_squared
            first_s = (8 * first_p * q - 3) // r_squared

            first_sum = first_p * (3 * q + r) + first_s * q_squared
            if first_sum > bound:
                continue
            step = r_squared * (3 * q + r) + 8 * q * q_squared
            total += (bound - first_sum) // step + 1
    return total


if __name__ == "__main__":
    print(cardano_triplet_count(110_000_000))
