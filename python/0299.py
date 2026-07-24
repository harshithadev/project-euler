"""
Project Euler Problem 299: Three Similar Triangles
https://projecteuler.net/problem=299

Count qualifying triplets (a,b,d) with b+d<100,000,000.

Answer: 549936643
"""
from math import gcd, isqrt


def _incenter_family(limit: int) -> int:
    # Primitive Pythagorean triples are generated once by the Berggren tree.
    # Each scaling with leg sum below the strict bound gives two ordered pairs.
    maximum = limit - 1
    total = 0
    pending = [(3, 4, 5)]
    while pending:
        a, b, c = pending.pop()
        leg_sum = a + b
        if leg_sum > maximum:
            continue
        total += maximum // leg_sum
        children = (
            (a - 2*b + 2*c, 2*a - b + 2*c, 2*a - 2*b + 3*c),
            (a + 2*b + 2*c, 2*a + b + 2*c, 2*a + 2*b + 3*c),
            (-a + 2*b + 2*c, -2*a + b + 2*c, -2*a + 2*b + 3*c),
        )
        for child in children:
            if child[0] + child[1] <= maximum:
                pending.append(child)
    return 2 * total


def _parallel_family(limit: int) -> int:
    maximum_b = (limit - 1) // 2
    total = 0
    for u in range(1, isqrt(2 * maximum_b) + 2, 2):
        discriminant = 2 * maximum_b - u * u
        if discriminant < 0:
            break
        maximum_v = (isqrt(discriminant) - u) // 2
        for v in range(1, maximum_v + 1):
            if gcd(u, v) == 1:
                primitive_b = u * u + 2 * v * v + 2 * u * v
                total += maximum_b // primitive_b
    return total


def similar_triangle_count(limit: int) -> int:
    return _incenter_family(limit) + _parallel_family(limit)


if __name__ == "__main__":
    print(similar_triangle_count(100_000_000))
