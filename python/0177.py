"""
Project Euler Problem 177: Integer Angled Quadrilaterals
https://projecteuler.net/problem=177

Count non-similar convex quadrilaterals whose eight diagonal-split angles are
positive integral numbers of degrees.

Answer: 129325
"""
import numpy as np


def canonical_angles(angles: tuple[int, ...]) -> tuple[int, ...]:
    """Canonicalize cyclic corner-angle pairs under rotation and reflection."""
    variants = [angles[2 * shift:] + angles[:2 * shift] for shift in range(4)]
    reflected = (
        angles[1], angles[0], angles[7], angles[6],
        angles[5], angles[4], angles[3], angles[2],
    )
    variants.extend(
        reflected[2 * shift:] + reflected[:2 * shift]
        for shift in range(4)
    )
    return min(variants)


def integer_quadrilateral_count() -> int:
    """Solve one corner angle by the sine rule, then deduplicate symmetries."""
    radians = np.pi / 180
    sines = np.sin(np.arange(541) * radians)
    cosines = np.cos(np.arange(181) * radians)
    quadrilaterals = set()

    # a,b are the angles of triangle ABC at A,C; c,d are the corresponding
    # angles of triangle ADC.  g=ABD is enumerated and d is solved directly.
    for a in range(1, 179):
        maximum = 179 - a
        c_values = np.arange(1, maximum + 1, dtype=np.int16)[:, None]
        for b in range(1, maximum + 1):
            maximum_g = 179 - a - b
            if maximum_g < 1:
                continue
            g_values = np.arange(1, maximum_g + 1, dtype=np.int16)[None, :]
            valid_triangle = c_values + g_values < 180 - a
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio = (
                    sines[g_values] * sines[b]
                    / (sines[a + c_values + g_values] * sines[a + b])
                )
                d_angles = np.degrees(np.arctan2(
                    ratio * sines[c_values],
                    1 - ratio * cosines[c_values],
                ))
            d_values = np.rint(d_angles).astype(np.int16)
            integral = (
                valid_triangle
                & (np.abs(d_angles - d_values) < 1e-9)
                & (d_values > 0)
                & (a + g_values > d_values)
                & (b + d_values < 180)
                & (c_values + d_values < 180)
            )

            for c_index, g_index in np.argwhere(integral):
                c = int(c_values[c_index, 0])
                g = int(g_values[0, g_index])
                d = int(d_values[c_index, g_index])
                delta = 180 - a - b - g
                theta = 180 - a - c - g
                eta = a + g - d
                # Each pair follows the boundary orientation: incoming side,
                # diagonal, outgoing side.  This makes dihedral actions exact.
                quadrilaterals.add(canonical_angles(
                    (c, a, g, delta, b, d, eta, theta)
                ))
    return len(quadrilaterals)


if __name__ == "__main__":
    print(integer_quadrilateral_count())
