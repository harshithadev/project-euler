"""
Project Euler Problem 315: Digital Root Clocks
https://projecteuler.net/problem=315

Compare Sam's and Max's transitions for primes from 10^7 to 2*10^7.

Answer: 13625242
"""
from math import isqrt


DIGIT_MASKS = (0x77, 0x24, 0x5D, 0x6D, 0x2E,
               0x6B, 0x7B, 0x27, 0x7F, 0x6F)


def digit_sum(value: int) -> int:
    total = 0
    while value:
        value, digit = divmod(value, 10)
        total += digit
    return total


def _display(value: int) -> int:
    result = 0
    shift = 0
    while value:
        value, digit = divmod(value, 10)
        result |= DIGIT_MASKS[digit] << shift
        shift += 8
    return result


def sam_transitions(value: int) -> int:
    total = 0
    while True:
        total += 2 * _display(value).bit_count()
        if value < 10:
            return total
        value = digit_sum(value)


def max_transitions(value: int) -> int:
    previous = total = 0
    while True:
        display = _display(value)
        total += (display ^ previous).bit_count()
        if value < 10:
            return total + display.bit_count()
        previous = display
        value = digit_sum(value)


def _odd_prime_sieve(limit: int):
    sieve = bytearray(b"\x01") * (limit // 2 + 1)
    sieve[0] = 0
    for index in range(1, (isqrt(limit) - 1) // 2 + 1):
        if sieve[index]:
            prime = 2 * index + 1
            start = prime * prime // 2
            sieve[start::prime] = b"\x00" * (
                (len(sieve) - start - 1) // prime + 1
            )
    return sieve


def digital_root_clock_difference(lower: int, upper: int) -> int:
    small_sam = [sam_transitions(value) for value in range(73)]
    small_max_after_display = []
    for value in range(73):
        display = _display(value)
        small_max_after_display.append(max_transitions(value)
                                       - display.bit_count())
    sieve = _odd_prime_sieve(upper)
    total = 0
    for prime in range(lower | 1, upper + 1, 2):
        if not sieve[prime // 2]:
            continue
        display = _display(prime)
        reduced = digit_sum(prime)
        total += (
            display.bit_count() + small_sam[reduced]
            - (display ^ _display(reduced)).bit_count()
            - small_max_after_display[reduced]
        )
    return total


if __name__ == "__main__":
    print(digital_root_clock_difference(10_000_000, 20_000_000))
