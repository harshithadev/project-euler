"""
Project Euler Problem 22: Names Scores
https://projecteuler.net/problem=22

Sort the names in the supplied file alphabetically; each name's score is its
alphabetical value times its (1-based) position. Find the total of all scores.

Answer: 871198282
"""
from pathlib import Path

NAMES_FILE = Path(__file__).resolve().parent.parent / "data" / "0022_names.txt"


def total_name_score() -> int:
    names = sorted(NAMES_FILE.read_text().replace('"', "").split(","))
    return sum(
        (i + 1) * sum(ord(c) - ord("A") + 1 for c in name)
        for i, name in enumerate(names)
    )


if __name__ == "__main__":
    print(total_name_score())
