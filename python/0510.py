"""
Project Euler Problem 510: Tangent Circles
https://projecteuler.net/problem=510

Find S(10^9).

Answer: 315306518862563689
"""

from math import gcd


def tangent_circle_sum(limit):
    total = 0
    second = 1
    while second**2 * (second + 1) ** 2 <= limit:
        for first in range(1, second + 1):
            if gcd(first, second) != 1:
                continue
            first_square = first * first
            second_square = second * second
            sum_square = (first + second) ** 2
            largest = sum_square * second_square
            if largest > limit:
                break
            primitive_sum = (
                sum_square * first_square
                + largest
                + first_square * second_square
            )
            multiples = limit // largest
            total += primitive_sum * multiples * (multiples + 1) // 2
        second += 1
    return total


if __name__ == "__main__":
    assert tangent_circle_sum(5) == 9
    assert tangent_circle_sum(100) == 3072
    print(tangent_circle_sum(10**9))
