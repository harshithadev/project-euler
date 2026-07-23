"""
Project Euler Problem 261: Pivotal Square Sums
https://projecteuler.net/problem=261

Sum all distinct square-pivots not exceeding 10^10.

Answer: 238890850232021
"""
from math import isqrt


def smallest_prime_factors(limit: int) -> list[int]:
    factors = list(range(limit + 1))
    for prime in range(2, isqrt(limit) + 1):
        if factors[prime] == prime:
            for multiple in range(prime * prime, limit + 1, prime):
                if factors[multiple] == multiple:
                    factors[multiple] = prime
    return factors


def squarefree_decomposition(
    number: int, smallest_factor: list[int]
) -> tuple[int, int]:
    squarefree = 1
    square_root_part = 1
    while number > 1:
        prime = smallest_factor[number]
        exponent = 0
        while number % prime == 0:
            number //= prime
            exponent += 1
        if exponent % 2:
            squarefree *= prime
        square_root_part *= prime ** (exponent // 2)
    return squarefree, square_root_part


def pell_fundamental(discriminant: int, cache: dict[int, tuple[int, int]]) -> tuple[int, int]:
    if discriminant in cache:
        return cache[discriminant]
    root = isqrt(discriminant)
    m, denominator, term = 0, 1, root
    previous_numerator, numerator = 1, term
    previous_denominator, convergent_denominator = 0, 1
    while numerator * numerator - discriminant * convergent_denominator ** 2 != 1:
        m = denominator * term - m
        denominator = (discriminant - m * m) // denominator
        term = (root + m) // denominator
        older_numerator, previous_numerator = previous_numerator, numerator
        older_denominator, previous_denominator = (
            previous_denominator,
            convergent_denominator,
        )
        numerator = term * previous_numerator + older_numerator
        convergent_denominator = (
            term * previous_denominator + older_denominator
        )
    cache[discriminant] = numerator, convergent_denominator
    return numerator, convergent_denominator


def square_pivot_sum(limit: int) -> int:
    maximum_m = (isqrt(1 + 2 * limit) - 1) // 2
    smallest_factor = smallest_prime_factors(maximum_m + 2)
    pell_cache: dict[int, tuple[int, int]] = {}
    pivots = set()

    for m in range(1, maximum_m + 1):
        squarefree_m, square_m = squarefree_decomposition(m, smallest_factor)
        squarefree_next, square_next = squarefree_decomposition(
            m + 1, smallest_factor
        )
        discriminant = squarefree_m * squarefree_next
        unit_x, unit_y = pell_fundamental(discriminant, pell_cache)

        x, y = squarefree_next * square_next, square_m
        while True:
            numerator = squarefree_m * square_m * (square_m + y)
            if numerator // 2 > limit and y > square_m:
                break
            if numerator % 2 == 0:
                pivot = numerator // 2
                if pivot <= limit and pivot >= 2 * m * (m + 1):
                    u = x // squarefree_next
                    root_sum = squarefree_next * square_next * u
                    if (root_sum - m - 1) % 2 == 0:
                        n = (root_sum - m - 1) // 2
                        if n >= pivot:
                            pivots.add(pivot)
            x, y = (
                x * unit_x + y * unit_y * discriminant,
                x * unit_y + y * unit_x,
            )
    return sum(pivots)


if __name__ == "__main__":
    print(square_pivot_sum(10 ** 10))
