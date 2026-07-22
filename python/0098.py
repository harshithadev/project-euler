"""
Project Euler Problem 98: Anagramic Squares
https://projecteuler.net/problem=98

Find the largest square produced by a one-to-one letter/digit mapping shared
by two anagram words in the supplied word list.

Answer: 18769
"""
import csv
from collections import defaultdict
from itertools import combinations
from math import isqrt
from pathlib import Path

WORDS_FILE = Path(__file__).resolve().parent.parent / "data" / "0098_words.txt"


def pattern(text: str) -> tuple[int, ...]:
    labels: dict[str, int] = {}
    return tuple(labels.setdefault(character, len(labels)) for character in text)


def largest_anagramic_square() -> int:
    """Group anagrams, then index same-length squares by repeated-character
    pattern so only squares capable of a bijective mapping are tested."""
    words = next(csv.reader([WORDS_FILE.read_text()]))
    grouped: dict[str, list[str]] = defaultdict(list)
    for word in words:
        grouped["".join(sorted(word))].append(word)
    anagram_groups = [group for group in grouped.values() if len(group) > 1]

    lengths = {len(group[0]) for group in anagram_groups}
    square_sets: dict[int, set[int]] = {}
    squares_by_pattern: dict[int, dict[tuple[int, ...], list[str]]] = {}
    for length in lengths:
        first_root = isqrt(10 ** (length - 1) - 1) + 1
        last_root = isqrt(10 ** length - 1)
        squares = [str(root * root) for root in range(first_root, last_root + 1)]
        square_sets[length] = {int(square) for square in squares}
        indexed: dict[tuple[int, ...], list[str]] = defaultdict(list)
        for square in squares:
            indexed[pattern(square)].append(square)
        squares_by_pattern[length] = indexed

    best = 0
    for group in anagram_groups:
        length = len(group[0])
        for first_word, second_word in combinations(group, 2):
            candidates = squares_by_pattern[length].get(pattern(first_word), ())
            for square in candidates:
                mapping = dict(zip(first_word, square))
                mapped = "".join(mapping[letter] for letter in second_word)
                mapped_number = int(mapped)
                if mapped[0] != "0" and mapped_number in square_sets[length]:
                    best = max(best, int(square), mapped_number)
    return best


if __name__ == "__main__":
    print(largest_anagramic_square())
