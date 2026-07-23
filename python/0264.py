"""
Project Euler Problem 264: Triangle Centres
https://projecteuler.net/problem=264

Sum the perimeters of lattice triangles with circumcentre (0,0), orthocentre
(5,0), and perimeter at most 100,000.

Answer: 2816417.1055
"""
from math import fsum, gcd, hypot, isqrt, sqrt


Point = tuple[int, int]


def ceiling_division(numerator: int, denominator: int) -> int:
    return -((-numerator) // denominator)


def perfect_square_root(number: int) -> int | None:
    if number < 0:
        return None
    root = isqrt(number)
    return root if root * root == number else None


def triangle_perimeter(vertices: tuple[Point, Point, Point]) -> float:
    first, second, third = vertices
    return (
        hypot(first[0] - second[0], first[1] - second[1])
        + hypot(second[0] - third[0], second[1] - third[1])
        + hypot(third[0] - first[0], third[1] - first[1])
    )


def triangle_perimeters(limit: int) -> list[float]:
    # With position vectors a,b,c and circumcentre O, the orthocentre is
    # h=a+b+c.  Put d=b+c=(gp,gq) in a primitive direction and P=b-c,
    # perpendicular to d.  Equal radii reduce the search to the square test
    # |P|^2 = 3|d|^2 - 40*d_x + 100.
    radius_squared_limit = (limit / 4) ** 2
    direction_norm_limit = 20 * limit + 100
    coordinate_limit = isqrt(direction_norm_limit) + 1
    seen: set[tuple[Point, Point, Point]] = set()
    perimeters = []

    # d=0 is the one direction not represented below.
    circle_points = set()
    for x in range(-5, 6):
        y = perfect_square_root(25 - x * x)
        if y is not None:
            circle_points.add((x, y))
            circle_points.add((x, -y))
    orthocentre = (5, 0)
    for second in circle_points:
        third = (-second[0], -second[1])
        triangle = tuple(sorted((orthocentre, second, third)))
        if len(set(triangle)) == 3 and triangle not in seen:
            perimeter = triangle_perimeter(triangle)
            if perimeter <= limit:
                seen.add(triangle)
                perimeters.append(perimeter)

    for p in range(coordinate_limit + 1):
        if p * p > direction_norm_limit:
            break
        maximum_q = isqrt(direction_norm_limit - p * p)
        for q in range(-maximum_q, maximum_q + 1):
            if p == 0 and q != 1:
                continue
            if gcd(p, abs(q)) != 1:
                continue
            norm = p * p + q * q
            if norm == 0:
                continue

            # norm divides 40gp-100.  Solve this linear congruence for g.
            coefficient = (40 * p) % norm
            target = 100 % norm
            common = gcd(coefficient, norm)
            if target % common:
                continue
            reduced_modulus = norm // common
            if reduced_modulus == 1:
                first_g = 0
            else:
                first_g = (
                    target // common
                    * pow(coefficient // common, -1, reduced_modulus)
                ) % reduced_modulus

            maximum_g = int((limit / 2) / sqrt(norm)) + 2
            if p == 0 or norm <= 100:
                minimum_g = 1
            else:
                minimum_g = max(1, (norm - 100 + 40 * p - 1) // (40 * p))
            if minimum_g > maximum_g:
                continue

            minimum_k = ceiling_division(-maximum_g - first_g, reduced_modulus)
            maximum_k = (maximum_g - first_g) // reduced_modulus
            for k in range(minimum_k, maximum_k + 1):
                scale = first_g + k * reduced_modulus
                if scale == 0 or abs(scale) < minimum_g:
                    continue
                p_vector_squared = 3 * scale * scale * norm - 40 * scale * p + 100
                if p_vector_squared <= 0 or p_vector_squared % norm:
                    continue
                perpendicular_scale = perfect_square_root(p_vector_squared // norm)
                if perpendicular_scale is None:
                    continue
                if (
                    (scale * p + perpendicular_scale * q) % 2
                    or (scale * q - perpendicular_scale * p) % 2
                ):
                    continue

                first = (5 - scale * p, -scale * q)
                second = (
                    (scale * p + perpendicular_scale * q) // 2,
                    (scale * q - perpendicular_scale * p) // 2,
                )
                third = (
                    (scale * p - perpendicular_scale * q) // 2,
                    (scale * q + perpendicular_scale * p) // 2,
                )
                triangle = tuple(sorted((first, second, third)))
                if len(set(triangle)) < 3 or triangle in seen:
                    continue
                radius_squared = first[0] ** 2 + first[1] ** 2
                if radius_squared > radius_squared_limit:
                    continue
                perimeter = triangle_perimeter(triangle)
                if perimeter <= limit + 1e-9:
                    seen.add(triangle)
                    perimeters.append(perimeter)
    return perimeters


def perimeter_sum(limit: int) -> tuple[float, int]:
    perimeters = triangle_perimeters(limit)
    return fsum(perimeters), len(perimeters)


if __name__ == "__main__":
    total, _ = perimeter_sum(100_000)
    print(f"{total:.4f}")
