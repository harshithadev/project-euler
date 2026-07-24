"""
Project Euler Problem 405: A Rectangular Tiling
https://projecteuler.net/problem=405

Find f(10^k), where k=10^18, modulo 17^7.

Answer: 237696125
"""


MODULUS = 17 ** 7
TOTIENT = MODULUS - MODULUS // 17
INVERSE_FIFTEEN = pow(15, -1, MODULUS)


def meeting_points_from_parts(
    exponent_mod_totient: int, parity: int
) -> int:
    numerator = (
        6 * pow(4, exponent_mod_totient, MODULUS)
        - 20 * pow(2, exponent_mod_totient, MODULUS)
        + 15 - (1 if parity == 0 else -1)
    ) % MODULUS
    return numerator * INVERSE_FIFTEEN % MODULUS


def meeting_points(iterations: int) -> int:
    return meeting_points_from_parts(
        iterations % TOTIENT, iterations % 2
    )


def power_ten_meeting_points(exponent: int) -> int:
    return meeting_points_from_parts(
        pow(10, exponent, TOTIENT),
        pow(10, exponent, 2),
    )


if __name__ == "__main__":
    assert meeting_points(1) == 0
    assert meeting_points(4) == 82
    assert meeting_points(10 ** 9) == 126897180
    print(power_ten_meeting_points(10 ** 18))
