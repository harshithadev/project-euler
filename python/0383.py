"""
Project Euler Problem 383: Divisibility Comparison Between Factorials
https://projecteuler.net/problem=383

Find T_5(10^18).

Answer: 22173624649806
"""

from functools import lru_cache


def reverse_transitions():
    result: dict[
        tuple[int, int, int],
        list[tuple[int, int, int]]
    ] = {}
    for carry_in in (0, 1):
        for borrow_in in (0, 1):
            for digit in range(5):
                raw = 2 * digit + carry_in - borrow_in
                if raw < 0:
                    raw += 5
                    borrow_out = 1
                else:
                    borrow_out = 0
                output_digit = raw % 5
                carry_out = raw // 5
                result.setdefault(
                    (carry_out, borrow_out, digit), []
                ).append((
                    carry_in, borrow_in, output_digit
                ))
    return result


REVERSE = reverse_transitions()


def factorial_divisibility_count(limit: int) -> int:
    digits = []
    value = limit
    while value:
        digits.append(value % 5)
        value //= 5
    digits.reverse()

    @lru_cache(None)
    def count(position: int, tight: bool,
              carry_after: int, borrow_after: int,
              digit_sum_difference: int) -> int:
        if position == len(digits):
            return int(
                carry_after == 0
                and borrow_after == 1
                and digit_sum_difference >= 0
            )
        maximum = digits[position] if tight else 4
        total = 0
        for digit in range(maximum + 1):
            next_tight = tight and digit == maximum
            for carry_before, borrow_before, output in (
                REVERSE.get(
                    (carry_after, borrow_after, digit), ()
                )
            ):
                total += count(
                    position + 1, next_tight,
                    carry_before, borrow_before,
                    digit_sum_difference + output - 2 * digit,
                )
        return total

    return sum(
        count(0, True, final_carry, 0, final_carry)
        for final_carry in (0, 1)
    )


if __name__ == "__main__":
    print(factorial_divisibility_count(10 ** 18))
