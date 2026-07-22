"""
Project Euler Problem 135: Same Differences
https://projecteuler.net/problem=135

Count positive n below one million for which x^2-y^2-z^2=n has exactly ten
solutions in consecutive arithmetic-progression terms x>y>z.

Answer: 4989
"""


def same_difference_count(limit: int, solutions: int) -> int:
    """With u=d+z and v=3d-z, every solution corresponds to n=uv, u+v
    divisible by four, and 0<v<3u.  Enumerate those factor pairs directly."""
    counts = bytearray(limit)
    for u in range(1, limit):
        first_v = (-u) % 4 or 4
        max_v = min(3 * u - 1, (limit - 1) // u)
        for v in range(first_v, max_v + 1, 4):
            counts[u * v] += 1
    return counts.count(solutions)


if __name__ == "__main__":
    print(same_difference_count(1_000_000, 10))
