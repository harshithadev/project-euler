"""
Project Euler Problem 443: GCD Sequence
https://projecteuler.net/problem=443

Find g(10^15).

Answer: 2744233049300770
"""

from math import gcd


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if number % prime == 0:
            return number == prime
    odd_part = number - 1
    shifts = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        shifts += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        value = pow(base, odd_part, number)
        if value in (1, number - 1):
            continue
        for _ in range(shifts - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False
    return True


def smallest_prime_factor(number: int) -> int:
    if is_prime(number):
        return number
    if number % 3 == 0:
        return 3
    factor, step = 5, 2
    while factor * factor <= number:
        if number % factor == 0:
            return factor
        factor += step
        step = 6 - step
    return number


def gcd_sequence(index: int) -> int:
    if index < 9:
        value = 13
        for current in range(5, index + 1):
            value += gcd(current, value)
        return value
    structural_index = 9
    while True:
        factor = smallest_prime_factor(2 * structural_index - 1)
        next_index = structural_index + (factor - 1) // 2
        if next_index > index:
            return index + 2 * structural_index
        if next_index == index:
            return 3 * index
        structural_index = next_index


if __name__ == "__main__":
    assert gcd_sequence(1000) == 2524
    assert gcd_sequence(1_000_000) == 2624152
    print(gcd_sequence(10**15))
