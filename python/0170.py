"""
Project Euler Problem 170: Pandigital Concatenating Products
https://projecteuler.net/problem=170

Find the largest 0-to-9 pandigital concatenated product whose inputs are also
0-to-9 pandigital when concatenated.

Answer: 9857164023
"""
from itertools import permutations
from math import gcd, isqrt


PANDIGITAL = "0123456789"


def divisors_above_one(number: int) -> list[int]:
    divisors = []
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            divisors.append(divisor)
            if divisor * divisor != number:
                divisors.append(number // divisor)
    if number > 1:
        divisors.append(number)
    return divisors


def has_pandigital_inputs(chunks: list[int]) -> bool:
    """Test every possible common multiplier of the product chunks."""
    common = chunks[0]
    for chunk in chunks[1:]:
        common = gcd(common, chunk)
    for multiplier in divisors_above_one(common):
        inputs = str(multiplier) + "".join(str(chunk // multiplier) for chunk in chunks)
        if len(inputs) == 10 and "".join(sorted(inputs)) == PANDIGITAL:
            return True
    return False


def largest_pandigital_product() -> int:
    """Try output permutations in descending order and return the first hit."""
    for output_digits in permutations(reversed(PANDIGITAL)):
        for cuts in range(1, 1 << 9):
            chunks = []
            start = 0
            for position in range(9):
                if cuts >> position & 1:
                    digits = output_digits[start:position + 1]
                    if digits[0] == "0":
                        break
                    chunks.append(int("".join(digits)))
                    start = position + 1
            else:
                digits = output_digits[start:]
                if digits[0] != "0":
                    chunks.append(int("".join(digits)))
                    if has_pandigital_inputs(chunks):
                        return int("".join(output_digits))
    raise ValueError("no pandigital concatenated product found")


if __name__ == "__main__":
    print(largest_pandigital_product())
