"""
Project Euler Problem 20: Factorial Digit Sum
https://projecteuler.net/problem=20

Find the sum of the digits in the number 100!.

Answer: 648
"""
from math import factorial


def factorial_digit_sum(n: int) -> int:
    return sum(map(int, str(factorial(n))))


if __name__ == "__main__":
    print(factorial_digit_sum(100))
