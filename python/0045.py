"""
Project Euler Problem 45: Triangular, Pentagonal, and Hexagonal
https://projecteuler.net/problem=45

Find the next number after 40755 that is triangular, pentagonal, and
hexagonal.

Answer: 1533776805
"""


def next_tri_pent_hex(after: int) -> int:
    """Every hexagonal number is triangular, so only generate hexagonals and
    test pentagonality via the inverse formula."""

    def is_pentagonal(x: int) -> bool:
        d = 1 + 24 * x
        r = int(d ** 0.5)
        while r * r < d:
            r += 1
        return r * r == d and (1 + r) % 6 == 0

    n = 1
    while True:
        h = n * (2 * n - 1)
        if h > after and is_pentagonal(h):
            return h
        n += 1


if __name__ == "__main__":
    print(next_tri_pent_hex(40755))
