"""
Project Euler Problem 148: Exploring Pascal's Triangle
https://projecteuler.net/problem=148

Count entries not divisible by seven in the first one billion rows of
Pascal's triangle.

Answer: 2129970655314432
"""


def nondivisible_pascal_entries(rows: int, prime: int = 7) -> int:
    """Lucas's theorem gives product(digit+1) entries per row from its base-p
    digits.  A prefix digit DP sums those products without visiting each row."""
    digits = []
    value = rows
    while value:
        value, digit = divmod(value, prime)
        digits.append(digit)
    digits.reverse()

    digit_sum = prime * (prime + 1) // 2
    total = 0
    prefix_product = 1
    for position, digit in enumerate(digits):
        remaining = len(digits) - position - 1
        total += prefix_product * digit * (digit + 1) // 2 * digit_sum ** remaining
        prefix_product *= digit + 1
    return total


if __name__ == "__main__":
    print(nondivisible_pascal_entries(10 ** 9))
