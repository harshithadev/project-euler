"""
Project Euler Problem 284: Steady Squares
https://projecteuler.net/problem=284

Sum digits of base-14 steady squares of lengths through 10,000.

Answer: 5a411d7b
"""


DIGITS = "0123456789abcd"
INVERSES = {1: 1, 3: 5, 5: 3, 9: 11, 11: 9, 13: 13}


def base14(value: int) -> str:
    result = []
    while value:
        value, digit = divmod(value, 14)
        result.append(DIGITS[digit])
    return "".join(reversed(result)) or "0"


def _lift(state):
    value, quotient, place, digit_sum, _ = state
    coefficient = (2 * value - 1) % 14
    digit = (-quotient * INVERSES[coefficient]) % 14
    return (
        value + digit * place,
        (quotient + (2 * value - 1) * digit + digit * digit * place) // 14,
        place * 14,
        digit_sum + digit,
        digit,
    )


def steady_square_digit_sum(maximum_digits: int) -> str:
    # Besides 0 and 1, the two 14-adic idempotents begin in digits 7 and 8.
    # Hensel lifting determines one new digit of each branch at every step.
    branches = [(root, (root * root - root) // 14, 14, root, root)
                for root in (7, 8)]
    total = 1  # The one-digit steady square 1; leading zeroes are forbidden.
    for length in range(1, maximum_digits + 1):
        for _, _, _, digit_sum, leading_digit in branches:
            if leading_digit:
                total += digit_sum
        if length < maximum_digits:
            branches = [_lift(branch) for branch in branches]
    return base14(total)


if __name__ == "__main__":
    print(steady_square_digit_sum(10_000))
