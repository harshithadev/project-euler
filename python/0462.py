"""
Project Euler Problem 462: Permutation of 3-smooth Numbers
https://projecteuler.net/problem=462

Find F(10^18), in scientific notation rounded to ten decimal places.

Answer: 5.5350769703e1512
"""

from math import factorial


def diagram(number):
    rows = []
    power_of_three = 1
    while power_of_three <= number:
        rows.append((number // power_of_three).bit_length())
        power_of_three *= 3
    return rows


def permutations(number):
    rows = diagram(number)
    column_heights = [
        sum(row > column for row in rows) for column in range(rows[0])
    ]
    hook_product = 1
    for row_index, row in enumerate(rows):
        for column in range(row):
            hook_product *= (
                row - column + column_heights[column] - row_index - 1
            )
    return factorial(sum(rows)) // hook_product


def scientific(integer, decimals=10):
    digits = str(integer)
    exponent = len(digits) - 1
    significant = decimals + 1
    rounded = int(digits[:significant])
    if len(digits) > significant and digits[significant] >= "5":
        rounded += 1
    rounded_digits = str(rounded)
    if len(rounded_digits) > significant:
        exponent += 1
        rounded_digits = rounded_digits[:significant]
    return (
        f"{rounded_digits[0]}.{rounded_digits[1:].ljust(decimals, '0')}"
        f"e{exponent}"
    )


if __name__ == "__main__":
    assert permutations(6) == 5
    assert permutations(8) == 9
    assert permutations(20) == 450
    assert scientific(permutations(1000)) == "8.8521816557e21"
    print(scientific(permutations(10**18)))
