"""
Project Euler Problem 409: Nim Extreme
https://projecteuler.net/problem=409

Find W(10,000,000) modulo 1,000,000,007.

Answer: 253223948
"""

from array import array


MODULUS = 1_000_000_007


def winning_position_count(pile_count: int) -> int:
    field_size = pow(2, pile_count, MODULUS)
    nonzero_count = (field_size - 1) % MODULUS
    ordered_total = 1
    factorial = 1
    factor = nonzero_count
    for index in range(1, pile_count + 1):
        ordered_total = ordered_total * factor % MODULUS
        factor = (factor - 1) % MODULUS
        factorial = factorial * index % MODULUS

    maximum_r = pile_count // 2
    alternating_sum = 1
    if maximum_r:
        inverses = array("I", [0]) * (maximum_r + 1)
        inverses[1] = 1
        for index in range(2, maximum_r + 1):
            inverses[index] = (
                MODULUS
                - MODULUS // index * inverses[MODULUS % index]
                % MODULUS
            )
        half_field = pow(2, pile_count - 1, MODULUS)
        binomial = 1
        for index in range(1, maximum_r + 1):
            binomial = (
                binomial * (half_field - index + 1)
                * inverses[index] % MODULUS
            )
            alternating_sum += (
                -binomial if index % 2 else binomial
            )
            alternating_sum %= MODULUS
    correction = (
        -alternating_sum % MODULUS
        if pile_count % 2 else alternating_sum
    )
    unordered_total = (
        ordered_total * pow(factorial, -1, MODULUS)
    ) % MODULUS
    losing = (
        factorial * pow(field_size, -1, MODULUS)
        * (
            unordered_total
            + nonzero_count * correction
        )
    ) % MODULUS
    return (ordered_total - losing) % MODULUS


if __name__ == "__main__":
    assert winning_position_count(1) == 1
    assert winning_position_count(2) == 6
    assert winning_position_count(3) == 168
    assert winning_position_count(5) == 19764360
    assert winning_position_count(100) == 384777056
    print(winning_position_count(10_000_000))
