"""
Project Euler Problem 417: Reciprocal Cycles II
https://projecteuler.net/problem=417

Find sum(L(n)) for 3 <= n <= 100,000,000.

Answer: 446572970925740
"""

import numpy as np
from numba import njit


@njit
def modular_power(base: int, exponent: int, modulus: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result


@njit
def greatest_common_divisor(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


@njit
def odd_smallest_factors(limit: int):
    factors = np.zeros(limit // 2 + 1, dtype=np.uint32)
    root = int(limit ** 0.5)
    for prime in range(3, root + 1, 2):
        if factors[prime // 2] == 0:
            for number in range(
                prime * prime, limit + 1, 2 * prime
            ):
                if factors[number // 2] == 0:
                    factors[number // 2] = prime
    return factors


@njit
def prime_order(prime: int, factors) -> int:
    remaining = prime - 1
    distinct = np.empty(16, dtype=np.int64)
    factor_count = 0
    distinct[factor_count] = 2
    factor_count += 1
    while remaining % 2 == 0:
        remaining //= 2
    while remaining > 1:
        factor = factors[remaining // 2]
        if factor == 0:
            factor = remaining
        distinct[factor_count] = factor
        factor_count += 1
        while remaining % factor == 0:
            remaining //= factor
    order = prime - 1
    for index in range(factor_count):
        factor = distinct[index]
        while (
            order % factor == 0
            and modular_power(
                10, order // factor, prime
            ) == 1
        ):
            order //= factor
    return order


@njit
def terminating_factor_count(maximum: int, products) -> int:
    low, high = 0, len(products)
    while low < high:
        middle = (low + high) // 2
        if products[middle] <= maximum:
            low = middle + 1
        else:
            high = middle
    return low


@njit(cache=True)
def reciprocal_cycle_sum(limit: int) -> tuple[int, int]:
    product_count = 0
    power_two = 1
    while power_two <= limit:
        power_five = 1
        while power_two * power_five <= limit:
            product_count += 1
            power_five *= 5
        power_two *= 2
    products = np.empty(product_count, dtype=np.int64)
    product_count = 0
    power_two = 1
    while power_two <= limit:
        power_five = 1
        while power_two * power_five <= limit:
            products[product_count] = power_two * power_five
            product_count += 1
            power_five *= 5
        power_two *= 2
    products.sort()
    unique_count = 0
    for index in range(product_count):
        if (
            unique_count == 0
            or products[index] != products[unique_count - 1]
        ):
            products[unique_count] = products[index]
            unique_count += 1
    products = products[:unique_count]
    factors = odd_smallest_factors(limit)
    orders = np.zeros(limit // 2 + 1, dtype=np.uint32)
    orders[0] = 1
    total = np.int64(0)
    checkpoint = np.int64(0)
    for number in range(3, limit + 1, 2):
        if number % 5 == 0:
            continue
        factor = factors[number // 2]
        if factor == 0:
            order = np.int64(prime_order(number, factors))
        else:
            remaining = number
            prime_power = 1
            while remaining % factor == 0:
                remaining //= factor
                prime_power *= factor
            rest_order = np.int64(
                orders[remaining // 2]
                if remaining > 1 else 1
            )
            if prime_power == factor:
                power_order = np.int64(orders[factor // 2])
            else:
                previous_power = prime_power // factor
                power_order = np.int64(
                    orders[previous_power // 2]
                )
                if modular_power(
                    10, power_order, prime_power
                ) != 1:
                    power_order *= factor
            common = greatest_common_divisor(
                rest_order, power_order
            )
            order = np.int64(
                rest_order // common * power_order
            )
        orders[number // 2] = order
        total += order * terminating_factor_count(
            limit // number, products
        )
        if number <= 1_000_000:
            checkpoint += order * terminating_factor_count(
                1_000_000 // number, products
            )
    return total, checkpoint


if __name__ == "__main__":
    answer, checkpoint = reciprocal_cycle_sum(100_000_000)
    assert checkpoint == 55535191115
    print(answer)
