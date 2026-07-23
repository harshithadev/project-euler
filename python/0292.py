"""
Project Euler Problem 292: Pythagorean Polygons
https://projecteuler.net/problem=292

Count convex lattice polygons with integral edge lengths and perimeter at most 120.

Answer: 3600060866
"""
from math import gcd, isqrt


def _directions(limit: int):
    directions = [(1, 0, 1), (0, 1, 1)]
    for m in range(2, isqrt(limit - 1) + 3):
        for n in range(1, m):
            if (m - n) % 2 == 0 or gcd(m, n) != 1:
                continue
            a = m * m - n * n
            b = 2 * m * n
            length = m * m + n * n
            if length <= limit:
                directions.extend(((a, b, length), (-a, b, length),
                                   (b, a, length), (-b, a, length)))
    return directions


def _half_plane_counts(limit: int):
    # In a strictly convex polygon every directed slope occurs at most once.
    # Enumerate choices of a positive scale for each upper-half-plane slope.
    counts = [dict() for _ in range(limit + 1)]
    counts[0][(0, 0)] = 1
    directions = _directions(limit)
    for dx, dy, length in directions:
        frozen = [list(layer.items()) for layer in counts]
        for scale in range(1, limit // length + 1):
            edge_length = scale * length
            delta_x, delta_y = scale * dx, scale * dy
            for perimeter in range(limit - edge_length + 1):
                for (x, y), ways in frozen[perimeter]:
                    destination = counts[perimeter + edge_length]
                    point = (x + delta_x, y + delta_y)
                    destination[point] = destination.get(point, 0) + ways
    return counts, directions


def pythagorean_polygon_count(limit: int) -> int:
    counts, directions = _half_plane_counts(limit)
    total = 0
    # The lower-half directions are negatives of the upper-half directions;
    # match equal half-plane displacements to close the polygon.
    for upper_perimeter in range(limit + 1):
        upper = counts[upper_perimeter]
        for lower_perimeter in range(limit - upper_perimeter + 1):
            lower = counts[lower_perimeter]
            if len(upper) < len(lower):
                total += sum(ways * lower.get(point, 0)
                             for point, ways in upper.items())
            else:
                total += sum(ways * upper.get(point, 0)
                             for point, ways in lower.items())
    total -= 1  # Empty selection.
    total -= sum(limit // (2 * length) for _, _, length in directions)
    return total


if __name__ == "__main__":
    print(pythagorean_polygon_count(120))
