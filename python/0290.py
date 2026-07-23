"""
Project Euler Problem 290: Digital Signature
https://projecteuler.net/problem=290

Count n below 10^18 for which digit_sum(n) equals digit_sum(137n).

Answer: 20444710234716473
"""
from collections import defaultdict


def digit_sum(value: int) -> int:
    total = 0
    while value:
        value, digit = divmod(value, 10)
        total += digit
    return total


def matching_digit_sum_count(digits: int, multiplier: int = 137) -> int:
    # Read n from least to most significant.  The state records the carry in
    # multiplier*n and the accumulated output-digit minus input-digit sum.
    states = {(0, 0): 1}
    for _ in range(digits):
        following = defaultdict(int)
        for (carry, difference), count in states.items():
            for digit in range(10):
                product = multiplier * digit + carry
                following[(product // 10,
                           difference + product % 10 - digit)] += count
        states = following
    return sum(count for (carry, difference), count in states.items()
               if difference + digit_sum(carry) == 0)


if __name__ == "__main__":
    print(matching_digit_sum_count(18))
