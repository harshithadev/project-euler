"""
Project Euler Problem 295: Lenticular Holes
https://projecteuler.net/problem=295

Count distinct lenticular radius pairs with both radii at most 100,000.

Answer: 4884650818
"""
from math import gcd, isqrt, sqrt


def _extended_gcd(left: int, right: int):
    if right == 0:
        return left, 1, 0
    divisor, x, y = _extended_gcd(right, left % right)
    return divisor, y, x - left // right * y


def _inside_interval(u, v, centre_x, centre_y, radius_squared, x, y):
    # Points on the lattice line are (x,y)+t(u,v).  Solve the resulting
    # quadratic inequality exactly for integral t.
    coefficient = u * u + v * v
    dx, dy = x - centre_x, y - centre_y
    linear = 2 * (u * dx + v * dy)
    constant = dx * dx + dy * dy - radius_squared
    discriminant = linear * linear - 4 * coefficient * constant
    if discriminant <= 0:
        return None
    bound = isqrt(discriminant - 1)
    denominator = 2 * coefficient
    minimum = -(-(-linear - bound) // denominator)
    maximum = (-linear + bound) // denominator
    return (minimum, maximum) if minimum <= maximum else None


def _line_hits_lens(u, v, m, offset, bezout_u, bezout_v):
    squared_chord = u * u + v * v
    left_x = (u - m * v) // 2
    left_y = (v + m * u) // 2
    right_x = (u + m * v) // 2
    right_y = (v - m * u) // 2
    radius_squared = squared_chord * (1 + m * m) // 4
    x, y = -offset * bezout_v, offset * bezout_u
    left = _inside_interval(
        u, v, left_x, left_y, radius_squared, x, y,
    )
    right = _inside_interval(
        u, v, right_x, right_y, radius_squared, x, y,
    )
    return (left is not None and right is not None
            and max(left[0], right[0]) <= min(left[1], right[1]))


def _minimum_empty_parameter(u: int, v: int, maximum: int):
    squared_chord = u * u + v * v
    divisor, bezout_u, bezout_v = _extended_gcd(u, v)
    if divisor != 1:
        return None
    for m in range(1, maximum + 1, 2):
        maximum_offset = int(
            squared_chord / (2.0 * (sqrt(1 + m * m) + m))
        )
        if all(not _line_hits_lens(u, v, m, offset,
                                   bezout_u, bezout_v)
               for offset in range(1, maximum_offset + 1)):
            return m
    return None


def lenticular_pair_count(limit: int) -> int:
    # A primitive odd chord vector (u,v) has s=u^2+v^2.  Empty-lens geometry
    # implies s<=4N.  For odd m the associated squared radius is s(1+m^2)/4.
    chord_limit = 4 * limit
    representations = {}
    for u in range(1, isqrt(chord_limit) + 1, 2):
        for v in range(1, isqrt(chord_limit - u * u) + 1, 2):
            if gcd(u, v) == 1:
                squared_chord = u * u + v * v
                representations.setdefault(squared_chord, []).append((u, v))

    radius_chords = {}
    for squared_chord, vectors in representations.items():
        maximum = isqrt(4 * limit * limit // squared_chord - 1)
        minimum = None
        for u, v in vectors:
            candidate = _minimum_empty_parameter(u, v, maximum)
            if candidate is not None:
                minimum = candidate if minimum is None else min(minimum, candidate)
        if minimum is None:
            continue
        for m in range(minimum, maximum + 1, 2):
            radius_squared = squared_chord * (1 + m * m) // 4
            radius_chords.setdefault(radius_squared, set()).add(squared_chord)

    # Two radii form a lenticular pair exactly when their possible primitive
    # chord sets intersect.  Group equal sets to count all r1<=r2 pairs.
    groups = {}
    for chords in radius_chords.values():
        key = tuple(sorted(chords))
        groups[key] = groups.get(key, 0) + 1
    items = list(groups.items())
    total = sum(count * (count + 1) // 2 for _, count in items)
    for left in range(len(items)):
        left_chords, left_count = items[left]
        left_set = set(left_chords)
        for right in range(left + 1, len(items)):
            right_chords, right_count = items[right]
            if left_set.intersection(right_chords):
                total += left_count * right_count
    return total


if __name__ == "__main__":
    print(lenticular_pair_count(100_000))
