"""
Project Euler Problem 101: Optimum Polynomial
https://projecteuler.net/problem=101

For u(n) = 1-n+n^2-...+n^10, find the sum of the first incorrect
terms produced by optimum polynomials fitted to its successive prefixes.

Answer: 37076114526
"""
from fractions import Fraction


def sequence_term(n: int) -> int:
    return sum((-1) ** power * n ** power for power in range(11))


def fit_sum() -> int:
    """Evaluate each degree-(k-1) interpolant at k+1 with exact Lagrange
    interpolation; this point is its first possible incorrect term."""
    total = Fraction(0)
    for terms in range(1, 11):
        x = terms + 1
        prediction = Fraction(0)
        for i in range(1, terms + 1):
            basis = Fraction(1)
            for j in range(1, terms + 1):
                if i != j:
                    basis *= Fraction(x - j, i - j)
            prediction += sequence_term(i) * basis
        total += prediction
    assert total.denominator == 1
    return int(total)


if __name__ == "__main__":
    print(fit_sum())
