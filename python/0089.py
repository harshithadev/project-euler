"""
Project Euler Problem 89: Roman Numerals
https://projecteuler.net/problem=89

How many characters are saved by rewriting the file's roman numerals in
minimal form?

Answer: 743
"""
from pathlib import Path

ROMAN_FILE = Path(__file__).resolve().parent.parent / "data" / "0089_roman.txt"

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
MINIMAL = (
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
    (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
    (5, "V"), (4, "IV"), (1, "I"),
)


def parse_roman(s: str) -> int:
    total = 0
    for i, c in enumerate(s):
        v = VALUES[c]
        total += -v if i + 1 < len(s) and VALUES[s[i + 1]] > v else v
    return total


def to_minimal(n: int) -> str:
    out = []
    for value, symbol in MINIMAL:
        count, n = divmod(n, value)
        out.append(symbol * count)
    return "".join(out)


def characters_saved() -> int:
    saved = 0
    for line in ROMAN_FILE.read_text().split():
        saved += len(line) - len(to_minimal(parse_roman(line)))
    return saved


if __name__ == "__main__":
    print(characters_saved())
