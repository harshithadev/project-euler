"""
Project Euler Problem 480: The Last Question
https://projecteuler.net/problem=480

Evaluate the requested lexicographic word expression.

Answer: turnthestarson
"""

from collections import Counter
from functools import lru_cache
from math import comb


PHRASE = "thereisasyetinsufficientdataforameaningfulanswer"
MAX_LENGTH = 15
COUNTER = Counter(PHRASE)
LETTERS = tuple(sorted(COUNTER))
BASE_COUNTS = tuple(COUNTER[letter] for letter in LETTERS)
INDEX = {letter: index for index, letter in enumerate(LETTERS)}


@lru_cache(maxsize=None)
def suffix_count(counts, maximum_length):
    ways = [1] + [0] * maximum_length
    for available in counts:
        updated = ways.copy()
        for length, count in enumerate(ways):
            for used in range(1, min(available, maximum_length - length) + 1):
                updated[length + used] += count * comb(length + used, used)
        ways = updated
    return sum(ways)


def position(word):
    counts = list(BASE_COUNTS)
    before = 0
    for offset, letter in enumerate(word):
        for index, candidate in enumerate(LETTERS):
            if candidate >= letter:
                break
            if counts[index]:
                counts[index] -= 1
                before += suffix_count(
                    tuple(counts), MAX_LENGTH - offset - 1
                )
                counts[index] += 1
        index = INDEX[letter]
        counts[index] -= 1
        if counts[index] < 0:
            raise ValueError("word exceeds the available letter multiset")
        if offset < len(word) - 1:
            before += 1
    return before + 1


def word_at(position_value):
    counts = list(BASE_COUNTS)
    prefix = ""
    while True:
        if prefix:
            if position_value == 1:
                return prefix
            position_value -= 1
        for index, letter in enumerate(LETTERS):
            if not counts[index]:
                continue
            counts[index] -= 1
            count = suffix_count(
                tuple(counts), MAX_LENGTH - len(prefix) - 1
            )
            if position_value <= count:
                prefix += letter
                break
            position_value -= count
            counts[index] += 1
        else:
            raise ValueError("position is outside the word list")


if __name__ == "__main__":
    assert word_at(10) == "aaaaaacdee"
    assert position("euler") == 115246685191495243
    assert word_at(525069350231428029) == "ywuuttttssssrrr"
    target = (
        position("legionary")
        + position("calorimeters")
        - position("annihilate")
        + position("orchestrated")
        - position("fluttering")
    )
    print(word_at(target))
