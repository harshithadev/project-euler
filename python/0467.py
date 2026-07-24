"""
Project Euler Problem 467: Superinteger
https://projecteuler.net/problem=467

Find f(10000) modulo 1000000007.

Answer: 775181359
"""

from math import isqrt


MODULUS = 1_000_000_007


def digit_sequences(count):
    limit = 200_000
    prime = bytearray(b"\1") * (limit + 1)
    prime[:2] = b"\0\0"
    for value in range(2, isqrt(limit) + 1):
        if prime[value]:
            prime[value * value : limit + 1 : value] = b"\0" * (
                (limit - value * value) // value + 1
            )
    primes = []
    composites = []
    for value in range(2, limit + 1):
        root = 1 + (value - 1) % 9
        if prime[value]:
            primes.append(root)
        elif value >= 4:
            composites.append(root)
        if len(primes) >= count and len(composites) >= count:
            return primes[:count], composites[:count]
    raise ValueError("sieve bound was insufficient")


def lcs_rows(first, second):
    length = len(first)
    limit_mask = (1 << length) - 1
    matches = [0] * 10
    for index, digit in enumerate(first):
        matches[digit] |= 1 << index
    rows = [0]
    state = 0
    for digit in second:
        union = state | matches[digit]
        difference = (union - ((state << 1) | 1)) & limit_mask
        state = union & (limit_mask ^ difference)
        rows.append(state)
    return rows


def superinteger(first, second, as_string=False):
    length = len(first)
    rows = lcs_rows(first[::-1], second[::-1])
    masks = [(1 << size) - 1 for size in range(length + 1)]
    first_index = second_index = 0
    result = 0
    digits = []
    while first_index < length and second_index < length:
        first_digit = first[first_index]
        second_digit = second[second_index]
        if first_digit == second_digit:
            digit = first_digit
            first_index += 1
            second_index += 1
        else:
            skip_first = (
                rows[length - second_index]
                & masks[length - first_index - 1]
            ).bit_count()
            skip_second = (
                rows[length - second_index - 1]
                & masks[length - first_index]
            ).bit_count()
            if skip_first > skip_second or (
                skip_first == skip_second and first_digit < second_digit
            ):
                digit = first_digit
                first_index += 1
            else:
                digit = second_digit
                second_index += 1
        result = (10 * result + digit) % MODULUS
        digits.append(str(digit))

    remainder = first[first_index:] + second[second_index:]
    for digit in remainder:
        result = (10 * result + digit) % MODULUS
        digits.append(str(digit))
    return "".join(digits) if as_string else result


if __name__ == "__main__":
    prime_digits, composite_digits = digit_sequences(10_000)
    assert "".join(map(str, prime_digits[:10])) == "2357248152"
    assert "".join(map(str, composite_digits[:10])) == "4689135679"
    assert (
        superinteger(prime_digits[:10], composite_digits[:10], True)
        == "2357246891352679"
    )
    assert superinteger(prime_digits[:100], composite_digits[:100]) == 771661825
    print(superinteger(prime_digits, composite_digits))
