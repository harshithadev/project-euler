"""
Project Euler Problem 396: Weak Goodstein Sequence
https://projecteuler.net/problem=396

Find the last nine digits of sum(G(n)) for 1 <= n < 16.

Answer: 173214653
"""


MODULUS = 10 ** 9
POWER_TWO = 2 ** 9
POWER_FIVE = 5 ** 9


def factor_two_five(number: int) -> tuple[int, int]:
    two_exponent = five_exponent = 0
    while number % 2 == 0:
        number //= 2
        two_exponent += 1
    while number % 5 == 0:
        number //= 5
        five_exponent += 1
    assert number == 1
    return two_exponent, five_exponent


def totient(number: int) -> int:
    if number == 1:
        return 1
    two_exponent, five_exponent = factor_two_five(number)
    two_part = (
        1 if two_exponent <= 1 else 2 ** (two_exponent - 1)
    )
    five_part = (
        1 if five_exponent == 0
        else 4 * 5 ** (five_exponent - 1)
    )
    return two_part * five_part


def modulus_chain() -> list[int]:
    result = [POWER_FIVE]
    while result[-1] != 1:
        result.append(totient(result[-1]))
    return result


CHAIN = modulus_chain()


def hardy_omega_squared(number: int) -> int:
    return (number + 1) * 2 ** (number + 1) - 1


def small_final_base(number: int) -> int:
    result = 2 + (number & 1)
    if number & 2:
        result = 2 * result + 1
    if number & 4:
        result = hardy_omega_squared(result)
    return result


def power_two_at_level(
    modulus: int, next_residue: int, exact: int | None
) -> int:
    two_exponent, five_exponent = factor_two_five(modulus)
    two_modulus = 2 ** two_exponent
    five_modulus = 5 ** five_exponent
    if two_exponent:
        residue_two = (
            2 ** (exact + 1)
            if exact is not None and exact + 1 < two_exponent
            else 0
        )
    else:
        residue_two = 0
    if five_exponent:
        phi_five = 4 * 5 ** (five_exponent - 1)
        residue_five = pow(
            2, (next_residue + 1) % phi_five, five_modulus
        )
    else:
        residue_five = 0
    if not two_exponent:
        return residue_five
    if not five_exponent:
        return residue_two
    multiplier = (
        (residue_two - residue_five)
        * pow(five_modulus, -1, two_modulus)
    ) % two_modulus
    return (residue_five + five_modulus * multiplier) % modulus


def iterate_mod_five(start: int, iterations: int) -> int:
    residues = [start % modulus for modulus in CHAIN]
    exact: int | None = start if start <= 20 else None
    for _ in range(iterations):
        following = [0] * len(CHAIN)
        for index, modulus in enumerate(CHAIN[:-1]):
            power = power_two_at_level(
                modulus, residues[index + 1], exact
            )
            following[index] = (
                (residues[index] + 1) * power - 1
            ) % modulus
        exact_next = (
            hardy_omega_squared(exact)
            if exact is not None else None
        )
        exact = (
            exact_next
            if exact_next is not None and exact_next <= 20
            else None
        )
        residues = following
    return residues[0]


def iterate_mod_two(start: int, iterations: int) -> int:
    residue = start % POWER_TWO
    exact: int | None = start if start <= 20 else None
    for _ in range(iterations):
        power = (
            2 ** (exact + 1)
            if exact is not None and exact + 1 < 9
            else 0
        )
        residue = ((residue + 1) * power - 1) % POWER_TWO
        exact_next = (
            hardy_omega_squared(exact)
            if exact is not None else None
        )
        exact = (
            exact_next
            if exact_next is not None and exact_next <= 20
            else None
        )
    return residue


def combine_residues(residue_two: int,
                     residue_five: int) -> int:
    multiplier = (
        (residue_five - residue_two)
        * pow(POWER_TWO, -1, POWER_FIVE)
    ) % POWER_FIVE
    return (residue_two + POWER_TWO * multiplier) % MODULUS


def final_base_mod(number: int, small_bases: list[int]) -> int:
    if number < 8:
        return small_bases[number]
    start = small_bases[number - 8]
    iterations = start + 1
    return combine_residues(
        iterate_mod_two(start, iterations),
        iterate_mod_five(start, iterations),
    )


def goodstein_length_sum() -> int:
    small_bases = [small_final_base(n) for n in range(8)]
    assert small_bases[2] - 2 == 3
    assert small_bases[4] - 2 == 21
    assert small_bases[6] - 2 == 381
    assert sum(base - 2 for base in small_bases[1:]) == 2517
    return sum(
        final_base_mod(n, small_bases) - 2
        for n in range(1, 16)
    ) % MODULUS


if __name__ == "__main__":
    print(f"{goodstein_length_sum():09d}")
