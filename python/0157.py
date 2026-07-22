"""
Project Euler Problem 157: Solving the Diophantine Equation
https://projecteuler.net/problem=157

Count positive solutions of 1/a + 1/b = p/10^n for 1 <= n <= 9.

Answer: 53490
"""
from math import gcd, isqrt


def divisor_count(number: int) -> int:
    """Return the number of positive divisors of `number`."""
    total = 1
    factor = 2
    while factor <= isqrt(number):
        if number % factor:
            factor += 1
            continue
        exponent = 0
        while number % factor == 0:
            number //= factor
            exponent += 1
        total *= exponent + 1
        factor += 1
    return total * (2 if number > 1 else 1)


def solution_count(power: int) -> int:
    """Count a <= b solutions for one denominator 10**power.

    Write a=g*x and b=g*y with coprime x,y.  Then x*y must divide
    10**power, and every divisor g of 10**power*(x+y)/(x*y) gives one p.
    """
    denominator = 10 ** power
    divisors = [2 ** two * 5 ** five for two in range(power + 1)
                for five in range(power + 1)]
    total = 0
    for x in divisors:
        for y in divisors:
            if x > y or gcd(x, y) != 1 or denominator % (x * y):
                continue
            total += divisor_count(denominator // (x * y) * (x + y))
    return total


if __name__ == "__main__":
    print(sum(solution_count(power) for power in range(1, 10)))
