"""
Project Euler Problem 415: Titanic Sets
https://projecteuler.net/problem=415

Find T(10^11) modulo 10^8.

Answer: 55859742
"""

import numpy as np
from numba import njit, types
from numba.typed import Dict


MODULUS = 10 ** 8
TABLE_LIMIT = 25_000_000


@njit(cache=True)
def totient_prefix_tables(limit: int):
    totients = np.arange(limit + 1, dtype=np.uint32)
    for prime in range(2, limit + 1):
        if totients[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                totients[multiple] = (
                    totients[multiple] // prime * (prime - 1)
                )
    first_moment = np.empty(limit + 1, dtype=np.uint32)
    second_moment = np.empty(limit + 1, dtype=np.uint32)
    first_moment[0] = second_moment[0] = 0
    sum_zero = sum_one = sum_two = 0
    for number in range(1, limit + 1):
        phi = int(totients[number])
        residue = number % MODULUS
        sum_zero = (sum_zero + phi) % MODULUS
        sum_one = (sum_one + residue * phi) % MODULUS
        sum_two = (
            sum_two + residue * residue % MODULUS * phi
        ) % MODULUS
        totients[number] = sum_zero
        first_moment[number] = sum_one
        second_moment[number] = sum_two
    return totients, first_moment, second_moment


@njit
def modular_power_sums(number: int):
    first = number
    second = number + 1
    if first % 2 == 0:
        first //= 2
    else:
        second //= 2
    sum_one = (
        first % MODULUS * (second % MODULUS) % MODULUS
    )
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
    sum_two = (
        first % MODULUS * (second % MODULUS) % MODULUS
        * (third % MODULUS) % MODULUS
    )
    return sum_one, sum_two, sum_one * sum_one % MODULUS


@njit
def recursive_moments(
    number: int,
    prefix_zero,
    prefix_one,
    prefix_two,
    cache_zero,
    cache_one,
    cache_two,
):
    if number <= TABLE_LIMIT:
        return (
            int(prefix_zero[number]),
            int(prefix_one[number]),
            int(prefix_two[number]),
        )
    if number in cache_zero:
        return (
            cache_zero[number],
            cache_one[number],
            cache_two[number],
        )
    total_zero, total_one, total_two = modular_power_sums(number)
    left = 2
    while left <= number:
        quotient = number // left
        right = number // quotient
        child_zero, child_one, child_two = recursive_moments(
            quotient,
            prefix_zero,
            prefix_one,
            prefix_two,
            cache_zero,
            cache_one,
            cache_two,
        )
        right_one, right_two, _ = modular_power_sums(right)
        left_one, left_two, _ = modular_power_sums(left - 1)
        total_zero = (
            total_zero
            - (right - left + 1) % MODULUS * child_zero
        ) % MODULUS
        total_one = (
            total_one
            - (right_one - left_one) % MODULUS * child_one
        ) % MODULUS
        total_two = (
            total_two
            - (right_two - left_two) % MODULUS * child_two
        ) % MODULUS
        left = right + 1
    cache_zero[number] = total_zero
    cache_one[number] = total_one
    cache_two[number] = total_two
    return total_zero, total_one, total_two


def power_sum_one(number: int) -> int:
    return (
        0 if number <= 0
        else number * (number + 1) // 2 % MODULUS
    )


def power_sum_two(number: int) -> int:
    return (
        0 if number <= 0
        else (
            number * (number + 1) * (2 * number + 1)
            // 6 % MODULUS
        )
    )


def power_sum_three(number: int) -> int:
    if number <= 0:
        return 0
    triangular = number * (number + 1) // 2
    return triangular * triangular % MODULUS


class TotientSums:
    def __init__(self):
        (
            self.prefix_zero,
            self.prefix_one,
            self.prefix_two,
        ) = totient_prefix_tables(TABLE_LIMIT)
        self.cache_zero = Dict.empty(
            key_type=types.int64, value_type=types.int64
        )
        self.cache_one = Dict.empty(
            key_type=types.int64, value_type=types.int64
        )
        self.cache_two = Dict.empty(
            key_type=types.int64, value_type=types.int64
        )

    def moments(self, number: int):
        return recursive_moments(
            number,
            self.prefix_zero,
            self.prefix_one,
            self.prefix_two,
            self.cache_zero,
            self.cache_one,
            self.cache_two,
        )


def direction_statistics(sums: TotientSums, maximum: int):
    if maximum <= 0:
        return 0, 0, 0
    sum_zero, sum_one, sum_two = sums.moments(maximum)
    return (
        (2 * sum_zero - 1) % MODULUS,
        (3 * sum_one - 1) % MODULUS,
        sum_two,
    )


def weighted_power_prefix(number: int,
                          next_power: int) -> int:
    if number < 0:
        return 0
    return ((number - 1) % MODULUS * next_power + 2) % MODULUS


def weighted_square_prefix(number: int,
                           next_power: int) -> int:
    if number < 0:
        return 0
    residue = number % MODULUS
    return (
        (
            residue * residue - 2 * residue + 3
        ) % MODULUS * next_power - 6
    ) % MODULUS


def titanic_set_count(bound: int, sums: TotientSums) -> int:
    side = bound + 1
    points = side * side
    all_sets = pow(2, points, MODULUS)
    trivial_sets = (1 + points) % MODULUS
    if bound < 2:
        return (all_sets - trivial_sets) % MODULUS
    blocks = []
    needed = set()
    left = 2
    while left <= bound:
        first = bound // left
        second = bound // (left + 1) if left < bound else 0
        right = min(
            bound // first,
            bound // second - 1 if second else bound,
        )
        blocks.append((left, right, first, second))
        needed.add(first)
        if second:
            needed.add(second)
        left = right + 1
    stats = {
        maximum: direction_statistics(sums, maximum)
        for maximum in needed
    }
    side_mod = side % MODULUS
    side_squared = side_mod * side_mod % MODULUS
    collinear = 0
    for left, right, first, second in blocks:
        count_a, sum_a, product_a = stats[first]
        count_b, sum_b, product_b = (
            stats[second] if second else (0, 0, 0)
        )
        quadratic = (product_a - product_b) % MODULUS
        linear = (
            side_mod * (sum_b - sum_a) - 2 * product_b
        ) % MODULUS
        constant = (
            side_squared * (count_a - count_b)
            + side_mod * sum_b - product_b
        ) % MODULUS
        quadratic = 2 * quadratic % MODULUS
        linear = 2 * linear % MODULUS
        constant = (
            2 * constant + 2 * side_mod
        ) % MODULUS
        power_left = pow(2, left, MODULUS)
        power_after = pow(2, right + 1, MODULUS)
        exponential_zero = (
            power_after - power_left
        ) % MODULUS
        exponential_one = (
            weighted_power_prefix(right, power_after)
            - weighted_power_prefix(left - 1, power_left)
        ) % MODULUS
        exponential_two = (
            weighted_square_prefix(right, power_after)
            - weighted_square_prefix(left - 1, power_left)
        ) % MODULUS
        exponential = (
            quadratic * exponential_two
            + linear * exponential_one
            + constant * exponential_zero
        ) % MODULUS
        range_one = (
            power_sum_one(right) - power_sum_one(left - 1)
        ) % MODULUS
        range_two = (
            power_sum_two(right) - power_sum_two(left - 1)
        ) % MODULUS
        range_three = (
            power_sum_three(right)
            - power_sum_three(left - 1)
        ) % MODULUS
        plain = (
            quadratic * (range_three + range_two)
            + linear * (range_two + range_one)
            + constant * (range_one + right - left + 1)
        ) % MODULUS
        collinear = (
            collinear + exponential - plain
        ) % MODULUS
    return (
        all_sets - trivial_sets - collinear
    ) % MODULUS


if __name__ == "__main__":
    totient_sums = TotientSums()
    assert titanic_set_count(1, totient_sums) == 11
    assert titanic_set_count(2, totient_sums) == 494
    assert titanic_set_count(4, totient_sums) == 33554178
    assert titanic_set_count(111, totient_sums) == 13500401
    assert titanic_set_count(100000, totient_sums) == 63259062
    print(titanic_set_count(10 ** 11, totient_sums))
