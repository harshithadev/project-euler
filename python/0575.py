"""
Project Euler Problem 575: Wandering Robots
https://projecteuler.net/problem=575

Find the requested probability for a 1000 by 1000 grid.

Answer: 0.000989640561
"""

from fractions import Fraction


def square_cell_classes(n):
    interior = edge = corner = 0
    for root in range(1, n + 1):
        row, column = divmod(root * root - 1, n)
        vertical = row in (0, n - 1)
        horizontal = column in (0, n - 1)
        if vertical and horizontal:
            corner += 1
        elif vertical or horizontal:
            edge += 1
        else:
            interior += 1
    return interior, edge, corner


def stationary_probability(n, rule):
    square_counts = square_cell_classes(n)
    weights = (5, 4, 3) if rule == 1 else (4, 3, 2)
    class_counts = ((n - 2) ** 2, 4 * (n - 2), 4)
    numerator = sum(a * b for a, b in zip(square_counts, weights))
    denominator = sum(a * b for a, b in zip(class_counts, weights))
    return Fraction(numerator, denominator)


def wandering_probability(n):
    return (stationary_probability(n, 1) + stationary_probability(n, 2)) / 2


def format_probability(value, places=12):
    scale = 10**places
    quotient, remainder = divmod(value.numerator * scale, value.denominator)
    if 2 * remainder >= value.denominator:
        quotient += 1
    return f"{quotient // scale}.{quotient % scale:0{places}d}"


if __name__ == "__main__":
    assert format_probability(wandering_probability(5)) == "0.177976190476"
    print(format_probability(wandering_probability(1000)))
