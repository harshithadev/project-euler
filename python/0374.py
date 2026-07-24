"""
Project Euler Problem 374: Maximum Integer Partition Product
https://projecteuler.net/problem=374

Sum f(n)m(n) for n <= 10^14, modulo 982451653.

Answer: 334420941
"""

from array import array
from math import isqrt


MODULUS = 982_451_653


def partition_block(number: int) -> int:
    block = (isqrt(1 + 8 * (number + 1)) - 1) // 2
    while block * (block + 1) // 2 - 1 > number:
        block -= 1
    while (
        (block + 1) * (block + 2) // 2 - 1 <= number
    ):
        block += 1
    return block


def optimal_partition(number: int) -> list[int]:
    if number == 1:
        return [1]
    block = partition_block(number)
    if block == 2:
        return [number]
    parts = list(range(2, block + 1))
    remainder = (
        number - (block * (block + 1) // 2 - 1)
    )
    quotient, extra = divmod(remainder, block - 1)
    if quotient:
        parts = [part + quotient for part in parts]
    for index in range(len(parts) - extra, len(parts)):
        parts[index] += 1
    return parts


def maximum_partition_product_sum(limit: int) -> int:
    if limit < 1:
        return 0
    result = 1
    if limit == 1:
        return result

    final_block = partition_block(limit)
    final_remainder = (
        limit - (final_block * (final_block + 1) // 2 - 1)
    )
    inverse = array("I", [0]) * (max(2, final_block) + 1)
    inverse[1] = 1
    for value in range(2, len(inverse)):
        inverse[value] = (
            MODULUS
            - (MODULUS // value)
            * inverse[MODULUS % value]
            % MODULUS
        )

    endpoint = min(4, limit)
    if endpoint >= 2:
        result += (2 + endpoint) * (endpoint - 1) // 2
    result %= MODULUS
    if final_block < 3:
        return result

    inverse_two = (MODULUS + 1) // 2
    factorial = 2
    reciprocal_sum = 0
    prefix_before_range = 0
    needs_prefix = 1 <= final_remainder <= final_block - 2
    capture_block = final_block - final_remainder

    for block in range(3, final_block):
        factorial = factorial * block % MODULUS
        reciprocal_sum = (
            reciprocal_sum + inverse[block]
        ) % MODULUS
        block_product_sum = factorial * (
            1
            + (block + 1) * reciprocal_sum
            + (2 * block + 3) * inverse_two
        ) % MODULUS
        result += (block - 1) * block_product_sum
        if block % 4096 == 0:
            result %= MODULUS
        if needs_prefix and block == capture_block:
            prefix_before_range = reciprocal_sum
    result %= MODULUS

    block = final_block
    factorial = factorial * block % MODULUS
    reciprocal_sum = (
        reciprocal_sum + inverse[block]
    ) % MODULUS
    if final_remainder <= block - 2:
        if final_remainder == 0:
            product_sum = factorial
        else:
            reciprocal_range = (
                reciprocal_sum - prefix_before_range
            ) % MODULUS
            product_sum = factorial * (
                1 + (block + 1) * reciprocal_range
            ) % MODULUS
    elif final_remainder == block - 1:
        product_sum = factorial * (
            1
            + (block + 1) * reciprocal_sum
            + (block + 1) * inverse_two
        ) % MODULUS
    else:
        product_sum = factorial * (
            1
            + (block + 1) * reciprocal_sum
            + (2 * block + 3) * inverse_two
        ) % MODULUS
    return (
        result + (block - 1) * product_sum
    ) % MODULUS


if __name__ == "__main__":
    print(maximum_partition_product_sum(10 ** 14))
