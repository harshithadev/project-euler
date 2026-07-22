"""
Project Euler Problem 99: Largest Exponential
https://projecteuler.net/problem=99

Find the line in the supplied base/exponent file representing the greatest
numerical value.

Answer: 709
"""
from math import log
from pathlib import Path

BASE_EXP_FILE = Path(__file__).resolve().parent.parent / "data" / "0099_base_exp.txt"


def largest_exponential_line() -> int:
    """Compare base^exponent values through the monotonic score
    exponent*log(base), avoiding construction of the enormous integers."""
    scores = []
    for line_number, line in enumerate(BASE_EXP_FILE.read_text().splitlines(), start=1):
        base, exponent = map(int, line.split(","))
        scores.append((exponent * log(base), line_number))
    return max(scores)[1]


if __name__ == "__main__":
    print(largest_exponential_line())
