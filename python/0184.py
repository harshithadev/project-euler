"""
Project Euler Problem 184: Triangles Containing the Origin
https://projecteuler.net/problem=184

Count lattice-point triangles strictly containing the origin in I_105.

Answer: 1725323624056
"""
from collections import Counter
from math import atan2, comb, gcd


def triangles_containing_origin(radius: int) -> int:
    """Subtract triples in an open semicircle and triples on antipodal rays."""
    ray_counts = Counter()
    for x in range(-radius + 1, radius):
        for y in range(-radius + 1, radius):
            if (x or y) and x * x + y * y < radius * radius:
                common = gcd(abs(x), abs(y))
                ray_counts[x // common, y // common] += 1

    directions = sorted(ray_counts, key=lambda point: atan2(point[1], point[0]))
    direction_count = len(directions)
    weights = [ray_counts[direction] for direction in directions]
    point_count = sum(weights)
    half = direction_count // 2
    for index, (x, y) in enumerate(directions):
        assert directions[(index + half) % direction_count] == (-x, -y)

    doubled = weights * 2
    prefix = [0]
    for weight in doubled:
        prefix.append(prefix[-1] + weight)

    open_semicircle = 0
    for index, weight in enumerate(weights):
        interior = prefix[index + half] - prefix[index + 1]
        open_semicircle += (
            weight * comb(interior, 2)
            + comb(weight, 2) * interior
            + comb(weight, 3)
        )

    antipodal = 0
    for index in range(half):
        first = weights[index]
        opposite = weights[index + half]
        antipodal += (
            first * opposite * (point_count - first - opposite)
            + comb(first, 2) * opposite
            + first * comb(opposite, 2)
        )
    return comb(point_count, 3) - open_semicircle - antipodal


if __name__ == "__main__":
    print(triangles_containing_origin(105))
