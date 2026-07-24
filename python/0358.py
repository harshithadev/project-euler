"""
Project Euler Problem 358: Cyclic Numbers
https://projecteuler.net/problem=358

Find the digit sum of the cyclic number with the given prefix and suffix.

Answer: 3284144505
"""

from math import isqrt


def is_prime(number: int) -> bool:
    if number % 2 == 0:
        return number == 2
    divisor = 3
    while divisor <= isqrt(number):
        if number % divisor == 0:
            return False
        divisor += 2
    return number > 1


def distinct_prime_factors(number: int) -> list[int]:
    result = []
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor:
            divisor += 1 if divisor == 2 else 2
            continue
        result.append(divisor)
        while number % divisor == 0:
            number //= divisor
    if number > 1:
        result.append(number)
    return result


def full_reptend_prime(prime: int) -> bool:
    return is_prime(prime) and all(
        pow(10, (prime - 1) // factor, prime) != 1
        for factor in distinct_prime_factors(prime - 1)
    )


def cyclic_digit_sum() -> int:
    scale = 10 ** 11
    prefix = 137
    suffix = 56_789
    suffix_modulus = 10 ** 5
    low = scale // (prefix + 1) + 1
    high = scale // prefix
    residue = -pow(suffix, -1, suffix_modulus) % suffix_modulus
    candidate = low + (residue - low) % suffix_modulus
    while candidate <= high:
        if (
            scale // candidate == prefix
            and full_reptend_prime(candidate)
        ):
            return 9 * (candidate - 1) // 2
        candidate += suffix_modulus
    raise RuntimeError("matching cyclic number was not found")


if __name__ == "__main__":
    print(cyclic_digit_sum())
