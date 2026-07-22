"""
Project Euler Problem 100: Arranged Probability
https://projecteuler.net/problem=100

Find the number of blue discs in the first arrangement with more than 10^12
total discs and a probability of exactly one half of drawing two blue discs.

Answer: 756872327473
"""


def first_blue_disc_count(minimum_total: int) -> int:
    """Generate integer solutions of 2*b*(b-1) = n*(n-1) with the Pell-derived
    recurrence, jumping directly between valid arrangements."""
    blue, total = 15, 21
    while total <= minimum_total:
        blue, total = 3 * blue + 2 * total - 2, 4 * blue + 3 * total - 3
    return blue


if __name__ == "__main__":
    print(first_blue_disc_count(10 ** 12))
