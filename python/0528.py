"""
Project Euler Problem 528: Constrained Sums
https://projecteuler.net/problem=528

Find the requested sum for 10 <= k <= 15 modulo 1000000007.

Answer: 779027989
"""


MODULUS = 1_000_000_007


def choose_small_k(n, k):
    if n < k:
        return 0
    numerator = 1
    for offset in range(k):
        numerator = numerator * (n - offset) % MODULUS
    return numerator * pow(
        __import__("math").factorial(k), MODULUS - 2, MODULUS
    ) % MODULUS


def constrained_sum(limit, variables, base):
    shifts = [base**index + 1 for index in range(1, variables + 1)]
    total = 0
    for mask in range(1 << variables):
        budget = limit - sum(
            shifts[index]
            for index in range(variables)
            if mask & (1 << index)
        )
        if budget >= 0:
            value = choose_small_k(budget + variables, variables)
            total += -value if mask.bit_count() % 2 else value
    return total % MODULUS


if __name__ == "__main__":
    assert constrained_sum(14, 3, 2) == 135
    assert constrained_sum(200, 5, 3) == 12949440
    assert constrained_sum(1000, 10, 5) == 624839075
    print(
        sum(
            constrained_sum(10**variables, variables, variables)
            for variables in range(10, 16)
        )
        % MODULUS
    )
