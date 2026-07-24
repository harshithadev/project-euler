"""
Project Euler Problem 303: Multiples with Small Digits
https://projecteuler.net/problem=303

Sum f(n)/n for 1<=n<=10000, where f(n) uses only digits 0, 1 and 2.

Answer: 1111981904675169
"""
from collections import deque


def smallest_digit_multiple(divisor: int) -> int:
    parents = [-2] * divisor
    digits = [-1] * divisor
    pending = deque()
    for digit in (1, 2):
        remainder = digit % divisor
        if parents[remainder] == -2:
            parents[remainder] = -1
            digits[remainder] = digit
            pending.append(remainder)
    while parents[0] == -2:
        remainder = pending.popleft()
        for digit in (0, 1, 2):
            following = (10 * remainder + digit) % divisor
            if parents[following] == -2:
                parents[following] = remainder
                digits[following] = digit
                pending.append(following)

    result_digits = []
    remainder = 0
    while remainder != -1:
        result_digits.append(str(digits[remainder]))
        remainder = parents[remainder]
    return int("".join(reversed(result_digits)))


def small_digit_quotient_sum(limit: int) -> int:
    return sum(smallest_digit_multiple(divisor) // divisor
               for divisor in range(1, limit + 1))


if __name__ == "__main__":
    print(small_digit_quotient_sum(10_000))
