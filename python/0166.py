"""
Project Euler Problem 166: Criss Cross
https://projecteuler.net/problem=166

Count 4 by 4 digit grids whose rows, columns, and diagonals have one sum.

Answer: 7130034
"""
from collections import Counter
from itertools import product


def criss_cross_count(maximum_digit: int = 9) -> int:
    """Meet in the middle on the upper and lower pairs of rows."""
    rows_by_sum = [[] for _ in range(4 * maximum_digit + 1)]
    for row in product(range(maximum_digit + 1), repeat=4):
        rows_by_sum[sum(row)].append(row)

    total = 0
    for target, rows in enumerate(rows_by_sum):
        lower_pairs = Counter()
        for third in rows:
            for fourth in rows:
                lower_pairs[(
                    third[0] + fourth[0],
                    third[1] + fourth[1],
                    third[2] + fourth[2],
                    third[3] + fourth[3],
                    third[2] + fourth[3],
                    third[1] + fourth[0],
                )] += 1

        for first in rows:
            for second in rows:
                total += lower_pairs[(
                    target - first[0] - second[0],
                    target - first[1] - second[1],
                    target - first[2] - second[2],
                    target - first[3] - second[3],
                    target - first[0] - second[1],
                    target - first[3] - second[2],
                )]
    return total


if __name__ == "__main__":
    print(criss_cross_count())
