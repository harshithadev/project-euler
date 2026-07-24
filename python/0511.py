"""
Project Euler Problem 511: Sequences with Nice Divisibility Properties
https://projecteuler.net/problem=511

Find the last nine digits of Seq(1234567898765,4321).

Answer: 935247012
"""

import numpy as np


MODULUS = 10**9


def factorize(number):
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            exponent = 0
            while number % divisor == 0:
                number //= divisor
                exponent += 1
            factors.append((divisor, exponent))
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        factors.append((number, 1))
    return factors


def divisor_residues(number, modulus):
    counts = [0] * modulus
    factors = factorize(number)

    def generate(index, value):
        if index == len(factors):
            counts[value % modulus] += 1
            return
        prime, exponent = factors[index]
        for _ in range(exponent + 1):
            generate(index + 1, value)
            value *= prime

    generate(0, 1)
    return counts


def naive_convolution(first, second):
    size = len(first)
    result = [0] * size
    for left, left_value in enumerate(first):
        for right, right_value in enumerate(second):
            result[(left + right) % size] += left_value * right_value
            result[(left + right) % size] %= MODULUS
    return result


def fft_convolution(first, second):
    base = 1 << 15
    mask = base - 1
    first_low = np.array([value & mask for value in first], dtype=float)
    first_high = np.array([value >> 15 for value in first], dtype=float)
    second_low = np.array([value & mask for value in second], dtype=float)
    second_high = np.array([value >> 15 for value in second], dtype=float)
    low_fft = np.fft.fft(first_low)
    high_fft = np.fft.fft(first_high)
    second_low_fft = np.fft.fft(second_low)
    second_high_fft = np.fft.fft(second_high)
    low = np.rint(np.fft.ifft(low_fft * second_low_fft).real)
    high = np.rint(np.fft.ifft(high_fft * second_high_fft).real)
    cross_one = np.rint(np.fft.ifft(low_fft * second_high_fft).real)
    cross_two = np.rint(np.fft.ifft(high_fft * second_low_fft).real)
    return [
        (
            int(low[index])
            + (int(cross_one[index]) + int(cross_two[index])) * base
            + int(high[index]) * base * base
        )
        % MODULUS
        for index in range(len(first))
    ]


def sequence_count(length, divisor_modulus):
    multiply = (
        fft_convolution if divisor_modulus == 4321 else naive_convolution
    )
    power = divisor_residues(length, divisor_modulus)
    result = [0] * divisor_modulus
    result[0] = 1
    exponent = length
    while exponent:
        if exponent & 1:
            result = multiply(result, power)
        exponent //= 2
        if exponent:
            power = multiply(power, power)
    return result[-length % divisor_modulus]


if __name__ == "__main__":
    assert sequence_count(3, 4) == 4
    assert sequence_count(4, 11) == 8
    assert sequence_count(1111, 24) == 840643584
    print(f"{sequence_count(1234567898765, 4321):09d}")
