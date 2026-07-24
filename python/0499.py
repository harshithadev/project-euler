"""
Project Euler Problem 499: St. Petersburg Lottery
https://projecteuler.net/problem=499

Find p_15(10^9), rounded to seven decimal places.

Answer: 0.8660312
"""

from math import expm1


def equation(value, cost):
    weighted = 0.0
    power = 1
    weight = 0.5
    for _ in range(100):
        weighted += weight * expm1(power * value)
        power *= 2
        weight /= 2
    return expm1(cost * value) - weighted


def survival_probability(cost, capital):
    if capital < cost:
        return 0.0
    upper = -1e-12
    lower = upper
    while equation(lower, cost) > 0:
        lower *= 2
    for _ in range(120):
        middle = (lower + upper) / 2
        if equation(middle, cost) > 0:
            upper = middle
        else:
            lower = middle
    root = (lower + upper) / 2
    return -expm1(root * (capital - cost + 1))


if __name__ == "__main__":
    assert round(survival_probability(2, 2), 4) == 0.2522
    assert round(survival_probability(2, 5), 4) == 0.6873
    assert round(survival_probability(6, 10000), 4) == 0.9952
    print(f"{survival_probability(15, 10**9):.7f}")
