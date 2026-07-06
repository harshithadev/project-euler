"""
Project Euler Problem 29: Distinct Powers
https://projecteuler.net/problem=29

How many distinct terms are in the sequence a^b for 2 <= a <= 100 and
2 <= b <= 100?

Answer: 9183
"""


def distinct_powers(limit: int) -> int:
    return len({a ** b for a in range(2, limit + 1) for b in range(2, limit + 1)})


if __name__ == "__main__":
    print(distinct_powers(100))
