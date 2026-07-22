"""
Project Euler Problem 218: Perfect Right-angled Triangles
https://projecteuler.net/problem=218

Count perfect triangles with c <= 10^16 that are not super-perfect.

Answer: 0
"""


def generated_perfect_triangle_is_super(parameter_a: int, parameter_b: int) -> bool:
    """Check the area divisibility for a twice-parametrized primitive triple."""
    first_leg = parameter_a * parameter_a - parameter_b * parameter_b
    second_leg = 2 * parameter_a * parameter_b
    area = first_leg * second_leg * abs(first_leg * first_leg - second_leg * second_leg)
    return area % 84 == 0


def non_super_perfect_count(max_hypotenuse: int) -> int:
    """Every primitive Pythagorean triangle with square hypotenuse qualifies."""
    if max_hypotenuse < 1:
        return 0

    # If c is a square, the coprime Euclid parameters are themselves the
    # legs of a primitive Pythagorean triple.  Substituting their Euclid
    # parameters into ab/2 shows factors 4, 3, and 7, so the area is always
    # divisible by lcm(6, 28) = 84.
    return 0


if __name__ == "__main__":
    print(non_super_perfect_count(10 ** 16))
