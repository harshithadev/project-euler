"""
Project Euler Problem 436: Unfair Wager
https://projecteuler.net/problem=436

Find the probability that the second player wins.

Answer: 0.5276662759
"""

from decimal import Decimal, getcontext


def winning_probability() -> Decimal:
    """The renewal-density integrals simplify to (1 + 14e - 5e^2) / 4."""
    getcontext().prec = 50
    e = Decimal(1).exp()
    return (1 + 14 * e - 5 * e * e) / 4


def play(draws):
    total = 0.0
    iterator = iter(draws)
    while total <= 1:
        first = next(iterator)
        total += first
    while total <= 2:
        second = next(iterator)
        total += second
    return first, second


if __name__ == "__main__":
    assert play([0.62, 0.44, 0.1, 0.27, 0.91]) == (0.44, 0.91)
    print(winning_probability().quantize(Decimal("0.0000000000")))
