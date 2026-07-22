"""
Project Euler Problem 93: Arithmetic Expressions
https://projecteuler.net/problem=93

Find the four distinct digits that can form the longest consecutive run of
positive integers using each digit once with +, -, *, /, and parentheses.

Answer: 1258
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations


@lru_cache(maxsize=None)
def expression_values(values: tuple[Fraction, ...]) -> frozenset[Fraction]:
    """Combine every pair recursively; this covers every operation ordering
    and parenthesization while exact Fractions avoid rounding errors."""
    if len(values) == 1:
        return frozenset(values)

    results = set()
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            left, right = values[i], values[j]
            rest = [value for k, value in enumerate(values) if k not in (i, j)]
            combined = {left + right, left * right, left - right, right - left}
            if right:
                combined.add(left / right)
            if left:
                combined.add(right / left)
            for value in combined:
                results.update(expression_values(tuple(sorted(rest + [value]))))
    return frozenset(results)


def longest_expression_digits() -> str:
    best_digits = ()
    best_length = 0
    for digits in combinations(range(10), 4):
        values = expression_values(tuple(Fraction(digit) for digit in digits))
        positive_integers = {
            int(value) for value in values if value.denominator == 1 and value > 0
        }
        target = 1
        while target in positive_integers:
            target += 1
        if target - 1 > best_length:
            best_digits, best_length = digits, target - 1
    return "".join(map(str, best_digits))


if __name__ == "__main__":
    print(longest_expression_digits())
