"""
Project Euler Problem 119: Digit Power Sum
https://projecteuler.net/problem=119

Find the thirtieth number with at least two digits that equals a positive
integer power of its digit sum.

Answer: 248155780267521
"""


def digit_power_term(index: int) -> int:
    """Increase a decimal magnitude bound.  Below 10^d every possible base is
    at most 9d, so once enough values are found the requested prefix is exact."""
    max_digits = 2
    while True:
        limit = 10 ** max_digits
        values = set()
        for base in range(2, 9 * max_digits + 1):
            value = base * base
            while value < limit:
                if value >= 10 and sum(map(int, str(value))) == base:
                    values.add(value)
                value *= base
        ordered = sorted(values)
        if len(ordered) >= index:
            return ordered[index - 1]
        max_digits *= 2


if __name__ == "__main__":
    print(digit_power_term(30))
