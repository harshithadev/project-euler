"""
Project Euler Problem 94: Almost Equilateral Triangles
https://projecteuler.net/problem=94

Sum the perimeters, up to one billion, of integral-area triangles whose equal
sides differ from the third side by exactly one.

Answer: 518408346
"""


def almost_equilateral_perimeter_sum(limit: int) -> int:
    """Generate solutions of x^2 - 3*y^2 = 4 by multiplying by 2+sqrt(3).
    Alternating solutions encode sides (a,a,a+1) and (a,a,a-1)."""
    total = 0
    x, y = 2, 0
    while True:
        x, y = 2 * x + 3 * y, x + 2 * y
        perimeter = x + 2 if x % 3 == 2 else x - 2
        if perimeter > limit:
            break
        if perimeter > 4:  # discard the degenerate first Pell solution
            total += perimeter
    return total


if __name__ == "__main__":
    print(almost_equilateral_perimeter_sum(1_000_000_000))
