"""
Project Euler Problem 138: Special Isosceles Triangles
https://projecteuler.net/problem=138

Sum the leg lengths of the twelve smallest integral isosceles triangles whose
height differs from their base by one.

Answer: 1118049290473932
"""


def special_isosceles_leg_sum(count: int) -> int:
    """The Pell-equation solutions give leg lengths 17, 305, ... with the
    recurrence L_n=18*L_(n-1)-L_(n-2)."""
    previous, current = 1, 17
    total = 0
    for _ in range(count):
        total += current
        previous, current = current, 18 * current - previous
    return total


if __name__ == "__main__":
    print(special_isosceles_leg_sum(12))
