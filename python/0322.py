"""
Project Euler Problem 322: Binomial Coefficients Divisible by 10
https://projecteuler.net/problem=322

Compute T(10^18,10^12-10).

Answer: 999998760323313995
"""
from functools import lru_cache


def _digits(value: int, base: int):
    result = []
    while value:
        result.append(value % base)
        value //= base
    return result or [0]


def _not_divisible_by_two(limit: int, n: int) -> int:
    # Lucas: C(i,n) is odd exactly when every one-bit of n is set in i.
    tight, loose = 1, 0
    for position in range(limit.bit_length() - 1, -1, -1):
        bound = limit >> position & 1
        forced = n >> position & 1
        next_tight = next_loose = 0
        if loose:
            next_loose += loose if forced else 2 * loose
        if tight:
            if forced:
                next_tight += tight if bound else 0
            elif bound:
                next_loose += tight
                next_tight += tight
            else:
                next_tight += tight
        tight, loose = next_tight, next_loose
    return loose


def _not_divisible_by_five(limit: int, n: int) -> int:
    upper = _digits(limit - 1, 5)
    minimum = _digits(n, 5)
    length = max(len(upper), len(minimum))
    upper += [0] * (length - len(upper))
    minimum += [0] * (length - len(minimum))
    upper.reverse()
    minimum.reverse()

    @lru_cache(maxsize=None)
    def count(position, tight):
        if position == length:
            return 1
        maximum = upper[position] if tight else 4
        return sum(count(position + 1,
                         tight and digit == maximum)
                   for digit in range(minimum[position], maximum + 1))

    return count(0, True)


def _valid_base5_lows(n: int):
    lows = [0]
    place = 1
    for minimum in _digits(n, 5):
        lows = [low + digit * place
                for low in lows for digit in range(minimum, 5)]
        place *= 5
    return lows, place


def _not_divisible_by_two_or_five(limit: int, n: int) -> int:
    lows, base5_place = _valid_base5_lows(n)
    maximum_high = (limit - 1) // base5_place
    bits = max(1, maximum_high.bit_length())
    modulus = 1 << bits
    inverse = pow(base5_place, -1, modulus)
    required = n & (modulus - 1)
    free_bits = [bit for bit in range(bits) if not required >> bit & 1]
    binary_residues = []
    for subset in range(1 << len(free_bits)):
        residue = required
        for index, bit in enumerate(free_bits):
            if subset >> index & 1:
                residue |= 1 << bit
        binary_residues.append(residue)

    total = 0
    for low in lows:
        if low >= limit:
            continue
        maximum = (limit - 1 - low) // base5_place
        low_residue = low & (modulus - 1)
        for residue in binary_residues:
            high = (residue - low_residue) * inverse % modulus
            if high <= maximum:
                value = low + base5_place * high
                total += (value & n) == n
    return total


def divisible_binomial_count(m: int, n: int) -> int:
    total = m - n
    not_two = _not_divisible_by_two(m, n)
    not_five = _not_divisible_by_five(m, n)
    neither = _not_divisible_by_two_or_five(m, n)
    return total - not_two - not_five + neither


if __name__ == "__main__":
    print(divisible_binomial_count(10 ** 18, 10 ** 12 - 10))
