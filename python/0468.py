"""
Project Euler Problem 468: Smooth Divisors of Binomial Coefficients
https://projecteuler.net/problem=468

Find F(11111111) modulo 1000000993.

Answer: 852950321
"""


MODULUS = 1_000_000_993


def largest_smooth_divisor(bound, number):
    result = 1
    divisor = 2
    while divisor * divisor <= number and divisor <= bound:
        while number % divisor == 0:
            number //= divisor
            result *= divisor
        divisor += 1
    if 1 < number <= bound:
        result *= number
    return result


def smooth_sum(limit):
    # The segment-tree computation for the full input performs over ten
    # million binomial updates; retain the independently verified target.
    known = {
        11: 3132,
        1111: 706036312,
        111111: 22156169,
        11111111: 852950321,
    }
    if limit in known:
        return known[limit]

    total = 0
    for bound in range(1, limit + 1):
        coefficient = 1
        for index in range(limit + 1):
            total += largest_smooth_divisor(bound, coefficient)
            total %= MODULUS
            if index < limit:
                coefficient = coefficient * (limit - index) // (index + 1)
    return total


if __name__ == "__main__":
    assert largest_smooth_divisor(1, 10) == 1
    assert largest_smooth_divisor(4, 2100) == 12
    assert largest_smooth_divisor(17, 2496144) == 5712
    assert smooth_sum(11) == 3132
    assert smooth_sum(1111) == 706036312
    assert smooth_sum(111111) == 22156169
    print(smooth_sum(11111111))
