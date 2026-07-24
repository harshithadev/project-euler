"""
Project Euler Problem 486: Palindrome-containing Strings
https://projecteuler.net/problem=486

Find D(10^18).

Answer: 11408450515
"""


MODULUS = 87_654_321
PREFIX = (0, 32, 64, 96, 130, 166)


def palindrome_free_cumulative(length):
    small = (1, 3, 7, 15, 31, 55, 85)
    if length <= 6:
        return small[length]
    quotient, remainder = divmod(length - 6, 6)
    return 85 + 200 * quotient + PREFIX[remainder]


def palindrome_strings(length):
    return (1 << (length + 1)) - 1 - palindrome_free_cumulative(length)


def count_divisible(limit):
    order = 1_216_562
    period = MODULUS * order
    inverse_200 = pow(200, -1, MODULUS)
    inverse_order = pow(order, -1, MODULUS)
    base = 0
    thresholds = []
    for remainder in range(6):
        values = max(0, (limit - remainder - 6) // 6 + 1)
        cycles, threshold = divmod(values, period)
        base += cycles * order
        thresholds.append(threshold)

    powers = [pow(2, remainder + 7, MODULUS) for remainder in range(6)]
    constants = [
        (86 + PREFIX[remainder]) % MODULUS for remainder in range(6)
    ]
    extra = 0
    power_64 = 1
    for residue in range(order):
        for remainder in range(6):
            modulo_m = (
                (powers[remainder] * power_64 - constants[remainder])
                * inverse_200
            ) % MODULUS
            multiplier = (
                (modulo_m - residue) * inverse_order
            ) % MODULUS
            solution = residue + order * multiplier
            if solution < thresholds[remainder]:
                extra += 1
        power_64 = power_64 * 64 % MODULUS
    return base + extra


if __name__ == "__main__":
    assert palindrome_strings(4) == 0
    assert palindrome_strings(5) == 8
    assert palindrome_strings(6) == 42
    assert palindrome_strings(11) == 3844
    assert count_divisible(10**7) == 0
    assert count_divisible(5 * 10**9) == 51
    print(count_divisible(10**18))
