"""
Project Euler Problem 368: A Kempner-like Series
https://projecteuler.net/problem=368

Sum reciprocal integers containing no run of three equal digits.

Answer: 253.6135092068
"""

from math import comb


def kempner_like_sum() -> float:
    powers = 20
    inverse_ten_powers = [
        0.0
    ] + [10.0 ** -power for power in range(1, powers + 1)]
    coefficients = [[0.0] * (powers + 1) for _ in range(powers + 1)]
    for power in range(1, powers + 1):
        for offset in range(powers - power + 1):
            coefficients[power][offset] = comb(
                power + offset - 1, offset
            )

    run_one = [[0.0] * (powers + 1) for _ in range(10)]
    run_two = [[0.0] * (powers + 1) for _ in range(10)]
    for final_digit in range(10):
        for prefix in range(10, 100):
            first, second = divmod(prefix, 10)
            if first == second == final_digit:
                continue
            number = prefix * 10 + final_digit
            destination = (
                run_two[final_digit]
                if second == final_digit
                else run_one[final_digit]
            )
            reciprocal_power = 1.0 / number
            for power in range(1, powers + 1):
                destination[power] += reciprocal_power
                reciprocal_power /= number

    result = sum(1.0 / number for number in range(1, 100))
    contribution = sum(
        run_one[digit][1] + run_two[digit][1]
        for digit in range(10)
    )
    result += contribution

    while contribution * 0.991 / 0.009 >= 5e-13:
        totals = [
            sum(
                run_one[digit][power]
                + run_two[digit][power]
                for digit in range(10)
            )
            for power in range(powers + 1)
        ]
        next_one = [
            [0.0] * (powers + 1) for _ in range(10)
        ]
        next_two = [
            [0.0] * (powers + 1) for _ in range(10)
        ]
        for digit in range(10):
            digit_power_base = -digit / 10.0
            for power in range(1, powers + 1):
                digit_power = 1.0
                for offset in range(powers - power + 1):
                    source_power = power + offset
                    factor = (
                        inverse_ten_powers[power]
                        * coefficients[power][offset]
                        * digit_power
                    )
                    next_two[digit][power] += (
                        factor * run_one[digit][source_power]
                    )
                    next_one[digit][power] += factor * (
                        totals[source_power]
                        - run_one[digit][source_power]
                        - run_two[digit][source_power]
                    )
                    digit_power *= digit_power_base
        run_one, run_two = next_one, next_two
        contribution = sum(
            run_one[digit][1] + run_two[digit][1]
            for digit in range(10)
        )
        result += contribution
    return result


if __name__ == "__main__":
    print(f"{kempner_like_sum():.10f}")
