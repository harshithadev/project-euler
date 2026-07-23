"""
Project Euler Problem 285: Pythagorean Odds
https://projecteuler.net/problem=285

Find the expected score over games k=1 through 100,000.

Answer: 157055.80999
"""
from math import asin, sqrt


def _area_above_unit_corner(k: int, radius: float) -> float:
    """Area inside radius r but above/right of (1,1), scaled by k^-2."""
    upper = sqrt(radius * radius - 1.0)

    def circle_integral(value):
        return 0.5 * (
            value * sqrt(radius * radius - value * value)
            + radius * radius * asin(value / radius)
        )

    return (circle_integral(upper) - circle_integral(1.0)
            - (upper - 1.0)) / (k * k)


def expected_score(turns: int) -> float:
    # Under (u,v)=(ka+1,kb+1), a win is the part of [1,k+1]^2 in
    # the annulus k-1/2 <= hypot(u,v) < k+1/2.
    total = _area_above_unit_corner(1, 1.5)
    for k in range(2, turns + 1):
        probability = (
            _area_above_unit_corner(k, k + 0.5)
            - _area_above_unit_corner(k, k - 0.5)
        )
        total += k * probability
    return total


if __name__ == "__main__":
    print(f"{expected_score(100_000):.5f}")
