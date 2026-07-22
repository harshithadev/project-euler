"""
Project Euler Problem 155: Counting Capacitor Circuits
https://projecteuler.net/problem=155

Count distinct capacitances obtainable with at most 18 identical capacitors.

Answer: 3857447
"""
from math import gcd


SHIFT = 16
MASK = (1 << SHIFT) - 1


def pack_fraction(numerator: int, denominator: int) -> int:
    """Reduce a positive fraction and pack it into one small integer."""
    common = gcd(numerator, denominator)
    numerator //= common
    denominator //= common
    if numerator > MASK or denominator > MASK:
        raise OverflowError("increase SHIFT for this capacitor count")
    return numerator << SHIFT | denominator


def distinct_capacitances(capacitors: int) -> int:
    """Build every series and parallel composition by its capacitor count."""
    exact = [set() for _ in range(capacitors + 1)]
    exact[1].add(pack_fraction(1, 1))
    all_values = set(exact[1])

    for size in range(2, capacitors + 1):
        current = exact[size]
        for left_size in range(1, size // 2 + 1):
            right_size = size - left_size
            for left in exact[left_size]:
                a, b = left >> SHIFT, left & MASK
                for right in exact[right_size]:
                    c, d = right >> SHIFT, right & MASK
                    middle = a * d + b * c
                    current.add(pack_fraction(middle, b * d))  # parallel
                    current.add(pack_fraction(a * c, middle))  # series
        all_values.update(current)
    return len(all_values)


if __name__ == "__main__":
    print(distinct_capacitances(18))
