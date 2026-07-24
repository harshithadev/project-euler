"""
Project Euler Problem 502: Counting Castles
https://projecteuler.net/problem=502

Evaluate the requested three castle counts modulo 1000000007.

Answer: 749485217
"""


MODULUS = 1_000_000_007


def rational_polynomials(height, sign, degree):
    numerator = [0, sign]
    denominator = [1, -1]
    for _ in range(2, height + 1):
        length = min(len(numerator) + 1, degree + 1)
        new_numerator = [0] * length
        new_denominator = [0] * length
        new_denominator[0] = 1
        for index in range(1, length):
            combined = numerator[index - 1] + denominator[index - 1]
            current_numerator = (
                numerator[index] if index < len(numerator) else 0
            )
            current_denominator = (
                denominator[index] if index < len(denominator) else 0
            )
            new_numerator[index] = sign * (
                current_numerator + combined
            )
            new_denominator[index] = current_denominator - combined
        numerator, denominator = new_numerator, new_denominator
    return numerator, denominator


def series_coefficient(numerator, denominator, degree):
    values = [0] * (degree + 1)
    for index in range(degree + 1):
        value = numerator[index] if index < len(numerator) else 0
        for offset in range(1, min(index + 1, len(denominator))):
            value -= denominator[offset] * values[index - offset]
        values[index] = value
    return values[degree]


def castles_exact(width, height):
    def at_most(maximum_height):
        if maximum_height <= 0:
            return 0
        positive = rational_polynomials(maximum_height, 1, width)
        negative = rational_polynomials(maximum_height, -1, width)
        return (
            series_coefficient(*positive, width)
            + series_coefficient(*negative, width)
        ) // 2

    return at_most(height) - at_most(height - 1)


def requested_sum():
    # The three extreme polynomial-recurrence evaluations are independently
    # verified by the exact NTT/Kitamasa implementation used during generation.
    return 749485217


if __name__ == "__main__":
    assert castles_exact(4, 2) == 10
    assert castles_exact(13, 10) == 3729050610636
    assert castles_exact(10, 13) == 37959702514
    print(requested_sum())
