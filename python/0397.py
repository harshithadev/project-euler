"""
Project Euler Problem 397: Triangle on Parabola
https://projecteuler.net/problem=397

Find F(10^6, 10^9).

Answer: 141630459461893728
"""

import numpy as np
from numba import njit


@njit
def left_vertex_count(bound: int, first_sum: int,
                      second_sum: int) -> int:
    lower = max(second_sum - bound, -bound)
    upper = min(first_sum + bound, bound, (first_sum - 1) // 2)
    return max(0, upper - lower + 1)


@njit
def middle_vertex_count(bound: int, first_sum: int,
                        second_sum: int) -> int:
    lower = max(
        first_sum - bound,
        second_sum - bound,
        -bound,
        first_sum // 2 + 1,
    )
    upper = min(
        first_sum + bound,
        bound,
        (second_sum - 1) // 2,
    )
    return max(0, upper - lower + 1)


@njit
def smallest_prime_factors(limit: int):
    factors = np.arange(limit + 1, dtype=np.int32)
    for prime in range(2, int(limit ** 0.5) + 1):
        if factors[prime] == prime:
            for multiple in range(
                prime * prime, limit + 1, prime
            ):
                if factors[multiple] == multiple:
                    factors[multiple] = prime
    return factors


@njit(cache=True)
def parabola_triangle_count(maximum_k: int, bound: int) -> int:
    smallest_factor = smallest_prime_factors(maximum_k)
    twice_bound = 2 * bound
    left_count = 0
    middle_count = 0
    left_middle_overlap = 0
    left_right_overlap = 0

    factor_primes = np.empty(16, dtype=np.int64)
    factor_exponents = np.empty(16, dtype=np.int64)
    for k in range(1, maximum_k + 1):
        value = k
        factor_count = 0
        has_two = False
        while value > 1:
            prime = smallest_factor[value]
            exponent = 0
            while value % prime == 0:
                value //= prime
                exponent += 1
            factor_primes[factor_count] = prime
            factor_exponents[factor_count] = (
                2 * exponent + 1 if prime == 2
                else 2 * exponent
            )
            has_two = has_two or prime == 2
            factor_count += 1
        if not has_two:
            factor_primes[factor_count] = 2
            factor_exponents[factor_count] = 1
            factor_count += 1

        divisor_count = 1
        for factor_index in range(factor_count):
            divisor_count *= factor_exponents[factor_index] + 1
        divisors = np.empty(divisor_count, dtype=np.int64)
        divisors[0] = 1
        built = 1
        for factor_index in range(factor_count):
            prime = factor_primes[factor_index]
            old_count = built
            power = 1
            for _ in range(factor_exponents[factor_index]):
                power *= prime
                for index in range(old_count):
                    divisors[built] = divisors[index] * power
                    built += 1

        double_square = 2 * k * k
        for divisor in divisors:
            paired = double_square // divisor
            first_sum = k - paired
            second_sum = divisor - k
            if (
                -twice_bound <= first_sum <= twice_bound
                and -twice_bound <= second_sum <= twice_bound
            ):
                left_count += left_vertex_count(
                    bound, first_sum, second_sum
                )
                denominator = first_sum + k
                numerator = k * (first_sum - k)
                if denominator and numerator % denominator == 0:
                    third_sum = numerator // denominator
                    if (
                        -twice_bound <= third_sum <= twice_bound
                        and (first_sum + second_sum - third_sum) % 2 == 0
                    ):
                        a = (
                            first_sum + second_sum - third_sum
                        ) // 2
                        b = (
                            first_sum + third_sum - second_sum
                        ) // 2
                        c = (
                            second_sum + third_sum - first_sum
                        ) // 2
                        if -bound <= a < b < c <= bound:
                            left_middle_overlap += 1

                denominator = k - second_sum
                numerator = k * (k + second_sum)
                if denominator and numerator % denominator == 0:
                    third_sum = numerator // denominator
                    if (
                        -twice_bound <= third_sum <= twice_bound
                        and (first_sum + second_sum - third_sum) % 2 == 0
                    ):
                        a = (
                            first_sum + second_sum - third_sum
                        ) // 2
                        b = (
                            first_sum + third_sum - second_sum
                        ) // 2
                        c = (
                            second_sum + third_sum - first_sum
                        ) // 2
                        if -bound <= a < b < c <= bound:
                            left_right_overlap += 1

            first_sum = -(k + paired)
            second_sum = k + divisor
            if (
                -twice_bound <= first_sum <= twice_bound
                and second_sum <= twice_bound
            ):
                middle_count += middle_vertex_count(
                    bound, first_sum, second_sum
                )

    return (
        2 * left_count + middle_count
        - 2 * left_middle_overlap - left_right_overlap
    )


if __name__ == "__main__":
    assert parabola_triangle_count(1, 10) == 41
    assert parabola_triangle_count(10, 100) == 12492
    print(parabola_triangle_count(10 ** 6, 10 ** 9))
