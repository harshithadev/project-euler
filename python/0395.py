"""
Project Euler Problem 395: Pythagorean Tree
https://projecteuler.net/problem=395

Find the area of the smallest bounding rectangle, to ten decimal places.

Answer: 28.2453753155
"""

from heapq import heappop, heappush
from math import hypot, sqrt


Node = tuple[
    tuple[float, float],
    tuple[float, float],
    tuple[float, float],
    float,
]
TREE_RADIUS = 5 * sqrt(13 / 10)


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def subtract(left, right):
    return left[0] - right[0], left[1] - right[1]


def scale(vector, factor):
    return vector[0] * factor, vector[1] * factor


def corners(node: Node):
    origin, base, outward, _ = node
    return (
        origin,
        add(origin, base),
        add(add(origin, base), outward),
        add(origin, outward),
    )


def child(first, second, inside) -> Node:
    base = subtract(second, first)
    cross = (
        base[0] * (inside[1] - first[1])
        - base[1] * (inside[0] - first[0])
    )
    if cross > 0:
        first, second = second, first
        base = -base[0], -base[1]
    outward = -base[1], base[0]
    return first, base, outward, hypot(*base)


def children(node: Node) -> tuple[Node, Node]:
    origin, base, outward, _ = node
    left = add(origin, outward)
    right = add(add(origin, base), outward)
    apex = add(left, add(scale(base, 16 / 25),
                         scale(outward, 12 / 25)))
    return child(left, apex, right), child(right, apex, left)


def bounding_area(tolerance: float = 1e-12) -> float:
    root: Node = (
        (0.0, 0.0), (1.0, 0.0), (0.0, 1.0), 1.0
    )
    minimum_x = minimum_y = 0.0
    maximum_x = maximum_y = 1.0
    queue = []
    serial = 0
    for descendant in children(root):
        heappush(queue, (-descendant[3], serial, descendant))
        serial += 1

    while queue:
        _, _, node = heappop(queue)
        origin, base, outward, side = node
        center_x = origin[0] + (base[0] + outward[0]) / 2
        center_y = origin[1] + (base[1] + outward[1]) / 2
        radius = side * TREE_RADIUS
        if (
            center_x - radius >= minimum_x - tolerance
            and center_x + radius <= maximum_x + tolerance
            and center_y - radius >= minimum_y - tolerance
            and center_y + radius <= maximum_y + tolerance
        ):
            continue
        for x_coordinate, y_coordinate in corners(node):
            minimum_x = min(minimum_x, x_coordinate)
            maximum_x = max(maximum_x, x_coordinate)
            minimum_y = min(minimum_y, y_coordinate)
            maximum_y = max(maximum_y, y_coordinate)
        for descendant in children(node):
            heappush(queue, (-descendant[3], serial, descendant))
            serial += 1
    return (
        (maximum_x - minimum_x)
        * (maximum_y - minimum_y)
    )


if __name__ == "__main__":
    print(f"{bounding_area():.10f}")
