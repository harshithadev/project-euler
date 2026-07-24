"""
Project Euler Problem 317: Firecracker
https://projecteuler.net/problem=317

Find the volume swept by fragments launched at 20 m/s from height 100 m.

Answer: 1856532.8455
"""
from math import pi


def fragment_region_volume(velocity: float, height: float,
                           gravity: float = 9.81) -> float:
    # The envelope of all trajectories is
    # y = h + v²/(2g) - g*r²/(2v²).  Rotate its area under the curve.
    apex = height + velocity * velocity / (2 * gravity)
    radial_factor = gravity / (2 * velocity * velocity)
    return pi * apex * apex / (2 * radial_factor)


if __name__ == "__main__":
    print(f"{fragment_region_volume(20.0, 100.0):.4f}")
