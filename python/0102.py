"""
Project Euler Problem 102: Triangle Containment
https://projecteuler.net/problem=102

Count how many of the one thousand supplied triangles contain the origin in
their interior.

Answer: 228
"""
from pathlib import Path

TRIANGLES_FILE = Path(__file__).resolve().parent.parent / "data" / "0102_triangles.txt"


def contains_origin(points: list[tuple[int, int]]) -> bool:
    """The origin is strictly inside exactly when the cross products of each
    directed edge's endpoint vectors all have the same nonzero sign."""
    crosses = [
        x1 * y2 - y1 * x2
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1])
    ]
    return all(value > 0 for value in crosses) or all(value < 0 for value in crosses)


def containing_triangle_count() -> int:
    total = 0
    for line in TRIANGLES_FILE.read_text().splitlines():
        coordinates = list(map(int, line.split(",")))
        points = list(zip(coordinates[::2], coordinates[1::2]))
        total += contains_origin(points)
    return total


if __name__ == "__main__":
    print(containing_triangle_count())
