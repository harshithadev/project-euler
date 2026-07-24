"""
Project Euler Problem 520: Simbers
https://projecteuler.net/problem=520

Find sum(Q(2^u), 1<=u<=39) modulo 1000000123.

Answer: 238413705
"""


MODULUS = 1_000_000_123
INVERSE_TWO = pow(2, -1, MODULUS)


def multiply(first, second):
    result = {}
    for first_power, first_value in first.items():
        for second_power, second_value in second.items():
            power = first_power + second_power
            result[power] = (
                result.get(power, 0) + first_value * second_value
            ) % MODULUS
    return result


def polynomial_power(polynomial, exponent):
    result = {0: 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, polynomial)
        polynomial = multiply(polynomial, polynomial)
        exponent //= 2
    return result


COSH = {1: INVERSE_TWO, -1: INVERSE_TWO}
SINH = {1: INVERSE_TWO, -1: -INVERSE_TWO % MODULUS}
ONE_PLUS_SINH = {
    0: 1,
    1: INVERSE_TWO,
    -1: -INVERSE_TWO % MODULUS,
}
ALL_STRINGS = multiply(
    polynomial_power(COSH, 5), polynomial_power(ONE_PLUS_SINH, 5)
)
LEADING_ZERO = multiply(
    multiply(SINH, polynomial_power(COSH, 4)),
    polynomial_power(ONE_PLUS_SINH, 5),
)


def geometric(base, count, start):
    base %= MODULUS
    if base == 1:
        return count % MODULUS
    if start == 0:
        return (pow(base, count, MODULUS) - 1) * pow(
            base - 1, -1, MODULUS
        ) % MODULUS
    return (
        (pow(base, count + 1, MODULUS) - base)
        * pow(base - 1, -1, MODULUS)
        % MODULUS
    )


def simbers(maximum_digits):
    unrestricted = sum(
        coefficient * geometric(power, maximum_digits, 1)
        for power, coefficient in ALL_STRINGS.items()
    )
    leading = sum(
        coefficient * geometric(power, maximum_digits, 0)
        for power, coefficient in LEADING_ZERO.items()
    )
    return (unrestricted - leading) % MODULUS


if __name__ == "__main__":
    assert simbers(7) == 287975
    assert simbers(100) == 123864868
    print(sum(simbers(1 << exponent) for exponent in range(1, 40)) % MODULUS)
