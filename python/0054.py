"""
Project Euler Problem 54: Poker Hands
https://projecteuler.net/problem=54

How many of the 1000 poker hands in the supplied file does Player 1 win?

Answer: 376
"""
from collections import Counter
from pathlib import Path

HANDS_FILE = Path(__file__).resolve().parent.parent / "data" / "0054_poker.txt"
VALUES = {c: i for i, c in enumerate("23456789TJQKA", start=2)}


def hand_rank(cards: list[str]) -> tuple:
    """Return a tuple that sorts by poker strength: (category, tiebreakers).
    Counter multiplicities distinguish pairs/trips/quads/full houses."""
    values = sorted((VALUES[c[0]] for c in cards), reverse=True)
    suits = {c[1] for c in cards}
    counts = Counter(values)
    # sort by (multiplicity, value) so e.g. full house compares trips first
    by_count = sorted(counts, key=lambda v: (counts[v], v), reverse=True)
    shape = sorted(counts.values(), reverse=True)

    is_flush = len(suits) == 1
    is_straight = len(counts) == 5 and values[0] - values[4] == 4
    if values == [14, 5, 4, 3, 2]:  # wheel: ace plays low
        is_straight, by_count = True, [5, 4, 3, 2, 1]

    if is_straight and is_flush:
        category = 8
    elif shape == [4, 1]:
        category = 7
    elif shape == [3, 2]:
        category = 6
    elif is_flush:
        category = 5
    elif is_straight:
        category = 4
    elif shape == [3, 1, 1]:
        category = 3
    elif shape == [2, 2, 1]:
        category = 2
    elif shape == [2, 1, 1, 1]:
        category = 1
    else:
        category = 0
    return (category, by_count)


def player_one_wins() -> int:
    wins = 0
    for line in HANDS_FILE.read_text().splitlines():
        cards = line.split()
        if hand_rank(cards[:5]) > hand_rank(cards[5:]):
            wins += 1
    return wins


if __name__ == "__main__":
    print(player_one_wins())
