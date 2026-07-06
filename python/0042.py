"""
Project Euler Problem 42: Coded Triangle Numbers
https://projecteuler.net/problem=42

Using the supplied words file, count words whose alphabetical value is a
triangle number.

Answer: 162
"""
from pathlib import Path

WORDS_FILE = Path(__file__).resolve().parent.parent / "data" / "0042_words.txt"


def triangle_word_count() -> int:
    words = WORDS_FILE.read_text().replace('"', "").split(",")
    values = [sum(ord(c) - ord("A") + 1 for c in w) for w in words]
    triangles = set()
    n, t = 1, 1
    while t <= max(values):
        triangles.add(t)
        n += 1
        t = n * (n + 1) // 2
    return sum(1 for v in values if v in triangles)


if __name__ == "__main__":
    print(triangle_word_count())
