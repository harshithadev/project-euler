"""
Project Euler Problem 364: Comfortable Distance
https://projecteuler.net/problem=364

Find T(1,000,000) modulo 100,000,007.

Answer: 44855254
"""


MODULUS = 100_000_007


def factorial_tables(limit: int) -> tuple[list[int], list[int]]:
    factorial = [1] * (limit + 1)
    for value in range(1, limit + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse = [1] * (limit + 1)
    inverse[limit] = pow(factorial[limit], -1, MODULUS)
    for value in range(limit, 0, -1):
        inverse[value - 1] = inverse[value] * value % MODULUS
    return factorial, inverse


def comfortable_orders(seats: int) -> int:
    factorial, inverse_factorial = factorial_tables(seats)
    powers_two = [1] * (seats // 3 + 2)
    for value in range(1, len(powers_two)):
        powers_two[value] = 2 * powers_two[value - 1] % MODULUS

    def choose(n: int, k: int) -> int:
        if k < 0 or k > n:
            return 0
        return (
            factorial[n]
            * inverse_factorial[k]
            * inverse_factorial[n - k]
        ) % MODULUS

    result = 0
    for first_position in (1, 2):
        for trailing_gap in (0, 1):
            span = seats - first_position - trailing_gap
            if span < 0:
                continue
            end_gaps = (
                (first_position == 2) + trailing_gap
            )
            for long_gaps in range(
                    span & 1, span // 3 + 1, 2):
                short_gaps = (
                    span - 3 * long_gaps
                ) // 2
                first_stage = 1 + long_gaps + short_gaps
                term = choose(first_stage - 1, long_gaps)
                term *= powers_two[long_gaps]
                term %= MODULUS
                term *= factorial[first_stage]
                term %= MODULUS
                term *= factorial[long_gaps + end_gaps]
                term %= MODULUS
                term *= factorial[first_stage - 1]
                result = (result + term) % MODULUS
    return result


if __name__ == "__main__":
    print(comfortable_orders(1_000_000))
