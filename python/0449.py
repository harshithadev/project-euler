"""
Project Euler Problem 449: Chocolate Covered Candy
https://projecteuler.net/problem=449

Find the volume coating the ellipsoid a=3, b=1 to eight decimals.

Answer: 103.37870096
"""

from math import atan, atanh, pi, sqrt


def chocolate_volume(equatorial: float, polar: float, thickness=1.0):
    if equatorial == polar:
        area = 4 * pi * equatorial**2
        mean_curvature = 4 * pi * equatorial
    elif equatorial > polar:
        eccentricity = sqrt(
            1 - polar**2 / equatorial**2
        )
        area = (
            2 * pi * equatorial**2
            * (
                1
                + polar**2 / equatorial**2
                * atanh(eccentricity) / eccentricity
            )
        )
        mean_curvature = (
            2 * pi * polar
            + 2 * pi * equatorial / eccentricity
            * atan(equatorial * eccentricity / polar)
        )
    else:
        raise ValueError("Only the problem's oblate case is required")
    return (
        area * thickness
        + mean_curvature * thickness**2
        + 4 * pi / 3 * thickness**3
    )


if __name__ == "__main__":
    assert abs(chocolate_volume(1, 1) - 28 * pi / 3) < 1e-12
    assert abs(chocolate_volume(2, 1) - 60.35475635) < 1e-8
    print(f"{chocolate_volume(3, 1):.8f}")
