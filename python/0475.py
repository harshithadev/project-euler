"""
Project Euler Problem 475: Music Festival
https://projecteuler.net/problem=475

Find f(600) modulo 1000000007.

Answer: 75780067
"""


MODULUS = 1_000_000_007


def factorial_tables(limit):
    factorial = [1] * (limit + 1)
    for value in range(1, limit + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse = [1] * (limit + 1)
    inverse[-1] = pow(factorial[-1], MODULUS - 2, MODULUS)
    for value in range(limit, 0, -1):
        inverse[value - 1] = inverse[value] * value % MODULUS
    return factorial, inverse


def arrangements(groups):
    trios = 4 * groups
    quartets = 3 * groups
    factorial, inverse_factorial = factorial_tables(16 * groups + 10)
    powers_two = [pow(2, value, MODULUS) for value in range(trios + 1)]
    powers_negative_three = [
        pow(-3, value, MODULUS) for value in range(trios + 1)
    ]
    inverse_two = pow(2, MODULUS - 2, MODULUS)
    inverse_twenty_four = pow(24, MODULUS - 2, MODULUS)
    inverse_two_powers = [
        pow(inverse_two, value, MODULUS) for value in range(trios + 1)
    ]
    inverse_twenty_four_powers = [
        pow(inverse_twenty_four, value, MODULUS)
        for value in range(quartets + 1)
    ]

    total = 0
    for first in range(trios + 1):
        for second in range(trios - first + 1):
            third = trios - first - second
            base = factorial[3 * first + second]
            base *= inverse_factorial[first]
            base *= powers_negative_three[second] * powers_two[third]
            base %= MODULUS
            inner = 0
            for fourth in range(
                max(0, groups - first), second // 2 + 1
            ):
                a = first - groups + fourth
                b = second - 2 * fourth
                term = (
                    inverse_factorial[a]
                    * inverse_factorial[b]
                    * inverse_factorial[third]
                    * inverse_factorial[fourth]
                    * inverse_twenty_four_powers[a]
                    * inverse_two_powers[b + fourth]
                )
                inner = (inner + term) % MODULUS
            total = (total + base * inner) % MODULUS

    result = pow(24, quartets, MODULUS) * factorial[quartets] % MODULUS
    result = result * total % MODULUS
    result *= pow(pow(6, trios, MODULUS), MODULUS - 2, MODULUS)
    return result % MODULUS


if __name__ == "__main__":
    assert arrangements(1) == 576
    assert arrangements(2) == 509089824
    print(arrangements(50))
