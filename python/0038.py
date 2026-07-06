"""
Project Euler Problem 38: Pandigital Multiples
https://projecteuler.net/problem=38

Find the largest 1-9 pandigital number formed by concatenating a number
with its multiples 1..n for some n > 1.

Answer: 932718654
"""


def largest_pandigital_multiple() -> int:
    """n >= 2 forces the seed below 10000 (concatenating two 5-digit
    products is already 10 digits), so brute force is tiny."""
    best = 0
    for seed in range(1, 10_000):
        concat = ""
        multiplier = 1
        while len(concat) < 9:
            concat += str(seed * multiplier)
            multiplier += 1
        if multiplier > 2 and len(concat) == 9 and set(concat) == set("123456789"):
            best = max(best, int(concat))
    return best


if __name__ == "__main__":
    print(largest_pandigital_multiple())
