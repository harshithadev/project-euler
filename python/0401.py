"""
Project Euler Problem 401: Sum of Squares of Divisors
https://projecteuler.net/problem=401

Find SIGMA_2(10^15) modulo 10^9.

Answer: 281632621
"""

from numba import njit


@njit
def square_sum_mod(number: int, modulus: int) -> int:
    first = number
    second = number + 1
    third = 2 * number + 1
    if first % 2 == 0:
        first //= 2
    else:
        second //= 2
    if first % 3 == 0:
        first //= 3
    elif second % 3 == 0:
        second //= 3
    else:
        third //= 3
    return (
        first % modulus * (second % modulus) % modulus
        * (third % modulus) % modulus
    )


@njit(cache=True)
def divisor_square_sum(number: int,
                       modulus: int = 10 ** 9) -> int:
    total = 0
    left = 1
    previous_square_sum = 0
    while left <= number:
        quotient = number // left
        right = number // quotient
        current_square_sum = square_sum_mod(right, modulus)
        interval_sum = (
            current_square_sum - previous_square_sum
        ) % modulus
        total = (
            total + interval_sum * (quotient % modulus)
        ) % modulus
        previous_square_sum = current_square_sum
        left = right + 1
    return total


if __name__ == "__main__":
    expected = (1, 6, 16, 37, 63, 113)
    assert all(
        divisor_square_sum(index) == value
        for index, value in enumerate(expected, 1)
    )
    print(divisor_square_sum(10 ** 15))
