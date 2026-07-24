"""
Project Euler Problem 326: Modulo Summations
https://projecteuler.net/problem=326

Find f(10^12, 10^6).

Answer: 1966666166408794329
"""

from array import array


def sequence_value(index: int) -> int:
    remainder = index % 6
    if remainder in (0, 2):
        return index // 2
    if remainder == 1:
        return (2 * index + 1) // 3
    if remainder == 3:
        return (index - 3) // 6
    if remainder == 4:
        return index - 1
    return (index - 5) // 6


def zero_modulo_sums(limit: int, modulus: int) -> int:
    period = 6 * modulus
    complete_periods, remainder = divmod(limit, period)
    frequencies = array("Q", [0]) * modulus
    frequencies[0] = complete_periods + 1

    prefix = 0
    if complete_periods == 0:
        for index in range(1, remainder + 1):
            prefix = (prefix + sequence_value(index)) % modulus
            frequencies[prefix] += 1
    else:
        for index in range(1, period):
            prefix = (prefix + sequence_value(index)) % modulus
            if index <= remainder:
                frequencies[prefix] += complete_periods + 1
            else:
                frequencies[prefix] += complete_periods

    return sum(
        frequency * (frequency - 1) // 2
        for frequency in frequencies
    )


if __name__ == "__main__":
    print(zero_modulo_sums(10 ** 12, 10 ** 6))
