"""
Project Euler Problem 252: Convex Holes
https://projecteuler.net/problem=252

Find the maximum area of an empty convex polygon whose vertices are among the
first 500 points from the given pseudo-random sequence.

Answer: 104924.0
"""
from collections import defaultdict
from math import atan2, gcd


Point = tuple[int, int]


def pseudo_random_points(count: int) -> list[Point]:
    state = 290797
    coordinates = []
    for _ in range(2 * count):
        state = state * state % 50_515_093
        coordinates.append(state % 2000 - 1000)
    return list(zip(coordinates[::2], coordinates[1::2]))


def left_half_plane_masks(points: list[Point]) -> list[list[int]]:
    """Bit mask of points strictly left of every directed point pair."""
    count = len(points)
    masks = [[0] * count for _ in range(count)]

    for anchor, (anchor_x, anchor_y) in enumerate(points):
        order = [index for index in range(count) if index != anchor]
        order.sort(
            key=lambda index: (
                atan2(points[index][1] - anchor_y, points[index][0] - anchor_x),
                (points[index][0] - anchor_x) ** 2
                + (points[index][1] - anchor_y) ** 2,
            )
        )
        doubled_order = order + order
        end = 1
        window = 0

        for position, target in enumerate(order):
            if end < position + 1:
                end = position + 1
                window = 0
            vector_x = points[target][0] - anchor_x
            vector_y = points[target][1] - anchor_y

            while end < position + len(order):
                candidate = doubled_order[end]
                candidate_x = points[candidate][0] - anchor_x
                candidate_y = points[candidate][1] - anchor_y
                cross = vector_x * candidate_y - vector_y * candidate_x
                if cross > 0:
                    window |= 1 << candidate
                    end += 1
                elif cross == 0 and vector_x * candidate_x + vector_y * candidate_y > 0:
                    # Same ray: skip it without treating it as strictly left.
                    end += 1
                else:
                    break

            masks[anchor][target] = window
            window &= ~(1 << doubled_order[position + 1])
    return masks


def clear_segments(points: list[Point]) -> list[list[bool]]:
    """Whether an open segment contains no other supplied point."""
    count = len(points)
    clear = [[True] * count for _ in range(count)]
    for anchor, (anchor_x, anchor_y) in enumerate(points):
        clear[anchor][anchor] = False
        rays: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
        for target, (target_x, target_y) in enumerate(points):
            if target == anchor:
                continue
            dx, dy = target_x - anchor_x, target_y - anchor_y
            common = gcd(dx, dy)
            direction = (dx // common, dy // common)
            rays[direction].append((dx * dx + dy * dy, target))
        for ray in rays.values():
            ray.sort()
            for _, target in ray[1:]:
                clear[anchor][target] = False
    return clear


def maximum_convex_hole_area_twice(points: list[Point]) -> int:
    count = len(points)
    left_masks = left_half_plane_masks(points)
    segment_is_clear = clear_segments(points)
    best_area = 0

    # Every polygon is considered from its unique lexicographically lowest
    # vertex.  Empty fan triangles form a DAG in polar-angle order.
    for anchor, (anchor_x, anchor_y) in enumerate(points):
        candidates = [
            index
            for index, (x, y) in enumerate(points)
            if index != anchor and (y > anchor_y or (y == anchor_y and x > anchor_x))
        ]
        if len(candidates) < 2:
            continue
        candidates.sort(
            key=lambda index: (
                atan2(points[index][1] - anchor_y, points[index][0] - anchor_x),
                (points[index][0] - anchor_x) ** 2
                + (points[index][1] - anchor_y) ** 2,
            )
        )
        candidate_count = len(candidates)
        successors: list[list[tuple[int, int]]] = [
            [] for _ in range(candidate_count)
        ]

        for first_position in range(candidate_count - 1):
            first = candidates[first_position]
            first_dx = points[first][0] - anchor_x
            first_dy = points[first][1] - anchor_y
            for second_position in range(first_position + 1, candidate_count):
                second = candidates[second_position]
                area = (
                    first_dx * (points[second][1] - anchor_y)
                    - first_dy * (points[second][0] - anchor_x)
                )
                if area <= 0:
                    continue
                interior = (
                    left_masks[anchor][first]
                    & left_masks[first][second]
                    & left_masks[second][anchor]
                )
                if not interior:
                    successors[first_position].append((second_position, area))

        # chains[end][previous] is the largest doubled fan area for a convex
        # chain ending previous -> end.
        chains: list[dict[int, int]] = [dict() for _ in range(candidate_count)]
        for first_position in range(candidate_count - 1):
            for second_position, area in successors[first_position]:
                chains[second_position][first_position] = area

        for current_position, current in enumerate(candidates):
            current_x, current_y = points[current]
            for previous_position, area in chains[current_position].items():
                previous = candidates[previous_position]
                closing_turn = (
                    (current_x - points[previous][0]) * (anchor_y - current_y)
                    - (current_y - points[previous][1]) * (anchor_x - current_x)
                )
                if closing_turn > 0:
                    best_area = max(best_area, area)

            # A point on an internal fan diagonal would be inside the polygon.
            if not segment_is_clear[anchor][current]:
                continue
            for previous_position, area in chains[current_position].items():
                previous = candidates[previous_position]
                previous_x, previous_y = points[previous]
                for next_position, triangle_area in successors[current_position]:
                    next_point = candidates[next_position]
                    turn = (
                        (current_x - previous_x)
                        * (points[next_point][1] - current_y)
                        - (current_y - previous_y)
                        * (points[next_point][0] - current_x)
                    )
                    if turn <= 0:
                        continue
                    new_area = area + triangle_area
                    old_area = chains[next_position].get(current_position, -1)
                    if new_area > old_area:
                        chains[next_position][current_position] = new_area
    return best_area


def maximum_convex_hole_area(points: list[Point]) -> float:
    return maximum_convex_hole_area_twice(points) / 2


if __name__ == "__main__":
    answer = maximum_convex_hole_area(pseudo_random_points(500))
    print(f"{answer:.1f}")
