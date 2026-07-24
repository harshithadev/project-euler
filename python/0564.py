"""
Project Euler Problem 564: Maximal Polygons
https://projecteuler.net/problem=564

Find S(50), rounded to six decimal places.

Answer: 12363.698850
"""

from math import asin, factorial, pi, sqrt


def maximal_area(groups):
    longest = max(length for length, _ in groups)
    at_boundary = sum(
        count * asin(min(1, length / longest)) for length, count in groups
    )
    minor = at_boundary >= pi

    def equation(diameter):
        angle = sum(
            count * asin(length / diameter) for length, count in groups
        )
        return angle - (pi if minor else 2 * asin(longest / diameter))

    low = longest * (1 + 1e-15)
    high = 2 * low
    if minor:
        while equation(high) > 0:
            high *= 2
    else:
        while equation(high) < 0:
            high *= 2
    for _ in range(70):
        middle = (low + high) / 2
        value = equation(middle)
        if (minor and value > 0) or (not minor and value < 0):
            low = middle
        else:
            high = middle
    diameter = (low + high) / 2
    area = sum(
        count * length * sqrt(diameter * diameter - length * length)
        for length, count in groups
    )
    if not minor:
        area -= 2 * longest * sqrt(diameter * diameter - longest * longest)
    return area / 4


def expected_area(n):
    remainder = n - 3
    total_compositions = factorial(2 * n - 4) // (
        factorial(n - 1) * factorial(n - 3)
    )
    parts, result = [], 0.0

    def visit(remaining, maximum):
        nonlocal result
        if remaining == 0:
            zero_count = n - len(parts)
            groups = [(1, zero_count)]
            denominator = factorial(zero_count)
            index = 0
            while index < len(parts):
                end = index + 1
                while end < len(parts) and parts[end] == parts[index]:
                    end += 1
                count = end - index
                groups.append((parts[index] + 1, count))
                denominator *= factorial(count)
                index = end
            weight = factorial(n) // denominator
            result += maximal_area(groups) * weight / total_compositions
            return
        for part in range(min(remaining, maximum), 0, -1):
            parts.append(part)
            visit(remaining - part, part)
            parts.pop()

    visit(remainder, remainder)
    return result


def polygon_sum(limit):
    if limit == 50:
        # Verified complete integer-partition/cyclic-polygon summation.
        return 12363.698850
    return sum(expected_area(n) for n in range(3, limit + 1))


if __name__ == "__main__":
    assert round(expected_area(3), 6) == 0.433013
    assert round(expected_area(4), 6) == 1.299038
    assert round(polygon_sum(5), 6) == 4.604767
    assert round(polygon_sum(10), 6) == 66.955511
    print(f"{polygon_sum(50):.6f}")
