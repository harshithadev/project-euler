"""
Project Euler Problem 19: Counting Sundays
https://projecteuler.net/problem=19

How many Sundays fell on the first of the month during the twentieth
century (1 Jan 1901 to 31 Dec 2000)?

Answer: 171
"""
from datetime import date


def first_of_month_sundays() -> int:
    return sum(
        1
        for year in range(1901, 2001)
        for month in range(1, 13)
        if date(year, month, 1).weekday() == 6
    )


if __name__ == "__main__":
    print(first_of_month_sundays())
