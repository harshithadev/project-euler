"""
Project Euler Problem 16: Power Digit Sum
https://projecteuler.net/problem=16

What is the sum of the digits of the number 2^1000?

Answer: 1366
"""


def power_digit_sum(base: int, exponent: int) -> int:
    return sum(map(int, str(base ** exponent)))


if __name__ == "__main__":
    print(power_digit_sum(2, 1000))
