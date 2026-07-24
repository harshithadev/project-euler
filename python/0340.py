"""
Project Euler Problem 340: Crazy Function
https://projecteuler.net/problem=340

Find the last nine digits of S(21^7, 7^21, 12^7).

Answer: 291504964
"""


def crazy_function_sum(a: int, b: int, c: int,
                       modulus: int) -> int:
    """Sum the piecewise-linear closed form of F over 0..b."""
    full_blocks, remainder = divmod(b, a)
    slope = 4 * a - 3 * c
    intercept = 4 * (a - c)

    input_sum = b * (b + 1) // 2
    full_offsets = a * (
        slope * full_blocks * (full_blocks - 1) // 2
        + intercept * full_blocks
    )
    partial_offset = (
        (remainder + 1)
        * (slope * full_blocks + intercept)
    )
    return (
        input_sum + full_offsets + partial_offset
    ) % modulus


if __name__ == "__main__":
    print(crazy_function_sum(
        21 ** 7, 7 ** 21, 12 ** 7, 10 ** 9
    ))
