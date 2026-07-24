"""
Project Euler Problem 411: Uphill Paths
https://projecteuler.net/problem=411

Find sum(S(k^5)) for 1 <= k <= 30.

Answer: 9936352
"""

from math import gcd

import numpy as np
from numba import njit


def factor(number: int) -> dict[int, int]:
    result = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            number //= divisor
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        result[number] = 1
    return result


def totient(number: int) -> int:
    result = number
    for prime in factor(number):
        result = result // prime * (prime - 1)
    return result


def multiplicative_order(base: int, modulus: int) -> int:
    if modulus == 1:
        return 1
    order = totient(modulus)
    for prime, exponent in factor(order).items():
        for _ in range(exponent):
            if (
                order % prime == 0
                and pow(base, order // prime, modulus) == 1
            ):
                order //= prime
            else:
                break
    return order


@njit
def longest_station_path(
    modulus: int, sequence_length: int
) -> int:
    counts = np.zeros(modulus + 1, dtype=np.uint32)
    x_coordinate = 1 % modulus
    for _ in range(sequence_length):
        counts[x_coordinate] += 1
        x_coordinate = x_coordinate * 2 % modulus
    running = 0
    for coordinate in range(modulus):
        count = counts[coordinate]
        counts[coordinate] = running
        running += count
    counts[modulus] = running
    positions = counts[:-1].copy()
    y_coordinates = np.empty(sequence_length, dtype=np.uint32)
    x_coordinate = y_coordinate = 1 % modulus
    for _ in range(sequence_length):
        position = positions[x_coordinate]
        y_coordinates[position] = y_coordinate
        positions[x_coordinate] += 1
        x_coordinate = x_coordinate * 2 % modulus
        y_coordinate = y_coordinate * 3 % modulus

    tails = np.empty(sequence_length, dtype=np.uint32)
    tail_count = 0
    for x_coordinate in range(modulus):
        start = counts[x_coordinate]
        end = counts[x_coordinate + 1]
        if start == end:
            continue
        segment = np.sort(y_coordinates[start:end])
        for y_coordinate in segment:
            low, high = 0, tail_count
            while low < high:
                middle = (low + high) // 2
                if tails[middle] <= y_coordinate:
                    low = middle + 1
                else:
                    high = middle
            if low == tail_count:
                tail_count += 1
            tails[low] = y_coordinate
    return tail_count


def station_path_count(modulus: int) -> int:
    reduced_two = modulus
    power_two = 0
    while reduced_two % 2 == 0:
        reduced_two //= 2
        power_two += 1
    reduced_three = modulus
    power_three = 0
    while reduced_three % 3 == 0:
        reduced_three //= 3
        power_three += 1
    preperiod = max(power_two, power_three)
    order_two = multiplicative_order(2, reduced_two)
    order_three = multiplicative_order(3, reduced_three)
    period = (
        order_two // gcd(order_two, order_three)
        * order_three
    )
    return int(longest_station_path(
        modulus, preperiod + period
    ))


if __name__ == "__main__":
    assert station_path_count(22) == 5
    assert station_path_count(123) == 14
    assert station_path_count(10000) == 48
    print(sum(station_path_count(k ** 5) for k in range(1, 31)))
