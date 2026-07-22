"""
Project Euler Problem 151: A Preference for A5
https://projecteuler.net/problem=151

Find the expected number of nonterminal batches that begin with exactly one
sheet in the envelope, rounded to six decimal places.

Answer: 0.464399
"""
from fractions import Fraction
from functools import lru_cache


def expected_single_sheet_events() -> Fraction:
    """Memoize the expectation for each (A2,A3,A4,A5) inventory state and
    weight transitions by the probability of drawing each available size."""
    @lru_cache(maxsize=None)
    def expected(state: tuple[int, ...]) -> Fraction:
        sheets = sum(state)
        if sheets == 0:
            return Fraction(0)
        event = sheets == 1 and state != (0, 0, 0, 1)
        result = Fraction(int(event))
        for size, count in enumerate(state):
            if not count:
                continue
            updated = list(state)
            updated[size] -= 1
            for smaller in range(size + 1, 4):
                updated[smaller] += 1
            result += Fraction(count, sheets) * expected(tuple(updated))
        return result

    # After cutting the initial A1 and consuming the first A5, one sheet of
    # each intermediate size remains for batches 2 through 16.
    return expected((1, 1, 1, 1))


if __name__ == "__main__":
    print(f"{float(expected_single_sheet_events()):.6f}")
