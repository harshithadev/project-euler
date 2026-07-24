"""
Project Euler Problem 372: Pencils of Rays
https://projecteuler.net/problem=372

Find R(2,000,000, 1,000,000,000).

Answer: 301450082318807027
"""

from math import gcd, isqrt


def floor_linear_sum(count: int, modulus: int,
                     multiplier: int, offset: int) -> int:
    result = 0
    while True:
        if multiplier >= modulus:
            result += (
                (count - 1) * count
                * (multiplier // modulus) // 2
            )
            multiplier %= modulus
        if offset >= modulus:
            result += count * (offset // modulus)
            offset %= modulus
        maximum = multiplier * count + offset
        if maximum < modulus:
            return result
        count = maximum // modulus
        offset = maximum % modulus
        multiplier, modulus = modulus, multiplier


def floor_quadratic_surd(
        rational: int, radical: int,
        denominator: int, squarefree: int) -> int:
    absolute_radical = abs(radical)
    root_part = isqrt(
        absolute_radical ** 2 * squarefree
    )
    if radical > 0:
        estimate = (rational + root_part) // denominator
        difference = (
            (estimate + 1) * denominator - rational
        )
        if (
            difference <= 0
            or difference * difference
            <= absolute_radical ** 2 * squarefree
        ):
            estimate += 1
        return estimate

    estimate = (
        rational - root_part - 1
    ) // denominator
    difference = rational - (
        estimate + 1
    ) * denominator
    if (
        difference >= 0
        and difference * difference
        >= absolute_radical ** 2 * squarefree
    ):
        estimate += 1
    return estimate


def normalized(rational: int, radical: int,
               denominator: int) -> tuple[int, int, int]:
    if denominator < 0:
        rational, radical, denominator = (
            -rational, -radical, -denominator
        )
    common = gcd(gcd(abs(rational), abs(radical)), denominator)
    return (
        rational // common,
        radical // common,
        denominator // common,
    )


def reciprocal_surd(rational: int, radical: int,
                    denominator: int,
                    squarefree: int) -> tuple[int, int, int]:
    return normalized(
        denominator * rational,
        -denominator * radical,
        rational * rational - radical * radical * squarefree,
    )


def sum_floor_surd(squarefree: int, count: int) -> int:
    """Return sum floor(i*sqrt(squarefree)), i=1..count."""
    rational, radical, denominator = 0, 1, 1
    result = 0
    sign = 1
    while count > 0:
        integer_part = floor_quadratic_surd(
            rational, radical, denominator, squarefree
        )
        if integer_part:
            result += (
                sign * integer_part * count * (count + 1) // 2
            )
            rational -= integer_part * denominator
        next_count = floor_quadratic_surd(
            rational * count,
            radical * count,
            denominator,
            squarefree,
        )
        if next_count == 0:
            break
        result += sign * count * next_count
        rational, radical, denominator = reciprocal_surd(
            rational, radical, denominator, squarefree
        )
        count = next_count
        sign = -sign
    return result


def pencils_of_rays(lower: int, upper: int) -> int:
    first = lower + 1
    side = upper - lower
    pair_count = side * side
    largest_floor = upper * upper // (first * first)
    last_odd = (
        largest_floor if largest_floor % 2
        else largest_floor - 1
    )

    def below(slope_square: int) -> int:
        """Count y^2 < slope_square*x^2 in the requested square."""
        if slope_square == 1:
            return side * (side - 1) // 2
        root = isqrt(slope_square)
        if root * root == slope_square:
            last_unsaturated = min(upper, upper // root)
            if last_unsaturated < first:
                return pair_count
            count = last_unsaturated - first + 1
            x_sum = (
                first + last_unsaturated
            ) * count // 2
            return (
                root * x_sum - first * count
                + (upper - last_unsaturated) * side
            )

        last_unsaturated = min(
            upper,
            isqrt((upper * upper - 1) // slope_square),
        )
        if last_unsaturated < first:
            return pair_count
        count = last_unsaturated - first + 1
        floor_sum = (
            sum_floor_surd(
                slope_square, last_unsaturated
            )
            - sum_floor_surd(slope_square, lower)
        )
        return (
            floor_sum - lower * count
            + (upper - last_unsaturated) * side
        )

    return sum(
        below(odd + 1) - below(odd)
        for odd in range(1, last_odd + 1, 2)
    )


if __name__ == "__main__":
    print(pencils_of_rays(2_000_000, 1_000_000_000))
