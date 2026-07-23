"""
Project Euler Problem 257: Angular Bisectors
https://projecteuler.net/problem=257

Count integer-sided triangles of perimeter at most 10^8 for which
area(ABC)/area(AEG) is integral.

Answer: 139012411
"""
from numba import njit


@njit
def gcd(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


@njit
def angular_bisector_triangles(limit: int) -> int:
    # The ratio is (a+b)(a+c)/(bc), hence it can only be 2, 3, or 4.
    # Ratio 4 gives precisely the equilateral triangles.
    total = limit // 3

    # Ratio 2: coprime x<y<=sqrt(2)x.
    maximum_x = int((limit * 2 / (3 + 2 ** 0.5 + 2 / 2 ** 0.5)) ** 0.5) + 10
    for x in range(3, maximum_x + 1):
        maximum_y = int((2 * x * x) ** 0.5)
        while (maximum_y + 1) ** 2 <= 2 * x * x:
            maximum_y += 1
        for y in range(x + 1, maximum_y + 1):
            if gcd(x, y) != 1:
                continue
            scale = y if y % 2 else y // 2
            a = scale * x
            b = scale * (x + y)
            c = x * (2 * x + y) if y % 2 else x * (2 * x + y) // 2
            perimeter = a + b + c
            if perimeter <= limit:
                total += limit // perimeter

    # Ratio 3: coprime x<y<=sqrt(3)x.
    maximum_x = int(
        (
            limit
            * 3
            / (1 + (1 + 3 ** 0.5) / 2 + (3 + 3 ** 0.5) / (2 * 3 ** 0.5))
        )
        ** 0.5
    ) + 10
    for x in range(2, maximum_x + 1):
        maximum_y = int((3 * x * x) ** 0.5)
        while (maximum_y + 1) ** 2 <= 3 * x * x:
            maximum_y += 1
        for y in range(x + 1, maximum_y + 1):
            if gcd(x, y) != 1:
                continue
            if x % 2 == 0:
                denominator = y // 3 if y % 3 == 0 else y
            elif y % 2 == 0:
                denominator = 2 * y // 3 if y % 3 == 0 else 2 * y
            else:
                denominator = y // 3 if y % 3 == 0 else y

            if (x + y) % 2 == 0:
                scale = denominator
            else:
                scale = denominator if denominator % 2 == 0 else 2 * denominator
            a = scale * x
            b = scale * (x + y) // 2
            c = scale * x * (3 * x + y) // (2 * y)
            perimeter = a + b + c
            if perimeter <= limit:
                total += limit // perimeter
    return total


if __name__ == "__main__":
    print(angular_bisector_triangles(100_000_000))
