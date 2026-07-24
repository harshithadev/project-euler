"""
Project Euler Problem 438: Integer Part of Polynomial Equation's Solutions
https://projecteuler.net/problem=438

Find the sum of absolute coefficient sums for n=7.

Answer: 2046409616809
"""

from math import comb, factorial


def absolute_range_sum(low: int, high: int) -> int:
    if high < 0:
        return -(low + high) * (high - low + 1) // 2
    if low > 0:
        return (low + high) * (high - low + 1) // 2
    return (-low) * (-low + 1) // 2 + high * (high + 1) // 2


def difference_polynomials(size: int):
    """
    Encode inequalities at 1-epsilon,...,n+1-epsilon.

    Their successive finite differences give linear bounds on one new
    coefficient at each recursion depth. Epsilon coefficients are retained
    so equality at the integer part is handled exactly.
    """
    shifted_powers = {}
    for base in range(1, 2 * size + 2):
        for power in range(size + 1):
            shifted_powers[base, power] = [
                (
                    comb(power, epsilon)
                    * base ** (power - epsilon)
                    * (-1) ** epsilon
                )
                if epsilon <= power else 0
                for epsilon in range(size + 1)
            ]

    coefficients = [
        [[None] * (size + 1) for _ in range(depth + 2)]
        for depth in range(size + 1)
    ]
    leading = [
        [0] * (depth + 2) for depth in range(size + 1)
    ]
    for depth in range(1, size + 1):
        difference_order = size - depth
        difference_weights = [
            (-1) ** (difference_order - shift)
            * comb(difference_order, shift)
            for shift in range(difference_order + 1)
        ]
        sign_factorial = factorial(difference_order)
        for point in range(1, depth + 2):
            sign = (
                1 if (depth + 1 - point) % 2 == 0 else -1
            )
            for coefficient in range(depth + 1):
                polynomial = [0] * (size + 1)
                power = size - coefficient
                for shift, weight in enumerate(difference_weights):
                    term = shifted_powers[point + shift, power]
                    for epsilon in range(size + 1):
                        polynomial[epsilon] += (
                            sign * weight * term[epsilon]
                        )
                coefficients[depth][point][coefficient] = polynomial
            leading[depth][point] = sign * sign_factorial
    return coefficients, leading


def first_nonzero_sign(polynomial) -> int:
    for value in polynomial[1:]:
        if value:
            return 1 if value > 0 else -1
    return 0


def coefficient_tuple_sum(size: int):
    coefficients, leading = difference_polynomials(size)
    constants = [
        [None] * (depth + 2) for depth in range(size + 1)
    ]
    for depth in range(1, size + 1):
        for point in range(1, depth + 2):
            constants[depth][point] = (
                coefficients[depth][point][0].copy()
            )

    def apply(coefficient: int, value: int):
        if value == 0:
            return
        for depth in range(coefficient + 1, size + 1):
            for point in range(1, depth + 2):
                source = coefficients[depth][point][coefficient]
                target = constants[depth][point]
                for epsilon in range(size + 1):
                    target[epsilon] += value * source[epsilon]

    def bounds(depth: int):
        low, high = -10**30, 10**30
        for point in range(1, depth + 2):
            multiplier = leading[depth][point]
            polynomial = constants[depth][point]
            constant = polynomial[0]
            epsilon_sign = first_nonzero_sign(polynomial)
            if multiplier > 0:
                numerator = -constant
                bound = numerator // multiplier
                if (
                    numerator % multiplier
                    or epsilon_sign <= 0
                ):
                    bound += 1
                low = max(low, bound)
            else:
                denominator = -multiplier
                bound = constant // denominator
                if (
                    constant % denominator == 0
                    and epsilon_sign <= 0
                ):
                    bound -= 1
                high = min(high, bound)
        return low, high

    count = 0
    total = 0

    def search(depth: int, prefix_absolute: int):
        nonlocal count, total
        low, high = bounds(depth)
        if low > high:
            return
        if depth == size:
            choices = high - low + 1
            count += choices
            total += (
                choices * prefix_absolute
                + absolute_range_sum(low, high)
            )
            return
        for value in range(low, high + 1):
            apply(depth, value)
            search(depth + 1, prefix_absolute + abs(value))
            apply(depth, -value)

    search(1, 0)
    return count, total


if __name__ == "__main__":
    assert coefficient_tuple_sum(4) == (12, 2087)
    print(coefficient_tuple_sum(7)[1])
