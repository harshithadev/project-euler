"""
Project Euler Problem 85: Counting Rectangles
https://projecteuler.net/problem=85

Find the area of the grid whose rectangle count is nearest to two million.

Answer: 2772
"""


def nearest_rectangle_grid_area(target: int) -> int:
    """An m x n grid contains T(m) * T(n) rectangles where T is triangular.
    Scan m up to where T(m)^2 passes the target."""
    best_area, best_diff = 0, float("inf")
    m = 1
    while m * (m + 1) // 2 * (m * (m + 1) // 2) < target * 2:
        tm = m * (m + 1) // 2
        n = 1
        while True:
            count = tm * n * (n + 1) // 2
            diff = abs(count - target)
            if diff < best_diff:
                best_diff, best_area = diff, m * n
            if count > target:
                break
            n += 1
        m += 1
    return best_area


if __name__ == "__main__":
    print(nearest_rectangle_grid_area(2_000_000))
