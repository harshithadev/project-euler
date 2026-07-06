"""
Project Euler Problem 56: Powerful Digit Sum
https://projecteuler.net/problem=56

For natural numbers a, b < 100, find the maximum digit sum of a^b.

Answer: 972
"""


def max_digit_sum(limit: int) -> int:
    return max(
        sum(map(int, str(a ** b)))
        for a in range(1, limit)
        for b in range(1, limit)
    )


if __name__ == "__main__":
    print(max_digit_sum(100))
