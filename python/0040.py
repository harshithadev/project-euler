"""
Project Euler Problem 40: Champernowne's Constant
https://projecteuler.net/problem=40

For Champernowne's constant 0.123456789101112..., find the product of the
digits at positions 1, 10, 100, ..., 1000000.

Answer: 210
"""


def champernowne_digit(position: int) -> int:
    """Skip whole blocks of k-digit numbers arithmetically instead of
    building the million-character string."""
    k, block_start, block_digits = 1, 1, 9
    while position > k * block_digits:
        position -= k * block_digits
        k += 1
        block_start *= 10
        block_digits *= 10
    number = block_start + (position - 1) // k
    return int(str(number)[(position - 1) % k])


def digit_product() -> int:
    product = 1
    for exp in range(7):
        product *= champernowne_digit(10 ** exp)
    return product


if __name__ == "__main__":
    print(digit_product())
