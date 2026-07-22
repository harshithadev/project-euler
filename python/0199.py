"""
Project Euler Problem 199: Iterative Circle Packing
https://projecteuler.net/problem=199

Find the uncovered fraction after ten iterations, to eight decimal places.

Answer: 0.00396087
"""
from math import sqrt


def gap_area(curvature_a: float, curvature_b: float, curvature_c: float, depth: int) -> float:
    """Return the area ratios of all circles added inside one gap."""
    if depth == 0:
        return 0.0

    new_curvature = (
        curvature_a
        + curvature_b
        + curvature_c
        + 2
        * sqrt(
            curvature_a * curvature_b
            + curvature_a * curvature_c
            + curvature_b * curvature_c
        )
    )
    return (
        1 / (new_curvature * new_curvature)
        + gap_area(curvature_a, curvature_b, new_curvature, depth - 1)
        + gap_area(curvature_a, curvature_c, new_curvature, depth - 1)
        + gap_area(curvature_b, curvature_c, new_curvature, depth - 1)
    )


def uncovered_fraction(iterations: int) -> float:
    outer_curvature = -1.0
    inner_curvature = 1 + 2 / sqrt(3)
    covered = 3 / (inner_curvature * inner_curvature)
    covered += gap_area(inner_curvature, inner_curvature, inner_curvature, iterations)
    covered += 3 * gap_area(
        outer_curvature, inner_curvature, inner_curvature, iterations
    )
    return 1 - covered


if __name__ == "__main__":
    print(f"{uncovered_fraction(10):.8f}")
