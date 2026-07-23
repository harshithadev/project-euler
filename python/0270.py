"""
Project Euler Problem 270: Cutting Squares
https://projecteuler.net/problem=270

Count maximal noncrossing legal cuts of a 30x30 square, modulo 10^8.

Answer: 82282080
"""


def boundary_side_masks(size: int) -> list[int]:
    masks = []
    for x in range(size + 1):
        masks.append(1 | (8 if x == 0 else 0) | (2 if x == size else 0))
    for y in range(1, size + 1):
        masks.append(2 | (4 if y == size else 0))
    for x in range(size - 1, -1, -1):
        masks.append(4 | (8 if x == 0 else 0))
    for y in range(size - 1, 0, -1):
        masks.append(8)
    return masks


def cutting_square_count(size: int, modulus: int = 100_000_000) -> int:
    side_masks = boundary_side_masks(size)
    point_count = len(side_masks)
    mask_types = {1: 0, 2: 1, 4: 2, 8: 3, 3: 4, 6: 5, 12: 6, 9: 7}
    types = [mask_types[mask] for mask in side_masks]
    masks_by_type = [0] * 8
    for mask, kind in mask_types.items():
        masks_by_type[kind] = mask
    compatible = [
        sum(
            1 << other
            for other in range(8)
            if masks_by_type[kind] & masks_by_type[other]
        )
        for kind in range(8)
    ]

    legal = [[False] * point_count for _ in range(point_count)]
    for first in range(point_count):
        for second in range(first + 2, point_count):
            legal[first][second] = not (
                side_masks[first] & side_masks[second]
            )

    # dp[i][j] counts maximal dissections of the boundary subpolygon i..j.
    dp = [[0] * point_count for _ in range(point_count)]
    for index in range(point_count - 1):
        dp[index][index + 1] = 1

    for length in range(2, point_count):
        for first in range(point_count - length):
            last = first + length
            memo: dict[tuple[int, int], int] = {}

            def face_paths(current: int, constraints: int) -> int:
                key = current, constraints
                if key in memo:
                    return memo[key]
                total = 0
                for following in range(current + 1, last + 1):
                    if current == first and following == last:
                        continue
                    if not constraints & (1 << types[following]):
                        continue
                    if following != current + 1 and not legal[current][following]:
                        continue
                    if (
                        current != first
                        and following != last
                        and not side_masks[following] & side_masks[first]
                    ):
                        continue
                    if (
                        following != last
                        and current != first
                        and not side_masks[current] & side_masks[last]
                    ):
                        continue
                    weight = dp[current][following]
                    if following == last:
                        total += weight
                    elif weight:
                        next_constraints = (
                            constraints
                            if current == first
                            else constraints & compatible[types[current]]
                        )
                        total += weight * face_paths(following, next_constraints)
                memo[key] = total % modulus
                return memo[key]

            dp[first][last] = face_paths(first, 255)
    return dp[0][-1]


if __name__ == "__main__":
    print(cutting_square_count(30))
