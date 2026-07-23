"""
Project Euler Problem 271: Modular Cubes, Part 1
https://projecteuler.net/problem=271

Sum the nontrivial cube roots of one modulo 13082761331670030.

Answer: 4617456485273129588
"""
from sympy import factorint


def combine_congruences(
    first_value: int, first_modulus: int, second_value: int, second_modulus: int
) -> int:
    adjustment = (
        (second_value - first_value)
        * pow(first_modulus, -1, second_modulus)
    ) % second_modulus
    return first_value + first_modulus * adjustment


def modular_cube_root_sum(modulus: int) -> int:
    current_modulus = 1
    solutions = {0}
    for prime, exponent in factorint(modulus).items():
        prime_power = int(prime ** exponent)
        local = [value for value in range(prime_power) if pow(value, 3, prime_power) == 1]
        solutions = {
            combine_congruences(a, current_modulus, b, prime_power)
            for a in solutions
            for b in local
        }
        current_modulus *= prime_power
    return sum(solutions) - 1


if __name__ == "__main__":
    print(modular_cube_root_sum(13_082_761_331_670_030))
