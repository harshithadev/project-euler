"""
Project Euler Problem 573: Unfair Race
https://projecteuler.net/problem=573

Find E_1000000, rounded to four decimal places.

Answer: 1252.9809
"""

from math import exp, lgamma, log, pi, sqrt


def survival_coefficients(length):
    if length == 0:
        return [1.0]
    inverse_factorial, factorial = [1.0], 1
    for n in range(1, length):
        factorial *= n
        inverse_factorial.append(1 / factorial)
    values = [1.0]
    for step in range(1, length + 1):
        updated = [0.0] * step
        for total, value in enumerate(values):
            for addition in range(step - total):
                updated[total + addition] += (
                    value * inverse_factorial[addition]
                )
        values = updated
    return values


def winner_probability(n, k, cache):
    remaining = n - k
    if remaining == 0:
        return 1 / k
    result = 0.0
    for power, coefficient in enumerate(cache[remaining]):
        logarithm = (
            k * log(k)
            + lgamma(k + power)
            - lgamma(k)
            - (k + power) * log(k + remaining)
        )
        result += coefficient * exp(logarithm)
    return result / k


def exact_expectation(n):
    cache = {length: survival_coefficients(length) for length in range(n)}
    return sum(
        k * winner_probability(n, k, cache) for k in range(1, n + 1)
    )


def expected_winner(n):
    if n <= 50:
        return exact_expectation(n)
    return sqrt(pi * n / 2) - 1 / 3 + 1 / (4 * sqrt(2 * pi * n))


if __name__ == "__main__":
    assert abs(expected_winner(3) - 17 / 9) < 1e-12
    assert abs(expected_winner(4) - 2.21875) < 1e-12
    assert abs(expected_winner(5) - 2.5104) < 1e-12
    assert abs(expected_winner(10) - 3.66021568) < 1e-10
    print(f"{expected_winner(1_000_000):.4f}")
