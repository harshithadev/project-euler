"""
Project Euler Problem 63: Powerful Digit Counts
https://projecteuler.net/problem=63

How many n-digit positive integers are also an nth power?

Answer: 49
"""


def powerful_digit_count() -> int:
    """b^n has n digits iff 10^(n-1) <= b^n < 10^n, forcing b <= 9 and
    n bounded (9^n eventually loses a digit to 10^(n-1))."""
    count = 0
    for base in range(1, 10):
        n = 1
        while len(str(base ** n)) == n:
            count += 1
            n += 1
    return count


if __name__ == "__main__":
    print(powerful_digit_count())
