"""
Project Euler Problem 139: Pythagorean Tiles
https://projecteuler.net/problem=139

Count integer right triangles with perimeter below one hundred million whose
four-copy central square tiles the outer square.

Answer: 10057761
"""


def pythagorean_tiling_count(limit: int) -> int:
    """Primitive qualifying perimeters form the Pell sequence 12, 70, ...
    with p_n=6*p_(n-1)-p_(n-2); every positive multiple also qualifies."""
    previous, current = 12, 70
    total = 0
    while previous < limit:
        total += (limit - 1) // previous
        previous, current = current, 6 * current - previous
    return total


if __name__ == "__main__":
    print(pythagorean_tiling_count(100_000_000))
